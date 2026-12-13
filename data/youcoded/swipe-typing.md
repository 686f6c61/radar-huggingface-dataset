# youcoded/swipe-typing

## Resumen

swipe-typing es una red neuronal pequena y totalmente offline que interpreta el trazo de un dedo sobre un teclado en pantalla y estima por que teclas ha pasado. Desarrollada por Destin Moss a traves de youcoded.ai en 2026, se publica como un unico fichero binario de 2,1 MB (`swipe-model.bin`) con unos 529.000 parametros en float32. No es un modelo de lenguaje: emite probabilidades sobre teclas, no sobre palabras, y necesita un diccionario y un paso de busqueda para convertir un gesto en una lista de palabras candidatas.

Su relevancia practica esta en el nicho de teclados para escritorio: un motor de deslizamiento que corre en CPU sin bibliotecas de aprendizaje automatico, con unos 3,5 ms por trazo en un solo hilo, y que sirve para ingles, espanol, frances y aleman con cualquier distribucion de teclas (QWERTY, AZERTY, QWERTZ o teclados espanoles). Es el unico motor de deslizamiento del complemento Swipe Keyboard para el teclado en pantalla de KDE Plasma desde la version 0.5.0, en sustitucion del motor de FUTO.

La arquitectura combina dos capas convolucionales, una GRU bidireccional de dos capas y un pequeno scorer compartido que puntua cada tecla a partir del desplazamiento del dedo respecto a ella, lo que permite reutilizar los mismos pesos con geometrias de teclado distintas. La licencia es MIT, lo que facilita su integracion en proyectos comerciales y de codigo abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (2 capas convolucionales de 96 canales, kernel 5) + GRU bidireccional de 2 capas (128 unidades ocultas) + scorer compartido de teclas; entrenamiento con CTC |
| Parametros totales | Aproximadamente 529.000 numeros (float32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la entrada es un trazo remuestreado a 64 pasos temporales con 8 caracteristicas cada uno) |
| Tipos de cuantizacion | No disponible (el fichero distribuido es float32) |
| Idiomas soportados | Ingles, espanol, frances, aleman |
| Licencia | MIT |
| Formato de pesos | Binario propio (`swipe-model.bin`, 2.115.260 bytes); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

La red procesa el trazo del dedo remuestreado por longitud de arco a 64 pasos, cada uno con 8 caracteristicas (x, y, dx, dy, logaritmo del tiempo transcurrido, fraccion del trazo completada, longitud del paso y logaritmo de la longitud total del trazo), junto con los rectangulos de las teclas activas. Dos capas convolucionales de 96 canales y kernel 5 extraen patrones locales, una GRU bidireccional de dos capas con 128 unidades modela la secuencia y un scorer compartido puntua cada tecla en cada paso temporal a partir del desplazamiento del dedo respecto a la tecla (en anchos de tecla) y del tamano de esta. Esa comparticion de pesos es lo que permite usar el mismo modelo con QWERTY, AZERTY, QWERTZ y distribuciones espanolas. El entrenamiento usa perdida CTC sobre la secuencia de teclas atravesadas, optimizador AdamW, ciclo unico de learning rate, 30 epocas, batch de 512, dropout de 0,2 y aumentacion aleatoria de geometria de teclas, velocidad y posicion del trazo; el entrenamiento completo tarda unos 16 minutos en una NVIDIA RTX 4070 Super.

