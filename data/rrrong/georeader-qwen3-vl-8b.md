# RRRong/GeoReader-Qwen3-VL-8B

## Resumen

GeoReader-Qwen3-VL-8B es un ajuste fino del modelo vision-lenguaje Qwen3-VL-8B-Instruct, desarrollado por RRRong (equipo academico, con autores del paper procedentes de varias instituciones) para mejorar el razonamiento espacial en modelos vision-lenguaje. El modelo parte de la arquitectura Qwen3-VL de 8 mil millones de parametros y anade dos modulos "Reader" congelados y un inyector que introducen geometria latente en el proceso de razonamiento visual. El problema que aborda es la conocida debilidad de los VLM genericos a la hora de razonar sobre relaciones espaciales, orientaciones y perspectivas en imagenes.

Segun la model card, el modelo alcanza un 70,05 % de precision media en seis benchmarks de razonamiento espacial, lo que supone una mejora de 5,63 puntos porcentuales respecto al ajuste fino supervisado convencional (Vanilla SFT) sobre el mismo backbone. Las ganancias mas destacadas se dan en CV-Bench (+7,29) y SPBench (+7,71).

El checkpoint se distribuye bajo licencia Apache 2.0 e incluye el VLM completo, los dos Readers congelados, el inyector y el procesador. Esta pensado para evaluacion e investigacion en razonamiento espacial multimodal, y el codigo de entrenamiento y evaluacion se publicara en un repositorio de GitHub que, en el momento de redactar esta ficha, esta en preparacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base Qwen3-VL-8B-Instruct) con dos modulos Reader congelados y un inyector de geometria latente |
| Parametros totales | 8 mil millones (backbone); el total del checkpoint con Readers no se especifica. Tamano del repo: 22,4 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `pytorch_model.bin`, sin variantes GGUF/AWQ/GPTQ publicadas) |
| Idiomas soportados | ingles (`en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`pytorch_model.bin`); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3-VL-8B-Instruct, un transformer vision-lenguaje de 8B parametros. GeoReader anade dos modulos denominados Readers, que permanecen congelados durante el entrenamiento, junto con un inyector que proyecta informacion geometrica latente hacia el espacio del modelo de lenguaje. El entrenamiento se realiza en dos etapas: una primera de ajuste fino supervisado (Vanilla SFT) y una segunda etapa especifica de GeoReader que utiliza los Readers publicados. La model card indica que para reproducir la etapa 2 hay que apuntar ambos argumentos de Reader al directorio del modelo y inicializar el backbone desde Qwen3-VL-8B-Instruct.

El dataset de entrenamiento es `RRRong/GeoReader-MultiSource`, una coleccion multisource orientada a razonamiento espacial. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion principal declarada es la incorporacion de geometria latente mediante Readers congelados, que actuan como extractores de informacion espacial sin necesidad de reentrenarlos.

## Capacidades

- Razonamiento espacial sobre imagenes: relaciones entre objetos, orientaciones, perspectivas y configuraciones 3D.
- Generacion de texto e image-text-to-text conversacional (pipeline `image-text-to-text`).
- Razonamiento visual multi-step sobre escenas y vistas (evaluado en ViewSpatial, VSI-Bench, SPAR-Bench).
- Comprension de imagenes con preguntas de opcion multiple y respuesta abierta (CV-Bench, MMSI-Bench).
- Capacidades heredadas del backbone Qwen3-VL-8B-Instruct (generacion de texto, codigo, matematicas, vision general), aunque no se detallan en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de razonamiento espacial en investigacion: usar los entrypoints de GeoReader (`evaluate.py`) para reproducir los resultados en los seis benchmarks oficiales y comparar con Vanilla SFT.
- Robotica y navegacion asistida: el modelo puede interpretar escenas y responder preguntas sobre posiciones relativas y orientaciones, util para planificacion de trayectorias en entornos simulados.
- Analisis de imagenes de satelite y mapas: aunque el nombre "GeoReader" sugiere geolocalizacion, el modelo esta orientado a razonamiento espacial general; puede emplearse para preguntas sobre disposicion de elementos en imagenes aereas.
- Asistencia a personas con discapacidad visual: descripcion de escenas con enfasis en relaciones espaciales ("el objeto esta a la izquierda, detras de..."), aprovechando la mejora en ViewSpatial y SPAR-Bench.
- Verificacion de diseños y planos: responder preguntas sobre la configuracion espacial de diagramas, planos o renders 3D en flujos de revision de diseño.
- Educacion STEM: generar explicaciones sobre geometria y perspectiva a partir de figuras, con capacidad de razonar sobre vistas y proyecciones.
- Benchmarking interno de VLM: servir como referencia de ajuste fino especializado para medir la brecha de razonamiento espacial de modelos genericos.

## Benchmarks y rendimiento

Resultados de la model card (precision en porcentaje; la media da el mismo peso a las seis metricas):

| Benchmark | Vanilla SFT | GeoReader | Ganancia (puntos) |
|---|---|---|---|
| VSI-Bench | 60,81 | 66,20 | +5,39 |
| SPBench | 69,01 | 76,72 | +7,71 |
| CV-Bench | 79,24 | 86,53 | +7,29 |
| SPAR-Bench | 60,48 | 65,71 | +5,23 |
| ViewSpatial | 76,09 | 78,52 | +2,43 |
| MMSI-Bench | 40,90 | 46,60 | +5,70 |
| Media | 64,42 | 70,05 | +5,63 |

No se proporcionan resultados frente a otros modelos externos (solo frente a Vanilla SFT sobre el mismo backbone).

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP16/BF16): aproximadamente 16-18 GB solo para los pesos del backbone de 8B, mas el overhead de los Readers y del procesador; el repo completo ocupa 22,4 GB, por lo que se recomienda al menos 24 GB de VRAM.
- GPU recomendadas: A100 (40/80 GB), H100, L40S, RTX A6000. Para cuantizacion no disponible, no se puede estimar una VRAM reducida con precision.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 si el overhead de los Readers es moderado; en RTX 3090 (24 GB) al limite. No se garantiza en GPUs de 16 GB o menos sin cuantizacion, que no esta publicada.
- Opciones de despliegue: la model card solo documenta los entrypoints propios de GeoReader (`evaluate.py`) sobre PyTorch. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI, y al no haber pesos GGUF ni safetensors, el despliegue con esas herramientas requeriria conversion manual.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento espacial | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GeoReader-Qwen3-VL-8B | 8B (backbone) | no disponible | 70,05 media en 6 benchmarks | Apache 2.0 | Hugging Face (PyTorch) |
| Qwen3-VL-8B-Instruct (base) | 8B | no disponible | no disponible (referencia del backbone) | Apache 2.0 | Hugging Face |
| Vanilla SFT (mismo backbone) | 8B | no disponible | 64,42 media en 6 benchmarks | Apache 2.0 | Resultados en el repo de GeoReader |

No se dispone de datos de benchmarks de otros VLM especializados en razonamiento espacial en la informacion proporcionada para una comparativa mas amplia.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- El modelo esta especializado en razonamiento espacial; puede degradar capacidades generales del backbone Qwen3-VL-8B-Instruct, aunque no se aportan datos al respecto.
- Riesgo de alucinacion inherente a los VLM: las respuestas sobre relaciones espaciales pueden ser plausibles pero incorrectas, especialmente en escenas complejas u oclusiones.
- Sesgos: no se documentan sesgos conocidos, pero al entrenarse sobre un dataset multisource propio, puede heredar sesgos de composicion y dominio de dicha coleccion.
- La licencia Apache 2.0 permite uso comercial, pero el codigo de entrenamiento y evaluacion aun no esta publicado (en preparacion), lo que limita la reproducibilidad.
- El checkpoint se distribuye como `pytorch_model.bin` (no safetensors), lo que requiere `torch.load` y puede plantear problemas de seguridad y de compatibilidad con herramientas modernas.
- No se publican datos de contexto maximo, cuantizacion ni latencia, lo que dificulta planificar despliegues en produccion.
- El nombre "GeoReader" puede inducir a error: no es un modelo de geolocalizacion ni de lectura de mapas especificamente, sino de razonamiento espacial general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RRRong/GeoReader-Qwen3-VL-8B
- Dataset: https://huggingface.co/datasets/RRRong/GeoReader-MultiSource
- Codigo (en preparacion): https://github.com/iris0329/GeoReader
- Paper: https://arxiv.org/abs/2610.18694
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
