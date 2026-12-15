# zekurio/alloy-game-classifier-v1-nano

## Resumen

Alloy Game Classifier v1 Nano es un modelo de clasificacion de imagenes basado en ConvNeXt Nano (partiendo de `timm/convnext_nano.in12k`) y distribuido en formato ONNX de 16,7 MiB. Lo desarrolla el autor zekurio para el proyecto Alloy, una herramienta que sugiere que videojuego aparece en un clip subido por el usuario. El modelo reconoce 723 juegos distintos, incluidos los 73 del prototipo original y 650 anadidos en la version v1.

La propuesta es relevante porque resuelve una tarea de clasificacion visual muy granular (723 clases) con un modelo de apenas 16,7 MiB, lo que permite ejecutarlo en local con ONNX Runtime sin GPU dedicada y con latencia baja. Ademas, incorpora un mecanismo de rechazo: puede declinar una sugerencia cuando la evidencia es debil, algo poco habitual en clasificadores de imagen cerrados.

Forma parte de una familia de tres modelos v1 (Nano, Tiny y Full) que cubren el mismo conjunto de juegos con distintos backbones y compromisos de precision/tamano. El modelo se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt Nano (backbone `timm/convnext_nano.in12k`) |
| Parametros totales | no disponible (archivo ONNX de 16,7 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (distribucion en ONNX; el modelo base figura como quantized) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, `labels.json`, `model_config.json`) |
| Numero de clases | 723 juegos |
| Libreria | ONNX Runtime |

## Arquitectura y entrenamiento

El modelo emplea un backbone ConvNeXt Nano, una red convolucional moderna de tipo ConvNet con bloques inspirados en transformers (convoluciones depthwise de kernel 7x7, normalizacion LayerNorm y GELU). El backbone se inicializa desde `timm/convnext_nano.in12k`, un checkpoint preentrenado en ImageNet-12k, y se ajusta para clasificacion de capturas de gameplay en 723 clases.

La model card no detalla el numero de tokens, la composicion del dataset de entrenamiento ni si se aplico RLHF/DPO (no aplica en vision). Si se indica que el modelo puede rechazar una sugerencia cuando la evidencia es debil, lo que implica un mecanismo de umbral o absteccion en la prediccion. El modelo se distribuye en formato ONNX junto con `labels.json` y `model_config.json`, que deben mantenerse de la misma revision porque los indices de clase y los embeddings son especificos de cada modelo.

## Capacidades

- Clasificacion de imagenes de gameplay en 723 clases de videojuegos.
- Capacidad de rechazo (absteccion) cuando la evidencia visual es debil.
- Funcionamiento sobre capturas individuales (single-frame) y sobre clips de cuatro frames, con mejora de precision al agregar frames.
- Inferencia en local mediante ONNX Runtime, sin dependencia de servicios externos.
- Integracion directa con la aplicacion Alloy para sugerir juegos a partir de clips subidos.
- No dispone de generacion de texto, razonamiento, codigo ni capacidades multilingues (es un clasificador puro).

## Casos de uso

- Sugerencia de juego en la aplicacion Alloy: el modelo clasifica capturas o clips subidos por el usuario y devuelve el juego mas probable, con opcion de rechazo si la confianza es baja. Es adecuado por su tamano reducido (16,7 MiB) y su integracion nativa.
- Etiquetado automatico de capturas para catalogos de videojuegos: procesar lotes de imagenes para asignar etiquetas de juego y reducir trabajo manual, aprovechando la cobertura de 723 titulos.
- Moderacion o enrutado de contenido en plataformas de streaming: detectar que juego se esta emitiendo para dirigir el contenido a la categoria correcta, con la ventaja de ejecutarse en local.
- Clasificacion de clips en pipelines de analisis de gameplay: combinar cuatro frames por clip para alcanzar ~94,8% de top-1, util en analisis de rendimiento o estadisticas por juego.
- Demo o prototipo de recomendacion de juegos: integrar el ONNX en una web o app de escritorio con ONNX Runtime para sugerir juegos similares a partir de una captura.
- Investigacion sobre clasificacion visual de grano fino: usar el modelo como baseline para estudiar absteccion y agregacion temporal en clasificacion de imagenes.
- Filtrado de datasets de imagenes de videojuegos: descartar imagenes que no corresponden a ningun juego del catalogo gracias a la capacidad de rechazo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| Single-frame top-1 | Alloy v1 held-out screenshots (723 juegos) | 0,8925 |
| Single-frame top-5 | Alloy v1 held-out screenshots (723 juegos) | 0,94594 |
| Macro F1 | Alloy v1 held-out screenshots (723 juegos) | 0,884925 |
| Four-frame top-1 | Alloy v1 held-out clips (1048 clips, 4 frames) | 0,948473 |

Cobertura por catalogo (precision de capturas held-out de los juegos v1, antes de rechazo):

