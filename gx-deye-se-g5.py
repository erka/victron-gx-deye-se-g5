#!/usr/bin/python3
import dbus
import dbus.mainloop.glib
from gi.repository import GLib
import time

BATTERY_SERVICE = "com.victronenergy.battery.socketcan_can0"

def invert_value(path):
    try:
        obj = bus.get_object(BATTERY_SERVICE, path)
        iface = dbus.Interface(obj, 'com.victronenergy.BusItem')
        value = iface.GetValue()
        if value is not None:
            iface.SetValue(-value)
    except Exception as e:
        print("Fehler bei {}: {}".format(path, e))

def update_values():
    invert_value("/Dc/0/Current")
    invert_value("/Dc/0/Power")
    return True

time.sleep(10)
dbus.mainloop.glib.DBusGMainLoop(set_as_default=True)
bus = dbus.SystemBus()
GLib.timeout_add_seconds(1, update_values)
print("DBus Inverter Service laeuft...")
GLib.MainLoop().run()
