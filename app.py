# APP DE FIGURITAS - MUNDIAL 2026
# Pegá este archivo completo en Jupyter o importalo como .py

import os
import pandas as pd
import streamlit as st

figuritas = []

def agregar_seleccion(grupo, seleccion, codigo, jugadores):
    if len(jugadores) != 18:
        raise ValueError(f"{seleccion} debe tener 18 jugadores. Tiene {len(jugadores)}.")

    figuritas.append({"grupo": grupo, "seleccion": seleccion, "codigo": codigo, "numero": 1, "nombre": f"EMBLEMA DE {seleccion}"})

    for numero, jugador in zip(range(2, 13), jugadores[:11]):
        figuritas.append({"grupo": grupo, "seleccion": seleccion, "codigo": codigo, "numero": numero, "nombre": jugador})

    figuritas.append({"grupo": grupo, "seleccion": seleccion, "codigo": codigo, "numero": 13, "nombre": f'EQUIPO DE {seleccion} (WE ARE "{seleccion}")'})

    for numero, jugador in zip(range(14, 21), jugadores[11:]):
        figuritas.append({"grupo": grupo, "seleccion": seleccion, "codigo": codigo, "numero": numero, "nombre": jugador})


equipos = [
("A","MÉXICO","MEX",["Luis Malagón","Johan Vásquez","Jorge Sánchez","César Montes","Jesús Gallardo","Israel Reyes","Diego Lainez","Carlos Rodríguez","Edson Álvarez","Orbelín Pineda","Marcel Ruiz","Erick Sánchez","Hirving Lozano","Santiago Giménez","Raúl Jiménez","Alexis Vega","Roberto Alvarado","César Huerta"]),
("A","SUDAFRICA","RSA",["Ronwen Williams","Sipho Chaine","Aubrey Modiba","Samukele Kabini","Mbekezeli Mbokazi","Khulumani Ndamane","Siyabonga Ngezana","Khuliso Mudau","Nkosinathi Sibisi","Teboho Mokoena","Thalente Mbatha","Bathusi Aubaas","Yaya Sithole","Sipho Mbule","Lyle Foster","Iqraam Rayners","Mohau Nkota","Oswin Appollis"]),
("A","COREA DEL SUR","KOR",["Hyeonwoo Jo","Seunggyu Kim","Minjae Kim","Yumin Cho","Youngwoo Seol","Hanbeom Lee","Taeseok Lee","Myungjae Lee","Jaesung Lee","Inbeom Hwang","Kangin Lee","Seungho Paik","Jens Castrop","Donggyeong Lee","Guesung Cho","Heungmin Son","Heechan Hwang","Hyeongyu Oh"]),
("A","REPÚBLICA CHECA","CZE",["Matěj Kovář","Jindřich Staněk","Ladislav Krejčí","Vladimír Coufal","Jaroslav Zelený","Tomáš Holeš","David Zima","Michal Sadílek","Lukáš Provod","Lukáš Červ","Tomáš Souček","Pavel Šulc","Matěj Vydra","Vasil Kušej","Tomáš Chorý","Václav Černý","Adam Hložek","Patrik Schick"]),
("B","CANADÁ","CAN",["Dayne St. Clair","Alphonso Davies","Alistair Johnston","Samuel Adekugbe","Richie Laryea","Derek Cornelius","Moïse Bombito","Kamal Miller","Stephen Eustáquio","Ismaël Koné","Jonathan Osorio","Jacob Shaffelburg","Mathieu Choinière","Niko Sigur","Tajon Buchanan","Liam Millar","Cyle Larin","Jonathan David"]),
("B","BOSNIA Y HERZEGOVINA","BIH",["Nikola Vasilj","Amar Dedić","Sead Kolašinac","Tarik Muharemović","Nihad Mujakić","Nikola Katić","Amir Hadžiahmetović","Benjamin Tahirović","Armin Gigović","Ivan Šunjić","Ivan Bašić","Dženis Burnić","Esmir Bajraktarević","Amar Memić","Ermedin Demirović","Edin Džeko","Samed Baždar","Haris Tabaković"]),
("B","QATAR","QAT",["Meshaal Barsham","Sultan Albrake","Lucas Mendes","Homam Ahmed","Boualem Khoukhi","Pedro Miguel","Tarek Salman","Mohammed Mannai","Karim Boudiaf","Assim Madibo","Hamed Fatehi","Mohammed Waad","Abdulaziz Hatem","Hassan Al-Haydos","Edmilson Junior","Akram Hassan Afif","Ahmed Al-Ganehi","Almoez Ali"]),
("B","SUIZA","SUI",["Gregor Kobel","Yvon Mvogo","Manuel Akanji","Ricardo Rodríguez","Nico Elvedi","Aurèle Amenda","Silvan Widmer","Granit Xhaka","Denis Zakaria","Remo Freuler","Fabian Rieder","Ardon Jashari","Johan Manzambi","Michel Aebischer","Breel Embolo","Ruben Vargas","Dan Ndoye","Zeki Amdouni"]),
("C","BRASIL","BRA",["Alisson Becker","Bento","Marquinhos","Éder Militão","Gabriel Magalhães","Danilo","Wesley","Lucas Paquetá","Casemiro","Bruno Guimarães","Luiz Henrique","Vinícius Júnior","Rodrygo Goes","João Pedro","Matheus Cunha","Gabriel Martinelli","Raphinha","Estêvão"]),
("C","MARRUECOS","MAR",["Yassine Bounou","Munir El Kajoui","Achraf Hakimi","Noussair Mazraoui","Nayef Aguerd","Romain Saïss","Jawad El Yamiq","Adam Masina","Sofyan Amrabat","Azzedine Ounahi","Eliesse Ben Seghir","Bilal El Khannouss","Ismael Saibari","Youssef En-Nesyri","Abde Ezzalzouli","Soufiane Rahimi","Brahim Díaz","Ayoub El Kaabi"]),
("C","HAITÍ","HAI",["Johny Placide","Carlens Arcus","Martin Experience","Jean-Kévin Duverne","Ricardo Ade","Duke Lacroix","Martin Metusala","Hannes Delcroix","Leverton Pierre","Danley Jean Jacques","Jean-Ricner Bellegarde","Christopher Attys","Derrick Etienne Jr.","Josué Casimir","Ruben Providence","Duckens Nazon","Louicius Deedson","Frantzoy Pierrot"]),
("C","ESCOCIA","SCO",["Angus Gunn","Jack Hendry","Kieran Tierney","Aaron Hickey","Andrew Robertson","Scott McKenna","John Souttar","Anthony Ralston","Grant Hanley","Scott McTominay","Billy Gilmour","Lewis Ferguson","Ryan Christie","Kenny McLean","John McGinn","Lyndon Dykes","Ché Adams","Ben Gannon-Doak"]),
("D","ESTADOS UNIDOS","USA",["Matt Freese","Chris Richards","Tim Ream","Mark McKenzie","Alex Freeman","Antonee Robinson","Tyler Adams","Tanner Tessmann","Weston McKennie","Cristian Roldan","Timothy Weah","Diego Luna","Malik Tillman","Christian Pulisic","Brenden Aaronson","Ricardo Pepi","Haji Wright","Folarin Balogun"]),
("D","PARAGUAY","PAR",["Roberto Fernández","Orlando Gill","Gustavo Gómez","Fabián Balbuena","Juan José Cáceres","Omar Alderete","Júnior Alonso","Mathías Villasanti","Diego Gómez","Damián Bobadilla","Andrés Cubas","Matías Galarza Fonda","Julio Enciso","Alejandro Romero Gamarra","Miguel Almirón","Ramón Sosa","Ángel Romero","Antonio Sanabria"]),
("D","AUSTRALIA","AUS",["Mathew Ryan","Joe Gauci","Harry Souttar","Alessandro Circati","Jordan Bos","Aziz Behich","Cameron Burgess","Lewis Miller","Milos Degenek","Jackson Irvine","Riley McGree","Aiden O'Neill","Connor Metcalfe","Patrick Yazbek","Craig Goodwin","Kusini Yengi","Nestory Irankunda","Mohamed Touré"]),
("D","TURQUÍA","TUR",["Uğurcan Çakır","Mert Müldür","Zeki Çelik","Abdülkerim Bardakci","Çağlar Söyüncü","Merih Demiral","Ferdi Kadioğlu","Kaan Ayhan","Ismail Yüksek","Hakan Çalhanoğlu","Orkun Kökçü","Arda Güler","İrfan Can Kahveci","Yunus Akgün","Can Uzun","Barış Alper Yılmaz","Kerem Aktürkoğlu","Kenan Yıldız"]),
("E","ALEMANIA","GER",["Marc-André ter Stegen","Jonathan Tah","David Raum","Nico Schlotterbeck","Antonio Rüdiger","Waldemar Anton","Ridle Baku","Maximilian Mittelstädt","Joshua Kimmich","Florian Wirtz","Felix Nmecha","Leon Goretzka","Jamal Musiala","Serge Gnabry","Kai Havertz","Leroy Sané","Karim Adeyemi","Nick Woltemade"]),
("E","CURAZAO","CUW",["Eloy Room","Armando Obispo","Sherel Floranus","Juriën Gaari","Joshua Brenet","Roshon Van Eijma","Shurandy Sambo","Livano Comenencia","Godfried Roemeratoe","Juninho Bacuna","Leandro Bacuna","Tahith Chong","Kenji Gorré","Jearl Margaritha","Jürgen Locadia","Jeremy Antonisse","Gervane Kastaneer","Sontje Hansen"]),
("E","COSTA DE MARFIL","CIV",["Yahia Fofana","Ghislain Konan","Wilfried Singo","Odilon Kossounou","Evan Ndicka","Willy Boly","Emmanuel Agbadou","Ousmane Diomande","Franck Kessié","Seko Fofana","Ibrahim Sangaré","Jean-Philippe Gbamin","Amad Diallo","Sébastien Haller","Simon Adingra","Yan Diomande","Evann Guessand","Oumar Diakité"]),
("E","ECUADOR","ECU",["Hernán Galíndez","Gonzalo Valle","Piero Hincapié","Pervis Estupiñán","Willian Pacho","Ángelo Preciado","Joel Ordóñez","Moisés Caicedo","Alan Franco","Kendry Páez","Pedro Vite","John Yeboah","Leonardo Campana","Gonzalo Plata","Nilson Angulo","Alan Minda","Kevin Rodríguez","Enner Valencia"]),
("F","PAÍSES BAJOS","NED",["Bart Verbruggen","Virgil van Dijk","Micky van de Ven","Jurriën Timber","Denzel Dumfries","Nathan Aké","Jeremie Frimpong","Jan Paul van Hecke","Tijjani Reijnders","Ryan Gravenberch","Teun Koopmeiners","Frenkie de Jong","Xavi Simons","Justin Kluivert","Memphis Depay","Donyell Malen","Wout Weghorst","Cody Gakpo"]),
("F","JAPÓN","JPN",["Zion Suzuki","Henry Heroki Mochizuki","Ayumu Seko","Junnosuke Suzuki","Shogo Taniguchi","Tsuyoshi Watanabe","Kaishu Sano","Yuki Soma","Ao Tanaka","Daichi Kamada","Takefusa Kubo","Ritsu Doan","Keito Nakamura","Takumi Minamino","Shuto Machino","Junya Ito","Koki Ogawa","Ayase Ueda"]),
("F","SUECIA","SWE",["Viktor Johansson","Isak Hien","Gabriel Gudmundsson","Emil Holm","Victor Nilsson Lindelöf","Gustaf Lagerbielke","Lucas Bergvall","Hugo Larsson","Jesper Karlström","Yasin Ayari","Mattias Svanberg","Daniel Svensson","Ken Sema","Roony Bardghji","Dejan Kulusevski","Anthony Elanga","Alexander Isak","Viktor Gyökeres"]),
("F","TÚNEZ","TUN",["Bechir Ben Saïd","Aymen Dahmen","Yan Valery","Montassar Talbi","Yassine Meriah","Ali Abdi","Dylan Bronn","Ellyes Skhiri","Aïssa Laïdouni","Ferjani Sassi","Mohamed Ali Ben Romdhane","Hannibal Mejbri","Elias Achouri","Elias Saad","Hazem Mastouri","Ismaël Gharbi","Sayfallah Ltaief","Naïm Sliti"]),
("G","BÉLGICA","BEL",["Thibaut Courtois","Arthur Theate","Timothy Castagne","Zeno Debast","Brandon Mechele","Maxim De Cuyper","Thomas Meunier","Youri Tielemans","Amadou Onana","Nicolas Raskin","Alexis Saelemaekers","Hans Vanaken","Kevin De Bruyne","Jérémy Doku","Charles De Ketelaere","Leandro Trossard","Loïs Openda","Romelu Lukaku"]),
("G","EGIPTO","EGY",["Mohamed ElShenawy","Mohamed Hany","Mohamed Hamdy","Yasser Ibrahim","Khaled Sobhi","Ramy Rabia","Hossam Abdelmaguid","Ahmed Fatouh","Marwan Attia","Zizo","Hamdy Fathy","Mohanad Lasheen","Emam Ashour","Osama Faisal","Mohamed Salah","Mostafa Mohamed","Trezeguet","Omar Marmoush"]),
("G","IRÁN","IRN",["Alireza Beiranvand","Morteza Pouraliganji","Ehsan Hajsafi","Milad Mohammadi","Shojae Khalilzadeh","Ramin Rezaeian","Hossein Kanaani","Sadegh Moharrami","Saleh Hardani","Saeed Ezatolahi","Saman Ghoddos","Omid Noorafkan","Roozbeh Cheshmi","Mohammad Mohebi","Sardar Azmoun","Mehdi Taremi","Alireza Jahanbakhsh","Ali Gholizadeh"]),
("G","NUEVA ZELANDA","NZL",["Max Crocombe","Alex Paulsen","Michael Boxall","Liberato Cacace","Tim Payne","Tyler Bindon","Francis de Vries","Finn Surman","Joe Bell","Sarpreet Singh","Ryan Thomas","Matthew Garbett","Marko Stamenić","Ben Old","Chris Wood","Elijah Just","Callum McCowatt","Kosta Barbarouses"]),
("H","ESPAÑA","ESP",["Unai Simón","Robin Le Normand","Aymeric Laporte","Dean Huijsen","Pedro Porro","Dani Carvajal","Marc Cucurella","Martín Zubimendi","Rodri","Pedri","Fabián Ruiz","Mikel Merino","Lamine Yamal","Dani Olmo","Nico Williams","Ferran Torres","Álvaro Morata","Mikel Oyarzabal"]),
("H","CABO VERDE","CPV",["Vozinha","Logan Costa","Pico","Diney","Steven Moreira","Wagner Pina","João Paulo","Jannick Semedo","Kevin Pina","Patrick Andrade","Jamiro Monteiro","Deroy Duarte","Garry Rodrigues","Jovane Cabral","Ryan Mendes","Dailon Livramento","Willy Semedo","Bebé"]),
("H","ARABIA SAUDITA","KSA",["Nawaf Alaqidi","Abdulrahman Alsanbi","Saud Abdulhamid","Nawaf Buwashl","Jehad Thikri","Moteb Alharbi","Hassan Altambakti","Musab AlJuwayr","Ziyad Aljohani","Abdullah AlKhaibari","Nasser Aldawsari","Saleh Abu Alshamat","Marwan Alsahafi","Salem Aldawsari","Abdulrahman Alobud","Feras Albrikan","Saleh AlShehri","Abdullah Alhamdan"]),
("H","URUGUAY","URU",["Sergio Rochet","Santiago Mele","Ronald Araújo","José María Giménez","Sebastián Cáceres","Mathías Olivera","Guillermo Varela","Nahitan Nández","Federico Valverde","Giorgian de Arrascaeta","Rodrigo Bentancur","Manuel Ugarte","Nicolás de la Cruz","Maxi Araújo","Darwin Núñez","Federico Viñas","Rodrigo Aguirre","Facundo Pellistri"]),
("I","FRANCIA","FRA",["Mike Maignan","Théo Hernandez","William Saliba","Jules Koundé","Ibrahima Konaté","Dayot Upamecano","Lucas Digne","Aurélien Tchouaméni","Eduardo Camavinga","Manu Koné","Adrien Rabiot","Michael Olise","Ousmane Dembélé","Bradley Barcola","Désiré Doué","Kingsley Coman","Hugo Ekitike","Kylian Mbappé"]),
("I","SENEGAL","SEN",["Édouard Mendy","Yehvann Diouf","Moussa Niakhaté","Abdoulaye Seck","Ismail Jakobs","El Hadji Malick Diouf","Kalidou Koulibaly","Idrissa Gana Gueye","Pape Matar Sarr","Pape Gueye","Habib Diarra","Lamine Camara","Sadio Mané","Ismaïla Sarr","Boulaye Dia","Iliman Ndiaye","Nicolas Jackson","Krépin Diatta"]),
("I","IRAK","IRQ",["Jalal Hassan","Rebin Sulaka","Hussein Ali","Akam Hashem","Merchas Doski","Zaid Tahseen","Manaf Younis","Zidane Iqbal","Amir Al-Ammari","Ibrahim Bayesh","Ali Jasim","Youssef Amyn","Aimar Sher","Marko Farji","Osama Rashid","Ali Al-Hamadi","Aymen Hussein","Mohanad Ali"]),
("I","NORUEGA","NOR",["Ørjan Nyland","Julian Ryerson","Leo Østigård","Kristoffer Vassbakk Ajer","Marcus Holmgren Pedersen","David Møller Wolfe","Torbjørn Heggem","Morten Thorsby","Martin Ødegaard","Sander Berge","Andreas Schjelderup","Patrick Berg","Erling Haaland","Alexander Sørloth","Aron Dønnum","Jørgen Strand Larsen","Antonio Nusa","Oscar Bobb"]),
("J","ARGENTINA","ARG",["Emiliano Martínez","Nahuel Molina","Cristian Romero","Nicolás Otamendi","Nicolás Tagliafico","Leonardo Balerdi","Enzo Fernández","Alexis Mac Allister","Rodrigo De Paul","Exequiel Palacios","Leandro Paredes","Nico Paz","Franco Mastantuono","Nico González","Lionel Messi","Lautaro Martínez","Julián Álvarez","Giuliano Simeone"]),
("J","ARGELIA","ALG",["Alexis Guendouz","Ramy Bensebaini","Youcef Atal","Rayan Aït-Nouri","Mohamed Amine Tougai","Aïssa Mandi","Ismaël Bennacer","Houssem Aouar","Hicham Boudaoui","Ramiz Zerrouki","Nabil Bentaleb","Farès Chaïbi","Riyad Mahrez","Saïd Benrahma","Anis Hadj Moussa","Amine Gouiri","Baghdad Bounedjah","Mohamed Amoura"]),
("J","AUSTRIA","AUT",["Alexander Schlager","Patrick Pentz","David Alaba","Kevin Danso","Philipp Lienhart","Stefan Posch","Phillipp Mwene","Alexander Prass","Xaver Schlager","Marcel Sabitzer","Konrad Laimer","Florian Grillitsch","Nicolas Seiwald","Romano Schmid","Patrick Wimmer","Christoph Baumgartner","Michael Gregoritsch","Marko Arnautović"]),
("J","JORDANIA","JOR",["Yazeed Abulaila","Ihsan Haddad","Mohammad Abu Hashish","Yazan Al-Arab","Abdallah Nasib","Saleem Obaid","Mohammad Abualnadi","Ibrahim Saadeh","Nizar Al-Rashdan","Noor Al-Rawabdeh","Mohannad Abu Taha","Amer Jamous","Musa Al-Taamari","Yazan Al-Naimat","Mahmoud Al-Mardi","Ali Olwan","Mohammad Abu Zrayq","Ali Sabra"]),
("K","PORTUGAL","POR",["Diogo Costa","José Sá","Rúben Dias","João Cancelo","Diogo Dalot","Nuno Mendes","Gonçalo Inácio","Bernardo Silva","Bruno Fernandes","Rúben Neves","Vitinha","João Neves","Cristiano Ronaldo","Francisco Trincão","João Félix","Gonçalo Ramos","Pedro Neto","Rafael Leão"]),
("K","REPÚBLICA DEMOCRÁTICA DEL CONGO","COD",["Lionel Mpasi","Aaron Wan-Bissaka","Axel Tuanzebe","Arthur Masuaku","Chancel Mbemba","Joris Kayembe","Charles Pickel","Ngal'ayel Mukau","Edo Kayembe","Samuel Moutoussamy","Noah Sadiki","Théo Bongonda","Meschack Elia","Yoane Wissa","Brian Cipenga","Fiston Mayele","Cédric Bakambu","Nathanaël Mbuku"]),
("K","UZBEKISTÁN","UZB",["Utkir Yusupov","Farrukh Sayfiev","Sherzod Nasrullaev","Umar Eshmurodov","Husniddin Aliqulov","Rustam Ashurmatov","Khojiakbar Alijonov","Abdukodir Khusanov","Odiljon Hamrobekov","Otabek Shukurov","Jamshid Iskanderov","Azizbek Turgunboev","Khojimat Erkinov","Eldor Shomurodov","Oston Urunov","Jaloliddin Masharipov","Igor Sergeev","Abbosbek Fayzullaev"]),
("K","COLOMBIA","COL",["Camilo Vargas","David Ospina","Davinson Sánchez","Yerry Mina","Daniel Muñoz","Johan Mojica","Jhon Lucumí","Santiago Arias","Jefferson Lerma","Kevin Castaño","Richard Ríos","James Rodríguez","Juan Fernando Quintero","Jorge Carrascal","Jhon Arias","Jhon Córdoba","Luis Suárez","Luis Díaz"]),
("L","INGLATERRA","ENG",["Jordan Pickford","John Stones","Marc Guéhi","Ezri Konsa","Trent Alexander-Arnold","Reece James","Dan Burn","Jordan Henderson","Declan Rice","Jude Bellingham","Cole Palmer","Morgan Rogers","Anthony Gordon","Phil Foden","Bukayo Saka","Harry Kane","Marcus Rashford","Ollie Watkins"]),
("L","CROACIA","CRO",["Dominik Livaković","Duje Ćaleta-Car","Joško Gvardiol","Josip Stanišić","Luka Vušković","Josip Šutalo","Kristijan Jakić","Luka Modrić","Mateo Kovačić","Martin Baturina","Lovro Majer","Mario Pašalić","Petar Sučić","Ivan Perišić","Marco Pašalić","Ante Budimir","Andrej Kramarić","Franjo Ivanović"]),
("L","GHANA","GHA",["Lawrence Ati Zigi","Tariq Lamptey","Mohammed Salisu","Alidu Seidu","Alexander Djiku","Gideon Mensah","Caleb Yirenkyi","Abdul Issahaku Fatawu","Thomas Partey","Salis Abdul Samed","Kamaldeen Sulemana","Mohammed Kudus","Inaki Williams","Jordan Ayew","André Ayew","Joseph Paintsil","Osman Bukari","Antoine Semenyo"]),
("L","PANAMÁ","PAN",["Orlando Mosquera","Luis Mejía","Fidel Escobar","Andrés Andrade","Michael Amir Murillo","Eric Davis","José Córdoba","César Blackman","Cristian Martínez","Aníbal Godoy","Adalberto Carrasquilla","Édgar Bárcenas","Carlos Harvey","Ismael Díaz","José Fajardo","Cecilio Waterman","José Luis Rodríguez","Alberto Quintero"]),
]

