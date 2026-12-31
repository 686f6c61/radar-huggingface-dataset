# Rybib/EDEN-3

## Resumen

EDEN 3 es una red neuronal pequena de autocorreccion para teclado, desarrollada por Rytech Labs (publicada bajo el identificador Rybib en Hugging Face). Su tarea es corregir errores de mecanografiado en un iPhone sin conexion a red: lee la palabra recien escrita, la posicion de cada pulsacion, la frase anterior y, con un pequeno retardo, las palabras siguientes, y decide si corrige la palabra, sugiere una correccion o la deja tal cual. La innovacion principal frente a su predecesor (EDEN 2.0 RC3) es el uso de contexto: corrige palabras bien escritas pero erroneas para la frase ("keys in the cat" pasando a "car") y garabatos que solo la oracion permite resolver.

El modelo se distribuye compilado para Core ML en dos piezas (un encoder de contexto y un decoder paso a paso) con pesos cuantizados a 4 bits, que ocupan 18,5 MB en disco. La version publicada es unicamente la de 4 bits que se envia en la aplicacion, junto con las tablas de lexico, candidatos y bigramas necesarias para la integracion, la implementacion de referencia en Python y un conjunto de vectores de prueba. Esta orientado a ejecucion local en dispositivo y a un unico idioma: ingles.

Su relevancia practica es doble: por un lado, demuestra que un modelo diminuto de 4 bits puede resolver correcciones dependientes de contexto con una tasa de falsos positivos muy baja (0,30 %); por otro, la publicacion incluye una especificacion de integracion completa y vectores dorados que facilitan portar el modelo a otras plataformas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de contexto + decoder autorregresivo por caracteres (Core ML); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible (pesos de 18,5 MB en disco a 4 bits) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en numero de tokens; procesa la frase anterior, la palabra escrita y un retardo de palabras posteriores |
| Tipos de cuantizacion | 4 bits (pesos publicados); el predecesor EDEN 2.0 RC3 usaba 6 bits |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage: EdenEncoder.mlpackage 14,9 MB, EdenDecoderStep.mlpackage 3,6 MB); checkpoint PyTorch (eden3_4bit.pt, 145 MB) |

## Arquitectura y entrenamiento

EDEN 3 se divide en dos modelos Core ML de pesos a 4 bits: un encoder que recibe el contexto y la palabra tecleada (14,9 MB) y un decoder que genera las correcciones candidatas letra a letra en llamadas sucesivas (3,6 MB). El vocabulario de entrada tiene 4.122 piezas y el alfabeto de salida 33 simbolos. Ademas de la inferencia neuronal, el sistema emplea una tabla de confianza con un umbral de aplicacion (tau_auto 0,3) y pesos de una compuerta de aplicacion, junto con tres tablas de apoyo: un lexico de 325.365 palabras validas, un diccionario de 265.282 candidatos con recuentos y una tabla de bigramas con 37 MB de recuentos de pares de palabras. El proceso de decision es: corregir, sugerir o no tocar.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; la model card remite a notas de fuentes de datos y licencias de terceros (docs/DATA.md). Si se describen las metricas de evaluacion: un conjunto de test congelado de 18.193 pasajes usado una sola vez por release, conjuntos de desarrollo de 10.966 y 4.000 pasajes, 600 pasajes de deslizamientos de barra espaciadora y 66 casos escritos a mano con 57 errores. Los datos de las tres tablas son identicos byte a byte a los de EDEN 2.0 RC3, de modo que una aplicacion que ya las incluye no necesita reemplazarlas.

## Capacidades

