from operator import itemgetter

def leggi_allarmi(nome_file):
    with open(nome_file, 'r', encoding='utf-8') as f:  # con with non c'è bisogno di chiudere il file
        f.readline()

        lista_robot = []
        for line in f:
            campo = line.rstrip().split(';')
            robot = {'id': campo[0],
                     'severity': int(campo[1])}

            lista_robot.append(robot)

        #print(lista_robot)

    return lista_robot


def numero_allarmi(l_robot):
    lista_id_stampa = []
    lista_ID = []
    for robot in l_robot:
        lista_ID.append(robot['id'])
        if robot['id'] not in lista_id_stampa:
            lista_id_stampa.append(robot['id'])

    #print(lista_id_stampa)
    #print(lista_ID)

    lista_allarmi = []
    for id_stampa in lista_id_stampa:
        n_allarmi = {'id': id_stampa,
                     'allarmi': lista_ID.count(id_stampa)}
        lista_allarmi.append(n_allarmi)

    # print(lista_allarmi)
    return lista_allarmi


def allarmi_massimi(l_robot):
    lista_allarmi_max = []
    for robot in l_robot:
        if robot['severity'] == max(l_robot, key=itemgetter('severity'))['severity']:
            lista_allarmi_max.append(robot['id'])

    lista_allarmi_max.sort()
    #print(lista_allarmi_max)
    return lista_allarmi_max


def stampa(l_num_allarmi, l_allarmi_max):
    lista_tuple = sorted(l_num_allarmi, key=itemgetter('allarmi'), reverse=True)
    for x in lista_tuple:
        print(f"Per il robot {x['id']} si sono verificati {x['allarmi']} allarmi")

    print("\nIl livello massimo di severità 10 è stato raggiunto dai seguenti robot:")
    for robot in l_allarmi_max:
        print(robot)


def main():
    try:
        lista_robot = leggi_allarmi("allarmi.csv")
    except FileNotFoundError:
        print("File non trovato")

    lista_numero_allarmi = numero_allarmi(lista_robot)
    lista_allarmi_max = allarmi_massimi(lista_robot)
    stampa(lista_numero_allarmi, lista_allarmi_max)


main()

