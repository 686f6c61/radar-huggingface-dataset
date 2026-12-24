# US10F/Knuckle_Research

## Resumen

Knuckle_Research es un repositorio de investigacion de US10F que recoge los resultados de un estudio sobre reconocimiento de nudillos de dedo (finger-knuckle recognition) mediante preentrenamiento con imagenes sinteticas generadas por un modelo generativo propio, knuckle_GEN. No es un modelo de lenguaje ni un modelo de proposito general: el artefacto entregable es un reconocedor biometrico basado en ConvNeXt-Small (inicializado con DINOv3) que produce embeddings de 512 dimensiones para verificacion 1:1.

El estudio compara cuatro escenarios factoriales (A1, A2, B1, B2) segun el acceso a datos reales del dominio objetivo (PolyU) y al uso de datos sinteticos antes de los reales. La conclusion principal es que el preentrenamiento sintetico mejora la verificacion dentro del dataset y, de forma mas acusada, la generalizacion cruzada entre datasets: en PolyU con 228 personas el EER baja de 6,26 % a 2,33 % y el TAR@FAR 0,1 % sube de 68,23 % a 93,07 %.

Es relevante ahora porque aborda de forma cuantitativa el cuello de botella clasico de la biometria de nudillos: la escasez de identidades en los datasets publicos (456 nudillos en PolyU, 878 en 11k Hands), frente a las 44.400 identidades sinteticas generadas por knuckle_GEN. El repositorio ocupa 2,4 GB e incluye pesos entrenados (`best_convnext.pt`) y material de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Small inicializado con DINOv3; salida de embedding de 512 dimensiones (modelo generativo auxiliar: PCE-Palm, GAN en dos etapas) |
| Parametros totales | No disponible numericamente; ConvNeXt-Small, aproximadamente 50 M parametros (dato no confirmado en la model card) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada de imagenes de 300 px durante el entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (vision por computador) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`best_convnext.pt`) |

## Arquitectura y entrenamiento

El reconocedor es una red ConvNeXt-Small inicializada con DINOv3 que mapea una imagen de nudillo de 300 px a un embedding de 512 dimensiones. Se entrena con CircleLoss y cross-batch memory, con un batch de 640 (40 nudillos x 16 imagenes) y AdamW con scheduler de cosine learning rate. Los experimentos A2 y B2 entrenan primero con imagenes sinteticas y despues con imagenes reales; A1 y B1 solo con reales; A1-long y B1-long se entrenan con reales durante el mismo numero de pasos que A2 y B2 para aislar el efecto de la cantidad de datos sinteticos frente al tiempo de entrenamiento.

El generador knuckle_GEN es una adaptacion a nudillos de PCE-Palm, un generador de palmas en dos etapas. La primera red es un GAN de mapas de pliegues (CUT con el Line Feature Enhancement Block, LFEB) entrenado con traduccion no emparejada entre dibujos de pliegues y mapas de pliegues reales; la segunda es una GAN de apariencia (PCE U-Net) entrenada con pares de imagen real y su mapa de pliegues, que renderiza la imagen final condicionada por un codigo de apariencia. Ambas redes parten de los pesos de palma publicados de PCE-Palm y se ajustan solo con imagenes de 11k Hands. Cada nudillo sintetico se renderiza en 32 apariencias (tono de piel, iluminacion, nitidez, bordes del dedo): 44.400 nudillos x 32 = 1.420.800 imagenes. Las metricas de fidelidad del dibujo sintetico son 13 trazos por nudillo (real: 13), 2 cruces (real: 4) y 5,6 % de tinta (real: 6,5 %).

Datos empleados: 11k Hands limpio (6.662 imagenes, 878 nudillos), Inhouse limpio (967 imagenes, 75 nudillos), PolyU 3D Finger Knuckle (40.128 imagenes, 456 nudillos) y el conjunto sintetico (1.420.800 imagenes, 44.400 nudillos). La identidad sintetica se construye tomando la disposicion de pliegues de un nudillo real y sustituyendo sus pliegues individuales por pliegues de otros nudillos, casi siempre de personas distintas.