Los datos proceden de las colecciones publicas de FUTO (licencia MIT, copyright 2025): unas 317.000 pasadas reales del 35% de las sesiones de las colecciones 1 a 4, el conjunto `dev` de FUTO (unas 47.600 pasadas en ingles tras reservar sesiones de validacion) y toda la coleccion 5, que incluye pasadas reales en frances, aleman y espanol sobre sus propias distribuciones (repetida tres veces). Se anaden 100.000 pasadas sinteticas por idioma para espanol, frances y aleman generadas con un script propio; no se uso ingles sintetico. El split de test de FUTO (incluidas las rebanadas `bench-2000` y `test-extra-10000`) y las sesiones de validacion quedaron fuera del entrenamiento, con una comprobacion que no encontro solapamiento (56.005 claves de pasada y 768 sesiones comparadas). No se reutilizo codigo ni pesos de FUTO: la red y el codigo son propios, escritos a partir de metodos publicados (CTC, decodificacion de gestos restringida por lexico, SHARK2). Los conjuntos de gestos de HeliBoard (CC BY-SA) se usaron solo para pruebas.

## Capacidades

- Reconocimiento de deslizamiento sobre teclado en pantalla: dado un trazo (x, y, tiempo) y los rectangulos de las teclas, devuelve probabilidades por tecla en 64 pasos temporales.
- Funcionamiento offline y en dispositivo: no requiere red ni bibliotecas de aprendizaje automatico; la inferencia es C++20 plano con Qt 6 Core 6.8+ solo para Unicode.
- Multilingue: un unico modelo cubre ingles, espanol, frances y aleman.
- Independiente de la distribucion: los mismos pesos funcionan con QWERTY, AZERTY, QWERTZ y teclados espanoles.
- Integracion con busqueda lexica: el motor del proyecto combina las probabilidades de teclas con una busqueda en haz sobre un trie del diccionario, frecuencia de palabra, un prior de frase cuando se conocen palabras previas y una comprobacion clasica de forma (SHARK2).
- Degradacion controlada: si falta el fichero del modelo o esta danado, el motor cae al decodificador de coincidencia de forma unicamente.
- No soporta tool calling, agentes, generacion de texto, vision, audio ni razonamiento multi-paso; no es un modelo de lenguaje.
- No sirve para escritura a mano ni otros gestos distintos del deslizamiento sobre teclas.

## Casos de uso

- Teclados en pantalla de escritorio: el caso principal es el complemento Swipe Keyboard para KDE Plasma, que usa este modelo como unico motor de deslizamiento desde la version 0.5.0; la inferencia en CPU a unos 3,5 ms por trazo permite respuesta interactiva sin GPU.
- Integracion en teclados virtuales de otros entornos: cualquier teclado que pueda exponer la traza del dedo y los rectangulos de las teclas puede llamar al motor C++ y obtener candidatos ordenados; la licencia MIT elimina friccion legal.
- Escritura en multiples idiomas con un solo binario: aplicaciones que necesitan deslizamiento en ingles, espanol, frances y aleman pueden distribuir un unico fichero de 2,1 MB en lugar de un motor por idioma.
- Dispositivos con recursos limitados: al ocupar 2,1 MB y ejecutarse en un hilo de CPU sin dependencias de ML, encaja en equipos modestos, entornos embebidos o terminales ligeros donde no cabe un motor neuronal mayor.
- Sustitucion de motores propietarios en proyectos de codigo abierto: sirve como alternativa con licencia permisiva al motor de FUTO en distribuciones que exigen componentes totalmente abiertos.
- Pruebas y validacion de teclados: los conjuntos de gestos de HeliBoard y el split de test de FUTO permiten evaluar la precision del decodificador al cambiar distribuciones o diccionarios.
- Investigacion sobre decodificacion de gestos: la combinacion de CTC, busqueda en haz sobre trie y coincidencia de forma (SHARK2) es una base reproducible para experimentar con aumentacion de datos y geometrias de teclado.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index, no verificados de forma independiente:

| Tarea | Conjunto de evaluacion | Metrica | Valor |
|---|---|---|---|
| Decodificacion de deslizamiento, ingles, primer acierto (todas las pasadas, solo el modelo) | bench-2000 (2.000 pasadas reales en ingles, split de test MIT de FUTO) | Accuracy | 90,4% |
| Decodificacion de deslizamiento, ingles, palabra correcta en el top 3 (todas las pasadas, solo el modelo) | bench-2000 (2.000 pasadas reales en ingles, split de test MIT de FUTO) | Accuracy | 94,95% |

