# PleIAs/Pleias-OCR-Extended

## Resumen

Pleias-OCR-Extended es un modelo de reconocimiento optico de caracteres (OCR) y transcripcion documental desarrollado por PleIAs, publicado como extension del modelo base Pleias-OCR. Con 59,9 millones de parametros totales, mantiene el mismo motor central de 28,3 millones de parametros y anade 31,6 millones en modulos especialistas de carga diferida (lazy-loaded) orientados a materiales fuera del OCR impreso estandar y de la escritura manuscrita latina.

La extension cubre tres areas que el modelo base no abordaba: escritura manuscrita no latina (CJK con 8,83 M de parametros y 14.352 simbolos en vocabulario, escrituras del mundo como devanagari, bengali, tamil, thai, georgiano o amharico con 5,97 M, y escrituras de derecha a izquierda como arabe, persa, urdu y hebreo con 5,61 M); reconocimiento optico de partituras musicales (OMR) con 6,12 M de parametros; y escrituras antiguas, historicas y linguisticas con 5,07 M de parametros que cubren 22 sistemas de escritura, incluidos jeroglificos egipcios (lista completa de 1.071 signos de Gardiner), cuneiforme, lineal A y B, sirio, griego politonico, brahmi, runico, IPA y voynich.

El modelo se distribuye en formato ONNX (1,8 GB de repositorio) bajo licencia MIT, con soporte para CPU y GPU, y se integra mediante un enrutador de pagina (`manifest.json`) que activa cada especialista bajo demanda sin penalizacion de memoria ni latencia en paginas impresas estandar. Es relevante porque demuestra que un modelo de menos de 60 M de parametros puede cubrir un espectro documental muy amplio en un unico paquete desplegable en entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor OCR por lineas con enrutador de pagina y especialistas lazy-loaded; detector de regiones, CTC para impreso, EvidenceNet para notacion musical |
| Parametros totales | 59,94 M (28,34 M nucleo + 31,6 M especialistas) |
| Parametros activos | 19,5 M / 8,3 M activos en paginas impresas estandar (arquitectura de carga diferida) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 ONNX (verificado con `max_diff <= 2.77e-5` frente a PyTorch); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (la model card no enumera idiomas; cubre escrituras CJK, RTL, devanagari, bengali, tamil, thai, georgiano, amharico y 22 escrituras antiguas) |
| Licencia | MIT |
| Formato de pesos | ONNX (onnxruntime); repositorio de 1,8 GB |
| Tamano del especialista OMR | 6,12 M parametros (24,6 MB en FP32 ONNX) |
| Vocabulario CJK | 14.352 simbolos |
| Vocabulario de escrituras antiguas | 3.960 simbolos en 22 sistemas de escritura |
| Pipeline | image-to-text |
| Dataset de entrenamiento | PleIAs/synth-ocr (parcial) |

## Arquitectura y entrenamiento

Pleias-OCR-Extended no es un transformer generativo al uso, sino un sistema OCR modular por etapas. El nucleo compartido de 28,3 M de parametros ejecuta el pipeline completo sobre documentos impresos: orientacion (`orient2`), deteccion (`det`), enrutado (`route_v2`), cuatro modelos CTC para texto impreso, reconocimiento matematico (`math1d_v2`), relaciones de layout (`rel2`) y reconocedores manuscritos latinos cargados de forma diferida (`rec_hw_latin` y `linenet_v4`).

Sobre ese nucleo se anaden especialistas que se activan segun la region o el tipo de linea detectados. Los reconocedores manuscritos CJK, de escrituras del mundo y de escrituras RTL se despachan por linea desde el enrutador. El modulo de OMR (`omr_music`, 6,12 M de parametros) combina un detector de pentagramas (`det_v14d_music`) con un lector de notacion basado en EvidenceNet, disparado directamente por las regiones de pentagrama detectadas en lugar de por rutas de linea. El reconocedor de escrituras antiguas (`rec_ancient`, 3.960 simbolos) se activa por el enrutador o de forma explicita con `mode="ancient"`.

El entrenamiento se realizo parcialmente sobre el dataset sintetico PleIAs/synth-ocr. Para el modulo de OMR, la model card indica entrenamiento puramente sintetico y preentrenamiento autosupervisado MAE, sin destilacion. No se especifican el numero total de tokens, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles. La integracion de los modulos adicionales se describe como experimental y puede presentar compromisos de enrutado frente a la version base.

## Capacidades

