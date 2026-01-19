from pyscript import display, document


def club_info(e):
    document.getElementById('output').innerHTML=" "

    Clubs = {
        "Bball" : {
            'Club name':'Basketball varsity' ,
            'Description':'A club for basketball enthusiasts to improve their skill level' ,
            'Meeting time':'Every Monday 4:00PM - 6:00PM' ,
            'Location':'Quadrangle' ,
            'Advisor':'Mr. Amargo' ,
            'Number of members':'12' ,
            'Category':'Non-Academic' ,
        },

        "Vball" : {
            'Club name':'Volleyball varsity' ,
            'Description':'A club for volleyball enthusiasts to improve their skill level' ,
            'Meeting time':'Every Wednesday 2:00PM - 4:00PM' ,
            'Location':'Quadrangle' ,
            'Advisor':'Mr. Gervacio' ,
            'Number of members':'14' ,
            'Category':'Non-Academic' ,
        },

        "Robotics" : {
            'Club name':'Robotics club' ,
            'Description':'A club for robotic enthusiasts to improve their skill level' ,
            'Meeting time':'Every Monday 1:00PM - 2:00PM' ,
            'Location':'MM hall' ,
            'Advisor':'Mr. Ortiz' ,
            'Number of members':'5' ,
            'Category':'Academic' ,
        },

        "Math" : {
            'Club name':'Math club' ,
            'Description':'A club for Math enthusiasts to improve their skill level' ,
            'Meeting time':'Every Wednesday 1:00PM - 2:00PM' ,
            'Location':'Room 412' ,
            'Advisor':'Mr. Banting' ,
            'Number of members':'4' ,
            'Category':'Academic' ,
        }


    }

    Chooser = document.getElementById("club").value
    clubdata = Clubs[Chooser]

    Club =  f"""<p>Club name: {clubdata['Club name']}</p> 
    <p>Description: {clubdata['Description']}</p>
    <p>Meeting time: {clubdata['Meeting time']}</p> 
    <p>Location: {clubdata['Location']}</p>
    <p>Advisor: {clubdata['Advisor']}</p>
    <p>Number of members: {clubdata['Number of members']}</p>
    <p>Category: {clubdata['Category']}</p>
    """

    display(Club, target="output")
    document.getElementById("output").innerHTML = Club