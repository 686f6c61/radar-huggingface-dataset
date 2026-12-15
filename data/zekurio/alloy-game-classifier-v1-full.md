# zekurio/alloy-game-classifier-v1-full

## Resumen
Alloy Game Classifier v1 Full es un modelo de clasificacion de imagenes por vision artificial desarrollado por zekurio, disenado para identificar videojuegos a partir de capturas de pantalla y clips de gameplay. Se trata de un fine-tuning de ConvNeXt Small (base `timm/convnext_small.fb_in22k_ft_in1k`) exportado a ONNX para inferencia con ONNX Runtime. El modelo reconoce 723 juegos distintos y puede rechazar una sugerencia cuando la evidencia visual es debil, una capacidad clave para evitar falsos positivos en aplicaciones reales.

Con un peso de 51,3 MiB en formato ONNX, el modelo esta pensado para integrarse en Alloy, una herramienta que sugiere un juego a partir de un clip subido por el usuario. Su relevancia actual radica en que combina un backbone moderno (ConvNeXt Small) con un catalogo amplio de etiquetas y una evaluacion detallada por juego, lo que lo hace adecuado para sistemas de recomendacion, catalogacion automatica de contenido o moderacion de plataformas de videojuegos.

El proyecto incluye variantes mas ligeras (Tiny y Nano) con las mismas etiquetas, y publica datos de evaluacion por juego, receta de entrenamiento y benchmarks, lo que facilita la reproducibilidad y la comparacion entre versiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt Small (backbone `timm/convnext_small.fb_in22k_ft_in1k`) |
| Parametros totales | no disponible (el repo pesa 0,1 GB; el archivo ONNX 51,3 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (exportado a ONNX; el tag indica `base_model:quantized`) |
| Idiomas soportados | no disponible (modelo de imagen; las etiquetas son nombres de juegos) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, `labels.json`, `model_config.json`) |

## Arquitectura y entrenamiento
El modelo se basa en ConvNeXt Small, una red convolucional moderna que incorpora ideas de los transformers (kernels grandes, normalizacion LayerNorm, activaciones GELU) manteniendo la eficiencia de las CNN. El backbone parte de pesos preentrenados en ImageNet-22k (`fb_in22k_ft_in1k`) y se ha ajustado (fine-tuning) para la tarea especifica de clasificacion de gameplay entre 723 clases.

No se dispone en la informacion proporcionada del numero de tokens o imagenes de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de aumento de datos, regularizacion o ajuste fino con perdidas especificas. Tampoco se detalla si hubo etapas de destilacion o calibracion para la capacidad de rechazo. La model card menciona que el modelo puede "declinar una sugerencia cuando la evidencia es debil", lo que sugiere un mecanismo de umbral o clase de rechazo, pero no se especifica su implementacion.

La exportacion a ONNX y el uso de ONNX Runtime indican que el modelo esta optimizado para despliegue en produccion con baja latencia, aunque no se publican detalles sobre cuantizacion int8 o fp16 en la informacion disponible.

## Capacidades
- Clasificacion de imagenes de gameplay en 723 clases de videojuegos.
- Capacidad de rechazo (declinar una sugerencia) cuando la evidencia visual es debil.
- Funciona tanto con capturas de pantalla individuales como con clips de varios fotogramas (la evaluacion usa cuatro fotogramas por clip).
- Inferencia via ONNX Runtime, compatible con despliegue en servidor y en entornos con recursos limitados.
- No es un modelo de texto: no soporta generacion de lenguaje, tool calling, agentes ni razonamiento multi-paso.
- No soporta vision generalista (no es un VLM): solo clasificacion de imagenes de videojuegos.
- Multilingue: no aplica; las etiquetas son nombres de juegos en su mayoria en ingles.

## Casos de uso
- Sugerencia automatica de juego en Alloy: el modelo recibe un clip subido por el usuario y devuelve el juego mas probable; su capacidad de rechazo evita sugerencias erroneas cuando la captura no es concluyente.
- Catalogacion automatica de contenido en plataformas de video: permite etiquetar clips de gameplay con el juego correspondiente para mejorar la busqueda y la recomendacion.
- Moderacion y organizacion de bibliotecas de capturas: un usuario o sistema puede clasificar miles de screenshots por juego sin intervencion manual, aprovechando la precision del 90,99 % en top-1.
- Recomendacion en tiendas o launchers: integrar el modelo para detectar que juego esta en pantalla y ofrecer contenido relacionado (guías, DLC, comunidad).
- Analisis de audiencia en streaming: clasificar clips de Twitch o YouTube para medir que juegos dominan en un canal o periodo, con cobertura del 99 % de los 100 juegos mas vistos en Twitch segun la evaluacion.
- Deteccion de juegos en capturas de soporte tecnico: ayudar a un sistema de atencion al cliente a identificar el juego del usuario a partir de una captura para enrutar la consulta.
- Investigacion de tendencias: usar el modelo para procesar grandes volumenes de imagenes y estudiar la evolucion de juegos populares en distintas plataformas (Steam, Epic, Xbox, PlayStation, Switch).

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Metrica | Valor |
|---|---|
| Top-1 en capturas individuales (35.479 capturas, 723 juegos) | 0,90989 |
| Top-5 en capturas individuales | 0,956763 |
| Macro F1 en capturas individuales | 0,902529 |
| Top-1 en clips de cuatro fotogramas (1.048 clips) | 0,953244 |

