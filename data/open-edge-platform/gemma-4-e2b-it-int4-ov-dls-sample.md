# open-edge-platform/gemma-4-e2b-it-int4-ov-dls-sample

## Resumen

Gemma-4-E2B-it INT4 (OpenVINO) es un artefacto de inferencia listo para usar que empaqueta el modelo vision-lenguaje Gemma-4-E2B-it de Google en formato OpenVINO IR con cuantizacion INT4. Lo publica el equipo open-edge-platform de Intel dentro del ecosistema OpenVINO, y su proposito no es tanto distribuir un modelo nuevo como ofrecer una build pre-exportada y optimizada para desplegar el modelo base en hardware de borde: CPU, GPU integrada y NPU de PCs con IA moderna. El repositorio incluye ademas un caso de uso de referencia completo (descripcion de video de trafico urbano) con scripts de descarga, muestras de OpenVINO GenAI y de Intel DLStreamer.

El modelo base, Gemma-4-E2B-it, es un modelo vision-lenguaje de Google perteneciente a la familia Gemma 4 con arquitectura orientada a cliente ("edge client"), disenado para razonamiento multimodal eficiente en dispositivos. El artefacto que nos ocupa no aporta pesos nuevos: reutiliza las builds pre-cuantizadas `OpenVINO/gemma-4-E2B-it-int4-ov` (CPU/GPU) y `OpenVINO/gemma-4-E2B-it-int4-cw-ov` (NPU). La relevancia actual radica en que demuestra un flujo de trabajo reproducible para llevar un VLM de Google a inferencia local en tiempo real sobre video, un escenario cada vez mas demandado en vigilancia urbana, analitica de trafico y asistentes de operador.

La ficha se centra en lo que el artefacto documenta explicitamente. Muchos datos tecnicos del modelo base (numero exacto de parametros, longitud de contexto, composicion del dataset de entrenamiento, benchmarks) no aparecen en la informacion proporcionada y se marcan como no disponibles. El repositorio tiene un tamano declarado de 0.0 GB, lo que sugiere que los pesos se descargan aparte mediante el script incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (VLM) basada en el modelo Google Gemma 4 "edge client"; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (compresion de pesos); artefactos INT4 para CPU/GPU y variante optimizada para NPU |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (pre-exportado); tokenizer y detokenizer OpenVINO |
| Motor de inferencia | OpenVINO GenAI; DLStreamer (solo CPU/GPU) |
| Hardware soportado | OpenVINO GenAI: GPU, CPU, NPU; DLStreamer: GPU, CPU |
| Modelo base | google/gemma-4-E2B-it |
| Tarea | image-text-to-text; descripcion de video en texto libre |
| Tamano del repositorio | 0.0 GB (pesos descargados aparte) |

## Arquitectura y entrenamiento

El artefacto no documenta la arquitectura interna del modelo base mas alla de identificarlo como un vision-lenguaje de la familia Gemma 4 de Google, con una arquitectura "edge client" pensada para razonamiento multimodal eficiente en PCs con IA. No se proporcionan datos sobre numero de capas, mecanismo de atencion, tipo de encoder visual, numero de tokens de entrenamiento, composicion del dataset ni si hubo etapas de RLHF o DPO. Toda esa informacion debe consultarse en la model card del modelo base de Google, no incluida aqui.

La innovacion tecnica del artefacto es de despliegue, no de entrenamiento: ofrece builds OpenVINO IR pre-exportadas y pre-cuantizadas en INT4, de modo que el usuario no necesita exportar ni cuantizar localmente. Se distinguen dos artefactos: uno por defecto para CPU/GPU y otro optimizado para NPU (`gemma-4-E2B-it-int4-cw-ov`). El script de descarga re-convierte el tokenizer y detokenizer con la version activa de OpenVINO Tokenizers si el tokenizer incluido es mas reciente que el runtime, evitando un fallo conocido del elemento `gvagenai` al cargarlo. Tambien se documenta que la variante NPU paso una prueba de humo separada de DLStreamer con OpenVINO 2026.4.1, pero no con la imagen oficial de DLStreamer 2026.2.0.

## Capacidades

- Descripcion de video en texto libre a partir de un prompt en lenguaje natural, con foco en escenas de trafico urbano (vehiculos, peatones, flujo de trafico).
- Comprension de imagen y texto (pipeline image-text-to-text), incluyendo preguntas visuales sobre fotogramas o secuencias.
- Generacion de subtitulos continuos superpuestos sobre fotogramas de video en las muestras de referencia.
- Procesamiento por muestreo de fotogramas con stride configurable (la muestra usa `FRAME_STRIDE = 15`).
- Ejecucion en CPU, GPU y NPU mediante OpenVINO GenAI, con cache de compilacion para GPU.
- Integracion con Intel DLStreamer para pipelines de video en CPU/GPU.
- Soporte multilingue limitado al ingles segun los metadatos del repositorio.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, razonamiento multi-paso agentico, audio ni modo de razonamiento explicito.

## Casos de uso

