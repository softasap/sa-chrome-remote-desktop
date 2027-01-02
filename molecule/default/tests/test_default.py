import os

import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ['MOLECULE_INVENTORY_FILE']).get_hosts('all')


def test_hosts_file(host):
    f = host.file('/etc/hosts')

    assert f.exists
    assert f.user == 'root'
    assert f.group == 'root'


def test_chrome_remote_desktop_package(host):
    crd = host.package('chrome-remote-desktop')

    assert crd.is_installed


def test_x_display_prerequisites(host):
    # Pull in as deb Depends by the host package.
    assert host.package('xvfb').is_installed
    assert host.package('xserver-xorg-video-dummy').is_installed


def test_host_binary_present(host):
    f = host.file('/opt/google/chrome-remote-desktop/chrome-remote-desktop')

    assert f.exists
    assert f.user == 'root'


def test_host_service_enabled(host):
    crd = host.service('chrome-remote-desktop')

    assert crd.is_enabled
