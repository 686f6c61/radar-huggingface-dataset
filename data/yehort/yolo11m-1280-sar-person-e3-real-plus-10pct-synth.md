# yehort/yolo11m-1280-sar-person-e3-real-plus-10pct-synth

## Resumen

yolo11m-1280-sar-person-e3-real-plus-10pct-synth es un detector de objetos de una sola clase (persona) desarrollado por el usuario yehort, orientado a tareas de busqueda y rescate (SAR) con drones en entornos terrestres y maritimos. Se basa en la arquitectura YOLO11m de Ultralytics, entrenado a resolucion de 1280x1280, y forma parte de una serie de experimentos autonomos del autor (los modelos `yehort/*-sar-person-*`). El modelo resuelve el problema de detectar personas desde perspectiva aerea en condiciones de vuelo real, donde los objetos son muy pequenos (10-70 px) y los datasets genericos de deteccion no rinden bien.

La propuesta tecnica combina entrenamiento mayoritariamente con datos reales (VisDrone2019-DET y SeaDronesSee v2, 32.027 imagenes reales) con una proporcion pequena y acotada de datos sinteticos (10%, 3.203 imagenes compuestas con fondos generados por sd-turbo y recortes reales de personas segmentadas con SAM2.1). Esta mezcla busca mejorar la robustez en escenarios de wilderness sin que el sintetico domine el aprendizaje.

Es relevante ahora porque demuestra una receta reproducible (codigo incluido) para adaptar detectores YOLO a dominios aereos de alto valor humanitario, con evaluacion honesta en conjuntos held-out reales, incluido un vuelo de WiSARD nunca visto en entrenamiento. Su licencia es estrictamente de investigacion, heredada de los datasets de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11m (Ultralytics), detector de una etapa, single-class |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada estatica 1280x1280) |
| Tipos de cuantizacion | no disponible (se distribuye FP32 en `.pt` y `.onnx`) |
| Idiomas soportados | no disponible (no es modelo de lenguaje) |
| Licencia | research-only-inherited (other); VisDrone academico/no comercial, SeaDronesSee atribuido a Varga, Kiefer, Messmer, Zell) |
| Formato de pesos | `best.pt` (Ultralytics), `best.onnx` (opset 17, estatico 1280x1280, salida raw head, requiere NMS) |

## Arquitectura y entrenamiento

El modelo es un YOLO11m de Ultralytics, un detector denso de una etapa con backbone CSP y cabecera de deteccion anclada. Se entrena a imgsz=1280, 50 epocas, batch 16, seed 0, optimizador automatico y resto de hiperparametros por defecto de Ultralytics (documentados en `args.yaml`). La resolucion alta es clave para detectar personas de pocos pixeles en tomas aereas.

Los datos de entrenamiento son 32.027 imagenes reales (VisDrone2019-DET train, 6.471, mas SeaDronesSee v2, 25.556, re-dividido por video para evitar fuga entre frames) mas 3.203 imagenes sinteticas (ratio 0.100 respecto a las reales). Las sinteticas se generan con fondos cenitales de wilderness producidos por sd-turbo y recortes reales de personas (mascaras SAM2.1) tomados solo de VisDrone-train, con escala 10-70 px, rotacion aleatoria, sombra, ajuste de brillo, desenfoque, ruido y compresion JPEG; las etiquetas son exactas a partir de las mascaras. No se menciona RLHF/DPO (no aplica). El pipeline es reproducible con `build_mix.py` y `train.py`.

## Capacidades

- Deteccion de personas (clase unica `person`) en imagenes aereas de dron, en entornos terrestres y maritimos.
- Funcionamiento a resolucion 1280x1280, adecuado para objetos pequenos (10-70 px).
- Deteccion en luz visible; no se documenta soporte infrarrojo ni termico.
- Salida en formato Ultralytics (`.pt`) y ONNX estatico (opset 17) con cabecera raw que requiere NMS externo.
- Integrable en pipelines de inferencia por lotes o en tiempo real (7,06 ms/imagen en A100 incluyendo pre/post).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Busqueda y rescate maritimo: deteccion de nadadores y personas en el agua desde dron; el modelo rinde mejor en `sds_test` (mAP50 0.803, recall 0.832), lo que lo hace util para barridos de superficie con revision humana.
- Busqueda en wilderness: localizacion de excursionistas o personas perdidas en zonas remotas; evaluado en el vuelo WiSARD de Mt. Erie (mAP50 0.529) nunca visto en entrenamiento, indicativo de generalizacion a terreno no familiar.
- Vigilancia aerea urbana y de multitudes: uso sobre escenas tipo VisDrone (mAP50 0.502) para conteo y localizacion de peatones desde UAV.
- Triaje asistido en emergencias: pre-filtrado de frames de video de dron para priorizar la revision humana, reduciendo la carga de operadores en misiones largas.
- Investigacion en deteccion aerea de objetos pequenos: base reproducible para experimentar con mezclas real/sintetico y re-dividido por video.
- Despliegue en el borde (edge) en estaciones de tierra: exportacion ONNX para integrar en pipelines con NMS propio en GPUs de consumo o aceleradores.
- Generacion de datasets y aumentacion: el codigo `compose_synth.py` sirve para producir sinteticos con etiquetas exactas para otros dominios aereos.