for grupo, seleccion, codigo, jugadores in equipos:
    agregar_seleccion(grupo, seleccion, codigo, jugadores)

fwc = {
    0:"WE ARE PANINI",1:"EMBLEMA OFICIAL 1",2:"EMBLEMA OFICIAL 2",3:"MASCOTAS DEL MUNDIAL",
    4:"ESLOGAN OFICIAL",5:"PELOTA DEL MUNDIAL (TRIONDA)",6:"EMBLEMA DE ANFITRIÓN (CANADÁ)",
    7:"EMBLEMA DE ANFITRIÓN (MÉXICO)",8:"EMBLEMA DE ANFITRIÓN (ESTADOS UNIDOS)",
    9:"ITALIA 1934",10:"URUGUAY 1950",11:"ALEMANIA 1954",12:"BRASIL 1962",
    13:"ALEMANIA 1974",14:"ARGENTINA 1986",15:"BRASIL 1994",16:"BRASIL 2002",
    17:"ITALIA 2006",18:"ALEMANIA 2014",19:"ARGENTINA 2022"
}

for numero, nombre in fwc.items():
    figuritas.append({"grupo":"FWC","seleccion":"FWC","codigo":"FWC","numero":numero,"nombre":nombre})

cc = {
    1:"LAMINE YAMAL",2:"JOSHUA KIMMICH",3:"HARRY KANE",4:"SANTIAGO GIMÉNEZ",
    5:"JOŠKO GVARDIOL",6:"FEDERICO VALVERDE",7:"JEFFERSON LERMA",8:"ENNER VALENCIA",
    9:"GABRIEL MAGALHÃES",10:"VIRGIL VAN DIJK",11:"ALPHONSO DAVIES",
    12:"EMILIANO MARTÍNEZ",13:"RAÚL JIMÉNEZ",14:"LAUTARO MARTÍNEZ"
}