- Correccion de errores tipograficos en ingles, incluyendo palabras mal escritas, garabatos con varios vecinos de diccionario, deslizamientos de barra espaciadora y palabras reales erroneas para el contexto de la frase.
- Decision tripartita por palabra: aplicar la correccion, sugerirla o dejar la palabra como esta.
- Uso de contexto bidireccional con retardo: la prediccion para "by" en "he wanted to by" cambia de "be" a "buy" cuando se anade "a new phone but it was too expensive" a la derecha.
- Inferencia totalmente en dispositivo, sin conexion de red, con pesos a 4 bits.
- Integracion con posiciones de pulsacion (datos de toques) ademas de la palabra escrita.
- Soporte de lista de palabras aprendidas del usuario mediante la aplicacion anfitriona, para nombres, jerga y vocabulario propio.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Teclado iOS en produccion: el modelo se llama cada vez que el usuario termina una palabra (espacio o puntuacion) y decide si corregir, sugerir o dejar la palabra, con un coste de 18,5 MB en disco y sin trafico de red.
- Autocorreccion dependiente de contexto en mensajeria: el encoder lee la frase anterior y un retardo de palabras posteriores, lo que permite corregir palabras correctamente escritas pero erroneas para la oracion (75,2 % de acierto en el subconjunto de palabras reales erroneas del conjunto de desarrollo).
- Resolucion de garabatos ambiguos: con 92,9 % de acierto en el subconjunto de garabatos con varios vecinos de diccionario ("fils" -> files / films), es adecuado para teclados de movilidad reducida o escritura rapida.
- Recuperacion de deslizamientos de barra espaciadora: 80,0 % de correccion y 0,20 % de cambios erroneos en 600 pasajes con casos como "tobthe" o "ha e".
- Portado a otras plataformas: el repositorio incluye implementation de referencia en Python, spec de integracion (INTEGRATION.md) y 8 casos de una palabra con todos los intermedios mas 52 frases completas en golden/, lo que permite validar una reimplementacion sobre PyTorch o C++.
- Evaluacion de la viabilidad de correccion en dispositivo: el checkpoint PyTorch de 145 MB permite reproducir las metricas en Linux, donde Core ML no esta disponible, usando exactamente los pesos publicados.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test congelado (18.193 pasajes), con los pesos de 4 bits leidos de los ficheros Core ML y los ajustes de decodificacion publicados:

| Modelo | Errores corregidos | Palabras correctas cambiadas | Frases completamente correctas |
|---|---|---|---|
| EDEN 3 (4-bit) | 74,3 % | 0,30 % | 73,6 % |
| EDEN 2.0 RC3 (6-bit) | 73,1 % | 0,28 % | 73,0 % |
| EDEN 1.8 | 49,6 % | 0,33 % | 57,4 % |

Conjuntos de desarrollo:

| Conjunto | Que mide | EDEN 3 | EDEN 2.0 RC3 |
|---|---|---|---|
| Desarrollo completo (10.966 pasajes) | todos los tipos de error | 73,9 % corregidos, 0,30 % erroneos | 72,9 % corregidos, 0,30 % erroneos |
| Contexto (4.000 pasajes) | errores que solo resuelve la frase | 82,0 % corregidos, 0,28 % erroneos | 70,5 % corregidos, 0,20 % erroneos |
| Palabra real erronea para la frase | "keys in the cat" | 75,2 % | 61,3 % |
| Garabato con varios vecinos de diccionario | "fils" -> files / films | 92,9 % | 85,3 % |
| Deslizamientos de barra espaciadora (600 pasajes) | "tobthe", "ha e" | 80,0 % corregidos, 0,20 % erroneos | 78,1 % corregidos, 0,23 % erroneos |
| Casos nombrados (66 frases, 57 errores) | marcas, homofonos, palabras separadas y unidas | 47,4 % | 47,4 % |