## Capacidades

- Extraccion de embeddings biometricos de 512 dimensiones para verificacion 1:1 de identidad a partir de imagenes de nudillos de dedo.
- Discriminacion dentro del mismo dataset y entre sesiones distintas (cross-session), incluyendo cambio de camara (iPhone 16 Pro frente a OnePlus 15).
- Generalizacion cruzada a datasets no vistos (PolyU como test con zero-shot de dominio).
- Aprendizaje beneficiado por preentrenamiento con datos sinteticos de alta diversidad de identidades.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es un modelo puramente de vision.
- El componente generativo (knuckle_GEN) permite sintetizar nuevas identidades de nudillo a partir de mapas de pliegues y codigos de apariencia.

## Casos de uso

- Verificacion 1:1 en control de acceso: el embedding de 512 dimensiones permite comparar la imagen capturada en el lector con la plantilla almacenada; con EER del 0,55 % en pares de videos distintos del dataset inhouse, es adecuado para autenticacion con umbrales estrictos.
- Generalizacion a un dominio nuevo sin reentrenar: el experimento B2 muestra que un modelo entrenado solo con datos sinteticos y reales ajenos alcanza 2,33 % de EER en PolyU, util para desplegar en un sensor nuevo antes de disponer de datos etiquetados.
- Reduccion de coste de adquisicion de datos: con 75 nudillos reales en inhouse, el preentrenamiento sintetico reduce el EER de 1,31 % a 0,67 %, lo que sirve cuando no es posible reunir miles de identidades por cuestiones de privacidad o coste.
- Auditoria de rendimiento en biometria: los scripts y figuras de evaluacion permiten reproducir curvas DET (det_inhouse.png) y comparar variantes A1/A2/B1/B2 con metricas EER, TAR@FAR 1 % y TAR@FAR 0,1 %.
- Investigacion en privacidad de datos: el generador crea identidades que no existen, evitando usar imagenes reales de personas en conjuntos de entrenamiento y facilitando el cumplimiento de normativa de proteccion de datos.
- Benchmark academicos de biometria de nudillos: el repositorio publica los pesos `best_convnext.pt` y las particiones evaluadas (50 personas y 228 personas de PolyU, 1.959 pares genuinos y 444.075 impostores en cross-video), lo que permite comparar futuros metodos con una linea base documentada.

## Benchmarks y rendimiento

Resultados de verificacion 1:1 (EER mas bajo es mejor; TAR@FAR en porcentaje):

| Exp. | PolyU en entrenamiento | Datos sinteticos | Conjunto de test | EER | TAR@FAR 1 % | TAR@FAR 0,1 % |
|---|---|---|---|---|---|---|
| A1 | Si | No | inhouse | 1,31 % | 98,23 % | 94,62 % |
| A1 | Si | No | inhouse cross-video | 1,84 % | 96,99 % | 85,09 % |
| A1 | Si | No | polyu | 0,31 % | 99,78 % | 99,55 % |
| A2 | Si | Si | inhouse | 0,67 % (-0,64) | 99,54 % (+1,31) | 97,68 % (+3,06) |
| A2 | Si | Si | inhouse cross-video | 0,55 % (-1,29) | 99,69 % (+2,70) | 95,41 % (+10,32) |
| A2 | Si | Si | polyu | 0,28 % (-0,03) | 99,84 % (+0,06) | 99,60 % (+0,05) |
| B1 | No | No | polyu | 6,26 % | 84,06 % | 68,23 % |
| B2 | No | Si | polyu | 2,33 % (-3,93) | 96,79 % (+12,73) | 93,07 % (+24,84) |

Efecto de un entrenamiento mas largo (EER):

| Conjunto de test | Solo real (A1, B1) | Solo real, mas largo (A1-long, B1-long) | Sintetico y luego real (A2, B2) |
|---|---|---|---|
| inhouse | 1,31 % | 1,07 % | 0,67 % |
| inhouse cross-video | 1,84 % | 1,53 % | 0,55 % |
| polyu, 50 personas | 0,31 % | 0,46 % | 0,28 % |
| polyu, 228 personas | 6,26 % | 7,39 % | 2,33 % |