for numero, nombre in cc.items():
    figuritas.append({"grupo":"CC","seleccion":"COCA-COLA","codigo":"CC","numero":numero,"nombre":nombre})


df_album = pd.DataFrame(figuritas)
df_album["id"] = df_album["codigo"] + "-" + df_album["numero"].astype(str)
df_album = df_album[["id","grupo","seleccion","codigo","numero","nombre"]]


ARCHIVO_PROGRESO = "mis_figuritas.csv"

def cargar_progreso():
    if os.path.exists(ARCHIVO_PROGRESO):
        df = pd.read_csv(ARCHIVO_PROGRESO)
        return set(df["id"].astype(str).str.upper())
    return set()

def guardar_progreso(figuritas_tenidas):
    df = pd.DataFrame(sorted(figuritas_tenidas), columns=["id"])
    df.to_csv(ARCHIVO_PROGRESO, index=False)

mis_figuritas = cargar_progreso()

def actualizar_estado():
    df = df_album.copy()
    df["estado"] = df["id"].apply(lambda x: "TENGO" if x in mis_figuritas else "FALTA")
    return df

def resumen():
    total = len(df_album)
    tengo = len(mis_figuritas)
    faltan = total - tengo
    porcentaje = (tengo / total) * 100
    print("\n📊 RESUMEN DEL ÁLBUM")
    print("--------------------")
    print(f"Total de figuritas: {total}")
    print(f"Tengo: {tengo}")
    print(f"Faltan: {faltan}")
    print(f"Completado: {porcentaje:.2f}%")

