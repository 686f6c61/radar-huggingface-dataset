# yehort/yolo11n-1280-sar-person-e3-real-plus-10pct-synth

## Resumen

yolo11n-1280-sar-person-e3-real-plus-10pct-synth es un detector de objetos de una sola clase (persona) desarrollado por el usuario yehort, orientado a misiones de busqueda y rescate (SAR) con drones en entornos terrestres y maritimos. Se basa en la arquitectura YOLO11n de Ultralytics, la variante nano de la familia YOLO11, y se ha entrenado a una resolucion de entrada de 1280x1280 pixeles para mejorar la deteccion de personas de pequeno tamano en imagenes aereas.

El modelo forma parte de una serie de experimentos autonomos del autor (los modelos `yehort/*-sar-person-*`) y su rasgo distintivo es la composicion del dataset de entrenamiento: una mayoria abrumadora de datos reales (32.027 imagenes de VisDrone2019-DET y SeaDronesSee v2) complementada con solo un 10 por ciento de imagenes sinteticas (3.203 composiciones generadas con sd-turbo y recortes de personas segmentados con SAM2.1). Esta eleccion busca demostrar que un porcentaje pequeno y controlado de datos sinteticos puede complementar el entrenamiento sin dominarlo.

El modelo se distribuye en formato Ultralytics (`best.pt`) y ONNX (opset 17, estatico 1280x1280), lo que facilita su integracion en pipelines de inferencia. Su licencia es de solo investigacion, heredada de las condiciones de los datasets de entrenamiento (VisDrone es academico/no comercial), y el autor advierte explicitamente de que no esta validado para uso operativo en seguridad de vidas humanas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible (variante nano de YOLO11) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en FP32 via `.pt` y ONNX) |
| Idiomas soportados | no aplica (deteccion de objetos, sin capacidades linguisticas) |
| Licencia | research-only-inherited (solo investigacion, heredada de VisDrone y SeaDronesSee) |
| Formato de pesos | Ultralytics `.pt` y ONNX (opset 17, estatico 1280x1280, salida de cabeza cruda, requiere NMS) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11n, un detector de objetos de una etapa basado en una red neuronal convolucional con cabeza de deteccion anclada, optimizada para bajo coste computacional. Se entrena con resolucion de entrada de 1280x1280 pixeles, lo que permite detectar personas de pequeno tamano tipicas de imagenes aereas capturadas por drones. La configuracion de entrenamiento incluye 50 epocas, batch de 16, semilla 0, optimizador automatico y el resto de valores por defecto de Ultralytics.

El conjunto de entrenamiento combina 32.027 imagenes reales (6.471 de VisDrone2019-DET train y 25.556 de SeaDronesSee v2, re-dividido por video para evitar fuga de fotogramas) con 3.203 composiciones sinteticas, lo que supone una proporcion sintetica del 0,100 (10 por ciento) con tope fijado en 0,10. Las imagenes sinteticas se generan combinando fondos cenitales de naturaleza salvaje producidos con sd-turbo y recortes de personas reales segmentadas con SAM2.1, tomadas exclusivamente de VisDrone-train, con escalas de 10 a 70 pixeles, rotacion aleatoria, sombra, ajuste de brillo, desenfoque, ruido y compresion JPEG. Las etiquetas son exactas porque derivan de las mascaras de segmentacion. El autor incluye los scripts de reproduccion (`build_mix.py`, `train.py`, `compose_synth.py`, `convert_visdrone.py`, `convert_sds.py`, `evaluate.py`) bajo el directorio `code/`.

## Capacidades

- Deteccion de personas (clase unica) en imagenes aereas capturadas por drones, tanto en escenarios terrestres como maritimos.
- Deteccion de objetos de pequeno tamano gracias a la resolucion de entrada de 1280x1280.
- Deteccion de nadadores (clase swimmer mapeada a person) en imagenes de SeaDronesSee v2, con fotogramas 4K divididos en mosaico 2x2.
- Deteccion de peatones y personas (clases pedestrian y people mapeadas a person) en imagenes de VisDrone.
- Inferencia en formato ONNX con salida de cabeza cruda, lo que permite integrar el modelo en runtimes externos aplicando NMS posterior.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo puramente de vision.
- No dispone de modo thinking, vision multimodal, audio ni generacion de texto.

## Casos de uso

- Busqueda y rescate en montana: el modelo puede procesar imagenes aereas de vuelos de dron en entornos de naturaleza salvaje y localizar personas perdidas, como demuestra su evaluacion en el conjunto WiSARD (visible-light, Mt. Erie). Es adecuado por su entrenamiento con datos reales de VisDrone y su resolucion de 1280.
- Busqueda de personas en el mar: permite detectar nadadores en fotogramas 4K de SeaDronesSee divididos en mosaico 2x2, con un mAP50 de 0,797 en el conjunto de prueba, lo que lo hace util para operaciones de rescate maritimo.
- Vigilancia aerea de multitudes: puede identificar peatones en imagenes de VisDrone2019-DET test-dev (1.610 imagenes) para monitorizar aglomeraciones o flujos de personas en eventos.
- Analisis post-mision de vuelos de dron: al distribuirse en ONNX estatico 1280x1280, puede integrarse en pipelines de procesamiento por lotes para revisar grabaciones y generar informes de detecciones.
- Prototipado de sistemas SAR autonomos: sirve como componente de deteccion en plataformas de investigacion que combinan dron, telemetria y alerta a equipos de rescate, con la advertencia de mantener siempre un humano en el bucle.
- Evaluacion comparativa de estrategias de datos sinteticos: al formar parte de una serie de experimentos con distintas proporciones de datos sinteticos, permite a investigadores estudiar el impacto de la proporcion sintetica en el rendimiento de deteccion.
- Integracion en sistemas de alerta temprana con NMS externo: la salida cruda del ONNX permite aplicar NMS con umbrales ajustables (el autor evalua con conf=0,001 e IoU=0,6) para adaptar la sensibilidad a cada escenario operativo.