- Vigilancia de ciudad inteligente: el modelo recibe un flujo de video de una camara de trafico y genera descripciones en lenguaje natural de vehiculos, peatones y flujo viario, lo que permite indexar y buscar eventos urbanos sin revisar manualmente horas de grabacion.
- Triaje y monitorizacion de incidentes: al describir automaticamente escenas anormales en la calle, un operador puede priorizar alertas; el modelo actua como capa de resumen semantico sobre el pipeline de deteccion.
- Analisis de trafico: registro multimodal de densidad de vehiculos, flujo de peatones y actividad en pasos de cebra, util para informes periodicos y estudios de movilidad.
- Asistencia a operadores: preguntas y respuestas visuales conversacionales sobre una camara en directo, de modo que el operador consulta en lenguaje natural que esta ocurriendo en una interseccion concreta.
- Despliegue en PCs con IA y hardware de borde: al estar cuantizado en INT4 y soportar CPU, GPU integrada y NPU via OpenVINO GenAI, encaja en estaciones de trabajo sin GPU dedicada o en equipos de campo con requisitos de consumo ajustados.
- Prototipado rapido de pipelines de video: las muestras de OpenVINO GenAI y DLStreamer permiten validar en pocas horas un caso de descripcion de video con un clip de 10 segundos incluido (`test_video.mp4`), sirviendo de base para adaptar prompts y strides a otros dominios.
- Investigacion en eficiencia de VLM: al ser una build INT4 pre-exportada, facilita experimentos comparativos de latencia y calidad entre CPU, GPU y NPU sin invertir tiempo en el proceso de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K, MMMU ni de calidad de descripcion de video, ni comparaciones numericas con otros modelos. Tampoco se proporcionan cifras de latencia o throughput medidas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ser INT4 y admitir CPU y NPU, el artefacto esta pensado para ejecutarse incluso sin VRAM dedicada, pero no se publica el consumo exacto.
- GPU recomendadas: no se especifican modelos concretos; la documentacion indica soporte generico de GPU mediante OpenVINO GenAI y DLStreamer.
- NPU: requiere la build especifica `gemma-4-E2B-it-int4-cw-ov` y seleccionar `DEVICE = "NPU"` en la muestra; DLStreamer no soporta NPU en este artefacto.
- CPU: soportada tanto por OpenVINO GenAI como por DLStreamer.
- Cabe en GPU de consumo: no confirmado en la informacion disponible, aunque el enfasis en CPU/GPU integrada/NPU y la cuantizacion INT4 apuntan a ese segmento.
- Opciones de despliegue: OpenVINO GenAI (`openvino_genai.VLMPipeline`) e Intel DLStreamer; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de software: Python 3.11+, FFmpeg para transcribir el video de muestra y el stack de runtime OpenVINO indicado en la documentacion del repositorio (la validacion previa uso el stack de desarrollo RC1; las pruebas NPU de DLStreamer usaron OpenVINO 2026.4.1).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| open-edge-platform/gemma-4-e2b-it-int4-ov-dls-sample | no disponible | no disponible | OpenVINO IR INT4 | MIT | Artefacto de despliegue con muestra de descripcion de video |
| google/gemma-4-E2B-it | no disponible | no disponible | PyTorch/Transformers | no disponible en esta ficha | Modelo base original de Google |
| OpenVINO/gemma-4-E2B-it-int4-ov | no disponible | no disponible | OpenVINO IR INT4 | no disponible en esta ficha | Build pre-cuantizada CPU/GPU reutilizada por el artefacto |
| OpenVINO/gemma-4-E2B-it-int4-cw-ov | no disponible | no disponible | OpenVINO IR INT4 | no disponible en esta ficha | Build optimizada para NPU |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a formato, licencia y proposito de despliegue.

## Limitaciones y advertencias

- El artefacto solo declara soporte de ingles; no se documenta cobertura multilingue.
- La licencia del repositorio es MIT, pero el modelo base Gemma de Google puede tener terminos de uso propios que conviene revisar antes de un despliegue comercial; la informacion disponible no detalla la licencia del modelo base.
- El caso de uso de referencia esta acotado a descripcion de video de trafico urbano; el rendimiento en otros dominios visuales no esta validado en la documentacion.
- La descripcion de escenas puede contener errores o alucinaciones, especialmente con oclusiones, condiciones de baja luminosidad o camaras con angulos no vistos durante el entrenamiento; no se han publicado tasas de error.
- La variante NPU no funciona con la imagen oficial de DLStreamer 2026.2.0; solo paso la prueba de humo con OpenVINO 2026.4.1, lo que limita el despliegue combinado NPU + DLStreamer.
- Si el tokenizer incluido es mas reciente que el runtime activo, es necesario re-convertirlo con OpenVINO Tokenizers; de lo contrario el elemento `gvagenai` falla al cargar.
- El repositorio no incluye los pesos (tamano 0.0 GB); es necesario ejecutar el script de descarga, que solicita aprobacion y descarga artefactos adicionales desde los repositorios de OpenVINO.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por lo que no debe asumirse su disponibilidad en produccion.
- Las cifras de latencia, throughput y consumo de memoria no estan publicadas, lo que dificulta el dimensionamiento previo de infraestructura.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/open-edge-platform/gemma-4-E2B-it-int4-ov-dls-sample
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Build INT4 CPU/GPU: https://huggingface.co/OpenVINO/gemma-4-E2B-it-int4-ov
- Build INT4 optimizada para NPU: https://huggingface.co/OpenVINO/gemma-4-E2B-it-int4-cw-ov
- Documentacion de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
- Referencias internas del repositorio (no enlazables directamente): `README.md` del directorio padre, `DEVICE_SUPPORT_MATRIX.md`, `export_and_quantize.sh`, `openvino_sample.py`