def buscar_por_codigo(id_figurita):
    id_figurita = id_figurita.strip().upper()
    resultado = df_album[df_album["id"] == id_figurita]
    if resultado.empty:
        print(f"❌ No existe la figurita: {id_figurita}")
        return
    fila = resultado.iloc[0]
    estado = "TENGO ✅" if id_figurita in mis_figuritas else "FALTA ❌"
    print(f"{fila['id']} → {fila['nombre']}")
    print(f"Grupo: {fila['grupo']}")
    print(f"Selección/Categoría: {fila['seleccion']}")
    print(f"Estado: {estado}")

def buscar_por_nombre(texto):
    texto = texto.strip().lower()
    df = actualizar_estado()
    resultado = df[df["nombre"].str.lower().str.contains(texto, na=False)]
    if resultado.empty:
        print(f"❌ No se encontraron resultados para: {texto}")
        return
    print(f"\nResultados encontrados: {len(resultado)}\n")
    for _, fila in resultado.iterrows():
        marca = "✅" if fila["estado"] == "TENGO" else "❌"
        print(f"{marca} {fila['id']} → {fila['nombre']} | {fila['seleccion']} | Grupo {fila['grupo']}")

def procesar_figurita(entrada):
    global mis_figuritas
    entrada_original = entrada.strip()
    entrada = entrada_original.upper()

    if entrada == "":
        print("⚠️ No ingresaste nada.")
        return

    resultado = df_album[df_album["id"] == entrada]

    if resultado.empty:
        resultado = df_album[df_album["nombre"].str.upper().str.contains(entrada, na=False)]

    if resultado.empty:
        print(f"❌ No encontré ninguna figurita con: {entrada_original}")
        return

    if len(resultado) > 1:
        print(f"\n🔎 Encontré varias coincidencias para: {entrada_original}\n")
        for _, fila in resultado.iterrows():
            estado = "✅ TENGO" if fila["id"] in mis_figuritas else "❌ FALTA"
            print(f"{fila['id']} → {fila['nombre']} | {fila['seleccion']} | Grupo {fila['grupo']} | {estado}")
        print("\n⚠️ Escribí el código exacto para guardarla. Ejemplo: ARG-17")
        return

    fila = resultado.iloc[0]
    id_figurita = fila["id"]

    print("\nFigurita encontrada:")
    print(f"{fila['id']} → {fila['nombre']}")
    print(f"Selección/Categoría: {fila['seleccion']}")
    print(f"Grupo: {fila['grupo']}")

    if id_figurita in mis_figuritas:
        print("\n😢 YA LA TIENES, QUÉ LÁSTIMA.")
    else:
        mis_figuritas.add(id_figurita)
        guardar_progreso(mis_figuritas)
        print("\n🔥 BIEN AHÍ, ESTA ES NUEVA.")
        print("✅ Guardada en tu colección.")

