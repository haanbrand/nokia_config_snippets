import pandas as pd
from jinja2 import Template
from datetime import datetime
import os

# ==========================================
# 1. LOAD EXTERNAL STATIC TEMPLATES
# ==========================================

def load_general_configs(filename):
    """
    Parses a text file with sections marked by >>> HEADER
    Returns a dictionary of {HEADER: content}
    """
    if not os.path.exists(filename):
        print(f"ERROR: General templates file '{filename}' not found.")
        return {}
    
    templates = {}
    current_key = None
    buffer = []
    
    try:
        with open(filename, 'r') as f:
            for line in f:
                if line.strip().startswith(">>>"):
                    if current_key:
                        templates[current_key] = "".join(buffer).strip()
                    current_key = line.strip().replace(">>>", "").strip()
                    buffer = []
                else:
                    buffer.append(line)
            # Capture the last section
            if current_key:
                templates[current_key] = "".join(buffer).strip()
        return templates
    except Exception as e:
        print(f"Error reading template file: {e}")
        return {}

# ==========================================
# 2. DYNAMIC JINJA TEMPLATES
# ==========================================

# --- NI RR CLIENT TEMPLATE ---
ni_rr_client_template_raw = """
# ------------------------------
# BGP Configuration: NI RR Client
# ------------------------------
delete /configure router "Base" bgp
/configure router "Base" bgp admin-state enable
/configure router "Base" bgp authentication-keychain IBGP-AUTH
/configure router "Base" bgp router-id {{system_ip}}
/configure router "Base" bgp rapid-withdrawal true
/configure router "Base" bgp peer-ip-tracking true
/configure router "Base" bgp error-handling update-fault-tolerance true
/configure router "Base" bgp rapid-update vpn-ipv4 true
/configure router "Base" bgp rapid-update evpn true
/configure router "Base" bgp group "TO-NI-RR" admin-state enable
/configure router "Base" bgp group "TO-NI-RR" description "iBGP peering to RRs"
/configure router "Base" bgp group "TO-NI-RR" type internal
/configure router "Base" bgp group "TO-NI-RR" peer-as 65000
/configure router "Base" bgp group "TO-NI-RR" local-address {{system_ip}}
/configure router "Base" bgp group "TO-NI-RR" family vpn-ipv4 true
/configure router "Base" bgp group "TO-NI-RR" family evpn true
/configure router "Base" bgp neighbor "10.24.254.11" admin-state enable
/configure router "Base" bgp neighbor "10.24.254.11" group "TO-NI-RR"
/configure router "Base" bgp neighbor "10.48.254.11" admin-state enable
/configure router "Base" bgp neighbor "10.48.254.11" group "TO-NI-RR"
/configure router "Base" bgp neighbor "10.96.254.11" admin-state enable
/configure router "Base" bgp neighbor "10.96.254.11" group "TO-NI-RR"
"""

# --- SI RR CLIENT TEMPLATE ---
si_rr_client_template_raw = """
# ------------------------------
# BGP Configuration: SI RR Client
# ------------------------------
delete /configure router "Base" bgp
/configure router "Base" bgp admin-state enable
/configure router "Base" bgp authentication-keychain IBGP-AUTH
/configure router "Base" bgp router-id {{system_ip}}
/configure router "Base" bgp rapid-withdrawal true
/configure router "Base" bgp peer-ip-tracking true
/configure router "Base" bgp error-handling update-fault-tolerance true
/configure router "Base" bgp rapid-update vpn-ipv4 true
/configure router "Base" bgp rapid-update evpn true
/configure router "Base" bgp group "TO-SI-RR" admin-state enable
/configure router "Base" bgp group "TO-SI-RR" description "iBGP peering to RRs"
/configure router "Base" bgp group "TO-SI-RR" type internal
/configure router "Base" bgp group "TO-SI-RR" peer-as 65000
/configure router "Base" bgp group "TO-SI-RR" local-address {{system_ip}}
/configure router "Base" bgp group "TO-SI-RR" family vpn-ipv4 true
/configure router "Base" bgp group "TO-SI-RR" family evpn true
/configure router "Base" bgp neighbor "10.192.254.11" admin-state enable
/configure router "Base" bgp neighbor "10.192.254.11" group "TO-SI-RR"
/configure router "Base" bgp neighbor "10.171.254.11" admin-state enable
/configure router "Base" bgp neighbor "10.171.254.11" group "TO-SI-RR"
/configure router "Base" bgp neighbor "10.165.254.11" admin-state enable
/configure router "Base" bgp neighbor "10.165.254.11" group "TO-SI-RR"
"""

