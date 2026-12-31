def main():
    spacecraft=[
        {"name":"voyager 1","distance":163},
        {"name":"James Webb","distance":.01},
    ]
    
    print(create_report(spacecraft))

def create_report(spacecraft):
    return f"""" 
    ========= REPORT =========
    Nme:{spacecraft["name"]}
    Distance:{spacecraft["distance"]} AU
    """

main()