def quitar_figurita(id_figurita):
    global mis_figuritas
    id_figurita = id_figurita.strip().upper()
    if id_figurita not in mis_figuritas:
        print(f"⚠️ No tenías registrada la figurita {id_figurita}")
        return
    mis_figuritas.remove(id_figurita)
    guardar_progreso(mis_figuritas)
    print(f"🗑️ Quitada del progreso: {id_figurita}")

def mostrar_faltantes(grupo=None, codigo=None):
    df = actualizar_estado()
    df = df[df["estado"] == "FALTA"]
    if grupo:
        df = df[df["grupo"] == grupo.upper()]
    if codigo:
        df = df[df["codigo"] == codigo.upper()]
    if df.empty:
        print("✅ No hay faltantes con ese filtro.")
        return
    for _, fila in df.iterrows():
        print(f"❌ {fila['id']} → {fila['nombre']} | {fila['seleccion']} | Grupo {fila['grupo']}")

def resumen_por_grupo():
    df = actualizar_estado()
    tabla = df.groupby("grupo")["estado"].value_counts().unstack(fill_value=0)
    if "TENGO" not in tabla.columns:
        tabla["TENGO"] = 0
    if "FALTA" not in tabla.columns:
        tabla["FALTA"] = 0
    tabla["TOTAL"] = tabla["TENGO"] + tabla["FALTA"]
    tabla["% COMPLETADO"] = (tabla["TENGO"] / tabla["TOTAL"] * 100).round(2)
    print(tabla[["TENGO","FALTA","TOTAL","% COMPLETADO"]])

