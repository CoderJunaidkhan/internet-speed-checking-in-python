import speedtest

def chek_internet_speed():
    st = speedtest.Speedtest()
    print("----- SPEED TEST -----")
    download = st.download() / 1_000_000
    upload = st.upload() / 1_000_000
    st.get_best_server()
    ping = st.result.ping
    return{
        'download':round(download,2),
        'upload':round(upload,2),
        'ping':round(ping,2)
    }
speed = chek_internet_speed()

print(f"Download: {speed['download']} Mbps")
print(f"Upload: {speed['upload']} Mbps")
print(f"ping: {speed['ping']} Mbps")