# --- NI RR TEMPLATE ---
ni_rr_template_raw = """
# ------------------------------
# BGP Configuration: NI RR
# ------------------------------
delete /configure router "Base" bgp
/configure router "Base" bgp admin-state enable
/configure router "Base" bgp authentication-keychain IBGP-AUTH
/configure router "Base" bgp peer-ip-tracking true
/configure router "Base" bgp router-id {{system_ip}}
/configure router "Base" bgp rapid-withdrawal true
/configure router "Base" bgp error-handling update-fault-tolerance true
/configure router "Base" bgp rapid-update vpn-ipv4 true
/configure router "Base" bgp rapid-update evpn true

/configure router "Base" bgp group "TO-RR-iBGP-FULL-MESH" admin-state enable
/configure router "Base" bgp group "TO-RR-iBGP-FULL-MESH" description "iBGP Full mesh - peering with RRs"
/configure router "Base" bgp group "TO-RR-iBGP-FULL-MESH" type internal
/configure router "Base" bgp group "TO-RR-iBGP-FULL-MESH" peer-as 65000
/configure router "Base" bgp group "TO-RR-iBGP-FULL-MESH" local-address {{system_ip}}
/configure router "Base" bgp group "TO-RR-iBGP-FULL-MESH" family vpn-ipv4 true
/configure router "Base" bgp group "TO-RR-iBGP-FULL-MESH" family evpn true

/configure router "Base" bgp group "TO-CLIENTS-NI" admin-state enable
/configure router "Base" bgp group "TO-CLIENTS-NI" description "iBGP peer with NI RR Clients"
/configure router "Base" bgp group "TO-CLIENTS-NI" type internal
/configure router "Base" bgp group "TO-CLIENTS-NI" peer-as 65000
/configure router "Base" bgp group "TO-CLIENTS-NI" local-address {{system_ip}}
/configure router "Base" bgp group "TO-CLIENTS-NI" family vpn-ipv4 true
/configure router "Base" bgp group "TO-CLIENTS-NI" family evpn true
/configure router "Base" bgp group "TO-CLIENTS-NI" cluster cluster-id {{system_ip}}

/configure router "Base" bgp neighbor "10.24.254.12" admin-state enable
/configure router "Base" bgp neighbor "10.24.254.12" group "TO-CLIENTS-NI"
/configure router "Base" bgp neighbor "10.48.254.12" admin-state enable
/configure router "Base" bgp neighbor "10.48.254.12" group "TO-CLIENTS-NI"
/configure router "Base" bgp neighbor "10.96.254.12" admin-state enable
/configure router "Base" bgp neighbor "10.96.254.12" group "TO-CLIENTS-NI"
/configure router "Base" bgp neighbor "10.133.254.12" admin-state enable
/configure router "Base" bgp neighbor "10.133.254.12" group "TO-CLIENTS-NI"
/configure router "Base" bgp neighbor "10.133.254.11" admin-state enable
/configure router "Base" bgp neighbor "10.133.254.11" group "TO-CLIENTS-NI"

/configure router "Base" bgp neighbor {{rr_neighbor_1}} admin-state enable
/configure router "Base" bgp neighbor {{rr_neighbor_1}} group "TO-RR-iBGP-FULL-MESH"
/configure router "Base" bgp neighbor {{rr_neighbor_2}} admin-state enable
/configure router "Base" bgp neighbor {{rr_neighbor_2}} group "TO-RR-iBGP-FULL-MESH"
/configure router "Base" bgp neighbor "10.192.254.11" admin-state enable
/configure router "Base" bgp neighbor "10.192.254.11" group "TO-RR-iBGP-FULL-MESH"
/configure router "Base" bgp neighbor "10.171.254.11" admin-state enable
/configure router "Base" bgp neighbor "10.171.254.11" group "TO-RR-iBGP-FULL-MESH"
/configure router "Base" bgp neighbor "10.165.254.11" admin-state enable
/configure router "Base" bgp neighbor "10.165.254.11" group "TO-RR-iBGP-FULL-MESH"
"""