- OCR de texto impreso: pipeline completo con orientacion, deteccion, layout, reconocimiento CTC y relaciones de estructura.
- Reconocimiento matematico: modulo `math1d_v2` para expresiones matematicas en linea.
- Escritura manuscrita latina y multilingue: reconocedor `rec_hw_latin` con `linenet_v4`.
- Escritura manuscrita CJK: chino y coreano Hangul, con vocabulario de 14.352 simbolos.
- Escritura manuscrita de escrituras del mundo: devanagari, bengali, tamil, thai, georgiano, amharico y otras escrituras indicas.
- Escritura manuscrita de derecha a izquierda: arabe, persa, urdu y hebreo.
- Reconocimiento optico de partituras musicales (OMR): deteccion de pentagramas y lectura de notacion con salida en ABC 2.1.
- Escrituras antiguas e historicas: 22 sistemas, incluidos jeroglificos egipcios (1.071 signos de Gardiner), cuneiforme, lineal A y B, sirio, griego politonico, brahmi, kharoshthi, fenicio, runico, ogham, italico antiguo, copto, gotico, ugaritico, arameo imperial, persa antiguo, arabe del sur antiguo, hebreo antiguo, turco antiguo, IPA y voynich.
- Carga bajo demanda: los especialistas se activan mediante `manifest.json` sin coste en paginas impresas estandar.
- Salida en Markdown estructurado (`res["markdown"]`).
- No se documentan capacidades de tool calling, agentes, vision general, audio ni modo de razonamiento extendido.

## Casos de uso

- Digitalizacion de archivos historicos y bibliotecas: el modelo puede transcribir documentos con escrituras antiguas (jeroglificos, cuneiforme, lineal B, sirio) usando el reconocedor `rec_ancient` con `mode="ancient"`, lo que permite procesar fondos documentales que quedaban fuera del alcance de los OCR convencionales.
- Procesamiento de manuscritos multilingues en archivos nacionales: el enrutador despacha automaticamente lineas manuscritas en arabe, persa, urdu, hebreo, devanagari, bengali, tamil, thai o georgiano a los especialistas correspondientes, sin necesidad de configurar el idioma de antemano.
- Digitalizacion de manuscritos CJK: el especialista CJK (8,83 M de parametros, 14.352 simbolos) reconoce escritura manual china y coreana con una tasa de error de caracteres del 2,69 % en CASIA-HWDB2 y del 5,29 % en PE92, adecuado para fondos de archivo en esos idiomas.
- Conversion de partituras a formato legible por maquina: el modulo `omr_music` convierte paginas de partituras en ABC 2.1 valido (100 % de salida valida en la evaluacion de 110 extractos degradados) en 59 ms por extracto y 254 ms por pagina densa en 4 hilos de CPU, lo que permite lotes masivos de digitalizacion musical en servidores sin GPU.
- Pipeline de digitalizacion documental en produccion sin GPU: al ejecutarse en ONNX FP32 sobre CPU con 4 hilos y cargar los especialistas solo cuando se necesitan, el modelo es desplegable en servidores convencionales y entornos embebidos donde no hay acelerador disponible.
- Extraccion de contenido de documentos cientificos y tecnicos: el pipeline completo (deteccion, layout, relaciones, matematicas en linea) produce Markdown estructurado con `predict_file("page.png")`, util para alimentar bases de conocimiento o sistemas RAG con documentos escaneados.
- Investigacion filologica y linguistica: el reconocedor de 3.960 simbolos que cubre IPA, voynich y 20 escrituras historicas permite a investigadores transcribir corpus de estudio de forma automatizada y reproducible.
- Preservacion de patrimonio musical: la evaluacion en cinco benchmarks publicos de OMR (IMSLP, MuseScore, escaneos polacos) con distancias de edicion normalizadas entre 4,7 y 34,0 respalda su uso en proyectos de digitalizacion de fondo musical historico.

## Benchmarks y rendimiento

Resultados de OMR (Normalized Edit Distance %, menor es mejor; 0 de 744 paginas fallidas):

| Sistema | Parametros (det + ev) | Latencia CPU 4 hilos (extracto / pagina) | Quartets IMSLP (252) | Quartets MuseScore (252) | Lieder IMSLP (55) | Lieder MuseScore (64) | Polish Scans (112) |
|---|---:|---:|---:|---:|---:|---:|---:|
| copista-2m | 4,0 M | no disponible | 11,1 | 9,5 | 16,8 | 15,9 | 34,6 |
| copista-28m | 30,8 M | no disponible | 8,9 | 6,7 | 16,9 | 14,7 | 31,7 |
| omr_music (FP32 ONNX) | 6,12 M (24,6 MB) | 59 ms / 254 ms | 8,9 | 4,7 | 11,3 | 11,0 | 34,0 |

Resultados adicionales del modulo OMR en 110 extractos recortados degradados (`bank_eval_v0`): tasa media de compases erroneos del 3,46 % (0,0 % en cuartetos, 2,27 % en solo, 2,70 % en SATB, 3,17 % en piano), 0,0 % de fallos por cero notas y 100,0 % de salida ABC 2.1 valida mediante `musicxml2abc.py` (Apache-2.0).

Resultados del especialista CJK: 2,69 % CER en CASIA-HWDB2 y 5,29 % CER en PE92.

Resultados en documentos impresos estandar (coinciden con Pleias-OCR):