def marcar_varias(lista_ids):
    for id_figurita in lista_ids:
        procesar_figurita(id_figurita)

def iniciar_app_jupyter():
    print("📦 APP DE FIGURITAS - MUNDIAL 2026")
    print("----------------------------------")
    print("¿Qué figurita te ha tocado?")
    print("Ingresá el nombre del jugador o el código.")
    print("Ejemplos: Messi, ARG-17, MEX-1, FWC-0, CC-1")
    print("Escribí SALIR para terminar.\n")

    while True:
        entrada = input("👉 Figurita: ")

        if entrada.strip().upper() == "SALIR":
            print("\n✅ Sesión finalizada.")
            resumen()
            break

        procesar_figurita(entrada)
        print("\n" + "-" * 50 + "\n")



# ============================================================
# APP STREAMLIT
# ============================================================

st.set_page_config(
    page_title="Figuritas Mundial 2026",
    page_icon="📦",
    layout="wide"
)

st.title("📦 App de Figuritas - Mundial 2026")
st.caption("Cargá la figurita que te tocó por nombre o código y la app te dice si es nueva o repetida.")

# -------------------------
# Usuario / memoria
# -------------------------

st.sidebar.header("👤 Usuario")
usuario = st.sidebar.text_input(
    "Nombre para guardar tu progreso",
    value="valentino",
    help="Usá siempre el mismo nombre para recuperar tu progreso."
)

