# yehort/yolo11s-1280-sar-person-e2-real-plus-10pct-synth

## Resumen

yolo11s-1280-sar-person-e2-real-plus-10pct-synth es un detector de objetos de una sola clase (persona) construido sobre la arquitectura YOLO11 en su variante small, desarrollado por el usuario yehort dentro de una serie de experimentos autonomos orientados a busqueda y rescate (SAR) con drones. El modelo esta especializado en la deteccion de personas en imagenes aereas y maritimas captadas desde UAV, tanto en escenarios terrestres como en operaciones de salvamento en el mar. Se distribuye principalmente como pesos Ultralytics (`best.pt`) y como modelo ONNX exportado a 1280x1280 estatico.

El modelo se entrena mayoritariamente con datos reales (VisDrone2019-DET y SeaDronesSee v2, 32.027 imagenes reales) y anade una proporcion pequena y acotada de datos sinteticos (3.203 composiciones, ratio 0,100) generadas combinando fondos aereos de tipo wilderness con recortes reales de personas extraidos de VisDrone-train y segmentados con SAM2.1. Esta mezcla busca mejorar la robustez en dominios aereos sin desvirtuar la distribucion real.

Es relevante ahora porque aborda un nicho muy concreto —deteccion de personas desde dron para SAR humanitario— con evaluacion honesta sobre conjuntos reales retenidos y con advertencias explicitas sobre su licencia y su uso operativo. No es un modelo de proposito general, sino un artefacto de investigacion reproducible con codigo de entrenamiento incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 small (Ultralytics), detector de una etapa, single-class |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (se distribuye `best.pt` y ONNX fp32) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | other — research-only-inherited (hereda terminos de VisDrone y SeaDronesSee) |
| Formato de pesos | PyTorch Ultralytics (`best.pt`), ONNX (opset 17, 1280x1280 estatico, salida raw head, requiere NMS) |

## Arquitectura y entrenamiento

Se trata de un detector YOLO11s de Ultralytics, una arquitectura convolucional de una etapa con cabeza de deteccion anclada a multiples escalas, optimizada para inferencia en tiempo real. La resolucion de entrada es 1280x1280, lo que permite detectar personas de pequeno tamano en imagenes aereas de alta resolucion. El modelo se inicializa desde los pesos preentrenados `yolo11s.pt` y se entrena durante 50 epocas con batch 16, semilla 0 y optimizador automatico, manteniendo el resto de hiperparametros por defecto de Ultralytics.

El conjunto de entrenamiento combina 32.027 imagenes reales (VisDrone2019-DET train con 6.471 imagenes y SeaDronesSee v2 con 25.556, re-dividido por video para evitar fuga de fotogramas) mas 3.203 imagenes sinteticas, lo que supone una proporcion sintetica del 10 %. Las sinteticas se generan con fondos cenitales de tipo wilderness producidos con sd-turbo y recortes reales de personas (mascaras SAM2.1) tomados solo de VisDrone-train, escalados entre 10 y 70 px, con rotacion aleatoria, sombra, ajuste de brillo, desenfoque, ruido y compresion JPEG; las etiquetas se derivan exactamente de las mascaras. No se menciona uso de RLHF ni DPO (no aplica a deteccion). El repositorio incluye los scripts `train.py`, `build_mix.py`, `compose_synth.py`, `convert_visdrone.py`, `convert_sds.py` y `evaluate.py` para reproducir el pipeline.

## Capacidades

- Deteccion de personas (clase unica) en imagenes aereas y maritimas captadas desde dron.
- Funcionamiento en escenarios terrestres (VisDrone) y de salvamento maritimo (SeaDronesSee, clase swimmer mapeada a person).
- Inferencia a resolucion 1280x1280, adecuada para objetos pequenos en planos cenitales.
- Exportacion ONNX con salida raw head, integrable en pipelines que apliquen NMS posterior.
- No soporta tool calling, function calling ni razonamiento multi-paso: es exclusivamente un detector visual.
- No dispone de capacidades multilingues ni de generacion de texto.
- No incorpora modo thinking, vision general, audio ni otras modalidades.

## Casos de uso

- Busqueda y rescate terrestre con UAV: el modelo detecta personas en imagenes aereas de alta resolucion (1280 px) y puede integrarse en la telemetria de un dron para priorizar zonas de revision por operadores humanos.
- Salvamento maritimo: entrenado con SeaDronesSee, detecta nadadores y personas en el agua en fotogramas 4K troceados en mosaicos 2x2, util para barridos de superficie en operaciones costeras.
- Triaje asistido de imagenes de dron: procesar lotes de capturas tras un vuelo y ordenar las imagenes por presencia y numero de personas detectadas para que el equipo de rescate revise primero las mas criticas.
- Investigacion en deteccion aerea: servir como linea base reproducible (codigo y configuracion incluidos) para estudiar el impacto de datos sinteticos en dominios aereos.
- Analisis de aglomeraciones en eventos: contar personas en imagenes cenitales de multitudes con la clase person unificada (pedestrian + people en VisDrone).
- Integracion en pipelines ONNX: desplegar `best.onnx` en entornos con runtime ONNX (por ejemplo, en el borde o en servidores) aplicando NMS externo para obtener cajas finales.
- Evaluacion comparativa de modelos SAR: usar los conjuntos retenidos (visdrone_test, sds_test, wisard_test) como referencia para comparar variantes de la serie `yehort/*-sar-person-*`.