La model card senala ademas que en ingles el modelo queda 1 o 2 puntos por detras del motor de FUTO en primer acierto; no se proporcionan cifras completas de esa comparacion.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para CPU. El fichero ocupa 2,1 MB en disco y unos 529.000 numeros en float32 en memoria.
- GPU: no necesaria para inferencia. El entrenamiento de referencia se hizo en una NVIDIA RTX 4070 Super en unos 16 minutos.
- GPU de consumo: irrelevante para el despliegue; cualquier CPU moderna basta.
- Despliegue: motor C++20 propio (`engine/src/swipe_net.cpp` para la red y `engine/src/swipe_beam.cpp` para la busqueda), con Qt 6 Core 6.8+ solo para Unicode. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: aproximadamente 3,5 ms por pasada en un solo hilo de CPU, segun el autor.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| youcoded/swipe-typing | Unos 529.000 | No aplica (trazo de 64 pasos) | en, es, fr, de | MIT | Motor de deslizamiento en CPU, 3,5 ms por trazo; 90,4% de primer acierto en bench-2000 |
| Motor de deslizamiento de FUTO | No disponible | No disponible | No disponible | No disponible | Referencia usada por el autor; segun la model card supera a swipe-typing en 1 o 2 puntos en primer acierto en ingles |
| Decodificador de forma SHARK2 | No disponible | No aplica | Depende del lexico | No disponible | Metodo clasico de coincidencia de forma integrado como comprobacion cruzada en el motor de este proyecto |

No se dispone de datos publicos suficientes para comparar parametros, contexto y rendimiento con otros motores neuronales de deslizamiento.

## Limitaciones y advertencias

- No es un decodificador de palabras por si solo: emite probabilidades sobre teclas y requiere un diccionario y un paso de busqueda para producir palabras; todas las respuestas son palabras del diccionario cargado.
- Solo admite deslizamiento sobre teclas; no sirve para escritura a mano ni otros gestos.
- En ingles queda 1 o 2 puntos por detras del motor de FUTO en primer acierto, segun el propio autor.
- Los resultados de bench-2000 estan declarados por el autor y marcados como no verificados; no hay evaluacion independiente publicada.
- El autor no registro la linea de comandos exacta ni las intensidades de aumentacion de la ejecucion distribuida (la semilla por defecto del script es 1), lo que limita la reproducibilidad exacta del entrenamiento.
- Los datos de entrenamiento incluyen pasadas sinteticas para espanol, frances y aleman, lo que puede introducir sesgos respecto a trazos reales en esos idiomas; el ingles se entreno solo con datos reales.
- Riesgo de sesgo ligado a la composicion del corpus de FUTO: distribucion de usuarios, dispositivos y estilos de trazo no documentada en detalle.
- Alucinacion en sentido estricto no aplica, pero el decodificador puede devolver palabras plausibles del diccionario que no correspondan al trazo cuando la senal es ambigua; la comprobacion de forma y el prior de frase mitigan el problema.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero los conjuntos de datos de FUTO tienen su propia licencia MIT con copyright de 2025 y los conjuntos de HeliBoard son CC BY-SA y se usaron solo para pruebas.
- Dependencia de un diccionario y, opcionalmente, de un modelo n-grama de frase para obtener buenos resultados; sin ellos la calidad cae al decodificador de forma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youcoded/swipe-typing
- Proyecto Swipe Keyboard: https://github.com/itsdestin/swipe-keyboard
- Dataset de FUTO: https://huggingface.co/datasets/futo-org/swipe.futo.org
- Sitio del autor: https://youcoded.ai
- Conjuntos de gestos de HeliBoard (solo pruebas): no disponible como enlace directo en la informacion proporcionada
- Paper de CTC, decodificacion de gestos restringida por lexico y SHARK2: no disponible como enlace directo en la informacion proporcionada