Desglose de los casos nombrados (corregidos / total): marcas comerciales 6/7, homofonos 12/20, palabra erronea por significado 5/15, palabras unidas 3/7, espacio suelto dentro de una palabra 1/8.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- Peso en disco de los pesos del modelo: 18,5 MB (4 bits). El checkpoint PyTorch ocupa 145 MB y el repositorio completo 0,2 GB.
- Inferencia en dispositivo objetivo: iPhone con Core ML (el ejecutable de la aplicacion Rytech); el tamaño de los dos paquetes (14,9 MB y 3,6 MB) apunta a ejecucion en el Neural Engine o en CPU de moviles recientes.
- VRAM en GPU: no disponible; la model card no publica cifras de memoria para plataformas de escritorio.
- En Linux no se puede ejecutar Core ML; para reproducir resultados debe usarse la implementacion de referencia en PyTorch 2.6 o superior.
- Despliegue: Core ML como formato de produccion (EdenEncoder.mlpackage, EdenDecoderStep.mlpackage) y PyTorch para pruebas; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible (el modelo se ejecuta una vez por palabra y por llamada de decoder, un caracter por paso, pero no se publican tiempos).

## Comparativa con modelos similares

| Modelo | Tamano en disco | Formato | Datos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EDEN 3 (4-bit) | 18,5 MB | Core ML + PyTorch | 74,3 % corregidos, 0,30 % erroneos en test congelado (18.193 pasajes) | Apache 2.0 | Hugging Face (Rybib/EDEN-3) |
| EDEN 2.0 RC3 (6-bit) | 17,7 MB | Core ML | 73,1 % corregidos, 0,28 % erroneos en el mismo test | Apache 2.0 | no disponible en el repositorio consultado |
| EDEN 1.8 | no disponible | no disponible | 49,6 % corregidos, 0,33 % erroneos en el mismo test | no disponible | no disponible |

No se dispone de datos de otros modelos de autocorreccion en la informacion proporcionada para comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Un espacio suelto dentro de una palabra que deja dos palabras reales ("pan cakes" -> pancakes) raramente se corrige: 1/8 en los casos nombrados.
- Las correcciones que requieren gramatica o significado y no ortografia ("agree" -> agreed, "there" -> their en casos dificiles) suelen dejarse sin tocar; el modelo prefiere no cambiar una palabra real cuando duda.
- Nombres propios, jerga y palabras nunca vistas se conservan tal cual por diseno; el vocabulario del usuario debe gestionarse con la lista de palabras aprendidas de la aplicacion (INTEGRATION.md, seccion 5).
- Solo soporta ingles; no adapta ni corrige en otros idiomas.
- La licencia Apache 2.0 cubre el codigo y los pesos de Rytech Labs, pero los conjuntos de datos de terceros conservan sus propios terminos (docs/DATA.md); deben revisarse antes de uso comercial.
- El umbral tau_auto 0,3 y los pesos de la compuerta de aplicacion se eligieron sobre el conjunto de desarrollo completo; redistribuir el modelo requiere portar tambien calibration.json y las tablas byte a byte o perder el comportamiento medido.
- El modelo de 4 bits publicado no es identico al de 6 bits del RC3 en la tarea de contexto (82,0 % frente a 70,5 %), pero la tasa de cambios erroneos es ligeramente mayor (0,28 % frente a 0,20 %).
- Las cifras se midieron en Linux con la implementacion de referencia en PyTorch sobre los pesos exactos publicados; la aritmetica de media precision en dispositivo solo se verifica con los vectores dorados (INTEGRATION.md, seccion 6).

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/Rybib/EDEN-3
- Descarga directa del checkpoint PyTorch de 4 bits: https://huggingface.co/Rybib/EDEN-3/resolve/main/pytorch/eden3_4bit.pt?download=true
- Guia de integracion (INTEGRATION.md): https://huggingface.co/Rybib/EDEN-3/blob/main/INTEGRATION.md
- Vectores de prueba (carpeta golden/): https://huggingface.co/Rybib/EDEN-3/tree/main/golden
- Notas de fuentes de datos y licencias (docs/DATA.md): https://huggingface.co/Rybib/EDEN-3/blob/main/docs/DATA.md
- Licencia Apache 2.0 del repositorio: https://huggingface.co/Rybib/EDEN-3/blob/main/LICENSE