# --- SI RR TEMPLATE ---
si_rr_template_raw = """
# ------------------------------
# BGP Configuration: SI RR
# ------------------------------
delete /configure router "Base" bgp
/configure router "Base" bgp admin-state enable
/configure router "Base" bgp authentication-keychain IBGP-AUTH
/configure router "Base" bgp peer-ip-tracking true
/configure router "Base" bgp router-id {{system_ip}}
/configure router "Base" bgp rapid-withdrawal true
/configure router "Base" bgp error-handling update-fault-tolerance true
/configure router "Base" bgp rapid-update vpn-ipv4 true
/configure router "Base" bgp rapid-update evpn true

/configure router "Base" bgp group "TO-RR-iBGP-FULL-MESH" admin-state enable
/configure router "Base" bgp group "TO-RR-iBGP-FULL-MESH" description "iBGP Full mesh - peering with RRs"
/configure router "Base" bgp group "TO-RR-iBGP-FULL-MESH" type internal
/configure router "Base" bgp group "TO-RR-iBGP-FULL-MESH" peer-as 65000
/configure router "Base" bgp group "TO-RR-iBGP-FULL-MESH" local-address {{system_ip}}
/configure router "Base" bgp group "TO-RR-iBGP-FULL-MESH" family vpn-ipv4 true
/configure router "Base" bgp group "TO-RR-iBGP-FULL-MESH" family evpn true

/configure router "Base" bgp group "TO-CLIENTS-SI" admin-state enable
/configure router "Base" bgp group "TO-CLIENTS-SI" description "iBGP peer with SI RR Clients"
/configure router "Base" bgp group "TO-CLIENTS-SI" type internal
/configure router "Base" bgp group "TO-CLIENTS-SI" peer-as 65000
/configure router "Base" bgp group "TO-CLIENTS-SI" local-address {{system_ip}}
/configure router "Base" bgp group "TO-CLIENTS-SI" family vpn-ipv4 true
/configure router "Base" bgp group "TO-CLIENTS-SI" family evpn true
/configure router "Base" bgp group "TO-CLIENTS-SI" cluster cluster-id {{system_ip}}

/configure router "Base" bgp neighbor "10.192.254.12" admin-state enable
/configure router "Base" bgp neighbor "10.192.254.12" group "TO-CLIENTS-SI"
/configure router "Base" bgp neighbor "10.165.254.12" admin-state enable
/configure router "Base" bgp neighbor "10.165.254.12" group "TO-CLIENTS-SI"
/configure router "Base" bgp neighbor "10.171.254.12" admin-state enable
/configure router "Base" bgp neighbor "10.171.254.12" group "TO-CLIENTS-SI"
/configure router "Base" bgp neighbor "10.238.254.12" admin-state enable
/configure router "Base" bgp neighbor "10.238.254.12" group "TO-CLIENTS-SI"
/configure router "Base" bgp neighbor "10.238.254.11" admin-state enable
/configure router "Base" bgp neighbor "10.238.254.11" group "TO-CLIENTS-SI"

/configure router "Base" bgp neighbor {{rr_neighbor_1}} admin-state enable
/configure router "Base" bgp neighbor {{rr_neighbor_1}} group "TO-RR-iBGP-FULL-MESH"
/configure router "Base" bgp neighbor {{rr_neighbor_2}} admin-state enable
/configure router "Base" bgp neighbor {{rr_neighbor_2}} group "TO-RR-iBGP-FULL-MESH"
/configure router "Base" bgp neighbor "10.24.254.11" admin-state enable
/configure router "Base" bgp neighbor "10.24.254.11" group "TO-RR-iBGP-FULL-MESH"
/configure router "Base" bgp neighbor "10.48.254.11" admin-state enable
/configure router "Base" bgp neighbor "10.48.254.11" group "TO-RR-iBGP-FULL-MESH"
/configure router "Base" bgp neighbor "10.96.254.11" admin-state enable
/configure router "Base" bgp neighbor "10.96.254.11" group "TO-RR-iBGP-FULL-MESH"
"""