Cobertura por catalogo (precision top-1 sobre capturas retenidas de los juegos v1 presentes en cada lista):

| Catalogo | Juegos cubiertos (prototipo -> v1) | Precision v1 Full |
|---|---|---|
| Steam most played (12 dic) | 42/91 -> 90/91 | 90,6 % de 5.067 |
| Steam 250 most reviewed (13 dic) | 63/247 -> 241/247 | 91,2 % de 13.077 |
| Steam 250 top rated (13 dic) | 34/248 -> 232/248 | 92,9 % de 11.717 |
| Twitch por horas de visionado (30 dias hasta 13 dic) | 28/100 -> 99/100 | 90,6 % de 5.239 |
| Twitch por canales en directo (30 dias hasta 13 dic) | 35/100 -> 97/100 | 90,7 % de 5.299 |
| Blizzard games (mapa del sitio US) | 2/12 -> 11/12 | 92,3 % de 543 |
| Activision games (mapa del sitio US) | 0/8 -> 7/8 | 83,8 % de 357 |
| Epic most played (principios de diciembre) | 19/97 -> 92/97 | 89,7 % de 4.850 |
| Xbox most played (US) | 9/24 -> 22/24 | 88,3 % de 1.193 |
| PS5 descargas (US y Canada, noviembre) | 4/20 -> 18/20 | 86,8 % de 978 |
| PS5 descargas (Europa, noviembre) | 5/20 -> 19/20 | 87,9 % de 1.073 |
| Switch ventas acumuladas hasta septiembre | 0/10 -> 8/10 | 78,4 % de 310 |
| Switch 2 ventas acumuladas hasta septiembre | 0/9 -> 6/9 | 73,2 % de 179 |

## Requisitos de hardware
- VRAM estimada para inferencia: al tratarse de un archivo ONNX de 51,3 MiB, la huella en memoria es muy reducida; no se publican cifras exactas de VRAM, pero es compatible con entornos de baja memoria.
- GPU recomendadas: no se especifican; el modelo puede ejecutarse en CPU con ONNX Runtime y en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) sin problemas de capacidad.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (libreria nativa del modelo); integracion en Alloy; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision ONNX).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alloy Game Classifier v1 Full | ConvNeXt Small (no disponible) | no aplica | Top-1 90,99 % en 723 juegos | Apache 2.0 | Hugging Face (ONNX) |
| Alloy Game Classifier v1 Tiny | backbone menor (no disponible) | no aplica | no disponible | Apache 2.0 | Hugging Face (ONNX) |
| Alloy Game Classifier v1 Nano | backbone menor (no disponible) | no aplica | no disponible | Apache 2.0 | Hugging Face (ONNX) |
| Alloy Game Classifier prototype | ConvNeXt Small | no aplica | 73 juegos (cobertura menor) | Apache 2.0 | Hugging Face (ONNX) |

No se dispone de datos de benchmarks de las variantes Tiny y Nano en la informacion proporcionada. No se conocen modelos comparables de terceros para esta tarea especifica en la informacion disponible.

## Limitaciones y advertencias
- El modelo solo clasifica imagenes de gameplay; no es un VLM ni un modelo de texto, por lo que no puede generar descripciones ni razonar sobre el contenido.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`).
- Cobertura incompleta: faltan etiquetas separadas para tres juegos de las listas de Twitch (R2 Online, ARK: Survival Ascended y Perfect World) y dos del mapa del sitio de Blizzard (Warcraft Rumble y Call of Duty: Modern Warfare 2 Campaign Remastered).
- Grand Theft Auto V Enhanced comparte etiqueta con GTA V, por lo que su AppID cuenta como no emparejado en Steam.
- La precision cae en catalogos de Nintendo (78,4 % en Switch y 73,2 % en Switch 2), lo que sugiere menor representacion o mayor dificultad visual en esos titulos.
- Riesgo de confusion entre juegos visualmente similares o con interfaces genericas; la capacidad de rechazo mitiga pero no elimina este riesgo.
- Para uso en produccion con Alloy, es obligatorio mantener `model.onnx`, `labels.json` y `model_config.json` de la misma revision; los indices de clase y embeddings son especificos de cada modelo.
- No se detallan sesgos conocidos ni limitaciones de idioma (las etiquetas son nombres de juegos, mayoritariamente en ingles).
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones de los datasets de entrenamiento (no disponibles).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zekurio/alloy-game-classifier-v1-full
- Variante Tiny: https://huggingface.co/zekurio/alloy-game-classifier-v1
- Variante Nano: https://huggingface.co/zekurio/alloy-game-classifier-v1-nano
- Coleccion de clasificadores Alloy: https://huggingface.co/collections/zekurio/alloy-game-classifiers-6b210bad4bc1fc17459b0029
- Prototipo original: https://huggingface.co/zekurio/alloy-game-classifier-poc/tree/d3e1d674dc0a7bffe07274c63bd7aaa06519d93f
- Repositorio Alloy en GitHub: https://github.com/zekurio/alloy
- Matcher actual de Alloy: https://github.com/zekurio/alloy/blob/8c2b44624fa5
- Datos de evaluacion por juego: `evaluation/games.csv` (en el repo del modelo)
- Resultados de benchmarks: `evaluation/benchmarks.json` (en el repo del modelo)
- Receta de entrenamiento: `evaluation/recipe.json` (en el repo del modelo)
- Modelo base: https://huggingface.co/timm/convnext_small.fb_in22k_ft_in1k
