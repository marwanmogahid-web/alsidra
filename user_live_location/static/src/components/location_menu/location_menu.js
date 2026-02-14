import { Component, onWillStart, useState } from "@odoo/owl";
import { Dropdown } from "@web/core/dropdown/dropdown";
import { DropdownItem } from "@web/core/dropdown/dropdown_item";
import { useDropdownState } from "@web/core/dropdown/dropdown_hooks";
import { rpc } from "@web/core/network/rpc";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";
import { isIosApp } from "@web/core/browser/feature_detection";

export class LocationMenu extends Component {
    static components = {Dropdown, DropdownItem};
    static props = [];
    static template = "user_live_location.location_menu";

    setup() {
        this.ui = useService("ui");
        this.lazySession = useService("lazy_session");
        this.watchId = false;
        this.state = useState({
            isEnabled: false
        });
        this.dropdown = useDropdownState();
        onWillStart(()=> {
            // access lazy session but do no wait for it, to prevent from delaying the whole webclient
            this.lazySession.getValue("live_location_data", () => {
                this.enableDisableLiveLocation()
            });
        });
    }
    
    async enableDisableLiveLocation(){
        const {enabled} = await rpc("/live_location/state");
        this.state.isEnabled = enabled;
        if (enabled) {
            await this.enableLiveLocation()
        } else {
            await this.disableLiveLocation()
        }
    }

    async enableLiveLocation() {
        this.dropdown.close();
        if (!isIosApp() && navigator.geolocation) {
            // iOS app lacks permissions to call `watchPosition`
            this.watchId = navigator.geolocation.watchPosition(
                async ({coords: {latitude, longitude}}) => {
                    const {enabled} = await rpc("/live_location/enable", {
                        latitude,
                        longitude
                    })
                    this.state.isEnabled = enabled;
                },
                async err => {
                    await rpc("/live_location/error")
                    this.state.isEnabled = false;
                },
                {
                    enableHighAccuracy: true,
                }
            )
        }
    }

    async disableLiveLocation() {
        this.dropdown.close();
        const {enabled} = await rpc("/live_location/disable")
        this.state.isEnabled = enabled;
        if (this.watchId) {
            navigator.geolocation.clearWatch(this.watchId);
            this.watchId = false
        }
    }
}

export const systrayLocation = {
    Component: LocationMenu,
};

registry
    .category("systray")
    .add("user_live_location.location_menu", systrayLocation, { sequence: 101 });
