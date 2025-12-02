#Nombre pòr defecto de la agencia de viajes
print("Vuelos Birdramon")

#Precios a introducir por el agente
PrecioVueloAdulto= float(input("Introduce el precio del viaje de Adultos: "))
PrecioVueloNiños= float(input("Introduce el precio del viaje para Niños: "))
PrecioPorEquipajeExtra= float(input("introduce el precio del equipaje extra: "))

#Cantidad de pasajeros, a introducir por el agente
NAdultos= int(input("Introduce el numeor de adultos: "))
NNiños= int(input("introduce el numero de menores: "))
NEquipajeExtraEnKilos= float(input("Kilos de equipaje extra: "))

#Calculo del precio de adultos (no se por que no funciona, preguntar en clase)
#totalAdultos =PrecioVueloAdulto*NAdultos
#print ("el precio total de adultos es") + (str(totalAdultos )) + "€"
totalAdultos =PrecioVueloAdulto*NAdultos
print (str(totalAdultos ) + "€")

#calculo precio menores
totalMenores =PrecioVueloNiños*NNiños
print (str(totalMenores) + "€")

#calculo precio equipaje extra
totalExtra =PrecioPorEquipajeExtra*NEquipajeExtraEnKilos
print (str(totalExtra) + "€")

#Total del tiquet
print ("Total del vuelo " + str(totalAdultos+totalMenores+totalExtra)+"€")