usuario_limpio = "".join(c for c in usuario.lower().strip() if c.isalnum() or c in ["_", "-"])
if usuario_limpio == "":
    usuario_limpio = "usuario"

ARCHIVO_PROGRESO = f"mis_figuritas_{usuario_limpio}.csv"

def cargar_progreso_streamlit():
    if os.path.exists(ARCHIVO_PROGRESO):
        df = pd.read_csv(ARCHIVO_PROGRESO)
        return set(df["id"].astype(str).str.upper())
    return set()

def guardar_progreso_streamlit(figuritas_tenidas):
    df = pd.DataFrame(sorted(figuritas_tenidas), columns=["id"])
    df.to_csv(ARCHIVO_PROGRESO, index=False)

if "usuario_actual" not in st.session_state or st.session_state.usuario_actual != usuario_limpio:
    st.session_state.usuario_actual = usuario_limpio
    st.session_state.mis_figuritas = cargar_progreso_streamlit()

mis_figuritas = st.session_state.mis_figuritas

def guardar_estado():
    guardar_progreso_streamlit(st.session_state.mis_figuritas)

def df_con_estado():
    df = df_album.copy()
    df["estado"] = df["id"].apply(lambda x: "TENGO" if x in st.session_state.mis_figuritas else "FALTA")
    return df

# -------------------------
# Resumen
# -------------------------

total = len(df_album)
tengo = len(st.session_state.mis_figuritas)
faltan = total - tengo
porcentaje = (tengo / total) * 100 if total else 0

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total", total)
col2.metric("Tengo", tengo)
col3.metric("Faltan", faltan)
col4.metric("Completado", f"{porcentaje:.2f}%")

st.progress(porcentaje / 100)

# -------------------------
# Cargar figurita
# -------------------------

st.subheader("🎁 ¿Qué figurita te ha tocado?")

entrada = st.text_input(
    "Ingresá el nombre del jugador o el código",
    placeholder="Ejemplo: Messi, ARG-17, MEX-1, FWC-0, CC-1"
)

def buscar_entrada(entrada_usuario):
    entrada_original = entrada_usuario.strip()
    entrada_mayus = entrada_original.upper()

    if entrada_mayus == "":
        return pd.DataFrame()

    # Buscar primero por código exacto
    resultado = df_album[df_album["id"] == entrada_mayus]

    # Si no encuentra, buscar por nombre
    if resultado.empty:
        resultado = df_album[df_album["nombre"].str.upper().str.contains(entrada_mayus, na=False)]

    return resultado