# --- IXR GLOBAL ROUTER TEMPLATE ---
ixr_router_global_raw = """
# ------------------------------
# IXR Global Router Configuration (ISIS, System)
# ------------------------------
/configure router "Base" isis 0 admin-state enable
/configure router "Base" isis 0 authentication-keychain "ISIS-AUTH"
/configure router "Base" isis 0 csnp-authentication true
/configure router "Base" isis 0 psnp-authentication true
/configure router "Base" isis 0 csnp-authentication authentication-keychain "ISIS-AUTH"
/configure router "Base" isis 0 psnp-authentication authentication-keychain "ISIS-AUTH"
/configure router "Base" isis 0 advertise-router-capability as
/configure router "Base" isis 0 hello-authentication true
/configure router "Base" isis 0 hello-authentication authentication-keychain "ISIS-AUTH"
/configure router "Base" isis 0 level-capability 2
/configure router "Base" isis 0 reference-bandwidth 1000000000
/configure router "Base" isis 0 traffic-engineering true
/configure router "Base" isis 0 loopfree-alternate ti-lfa
/configure router "Base" isis 0 area-address 49.0000
/configure router "Base" isis 0 overload-on-boot timeout 900
/configure router "Base" isis 0 timers spf-wait spf-max-wait 2000
/configure router "Base" isis 0 timers spf-wait spf-initial-wait 50
/configure router "Base" isis 0 timers spf-wait spf-second-wait 100
/configure router "Base" isis 0 timers lsp-wait lsp-max-wait 5000
/configure router "Base" isis 0 timers lsp-wait lsp-initial-wait 10
/configure router "Base" isis 0 timers lsp-wait lsp-second-wait 1000
/configure router "Base" isis 0 traffic-engineering-options application-link-attributes
/configure router "Base" isis 0 segment-routing admin-state enable
/configure router "Base" isis 0 segment-routing adj-sid-hold 300
/configure router "Base" isis 0 segment-routing prefix-sid-range global

/configure router "Base" isis 0 interface "system" admin-state enable
/configure router "Base" isis 0 interface "system" ipv4-node-sid index {{nsid_index}}
/configure router "Base" isis 0 level 2 wide-metrics-only true
/configure router "Base" autonomous-system 65000
/configure router "Base" router-id {{system_ip}}
/configure router "Base" interface "system" admin-state enable
/configure router "Base" interface "system" ipv4 primary address {{system_ip}}
/configure router "Base" interface "system" ipv4 primary prefix-length 32
"""

# --- SAR GLOBAL ROUTER TEMPLATE ---
sar_router_global_raw = """
# ------------------------------
# SAR Global Router Configuration
# ------------------------------
/configure router Base
    autonomous-system 65000
    router-id {{system_ip}}
    isis 0         
        level-capability level-2
        area-id 49.0000       
        auth-keychain "ISIS-AUTH"
        traffic-engineering
        reference-bandwidth 1000000000
        level 2                        
            wide-metrics-only
        exit
        timers
            spf-wait 2000 spf-initial-wait 50 spf-second-wait 100        
        exit
        interface "system"
            passive
            no shutdown
        exit
        no shutdown
    exit
    mpls
        interface "system"
            no shutdown
        exit
    exit
    rsvp
        interface "system"
            no shutdown
        exit
    exit
    ldp
        no shutdown
    exit
exit
"""

# --- IXR L3 INTERFACE TEMPLATE ---
ixr_l3_intf_raw = """
# --- IXR Router Interface: {{ l3_intf }} ---
/configure router "Base" interface "{{l3_intf}}" admin-state enable
/configure router "Base" interface "{{l3_intf}}" description "{{l3_intf_desc}}"
/configure router "Base" interface "{{l3_intf}}" port "{{lag_name}}"
/configure router "Base" interface "{{l3_intf}}" egress qos percent-agg-rate pir 100.0
/configure router "Base" interface "{{l3_intf}}" egress qos percent-agg-rate cir 100.0
/configure router "Base" interface "{{l3_intf}}" ingress qos network-ingress policy-name "NW-INGRESS-POLICERS"
/configure router "Base" interface "{{l3_intf}}" ipv4 primary address {{local_ip}}
/configure router "Base" interface "{{l3_intf}}" ipv4 primary prefix-length 31

/configure router "Base" mpls interface "{{l3_intf}}" admin-state enable
/configure router "Base" rsvp interface "{{l3_intf}}" admin-state enable
/configure router "Base" rsvp interface "{{l3_intf}}" authentication-keychain RSVP-KEYCHAIN

/configure router "Base" isis 0 interface "{{l3_intf}}" admin-state enable
/configure router "Base" isis 0 interface "{{l3_intf}}" interface-type point-to-point
"""

