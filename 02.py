program = "ryyrvrbobvovorobrvvobbororboyvvrbobroboborovboryroyorrooorbborboboyooovrrorovrvbrrryooooorrbrorrrybyrrvyrbborooroooryboyvvybybrbrovyrrrobbrbyybrrvrrryovrovyyvyrrborobrvrobryyrborvovrrrroorrrvryryrryyovbvyboybvoorrbybbrvrbvooyoybborbybvboooorvoyrybrbbrrbbryobrrbrrbrrrooyrrrovvrbrrrbrobrobboyrrrbrororbvrrybvoyovyvbbbrooyvbrrooboobrbrbrborrrryrvborboororryvbrrbrrrbbyobbrryoovbbbyoobbryboobrrrborbbrorvyybvborvoorobrbyrrvbyorybbvbyobboryoorrbvorvbbbyvoryorybrbroobrorryyyroorbovbybrrbrrobbbbvorovryrovbrrrrybrorbryboorvboyrvoorrrbrbvovbbvrvrororobbbrrvroooyobvooyvrbrroyrrroryvrbboyrrvorooorybbyvorrorobbrorbborrbbbbvovryvbvbvvooybbboyyrbrvyvrroobobroyoorroyroovoobborrobyroobrboroooovoobbbvrorrrovrbrybbvbyobyrbbybrbyoroyobbbrvrvyrrobyoobrorvyoroborrorroryoyboyvooobbobyvvbyrbrrbbbrroroyrorbvororrooybobroobrrbbrrorbrboobrbobbrboyvvboooryrorvrvrbrbovrrrrbvrorrooroobyoobbyboryrvryrbbrorybyoooorbrrbobbyooryborybvbybrovobroyyovvvrvoyrovryvroybrvvyroyboooybooyorrorbrobobvoyoobyryyryvoobovbyybovybovoryrorrvrorrybyybrrboo"
waypoints = "oygbvr"

charCounter = {}
counter = 0
for char in program:
    waypoint = waypoints.index(char)
    counter += waypoint+1
    waypoints = waypoints[waypoint+1:] + waypoints[:waypoint+1]

    if char not in charCounter:
        charCounter[char] = 1
    else:
        charCounter[char] += 1
print("length by regular program:", counter)

rearranged = []
waypoints = "oygbvr"
for char in waypoints[::-1]:
    if char in charCounter:
        for i in range(charCounter[char]):
            rearranged.append(char)

program = "".join(rearranged)
counter = 0
for char in program:
    waypoint = waypoints.index(char)
    counter += waypoint+1
    waypoints = waypoints[waypoint+1:] + waypoints[:waypoint+1]

print("length by rearranged program:", counter)