## Benchmarks y rendimiento

Resultados sobre datos reales retenidos, imgsz=1280, conf=0,001, IoU=0,6, medidos en A100 (incluye pre y postproceso):

| Conjunto de test | mAP50 | mAP50-95 | Precision | Recall | F1 | ms/imagen (A100) |
|---|---|---|---|---|---|---|
| visdrone_test | 0,481 | 0,201 | 0,675 | 0,450 | 0,540 | 12,87 |
| sds_test | 0,794 | 0,363 | 0,827 | 0,817 | 0,822 | 9,96 |
| wisard_test | 0,560 | 0,157 | 0,648 | 0,573 | 0,609 | 10,3 |

Notas: `wisard_test` corresponde a una muestra de WiSARD (Broyles, Hayner, Leung, IROS 2022), vuelo visible 210417_MtErie_Enterprise_VIS_0003, 264 imagenes y 1.022 personas, entorno wilderness nunca visto en entrenamiento. `visdrone_test` es VisDrone2019-DET test-dev (1.610 imagenes) con pedestrian y people unificados en person. `sds_test` son 6 videos completos retenidos mas el 15 % de imagenes fijas de SeaDronesSee v2, con swimmer mapeado a person y fotogramas 4K troceados 2x2; al re-dividir por video para evitar fuga, los numeros no son comparables con el leaderboard oficial de SDS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un YOLO11s a 1280x1280 se espera un consumo moderado, pero el autor no publica cifras.
- GPU recomendadas: el autor reporta latencias en A100 (aproximadamente 10-13 ms/imagen incluyendo pre y postproceso). No se detallan otras GPU.
- Cabe en GPU de consumo: no confirmado por el autor; por el tamano del modelo (variante small) es plausible en GPU consumer modernas, pero no hay dato publicado.
- Opciones de despliegue: Ultralytics (`best.pt`) y ONNX Runtime con `best.onnx` (opset 17, 1280x1280 estatico, salida raw head que requiere NMS externo). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a vision).
- Latencia y throughput: aproximadamente 9,96-12,87 ms/imagen en A100 segun conjunto de test; no se publica throughput agregado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa se marca como no disponible. Como referencia cualitativa, se podria comparar con otros detectores aereos de personas basados en YOLO (por ejemplo, variantes de YOLOv8/YOLO11 entrenadas con VisDrone o SeaDronesSee), pero no se aportan numeros de esos modelos en la informacion disponible.

| Modelo | Parametros | Contexto/resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo11s-1280-sar-person-e2-real-plus-10pct-synth | no disponible | 1280x1280 | mAP50 0,481 / 0,794 / 0,560 en visdrone/sds/wisard | research-only-inherited | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva: los pesos heredan los terminos de los datos de entrenamiento; VisDrone es solo para investigacion academica no comercial y SeaDronesSee se atribuye a Varga, Kiefer, Messmer y Zell (Universidad de Tubingen). El uso comercial no esta permitido sin aclaracion adicional.
- No validado para uso operativo de seguridad vital: el propio autor advierte que una deteccion perdida puede costar una vida y que debe mantenerse siempre a un humano en el bucle.
- Riesgo de falsos negativos y de alucinacion de detecciones en dominios distintos a los de entrenamiento (aereo terrestre y maritimo); el mAP50-95 es bajo en visdrone_test (0,201) y wisard_test (0,157), lo que indica localizacion imprecisa.
- Sesgos de dominio: entrenado principalmente con VisDrone y SeaDronesSee, por lo que puede degradarse en condiciones de iluminacion, altitud, camuflaje o climatologia no representadas.
- Los numeros de sds_test no son comparables con el leaderboard oficial de SeaDronesSee debido a la re-division por video.
- El ONNX exportado entrega salida raw head y requiere aplicar NMS externo; un uso incorrecto del pipeline puede producir resultados erroneos.
- Los conjuntos de datos de entrenamiento son privados, lo que limita la reproducibilidad exacta aunque se incluyan los scripts.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/yehort/yolo11s-1280-sar-person-e2-real-plus-10pct-synth
- Serie de modelos relacionados: `yehort/*-sar-person-*` en Hugging Face (referenciada en la model card)
- Codigo de entrenamiento incluido en el repositorio: `train.py`, `build_mix.py`, `compose_synth.py`, `convert_visdrone.py`, `convert_sds.py`, `evaluate.py` (carpeta `code/`)
- Referencia WiSARD: Broyles, Hayner, Leung, "WiSARD: A Labeled Visual and Thermal Image Dataset for Wilderness Search and Rescue", IROS 2022
- Referencia SeaDronesSee: Varga, Kiefer, Messmer, Zell (Universidad de Tubingen)
- No se han encontrado otros enlaces relevantes en la busqueda web (el unico resultado devuelto no guarda relacion con el modelo).