if st.button("Cargar figurita", type="primary"):
    resultado = buscar_entrada(entrada)

    if entrada.strip() == "":
        st.warning("Ingresá un nombre o código.")
    elif resultado.empty:
        st.error(f"No encontré ninguna figurita con: {entrada}")
    elif len(resultado) > 1:
        st.warning("Encontré varias coincidencias. Elegí una de la tabla y cargala por código exacto.")
        temp = resultado.copy()
        temp["estado"] = temp["id"].apply(lambda x: "✅ TENGO" if x in st.session_state.mis_figuritas else "❌ FALTA")
        st.dataframe(temp[["id", "nombre", "seleccion", "grupo", "estado"]], use_container_width=True)
    else:
        fila = resultado.iloc[0]
        id_fig = fila["id"]

        st.info(f"{fila['id']} → {fila['nombre']} | {fila['seleccion']} | Grupo {fila['grupo']}")

        if id_fig in st.session_state.mis_figuritas:
            st.error("😢 YA LA TIENES, QUÉ LÁSTIMA.")
        else:
            st.session_state.mis_figuritas.add(id_fig)
            guardar_estado()
            st.success("🔥 BIEN AHÍ, ESTA ES NUEVA.")
            st.toast("Guardada en tu colección ✅")
            st.rerun()

# -------------------------
# Búsqueda general
# -------------------------

st.subheader("🔎 Buscar figuritas")

busqueda = st.text_input(
    "Buscar por nombre, selección o código",
    placeholder="Ejemplo: Argentina, Messi, ARG-17, FWC"
)

df_estado = df_con_estado()

if busqueda.strip():
    b = busqueda.strip().lower()
    resultados = df_estado[
        df_estado["id"].str.lower().str.contains(b, na=False) |
        df_estado["nombre"].str.lower().str.contains(b, na=False) |
        df_estado["seleccion"].str.lower().str.contains(b, na=False) |
        df_estado["grupo"].str.lower().str.contains(b, na=False)
    ]

    if resultados.empty:
        st.warning("No se encontraron resultados.")
    else:
        st.dataframe(
            resultados[["id", "grupo", "seleccion", "nombre", "estado"]],
            use_container_width=True
        )

# -------------------------
# Filtros y checklist
# -------------------------

st.subheader("📋 Checklist del álbum")

colf1, colf2, colf3 = st.columns(3)

grupos = ["TODOS"] + sorted(df_album["grupo"].unique().tolist())
grupo_sel = colf1.selectbox("Grupo", grupos)

codigos = ["TODOS"] + sorted(df_album["codigo"].unique().tolist())
codigo_sel = colf2.selectbox("Código", codigos)

estado_sel = colf3.selectbox("Estado", ["TODOS", "TENGO", "FALTA"])

df_filtrado = df_estado.copy()

if grupo_sel != "TODOS":
    df_filtrado = df_filtrado[df_filtrado["grupo"] == grupo_sel]

if codigo_sel != "TODOS":
    df_filtrado = df_filtrado[df_filtrado["codigo"] == codigo_sel]

if estado_sel != "TODOS":
    df_filtrado = df_filtrado[df_filtrado["estado"] == estado_sel]

st.dataframe(
    df_filtrado[["id", "grupo", "seleccion", "nombre", "estado"]],
    use_container_width=True,
    height=400
)

# -------------------------
# Quitar figurita
# -------------------------

st.subheader("🗑️ Quitar figurita cargada por error")

id_quitar = st.text_input("Código a quitar", placeholder="Ejemplo: ARG-17")

if st.button("Quitar del progreso"):
    id_quitar = id_quitar.strip().upper()

    if id_quitar == "":
        st.warning("Ingresá un código.")
    elif id_quitar not in st.session_state.mis_figuritas:
        st.warning("Esa figurita no estaba registrada como tuya.")
    else:
        st.session_state.mis_figuritas.remove(id_quitar)
        guardar_estado()
        st.success(f"Quitada del progreso: {id_quitar}")
        st.rerun()

# -------------------------
# Exportar / importar progreso
# -------------------------

st.sidebar.header("💾 Progreso")

df_progreso_actual = pd.DataFrame(sorted(st.session_state.mis_figuritas), columns=["id"])
csv_data = df_progreso_actual.to_csv(index=False).encode("utf-8")

st.sidebar.download_button(
    "Descargar mi progreso CSV",
    data=csv_data,
    file_name=f"mis_figuritas_{usuario_limpio}.csv",
    mime="text/csv"
)

archivo_subido = st.sidebar.file_uploader("Importar progreso CSV", type=["csv"])

if archivo_subido is not None:
    try:
        df_importado = pd.read_csv(archivo_subido)
        if "id" not in df_importado.columns:
            st.sidebar.error("El CSV debe tener una columna llamada 'id'.")
        else:
            nuevos_ids = set(df_importado["id"].astype(str).str.upper())
            ids_validos = set(df_album["id"])
            nuevos_ids = nuevos_ids.intersection(ids_validos)
            st.session_state.mis_figuritas = nuevos_ids
            guardar_estado()
            st.sidebar.success("Progreso importado correctamente.")
            st.rerun()
    except Exception as e:
        st.sidebar.error(f"No se pudo importar el archivo: {e}")

st.sidebar.caption(
    "Nota: en Streamlit Cloud, el guardado en CSV puede no ser permanente si la app se reinicia. "
    "Por eso conviene descargar tu progreso cada tanto."
)
