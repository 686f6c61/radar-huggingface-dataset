# open-edge-platform/qwen3.5-0.8B-int4-ov-dls

## Resumen

Qwen3.5-0.8B INT4 (OpenVINO) es una distribucion optimizada del modelo vision-lenguaje Qwen3.5-0.8B de Alibaba, publicada por open-edge-platform (Intel) como Intermediate Representation (IR) de OpenVINO con pesos cuantizados a INT4 mediante NNCF. No es un modelo nuevo: es un empaquetado listo para inferencia en dispositivos edge con OpenVINO GenAI y DLStreamer, sin necesidad de exportar ni cuantizar localmente.

El caso de uso principal es la descripcion automatica de video en entornos de ciudad inteligente: dado un flujo de camara de trafico y un prompt en lenguaje natural, el modelo genera subtitulos continuos sobre vehiculos, peatones y flujo circulatorio. Con 0,8B de parametros y un peso en disco de 878 MB, esta disenado para arranques en frio rapidos y hardware de baja potencia.

Su relevancia actual radica en que demuestra que un VLM de menos de 1 GB puede ejecutarse en CPU y GPU de consumo o en equipos edge Intel, habilitando analitica de video multimodal en el borde sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (transformer multimodal, detalles internos no disponibles) |
| Parametros totales | 0,8B (segun denominacion del modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (compresion de pesos con NNCF) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (OpenVINO Intermediate Representation) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3.5-0.8B (tipo de atencion, composicion del encoder visual, etc.). Se sabe que es un modelo vision-lenguaje que acepta imagen o video junto con un prompt textual y produce texto libre, y que el modelo original proviene de Alibaba, entrenado en PyTorch/Transformers.

La distribucion de open-edge-platform aplica cuantizacion INT4 sobre los pesos mediante NNCF (Neural Network Compression Framework) y exporta el resultado a OpenVINO IR. El paquete incluye tokenizador y detokenizador de OpenVINO, con un script de exportacion que reconvierte estos componentes si la version del tokenizador es mas nueva que el runtime activo. No se dispone de datos sobre volumen de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto descriptivo a partir de imagen o video (image-text-to-text).
- Descripcion de contenido de video en lenguaje natural: vehiculos, peatones, actividad en escena.
- Procesamiento de prompts libres en lenguaje natural para consultas visuales.
- Capacidades de vision-lenguaje orientadas a escenas urbanas y de trafico.
- Ejecucion en CPU y GPU mediante OpenVINO GenAI; NPU no soportado.
- Integracion con Intel DLStreamer para pipelines de video en tiempo real.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Modo thinking, audio u otras modalidades: no disponible.

## Casos de uso

- Videovigilancia de ciudad inteligente: el modelo procesa fotogramas de camaras de trafico (por ejemplo, con un frame stride de 15) y genera subtitulos continuos sobre vehiculos y peatones, permitiendo monitorizacion en tiempo real directamente en el borde.
- Triaje y monitorizacion de incidentes: ante escenas anormales en la calle, el modelo produce descripciones textuales que pueden alimentar sistemas de alerta o revision por operadores.
- Analisis de trafico multimodal: registro en lenguaje natural de densidad de vehiculos, flujo de peatones y actividad en pasos de cebra, util para informes automatizados.
- Asistencia a operadores: preguntas y respuestas visuales sobre feeds de camara en directo mediante prompts conversacionales.
- Pipelines de analitica de video con DLStreamer: integracion del elemento `gvagenai` en grafos de procesamiento de video para anadir capas de descripcion semantica a la deteccion clasica.
- Despliegue edge de bajo consumo: al ocupar 878 MB en INT4 y soportar CPU, es adecuado para equipos sin GPU dedicada o con GPUs integradas Intel en instalaciones urbanas.
- Prototipado rapido de aplicaciones VLM: el paquete IR pre-cuantizado permite arrancar demos con OpenVINO GenAI sin pasos de exportacion ni cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso del modelo en INT4 es de 878 MB, por lo que el requisito de memoria es inferior a 1 GB para los pesos, mas el overhead de runtime y cache de vision.
- GPU recomendadas: GPU Intel (el ejemplo usa `DEVICE = "GPU"` con OpenVINO); también funciona en CPU. No se especifican modelos concretos de GPU.
- Compatibilidad con GPU de consumo: si, al ser un modelo sub-1 GB es apto para GPUs integradas y dedicadas de gama baja; no se detallan modelos validados.
- NPU: no soportado explicitamente.
- Opciones de despliegue: OpenVINO GenAI (`VLMPipeline`), Intel DLStreamer (elemento `gvagenai`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modelo esta optimizado para arranques en frio rapidos y dispositivos edge de baja potencia, pero no se publican cifras.
- Dependencias: Python 3.11+, FFmpeg para transcodificar el video de muestra, OpenVINO GenAI y DLStreamer (guia de instalacion en Ubuntu).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B INT4 (OpenVINO, este) | 0,8B | No disponible | OpenVINO IR, INT4 | MIT | Paquete edge para video en ciudad inteligente |
| Qwen3.5-0.8B (base, Alibaba) | 0,8B | No disponible | PyTorch / Transformers | No disponible en la informacion | Modelo original sin cuantizar |
| OpenVINO/Qwen3.5-0.8B-int4-ov | 0,8B | No disponible | OpenVINO IR, INT4 | No disponible en la informacion | Build INT4 previo del mismo modelo base |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- NPU no soportado: solo CPU y GPU.
- El modelo esta orientado a descripcion de escenas de ciudad inteligente; su rendimiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion en descripciones de video: no se han publicado evaluaciones de fidelidad.
- La cuantizacion INT4 puede degradar la calidad respecto al modelo base en PyTorch; no hay comparativas publicadas.
- Si el tokenizador incluido es mas nuevo que el runtime de OpenVINO activo, el elemento `gvagenai` falla al cargarlo; es necesario reconvertir tokenizador y detokenizador con el script incluido.
- La validacion previa se realizo con un stack de desarrollo RC1, por lo que la compatibilidad con versiones estables debe verificarse.
- Licencia MIT: permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3.5-0.8B de Alibaba, no incluida en la informacion disponible.
- El repositorio tiene un tamano de 0.0 GB y solo 67 descargas, lo que sugiere un uso muy limitado y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/open-edge-platform/qwen3.5-0.8B-int4-ov-dls
- Repositorio de muestra: https://huggingface.co/open-edge-platform/qwen3.5-0.8B-int4-ov-dls-sample
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Build INT4 de OpenVINO: https://huggingface.co/OpenVINO/Qwen3.5-0.8B-int4-ov
- Guia de instalacion de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guia de instalacion de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Inferencia con OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