# --- SAR L3 INTERFACE TEMPLATE ---
sar_l3_intf_raw = """
# --- SAR Router Interface: {{ l3_intf }} ---
/configure router Base
    interface "{{l3_intf}}"
        description "{{l3_intf_desc}}"
        address {{local_ip}}/31
        port lag-{{lag_name}}
        qos 3000
        no shutdown
    exit
    isis 0
        interface "{{l3_intf}}"
            interface-type point-to-point
            no shutdown
        exit
    exit
    mpls        
        interface "{{l3_intf}}"
            no shutdown
        exit
    exit
    rsvp
        interface "{{l3_intf}}"
            auth-keychain "RSVP-KEYCHAIN"
            no shutdown
        exit
    exit
exit
"""

# --- PORT & LAG TEMPLATES ---
ixr_port_template_raw = """
# --- Port: {{ port_id }} (IXR) ---
/configure port {{conn_id}} admin-state enable
/configure port {{conn_id}} connector breakout {{breakout}}
/configure port {{conn_id}} description "{{port_desc}}"

/configure port {{port_id}} admin-state enable
/configure port {{port_id}} description "{{port_desc}}"
/configure port {{port_id}} ethernet mode network
/configure port {{port_id}} ethernet encap-type null
/configure port {{port_id}} ethernet hold-time up 5
/configure port {{port_id}} ethernet ssm admin-state enable
/configure port {{port_id}} ethernet egress port-qos-policy policy-name "PORT-QOS"
/configure port {{port_id}} ethernet lldp dest-mac nearest-bridge notification true
/configure port {{port_id}} ethernet lldp dest-mac nearest-bridge receive true
/configure port {{port_id}} ethernet lldp dest-mac nearest-bridge transmit true
/configure port {{port_id}} ethernet lldp dest-mac nearest-bridge tx-tlvs port-desc true
/configure port {{port_id}} ethernet lldp dest-mac nearest-bridge tx-tlvs sys-name true
/configure port {{port_id}} ethernet lldp dest-mac nearest-bridge tx-tlvs sys-desc true
/configure port {{port_id}} ethernet lldp dest-mac nearest-bridge tx-tlvs sys-cap true
/configure port {{port_id}} ethernet lldp dest-mac nearest-bridge tx-mgmt-address system admin-state enable
"""

sar_port_template_raw = """
# --- Port: {{ port_id }} (SAR) ---
/configure port {{port_id}}
        description "{{port_desc}}"
        ethernet
            mode network
            mtu 9212
            network
                queue-policy "4000"
            exit
            lldp
                dest-mac nearest-bridge
                    admin-status tx-rx
                    notification
                    tx-tlvs port-desc sys-name sys-desc sys-cap
                    tx-mgmt-address system
                    port-id-subtype tx-if-alias
                exit
            exit
            ssm
                no shutdown
            exit
        exit
        no shutdown
"""

ixr_lag_template_raw = """
# --- LAG: {{ lag_name }} (IXR) ---
/configure lag "{{lag_name}}" admin-state enable
/configure lag "{{lag_name}}" description "{{lag_desc}}"
/configure lag "{{lag_name}}" encap-type null
/configure lag "{{lag_name}}" mode network
/configure lag "{{lag_name}}" port {{port_id}}
/configure lag "{{lag_name}}" bfd-liveness ipv4 admin-state enable
/configure lag "{{lag_name}}" bfd-liveness ipv4 receive-interval 10
/configure lag "{{lag_name}}" bfd-liveness ipv4 transmit-interval 10
/configure lag "{{lag_name}}" bfd-liveness ipv4 local-ip-address {{local_ip}}
/configure lag "{{lag_name}}" bfd-liveness ipv4 remote-ip-address {{peer_ip}}
"""

sar_lag_template_raw = """
# --- LAG: {{ lag_name }} (SAR) ---
/configure lag {{lag_name}}
        mode network
        port {{port_id}} sub-group 1
        bfd
            family ipv4
                local-ip-address {{local_ip}}
                receive-interval 10
                remote-ip-address {{peer_ip}}
                transmit-interval 10
                no shutdown
            exit
        exit
        no shutdown
    exit
"""