Notas: B1 y B2 tenian inhouse como entrenamiento, por lo que no se evaluan en ese conjunto y figuran como "en entrenamiento"; las cifras de los `best_convnext.pt` subidos difieren de estas porque se evaluaron sobre 945 imagenes inhouse.

## Requisitos de hardware

- VRAM estimada para inferencia: ConvNeXt-Small a 300 px requiere aproximadamente 1-2 GB en FP32 (estimacion propia, no confirmada en la model card); en FP16 o con cuantizacion baja, por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB, incluidas RTX 3060, RTX 4070, RTX 4090; para el entrenamiento con batch 640 a 300 px se necesita una GPU de datacenter (A100, H100) o consumer de gama alta con suficiente memoria.
- Cabe en GPU consumer: si, practicamente en todas las RTX y muchas integradas, dado el tamano reducido de ConvNeXt-Small.
- Opciones de despliegue: PyTorch (pesos `.pt`); no se documentan exportaciones ONNX, TensorRT, vLLM, llama.cpp ni Ollama (estas ultimas no aplican a un modelo de vision).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos de reconocimiento de nudillos en la informacion disponible. La comparativa interna es la siguiente:

| Aspecto | A1 / B1 (solo real) | A2 / B2 (sintetico y real) |
|---|---|---|
| Identidades vistas en entrenamiento | 878 (11k Hands) + 456 (PolyU) como maximo | 44.400 sinteticas adicionales |
| EER en PolyU 228 personas (B) | 6,26 % | 2,33 % |
| EER en inhouse (A) | 1,31 % | 0,67 % |
| TAR@FAR 0,1 % en inhouse cross-video | 85,09 % | 95,41 % |
| Licencia | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia: la model card no especifica ninguna licencia, por lo que no puede asumirse uso comercial sin autorizacion explicita del autor.
- Estado incompleto: los experimentos B1 y B2 no tenian resultados cerrados en inhouse (marcados como "en entrenamiento" en la documentacion analizada), por lo que la evaluacion cruzada no esta completa.
- Riesgo de identificacion: se trata de un sistema biometrico; en despliegues reales debe aplicarse tratamiento de datos biometricos segun la normativa de proteccion de datos aplicable.
- Sesgos de dominio: los datos reales provienen de 11k Hands, Inhouse y PolyU; el rendimiento en sensores, resoluciones o condiciones de iluminacion distintas no esta caracterizado.
- Dependencia de la calidad del generador: la fidelidad de los dibujos sinteticos difiere de los reales (13 trazos frente a 13, 2 cruces frente a 4, 5,6 % de tinta frente a 6,5 %), lo que puede introducir artefactos aprendidos por el reconocedor.
- Sin cuantizaciones: no hay versiones GGUF u ONNX publicadas, lo que obliga a usar PyTorch en Python para inferencia.
- Ambiguedad de metricas: las cifras de la tabla principal corresponden al modelo al final del entrenamiento, mientras que los `best_convnext.pt` subidos se evaluaron sobre un subconjunto de 945 imagenes inhouse; comparar ambos resultados sin atender a esta diferencia lleva a conclusiones erroneas.
- No apto para tareas generales de IA: no tiene capacidades de lenguaje, razonamiento ni generacion de texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/US10F/Knuckle_Research
- Paginas de experimentos citadas en la model card (rutas relativas dentro del repo): A1/README.md, A2/README.md, B1/README.md, B2/README.md, A1_FULLUPDATE/README.md, B1_FULLUPDATE/README.md
- Material de evaluacion: carpeta `evaluation/` del repositorio (figuras yousef_sessions.png, polyu_sessions.png, polyu_samples.png, gan_training_data.png, synthetic_samples.png, det_inhouse.png)
- Referencias citadas: PCE-Palm [1] y CUT [2] (sin URL explicita en la model card)