| Catalogo | Etiquetas prototipo | Etiquetas v1 | Precision v1 Nano |
|---|---|---|---|
| Steam most played (12 dic) | 42/91 | 90/91 | 88,5% de 5.067 |
| Steam 250 most reviewed (13 dic) | 63/247 | 241/247 | 89,1% de 13.077 |
| Steam 250 top rated (13 dic) | 34/248 | 232/248 | 91,2% de 11.717 |
| Twitch por horas vistas (30 dias) | 28/100 | 99/100 | 88,5% de 5.239 |
| Twitch por canales en directo (30 dias) | 35/100 | 97/100 | 88,5% de 5.299 |
| Blizzard games (site map) | 2/12 | 11/12 | 90,8% de 543 |
| Activision games (site map) | 0/8 | 7/8 | 82,4% de 357 |
| Epic most played (inicio diciembre) | 19/97 | 92/97 | 87,6% de 4.850 |
| Xbox most played (US) | 9/24 | 22/24 | 85,5% de 1.193 |
| PS5 downloads US/Canada (noviembre) | 4/20 | 18/20 | 83,5% de 978 |
| PS5 downloads Europa (noviembre) | 5/20 | 19/20 | 85,1% de 1.073 |
| Switch ventas historicas (septiembre) | 0/10 | 8/10 | 76,5% de 310 |
| Switch 2 ventas historicas (septiembre) | 0/9 | 6/9 | 72,1% de 179 |

En clips reales de los juegos originales, v1 Nano identifico 218 de 228 al primer intento, frente a 203 del prototipo.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia en FP32; el archivo ONNX ocupa 16,7 MiB, por lo que cabe holgadamente en cualquier GPU consumer y tambien en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con ONNX Runtime. En GPU, cualquier tarjeta moderna (RTX 3060 o superior, A100, H100) es mas que suficiente y el cuello de botella sera el preprocesado.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer, e incluso en dispositivos de borde.
- Opciones de despliegue: ONNX Runtime (principal), integracion nativa en Alloy mediante `ALLOY_ML_MODEL=zekurio/alloy-game-classifier-v1-nano` o ajuste en Settings -> Administration. No se mencionan vLLM, llama.cpp ni Ollama (no aplican a un clasificador de vision).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos en CPU y menor en GPU.

## Comparativa con modelos similares

| Modelo | Backbone | Clases | Single-frame top-1 | Four-frame top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Alloy Game Classifier v1 Nano | ConvNeXt Nano | 723 | 0,8925 | 0,948473 | Apache 2.0 | Hugging Face (ONNX) |
| Alloy Game Classifier v1 Tiny | no disponible | 723 | superior a Nano en capturas individuales (valor no disponible) | no disponible | Apache 2.0 | Hugging Face |
| Alloy Game Classifier v1 Full | ConvNeXt Small | 723 | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alloy Game Classifier prototipo | ConvNeXt Small | 73 | supero a Nano en su test original de capturas | no disponible | no disponible | Hugging Face |

Los tres modelos v1 cubren el mismo conjunto de 723 juegos. v1 Tiny obtuvo mejor precision en capturas individuales que Nano; v1 Full comparte backbone ConvNeXt Small con el prototipo. No se dispone de comparativas con clasificadores externos de videojuegos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre capturas de catalogo, puede tener menor precision en juegos poco representados (Switch y Switch 2 muestran precisiones de 72-76%).
- Riesgo de alucinacion: el modelo puede asignar una clase incorrecta cuando la imagen es ambigua; por eso incorpora rechazo, pero no se detalla el umbral ni su calibracion.
- Limitaciones de cobertura: faltan etiquetas separadas para R2 Online, ARK: Survival Ascended y Perfect World (Twitch) y para Warcraft Rumble y Call of Duty: Modern Warfare 2 Campaign Remastered (Blizzard). Grand Theft Auto V Enhanced comparte etiqueta con GTA V, por lo que su AppID cuenta como no emparejado en Steam.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe mantener la atribucion y el aviso de licencia; conviene revisar las condiciones de los datos de entrenamiento, no detalladas.
- Caveats de produccion: `model.onnx`, `labels.json` y `model_config.json` deben provenir de la misma revision; los indices de clase y embeddings son especificos de cada modelo y no son intercambiables entre versiones. Para descargas fijadas, usar `zekurio/alloy-game-classifier-v1-nano@v1.0`.
- Los resultados de benchmarks estan declarados por el autor y no verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zekurio/alloy-game-classifier-v1-nano
- Repositorio Alloy: https://github.com/zekurio/alloy
- Prototipo original: https://huggingface.co/zekurio/alloy-game-classifier-poc
- Coleccion de clasificadores Alloy: https://huggingface.co/collections/zekurio/alloy-game-classifiers-6b210bad4bc1fc17459b0029
- Modelo v1 Tiny: https://huggingface.co/zekurio/alloy-game-classifier-v1
- Modelo v1 Full: https://huggingface.co/zekurio/alloy-game-classifier-v1-full
- Backbone base: https://huggingface.co/timm/convnext_nano.in12k
- Datos de evaluacion: `evaluation/games.csv`, `evaluation/benchmarks.json`, `evaluation/recipe.json` (en el repositorio del modelo)