# Compile Templates
ixr_router_global_template = Template(ixr_router_global_raw)
sar_router_global_template = Template(sar_router_global_raw)
ni_rr_client_template = Template(ni_rr_client_template_raw)
si_rr_client_template = Template(si_rr_client_template_raw)
ni_rr_template = Template(ni_rr_template_raw)
si_rr_template = Template(si_rr_template_raw)
ixr_l3_intf_template = Template(ixr_l3_intf_raw)
sar_l3_intf_template = Template(sar_l3_intf_raw)
ixr_port_template = Template(ixr_port_template_raw)
sar_port_template = Template(sar_port_template_raw)
ixr_lag_template = Template(ixr_lag_template_raw)
sar_lag_template = Template(sar_lag_template_raw)

# ==========================================
# 3. DATA INGESTION
# ==========================================

def get_excel_data(filename):
    if not os.path.exists(filename):
        print(f"ERROR: File '{filename}' not found.")
        return None, None
    try:
        df_routers = pd.read_excel(filename, sheet_name='router_info')
        df_circuits = pd.read_excel(filename, sheet_name='circuits')
        df_routers.columns = df_routers.columns.str.strip()
        df_circuits.columns = df_circuits.columns.str.strip()
        return df_routers, df_circuits
    except Exception as e:
        print(f"Error reading Excel: {e}")
        return None, None

# ==========================================
# 4. MAIN LOGIC
# ==========================================