## Benchmarks y rendimiento

Resultados en conjuntos de prueba retenidos, solo datos reales, imgsz=1280, conf=0,001, IoU=0,6:

| Conjunto de prueba | mAP50 | mAP50-95 | Precision | Recall | F1 | ms/imagen (A100, incl. pre/post) |
|---|---|---|---|---|---|---|
| visdrone_test | 0,437 | 0,176 | 0,633 | 0,409 | 0,497 | 3,1 |
| sds_test | 0,797 | 0,363 | 0,825 | 0,815 | 0,820 | 2,64 |
| wisard_test | 0,307 | 0,071 | 0,450 | 0,364 | 0,402 | 2,67 |

Notas del autor: `wisard_test` corresponde a una muestra de WiSARD (Broyles, Hayner, Leung, IROS 2022), vuelo de luz visible 210417_MtErie_Enterprise_VIS_0003, con 264 imagenes y 1.022 personas, nunca usado en entrenamiento. `visdrone_test` es VisDrone2019-DET test-dev (1.610 imagenes) con clases pedestrian y people mapeadas a person. `sds_test` es SeaDronesSee v2 con 6 videos completos retenidos y el 15 por ciento de imagenes fijas, con swimmer mapeado a person y fotogramas 4K divididos en mosaico 2x2; el autor advierte que la division publica de Hugging Face comparte videos entre train y val, por lo que re-dividio por video y los numeros no son comparables con la tabla oficial de SDS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de la variante nano de YOLO11 a 1280x1280, la huella es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: el autor reporta latencias medidas en una A100 (2,64-3,1 ms/imagen incluyendo pre y post-proceso). Para GPUs de consumo como RTX 4090, RTX 3090 o RTX 4070 se espera un rendimiento adecuado en tiempo real, aunque no se publican cifras concretas.
- Cabe en GPU de consumo: si, por el tamano reducido de la variante nano y la resolucion de 1280; no se especifican modelos exactos ni cifras de VRAM.
- Opciones de despliegue: Ultralytics (`.pt`), ONNX Runtime (opset 17, estatico 1280x1280, requiere NMS externo). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 3,1 ms/imagen en visdrone_test, 2,64 ms/imagen en sds_test y 2,67 ms/imagen en wisard_test, medidos en A100 incluyendo pre y post-proceso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo11n-1280-sar-person-e3-real-plus-10pct-synth | no disponible (YOLO11n) | 1280x1280 | mAP50 0,437 (VisDrone), 0,797 (SDS), 0,307 (WiSARD) | research-only-inherited | Hugging Face |
| YOLO11n base (Ultralytics) | no disponible (nano) | configurable | no disponible en la informacion | AGPL-3.0 / comercial Ultralytics | Ultralytics |
| Otros modelos `yehort/*-sar-person-*` | no disponible | 1280x1280 | no disponible en la informacion | research-only-inherited | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Licencia de solo investigacion: los pesos heredan las condiciones de VisDrone (academico/no comercial) y SeaDronesSee (credito a Varga, Kiefer, Messmer, Zell, Univ. Tubingen), por lo que el uso comercial no esta permitido.
- No validado para uso operativo en seguridad de vidas humanas: el autor advierte de que una deteccion perdida puede costar una vida y exige mantener siempre un humano en el bucle.
- Rendimiento bajo en entornos de naturaleza salvaje: mAP50 de 0,307 y mAP50-95 de 0,071 en WiSARD, lo que indica dificultades en escenarios de vegetacion y luz visible no vistos en entrenamiento.
- Clase unica: solo detecta personas; no distingue entre peatones, nadadores u otras categorias, y no detecta otros objetos de interes en rescate (vehiculos, embarcaciones, senales).
- Sesgos de los datasets: VisDrone y SeaDronesSee estan capturados en localizaciones y condiciones concretas (zonas urbanas de China, escenarios maritimos acotados), lo que puede limitar la generalizacion a otras geografias, condiciones meteorologicas o tipos de camara.
- Riesgo de falsos positivos y negativos: la evaluacion con conf=0,001 e IoU=0,6 es muy permisiva; en produccion habria que recalibrar umbrales y validar con datos propios.
- Dependencia de NMS externo: el ONNX entrega la cabeza cruda, por lo que es responsabilidad del integrador aplicar NMS correctamente.
- Datasets privados: las imagenes de entrenamiento no se publican, lo que dificulta la auditoria y la reproduccion exacta de los resultados.
- Numeros no comparables con el leaderboard oficial de SeaDronesSee: el autor re-dividio por video para evitar fuga de fotogramas, de modo que sus metricas no son directamente equiparables a las publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yehort/yolo11n-1280-sar-person-e3-real-plus-10pct-synth
- Ultralytics (framework YOLO11): https://github.com/ultralytics/ultralytics
- VisDrone2019-DET: https://github.com/VisDrone/VisDrone-Dataset
- SeaDronesSee v2: https://github.com/Ben93kie/SeaDronesSee
- WiSARD (Broyles, Hayner, Leung, IROS 2022): https://github.com/cbroyles/WiSARD
- SAM2.1 (Segment Anything Model 2): https://github.com/facebookresearch/sam2
- sd-turbo (Stable Diffusion Turbo): https://huggingface.co/stabilityai/sd-turbo
