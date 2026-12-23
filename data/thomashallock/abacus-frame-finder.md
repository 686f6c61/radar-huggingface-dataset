# thomashallock/abacus-frame-finder

## Resumen

abacus-frame-finder (joint-dP2) es un par de redes convolucionales ligeras desarrolladas por thomashallock para localizar un abaco en la imagen de una camara de movil y devolver las cuatro esquinas de su marco, ordenadas y con el lado del cielo (una cuenta) arriba, junto con una probabilidad de presencia. Con 1,49 M y 0,91 M de parametros y 9,5 MB en formato TF.js, esta disenado para ejecutarse en el navegador (on-device) como primera etapa del lector de camara de abaci.one.

El modelo se entrena exclusivamente con datos sinteticos: renders de Blender de las piezas imprimibles de Abacus Studio (de 3 a 21 columnas) y de sorobanes generados proceduralmente (de 3 a 27 varillas), sobre escritorios inventados con desorden, manos y luces. No se uso ninguna fotografia real durante el entrenamiento. La version 4 anade marcos con proporciones distintas a las anteriores y esta desplegada en abaci.one desde el 22 de diciembre de 2026, en fase de prueba.

Es relevante porque demuestra un flujo completo de vision por computador en el navegador con un presupuesto de parametros minimo, usando solo datos sinteticos y sin dependencias de servidor, aplicado a un dominio muy especifico (lectura de abacos y sorobanes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN basada en MobileNet-v2 (dos redes: `find` y `refine`) |
| Parametros totales | 1,49 M (`find`) + 0,91 M (`refine`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | float32 (pesos sin cuantizar) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | TF.js graph model (`find-model.json` + `find.bin`, `refine-model.json` + `refine.bin`) y Keras 3 (`.keras`) |
| Entrada | `find`: 192 x 320 x 3 (canales BGR, 0-255); `refine`: 64 x 64 |
| Salida | `find`: tensor `(N, 15361)` con cuatro mapas de calor 80 x 48 (esquinas TL, TR, BR, BL) + logit de presencia; `refine`: mapa de calor 32 x 32 |
| Umbral de presencia | 0,9 (definido en `finder.json`) |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El pipeline consta de dos etapas. La etapa `find` recibe el fotograma de 720 x 1280 reducido a 180 x 320 y centrado en un lienzo de 192 x 320, con canales en orden azul-verde-rojo (orden de OpenCV) y valores 0-255 que la red reescala internamente a [-1, 1]. Produce cuatro mapas de calor de 80 x 48, uno por esquina nombrada (superior izquierda, superior derecha, inferior derecha, inferior izquierda, segun se sostiene el abaco con el cielo arriba), mas un logit de "aqui hay un abaco". Las esquinas se extraen como celda argmax mas un promedio suave 5 x 5. La etapa `refine` toma un recorte de 64 x 64 alrededor de cada esquina, cortado a traves de la homografia actual con un margen de +/-0,30 de la profundidad del abaco, y devuelve un mapa de calor de 32 x 32 del que el llamador toma el soft argmax; se ejecuta dos veces. El orden de las esquinas lo da la propia red, por lo que el llamador no necesita ninguna nocion de "arriba".

El entrenamiento es 100 % sintetico: renders de Blender de las piezas imprimibles de Abacus Studio (3 a 21 columnas, colores de marco y cuentas aleatorios, con y sin marcadores y texto opcionales) y de sorobanes construidos proceduralmente (3 a 27 varillas, multiples formas de cuenta y estilos de marco), colocados sobre escritorios inventados con desorden, manos y luces. La version 4 incorpora dibujos de abacos Studio con marcos de proporciones propias, vistos desde un movil y desde la vista Desk View de un Mac. No se han publicado datos sobre numero de tokens, composicion exacta del dataset ni uso de RLHF o DPO (no aplica, al no ser un modelo de lenguaje). Como innovacion destacable, el modelo resuelve la deteccion y la orientacion de las cuatro esquinas en una sola pasada con mapas de calor por esquina nombrada, y usa una segunda etapa de refinamiento iterativo basada en homografia.

## Capacidades

- Deteccion de presencia de abaco en la imagen con una probabilidad calibrada (umbral 0,9).
- Localizacion de las cuatro esquinas del marco, ordenadas y con el lado del cielo arriba, sin necesidad de logica externa de orientacion.
- Reconocimiento de dos familias de abaco: Abacus Studio (3 a 21 columnas) y soroban 1/4 (3 a 8 y 9 a 27 varillas).
- Generalizacion a marcos de proporciones no estandar (mejora introducida en la version 4).
- Ejecucion on-device en el navegador mediante TensorFlow.js, sin servidor.
- Refinamiento de esquinas mediante homografia y soft argmax en dos pasadas.
- No es un modelo de lenguaje: no genera texto, no hace razonamiento simbolico, no soporta tool calling ni agentes, no tiene capacidades multilingues ni de audio.

## Casos de uso

- Lectura de abaco en tiempo real desde la camara del movil: el modelo actua como primera etapa del lector de abaci.one, localizando el marco y sus esquinas para que las etapas siguientes (`abacus-column-counter` y `abacus-column-reader`) cuenten y lean las columnas.
- Aplicaciones web educativas de aritmetica con soroban: al ejecutarse en TF.js en el navegador, permite integrar la deteccion del abaco en una web sin backend ni coste de inferencia en servidor, con 9,5 MB de descarga.
- Digitalizacion de fotografias de sorobanes para calculo o correccion: el modelo devuelve la homografia del marco, lo que permite rectificar la imagen antes de contar cuentas.
- Vision por computador con datos sinteticos como caso de estudio: sirve como referencia reproducible de entrenamiento exclusivamente con renders de Blender para un dominio estrecho, con pesos Keras y TF.js publicados.
- Filtrado previo en pipelines de captura: la probabilidad de presencia con umbral 0,9 permite descartar rapidamente imagenes sin abaco (98,6 % de rechazo en desarrollo) antes de ejecutar etapas mas costosas.
- Integracion en apps de escritorio con vista cenital (Desk View de Mac): la version 4 se entreno tambien con dibujos de esa perspectiva, lo que permite usarla en capturas de camara cenital ademas de la camara de movil.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (puntuaciones de desarrollo sobre conjuntos de dibujos usados para elegir el modelo; no hay puntuacion en conjunto reservado para esta version):

| Metrica | Valor |
|---|---|
| Marcos de otras proporciones, encontrados bien (desarrollo) | 54,5 |
| Abaco Studio, encontrado bien (desarrollo) | 71,7 |
| Soroban, encontrado bien (desarrollo) | 77,2 |
| Imagenes sin abaco rechazadas (desarrollo) | 98,6 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia en navegador con TensorFlow.js (WebGL/WebGPU): los dos modelos suman 9,5 MB en float32, por lo que caben en cualquier dispositivo con navegador moderno, incluidos moviles de gama media.
- VRAM estimada: muy baja (del orden de decenas de MB incluyendo buffers intermedios); no requiere GPU dedicada.
- GPU recomendadas: no aplica; funciona en CPU y en GPU integrada. En servidor podria ejecutarse en cualquier GPU, pero el diseno es on-device.
- Cabe en cualquier GPU de consumo y en moviles; no necesita A100, H100 ni RTX 4090.
- Opciones de despliegue: TensorFlow.js en navegador (formato graph model), Keras 3 en Python para reentrenamiento o evaluacion. No hay bundles GGUF, ONNX ni vLLM/TGI publicados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han identificado modelos comparables directos (detectores de marcos de abaco con keypoints) en la informacion disponible. Como referencia de la misma categoria (deteccion de keypoints ligera basada en MobileNet-v2), se puede comparar conceptualmente con:

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| abacus-frame-finder (joint-dP2) | 2,40 M en total (1,49 M + 0,91 M) | 192 x 320 (find), 64 x 64 (refine) | Apache-2.0 | Hugging Face + TF.js |
| MobileNet-v2 backbone generico | ~3,4 M (clasificacion) | 224 x 224 | Apache-2.0 | Amplia |
| Detectores de keypoints genericos (p. ej. MediaPipe Pose) | no disponible | no disponible | Apache-2.0 | Amplia |

La comparativa con alternativas concretas de la misma tarea no esta disponible.

## Limitaciones y advertencias

- Entrenado solo con datos sinteticos: no se uso ninguna fotografia real, lo que puede provocar errores confiados en fotos reales; el autor indica que la version 4 comete algunos errores seguros mas que la version 3 en la comprobacion con fotos reales.
- Las puntuaciones publicadas son de desarrollo, no de un conjunto reservado; no hay evaluacion independiente para esta version.
- El umbral de presencia 0,9 es una eleccion del autor hecha sobre los conjuntos de la version 2; rechaza antes las imagenes sin abaco, pero tambien descarta algunas imagenes validas, sobre todo con una esquina oculta.
- Rendimiento bajo en marcos de proporciones no estandar (54,5 % en desarrollo), muy inferior al de sorobanes (77,2 %) y abacos Studio (71,7 %).
- El orden de canales es BGR (orden de OpenCV), no RGB; las tarjetas de versiones 1 y 2 decian erroneamente RGB. Un uso incorrecto de los canales degradara la deteccion.
- Licencia Apache-2.0: permite uso comercial con atribucion y aviso de cambios, sin restricciones adicionales conocidas.
- No es un modelo de lenguaje: no tiene capacidades de generacion de texto, razonamiento, codigo ni multilingues.
- Riesgo de alucinacion en el sentido de falsos positivos de presencia o esquinas mal localizadas en imagenes fuera de distribucion (perspectivas extremas, oclusiones, iluminacion no representada en los renders).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thomashallock/abacus-frame-finder
- Etiqueta de la version 3: https://huggingface.co/thomashallock/abacus-frame-finder/tree/v3-20261222
- Etiqueta de la version 2: https://huggingface.co/thomashallock/abacus-frame-finder/tree/v2-20261204
- Etiqueta de la version 1: https://huggingface.co/thomashallock/abacus-frame-finder/tree/v1-20261203
- Etapa siguiente (contador de columnas): https://huggingface.co/thomashallock/abacus-column-counter
- Etapa siguiente (lector de columnas): https://huggingface.co/thomashallock/abacus-column-reader
- Aplicacion abaci.one: https://abaci.one
- Abacus Studio: https://abaci.one/create/abacus
- Paper de MobileNet-v2 (referenciado en los tags): arXiv:1801.04381