## Benchmarks y rendimiento

Resultados en held-out con datos reales, imgsz=1280, conf=0.001, IoU=0.6, latencia en A100 incluyendo pre/post:

| test set | mAP50 | mAP50-95 | P | R | F1 | ms/img (A100) |
|---|---|---|---|---|---|---|
| visdrone_test | 0.502 | 0.212 | 0.686 | 0.470 | 0.558 | 7.06 |
| sds_test | 0.803 | 0.375 | 0.837 | 0.832 | 0.834 | 6.44 |
| wisard_test | 0.529 | 0.131 | 0.670 | 0.490 | 0.566 | 6.3 |

Notas: `wisard_test` corresponde a un vuelo de luz visible (264 imagenes, 1.022 personas) nunca usado en entrenamiento; `visdrone_test` es test-dev (1.610 imagenes) con pedestrian+people mapeados a person; `sds_test` son 6 videos completos held-out mas 15% de imagenes fijas, con frames 4K teselados 2x2, y sus cifras no son comparables al leaderboard oficial de SDS por el re-dividido por video.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un YOLO11m a 1280x1280 en FP32 requiere tipicamente varios GB, pero el autor no publica la cifra.
- GPU recomendadas: A100 medida a 6,3-7,06 ms/imagen (incluyendo pre/post); cualquier GPU moderna con suficiente memoria para 1280x1280 deberia funcionar.
- Cabe en GPU de consumo: probablemente si (RTX 4090, 3090, 4080) por el tamano medio del modelo, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: Ultralytics (`best.pt`), ONNX Runtime con NMS externo (`best.onnx`, opset 17, estatico 1280x1280); no se documenta vLLM, llama.cpp ni Ollama (no aplica).
- Latencia y throughput: ~6,3-7,06 ms/imagen en A100 segun el conjunto de test; throughput no publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo11m-1280-sar-person-e3 (este) | no disponible | 1280x1280 | mAP50 0.502-0.803 segun test | research-only-inherited | Hugging Face (yehort) |
| Otros `yehort/*-sar-person-*` | no disponible | 1280x1280 | no disponible en esta ficha | research-only-inherited | Hugging Face (serie del autor) |
| YOLO11m base (Ultralytics) | no disponible | configurable | no comparable (no afinado a SAR) | AGPL/Enterprise segun Ultralytics | Ultralytics |

No se dispone de datos de benchmarks de los modelos de la serie ni de YOLO11m base en estos conjuntos, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Licencia estrictamente de investigacion: hereda las restricciones de VisDrone (academico/no comercial) y la atribucion de SeaDronesSee; no apta para uso comercial sin revisar terminos.
- No validada para uso operativo de seguridad vital: una deteccion perdida puede costar una vida; el autor exige mantener siempre un humano en el bucle.
- Rendimiento limitado en mAP50-95 (0.131-0.375), lo que indica localizacion imprecisa de cajas; el recall cae a 0.47-0.49 en VisDrone y WiSARD.
- Solo clase `person`; no detecta vehiculos, embarcaciones ni otros objetos.
- Entrenada en luz visible; sin validacion en infrarrojo, nocturno o condiciones meteorologicas adversas.
- Riesgo de falsos positivos y negativos en escenas con oclusion, personas muy pequenas o fondos complejos.
- El ONNX es estatico 1280x1280 y requiere NMS externo; no incluye post-procesado.
- Los conjuntos de datos de entrenamiento son privados, lo que dificulta la reproduccion exacta por terceros.
- El mirror publico de SeaDronesSee comparte videos entre train/val, por lo que las cifras no son comparables al leaderboard oficial.

## Enlaces

- Hugging Face: https://huggingface.co/yehort/yolo11m-1280-sar-person-e3-real-plus-10pct-synth
- Serie de modelos del autor: https://huggingface.co/yehort (modelos `yehort/*-sar-person-*`)
- Ultralytics YOLO11: https://docs.ultralytics.com/models/yolo11/
- VisDrone2019-DET: https://github.com/VisDrone/VisDrone-Dataset
- SeaDronesSee (Varga, Kiefer, Messmer, Zell, Univ. Tubingen): https://seadronessee.cs.uni-tuebingen.de/
- WiSARD (Broyles, Hayner, Leung, IROS 2022): https://doi.org/10.1109/IROS47612.2022.9981577
- SAM 2.1 (Meta): https://github.com/facebookresearch/sam2
- sd-turbo (Stability AI): https://huggingface.co/stabilityai/sd-turbo