def main():
    excel_file = "Nokia_MD_CLI_Gen.xlsx"
    general_templates_file = "Nokia_General_Templates.txt"
    
    print(f"Reading configuration from {excel_file}...")
    df_routers, df_circuits = get_excel_data(excel_file)
    
    # Load the static text snippets from the external file
    general_templates = load_general_configs(general_templates_file)

    if df_routers is None or df_circuits is None:
        return

    output_dir = "router_configs"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    print(f"Found {len(df_routers)} routers. Generating configs...")

    for index, router_row in df_routers.iterrows():
        router_name = router_row['router_name']
        router_model = str(router_row['router_model']).lower().strip()
        bgp_model = str(router_row.get('bgp_model', 'na')).lower().strip()
        system_ip = str(router_row.get('system_ip', '')).strip()
        
        config_content = []
        config_content.append(f"# Configuration for {router_name}")
        config_content.append(f"# Model: {router_model.upper()}")
        config_content.append("# ---------------------------------------")

        # --- IXR GENERIC CONFIG ---
        if 'ixr' in router_model:
            # Load from external file
            config_content.append(general_templates.get('IXR_GENERIC', ''))
            config_content.append(general_templates.get('ISIS_AUTH_IXR', ''))
        elif 'sar' in router_model:
            config_content.append(general_templates.get('SAR_GENERIC', ''))
            config_content.append(general_templates.get('ISIS_AUTH_SAR', ''))
            
        # --- BGP KEYCHAIN AUTH CONFIG ---
        if 'na' not in bgp_model:
             config_content.append(general_templates.get('BGP_AUTH_KEYCHAIN', ''))

        # --- BGP MODEL SPECIFIC CONFIG ---
        if bgp_model == 'ni_rr_client':
            try:
                config_content.append(ni_rr_client_template.render(**router_row.to_dict()))
            except Exception as e:
                print(f"Error rendering NI RR Client BGP for {router_name}: {e}")
                
        elif bgp_model == 'si_rr_client':
            try:
                config_content.append(si_rr_client_template.render(**router_row.to_dict()))
            except Exception as e:
                print(f"Error rendering SI RR Client BGP for {router_name}: {e}")
                
        elif bgp_model == 'ni_rr':
            # Logic to calculate full mesh neighbors for NI RRs
            rr_neighbor_1 = ""
            rr_neighbor_2 = ""
            if system_ip == "10.24.254.11":
                rr_neighbor_1 = "10.48.254.11"
                rr_neighbor_2 = "10.96.254.11"
            elif system_ip == "10.48.254.11":
                rr_neighbor_1 = "10.24.254.11"
                rr_neighbor_2 = "10.96.254.11"
            elif system_ip == "10.96.254.11":
                rr_neighbor_1 = "10.24.254.11"
                rr_neighbor_2 = "10.48.254.11"
            
            ni_rr_data = router_row.to_dict()
            ni_rr_data['rr_neighbor_1'] = rr_neighbor_1
            ni_rr_data['rr_neighbor_2'] = rr_neighbor_2

            try:
                config_content.append(ni_rr_template.render(**ni_rr_data))
            except Exception as e:
                print(f"Error rendering NI RR BGP for {router_name}: {e}")

        elif bgp_model == 'si_rr':
            # Logic to calculate full mesh neighbors for SI RRs
            rr_neighbor_1 = ""
            rr_neighbor_2 = ""
            if system_ip == "10.192.254.11":
                rr_neighbor_1 = "10.171.254.11"
                rr_neighbor_2 = "10.165.254.11"
            elif system_ip == "10.165.254.11":
                rr_neighbor_1 = "10.171.254.11"
                rr_neighbor_2 = "10.192.254.11"
            elif system_ip == "10.171.254.11":
                rr_neighbor_1 = "10.192.254.11"
                rr_neighbor_2 = "10.165.254.11"
            
            si_rr_data = router_row.to_dict()
            si_rr_data['rr_neighbor_1'] = rr_neighbor_1
            si_rr_data['rr_neighbor_2'] = rr_neighbor_2

            try:
                config_content.append(si_rr_template.render(**si_rr_data))
            except Exception as e:
                print(f"Error rendering SI RR BGP for {router_name}: {e}")


        # --- ROUTER GLOBAL CONFIG ---
        if 'ixr' in router_model:
            try:
                config_content.append(ixr_router_global_template.render(**router_row.to_dict()))
            except Exception as e:
                print(f"Error rendering IXR Global Router config for {router_name}: {e}")
        
        elif 'sar' in router_model:
            try:
                config_content.append(sar_router_global_template.render(**router_row.to_dict()))
            except Exception as e:
                print(f"Error rendering SAR Global Router config for {router_name}: {e}")

        # --- CIRCUIT PROCESSING ---
        router_circuits = df_circuits[df_circuits['router_name'] == router_name]
        
        if router_circuits.empty:
            print(f"Warning: No circuits found for {router_name}")
        else:
            for c_index, circuit_row in router_circuits.iterrows():
                row_data = circuit_row.to_dict()
                row_data.update(router_row.to_dict())

                connector = str(row_data.get('connector', ''))
                port_speed = str(row_data.get('port_speed', '10g'))
                peer_router = str(row_data.get('peer_router', 'UNKNOWN'))
                peer_port = str(row_data.get('peer_port', 'UNKNOWN'))
                
                lag_name = f"lag-NW-{peer_router}"
                lag_desc = f"from {router_name} to {peer_router}"
                
                # Setup L3 Interface Names
                l3_intf = f"To_{peer_router}-{peer_port}"
                l3_intf_desc = f"NETW L3 {l3_intf}"

                row_data['lag_name'] = lag_name
                row_data['lag_desc'] = lag_desc
                row_data['l3_intf'] = l3_intf
                row_data['l3_intf_desc'] = l3_intf_desc
                
                # === IXR MODEL ===
                if 'ixr' in router_model:
                    conn_id = f"1/1/{connector}"
                    port_id = f"{conn_id}/1"
                    breakout = f"c1-{port_speed}"
                    
                    row_data['conn_id'] = conn_id
                    row_data['port_id'] = port_id
                    row_data['breakout'] = breakout
                    
                    try:
                        # Render Port, LAG, Interface
                        config_content.append(ixr_port_template.render(**row_data))
                        config_content.append(ixr_lag_template.render(**row_data))
                        config_content.append(ixr_l3_intf_template.render(**row_data))
                    except Exception as e:
                        print(f"Error rendering IXR Logic for {router_name}: {e}")

                # === SAR MODEL ===
                elif 'sar' in router_model:
                    # SAR specific LAG ID logic
                    if connector.startswith('1/1/'):
                        row_data['lag_name'] = "1"
                    elif connector.startswith('1/2/'):
                        row_data['lag_name'] = "2"
                    
                    port_id = connector
                    row_data['conn_id'] = connector
                    row_data['port_id'] = port_id
                    
                    try:
                        # Render Port, LAG, Interface
                        config_content.append(sar_port_template.render(**row_data))
                        config_content.append(sar_lag_template.render(**row_data))
                        config_content.append(sar_l3_intf_template.render(**row_data))
                    except Exception as e:
                        print(f"Error rendering SAR Logic for {router_name}: {e}")
                
                else:
                    print(f"Unknown router model '{router_model}'")

        # Write to File
        filename = f"{router_name}.cfg"
        file_path = os.path.join(output_dir, filename)
        
        with open(file_path, "w") as f:
            f.write("\n".join(config_content))
            
        print(f" -> Generated: {filename}")

if __name__ == "__main__":
    main()