| Benchmark | Resultado |
|---|---:|
| olmOCR-Bench | 74,2 |
| OmniDocBench v1.6 CDM | 70,9 |
| OmniParseBench | 73,5 |
| BHL IMPACT CER | 0,0296 (#2 global) |

No se han publicado resultados de benchmarks para los especialistas de escrituras del mundo, RTL ni escrituras antiguas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 1,8 GB en disco en formato ONNX FP32; el especialista OMR pesa 24,6 MB. Al cargar los especialistas bajo demanda, la memoria en ejecucion es significativamente menor que el total del repositorio.
- GPU: soporta ejecucion en CPU y GPU segun los tags del modelo; no se especifican modelos de GPU concretos recomendados.
- Cabe en GPU de consumo: si, dado el tamano (menos de 60 M de parametros y 1,8 GB de repositorio), es desplegable en cualquier GPU de consumo e incluso en CPU.
- Opciones de despliegue: onnxruntime (libreria oficial del modelo), con runners ONNX standalone para CPU incluidos en el repositorio (`infer_music_onnx.py`) y notebooks de Google Colab (`notebooks/pleias_ocr_music.ipynb`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 59 ms por extracto y 254 ms por pagina densa en 4 hilos de CPU para el modulo OMR en FP32 ONNX. No se documentan latencias para el resto del pipeline.
- Dependencias: `onnxruntime`, `numpy`, `opencv-python-headless`, `pillow`, `scipy`, `huggingface-hub`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OMR | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Pleias-OCR-Extended (omr_music) | 59,94 M total (6,12 M OMR) | no disponible | 8,9 / 4,7 / 11,3 / 11,0 / 34,0 (NED %) | MIT | Hugging Face, ONNX |
| copista-2m | 4,0 M | no disponible | 11,1 / 9,5 / 16,8 / 15,9 / 34,6 | no disponible | no disponible |
| copista-28m | 30,8 M | no disponible | 8,9 / 6,7 / 16,9 / 14,7 / 31,7 | no disponible | no disponible |
| Pleias-OCR (base) | 28,34 M | no disponible | no cubre OMR | MIT | Hugging Face |

El modulo OMR de Pleias-OCR-Extended es 5 veces menor que copista-28m (6,12 M frente a 30,8 M) y mejora o iguala a este en 4 de los 5 benchmarks publicos, con una mejora de 5,6 puntos en Lieder IMSLP (11,3 frente a 16,9), 3,7 puntos en Lieder MuseScore (11,0 frente a 14,7) y 2,0 puntos en Quartets MuseScore (4,7 frente a 6,7). Solo queda por detras en Polish Scans (34,0 frente a 31,7). Frente a copista-2m, mejora en los cinco benchmarks excepto en Polish Scans (34,0 frente a 34,6, donde mejora ligeramente). No se dispone de comparativas con otros modelos OCR de proposito general en la informacion proporcionada.

## Limitaciones y advertencias

- La integracion de los especialistas adicionales se describe como experimental y puede presentar compromisos de enrutado frente a la version base Pleias-OCR.
- En documentos impresos estandar, los resultados coinciden con Pleias-OCR, pero no se garantiza que la extension no introduzca regresiones menores en casos limite por el enrutado.
- No se enumeran los idiomas soportados de forma explicita; la cobertura se describe por sistemas de escritura, no por idiomas.
- El reconocedor de escrituras antiguas cubre 3.960 simbolos en 22 sistemas; no se han publicado tasas de error para estos especialistas, por lo que su precision en produccion no esta cuantificada.
- El modulo OMR obtiene su peor resultado en escaneos polacos (34,0 NED), lo que sugiere menor robustez ante ciertos tipos de escaneo degradado.
- El entrenamiento del modulo OMR es puramente sintetico con preentrenamiento MAE, sin destilacion; la generalizacion a dominios muy alejados del sintetico no esta documentada.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero conviene verificar las licencias de los datasets de entrenamiento (PleIAs/synth-ocr) si se requiere trazabilidad completa.
- No se documentan tecnicas de mitigacion de sesgos ni evaluaciones de robustez adversarial.
- El modelo no es un LLM generativo: no soporta tool calling, agentes ni razonamiento multi-paso; su uso debe limitarse a tareas de transcripcion y extraccion de imagen a texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PleIAs/Pleias-OCR-Extended
- Modelo base Pleias-OCR: https://huggingface.co/PleIAs/Pleias-OCR
- Dataset de entrenamiento: https://huggingface.co/datasets/PleIAs/synth-ocr
- Repositorio del modelo (runners ONNX y notebooks incluidos): https://huggingface.co/PleIAs/Pleias-OCR-Extended/tree/main
- Notebook de OMR: `notebooks/pleias_ocr_music.ipynb` (incluido en el repositorio)
- Runner ONNX de OMR: `infer_music_onnx.py` (incluido en el repositorio)
