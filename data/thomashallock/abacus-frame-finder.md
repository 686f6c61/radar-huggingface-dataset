# thomashallock/abacus-frame-finder

## Resumen

abacus-frame-finder (studio-s2a) es un par de redes convolucionales pequenas desarrolladas por thomashallock para localizar un abaco impreso en 3D del diseno Abacus Studio dentro de una imagen de camara de movil. El modelo devuelve las cuatro esquinas del marco del abaco, ordenadas, con el lado del cielo (una cuenta) arriba, junto con una probabilidad de "hay un abaco aqui". Es la primera etapa del lector de camara de abaci.one y se ejecuta directamente en el navegador del telefono.

El modelo se compone de dos etapas: `find` (1.487.029 parametros, MobileNetV2 con alpha 0,5 como backbone y un decodificador tipo U-Net) y `refine` (910.361 parametros, un encoder convolucional de 8 capas entrenado desde cero). En total ocupa unos 9,5 MB como TF.js en float32. La innovacion principal es que se entreno exclusivamente con renders sinteticos de Blender de las propias piezas imprimibles del Studio, sin ninguna fotografia real, lo que permite generar datos de entrenamiento a gran escala sin coste de anotacion manual.

Es relevante para desarrolladores interesados en vision por computador en el navegador, deteccion de keypoints con datos sinteticos y despliegue on-device con TensorFlow.js. Su alcance es acotado: esta especializado en el diseno del Abacus Studio y no en sorobanes tradicionales, aunque el autor indica que sobre estos ultimos funciona "a ojo" sin haber sido evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos CNNs: `find` (MobileNetV2 alpha=0,5 + decodificador U-Net + cabecera de presencia) y `refine` (encoder de 8 convoluciones con skips y upsampling) |
| Parametros totales | 2.397.390 (1.487.029 en `find` + 910.361 en `refine`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | float32 (recomendado); float16 equivalente a float32; uint8 descartado (perdio 14 de 236 fotogramas en el conjunto de eleccion) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | TF.js GraphModel (`find-model.json` + `find.bin`, `refine-model.json` + `refine.bin`), Keras 3 (`.keras`), float32 |

## Arquitectura y entrenamiento

La etapa `find` parte de MobileNetV2 con alpha = 0,5 e `include_top=False`, inicializada con pesos ImageNet de Keras y ajustada por completo (706.224 parametros en el backbone). Sobre ella se anade un decodificador tipo U-Net que toma caracteristicas de `block_3`, `block_6`, `block_13_expand_relu` y `out_relu`, y una cabecera de presencia compuesta por global average pooling, una capa densa de 64 unidades y una salida logit. La entrada es un fotograma de 720 x 1280 reducido a 180 x 320 y centrado en un lienzo de 192 x 320, en RGB 0-255 (la red reescala a [-1, 1] internamente). La salida tiene 15.361 valores: cuatro mapas de calor de 80 x 48 (una por esquina nombrada: arriba-izquierda, arriba-derecha, abajo-derecha, abajo-izquierda) mas un logit de presencia.

La etapa `refine` es un encoder de 8 convoluciones con stride 16, tres upsamplings y conexiones skip, que produce un mapa de calor de 32 x 32 sobre el que el llamante aplica soft argmax. Se ejecuta dos veces por fotograma. El umbral de presencia es 0,5679, almacenado en `finder.json` (debe leerse del manifiesto, no codificarse a mano); se eligio como el mayor valor que rechaza como maximo el 0,5 % de imagenes validas de abaco en el conjunto de eleccion.

El entrenamiento uso 14.992 renders de Blender con abaco Studio (de 3 a 21 columnas, el 60 % con 3, 4, 9 o 10 columnas, que son las que la gente imprime realmente), 3.000 imagenes sin abaco y 60 imagenes piloto. Aproximadamente un tercio de las imagenes con abaco tienen una esquina oculta por una mano o un objeto. Los renders incluyen colores aleatorios de marco y cuentas, con y sin marcadores y texto impresos opcionales, sobre escritorios inventados con desorden, manos e iluminacion. No se uso ninguna fotografia real para entrenar. `refine` se entreno desde cero.

## Capacidades

- Deteccion de keypoints: localiza las cuatro esquinas ordenadas del marco de un abaco Abacus Studio en una imagen de camara.
- Clasificacion de presencia: devuelve una probabilidad de que haya un abaco en la imagen, con umbral calibrado.
- Orden intrinseco de esquinas: una mapa de calor por esquina nombrada, de modo que el llamante no necesita saber cual es "arriba".
- Refinamiento iterativo: la etapa `refine` mejora la precision de cada esquina mediante recortes de 64 x 64 a traves de la homografia, ejecutada dos veces.
- Ejecucion en navegador: TF.js, aproximadamente 9 ejecuciones por segundo (mediana de 86 ms) en el telefono del autor.
- Inferencia on-device: sin necesidad de servidor ni conexion.
- Robustez parcial a oclusion: entrenado con esquinas ocultas por manos u objetos en un tercio de las imagenes.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Lectura de abaco en tiempo real desde el movil: el modelo actua como primera etapa del lector de camara de abaci.one; detecta el marco y sus esquinas, y pasa la region alineada a las etapas siguientes (`abacus-column-counter` y `abacus-column-reader`) para interpretar las cuentas.
- Aplicaciones educativas de soroban: integrado en una web app, permite a estudiantes apuntar la camara a un abaco fisico y obtener retroalimentacion inmediata sin instalar nada, gracias a la ejecucion en navegador con TF.js.
- Vision por computador on-device sin servidor: sirve como ejemplo de despliegue de deteccion de keypoints en el navegador con latencia de decenas de milisegundos, util para prototipos de realidad aumentada ligera.
- Generacion de datos sinteticos para entrenamiento: el pipeline de renders de Blender con piezas CAD reales es replicable para otros objetos imprimibles, y el modelo demuestra que un detector entrenado solo con sinteticos puede funcionar en camara real.
- Alineacion y rectificacion de imagen: las cuatro esquinas y la homografia asociada permiten recortar y enderezar el abaco en la imagen, paso previo a cualquier analisis posterior de las cuentas.
- Control de calidad en fabricacion aditiva: la misma tecnica de deteccion de esquinas ordenadas podria adaptarse para verificar la presencia y orientacion de piezas impresas en 3D en una linea de montaje.
- Investigacion en deteccion de keypoints con datos sinteticos: el modelo y su kit de entrenamiento (con `finder/score.py`) sirven como referencia reproducible para estudiar la brecha entre dominio sintetico y real.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Marcos en vista completa encontrados bien (peor esquina dentro del 3 % del ancho, esquinas en orden) | 98,6 % |
| Todos los marcos con el abaco al menos parcialmente en vista, encontrados bien | 76,3 % |
| Imagenes sin abaco rechazadas correctamente | 96,9 % |

Conjunto de evaluacion: renders de abaco Studio, conjunto de test reservado (semilla 59003, 400 + 600 imagenes), de tipo sintetico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta pensado para ejecutarse en el navegador via WebGL/WebGPU con TF.js, no en GPU de servidor.
- GPU recomendadas: no aplica en el caso de uso principal; cualquier GPU integrada de movil con soporte WebGL es suficiente. En escritorio, cualquier GPU consumer moderna puede ejecutarlo.
- Cabe en GPU consumer: si, con enorme holgura; el tamano total es de unos 9,5 MB en float32.
- Opciones de despliegue: TensorFlow.js (GraphModel) en navegador; los modelos Keras 3 (`.keras`) se cargan con `keras.saving.load_model(path, compile=False)` en cualquier backend.
- Latencia y throughput: mediana de 86 ms por ejecucion (aproximadamente 9 ejecuciones por segundo) en el telefono del autor con TF.js.
- Almacenamiento: 5,8 MB (`find`) + 3,6 MB (`refine`) en TF.js; 18,6 MB + 11,1 MB en Keras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia cualitativa, la familia de detectores de keypoints en navegador incluye alternativas como MediaPipe (Google) o modelos de pose de cuerpo completo, pero no se han publicado comparaciones directas con abacus-frame-finder en la informacion disponible, por lo que no se presenta tabla comparativa.

## Limitaciones y advertencias

- Especifico del diseno Abacus Studio: no se evaluo sobre sorobanes tradicionales; el autor indica que sobre estos encuentra el marco "a ojo" pero sin puntuacion.
- Entrenado solo con renders sinteticos: aunque funciona en camara real, puede degradarse ante condiciones de iluminacion, fondos o camaras muy distintas de las del conjunto de renders.
- Rendimiento limitado en vistas parciales: solo el 76,3 % de los marcos con el abaco parcialmente en vista se encuentran bien, frente al 98,6 % en vista completa.
- Umbral de presencia dependiente del contexto: el valor 0,5679 esta calibrado sobre el conjunto de eleccion; debe leerse de `finder.json` y no codificarse a mano, y puede requerir recalibracion en dominios distintos.
- Cuantizacion uint8 no recomendada: pierde 14 de 236 fotogramas en el conjunto de eleccion; usar float32 o float16.
- Riesgo de falsos positivos y negativos: el 3,1 % de imagenes sin abaco no se rechazan correctamente; en produccion conviene combinar con la logica de retencion entre fotogramas que usa la app.
- Sin capacidades de lenguaje ni razonamiento: no es un modelo de proposito general; cualquier uso fuera de deteccion de keypoints de abaco requiere reentrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las dependencias (MobileNetV2 con pesos ImageNet de Keras) y citar el trabajo original de MobileNetV2 (arXiv:1801.04381).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thomashallock/abacus-frame-finder
- Modelo anterior en la cadena: https://huggingface.co/thomashallock/abacus-column-counter
- Modelo siguiente en la cadena: https://huggingface.co/thomashallock/abacus-column-reader
- App de origen (codigo de vision): https://github.com/antialias/abaci-one/tree/main/apps/web/src/lib/vision
- Abacus Studio (diseno imprimible): https://abaci.one/create/abacus
- Sitio del proyecto: https://abaci.one
- Paper de MobileNetV2: https://arxiv.org/abs/1801.04381
