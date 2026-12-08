# open-edge-platform/qwen3.5-2B-int4-ov-dls

## Resumen

Qwen3.5-2B INT4 (OpenVINO) es una distribucion optimizada del modelo vision-lenguaje Qwen3.5-2B de Alibaba, publicada por open-edge-platform (Intel) en formato OpenVINO Intermediate Representation con pesos comprimidos a INT4 mediante NNCF. El modelo esta disenado para comprension de video en entornos de borde, concretamente para descripcion en lenguaje natural de escenas de trafico urbano en aplicaciones de ciudad inteligente. Al estar pre-cuantizado y empaquetado como IR de OpenVINO, puede descargarse y ejecutarse directamente con OpenVINO GenAI o DLStreamer sin pasos adicionales de exportacion o cuantizacion local.

El modelo resuelve el problema de desplegar un VLM compacto de 2B parametros en hardware de borde (CPU y GPU, sin soporte de NPU) para tareas de analitica de video en tiempo real. Dada una secuencia de video de una camara de trafico y un prompt en lenguaje natural, genera leyendas de texto continuas describiendo vehiculos, peatones y flujo de trafico. Su relevancia actual radica en la combinacion de un tamano reducido (2B), cuantizacion INT4 (aproximadamente 1,99 GB de pesos) y un pipeline listo para produccion sobre OpenVINO, lo que facilita el despliegue en infraestructura Intel sin GPU de datacenter.

La informacion disponible no detalla la arquitectura interna exacta, el numero de tokens de entrenamiento ni los datos de benchmark del modelo base. La model card se centra en el flujo de despliegue, los requisitos de runtime y los ejemplos de codigo para OpenVINO GenAI y DLStreamer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (VLM); arquitectura interna del transformer no detallada en la informacion disponible |
| Parametros totales | 2B (aproximado, segun nombre del modelo base Qwen3.5-2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (compresion de pesos con NNCF) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (pre-cuantizado INT4), con tokenizer y detokenizer OpenVINO |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base Qwen3.5-2B (tipo de transformer, mecanismos de atencion, innovaciones como atencion lineal o decodificacion especulativa). Se trata de un modelo vision-lenguaje que procesa imagenes (frames de video) junto con prompts de texto para generar descripciones. El modelo distribuido por open-edge-platform es una conversion del modelo PyTorch original (Transformers) a OpenVINO IR, con los pesos comprimidos a INT4 mediante NNCF (Neural Network Compression Framework). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El pipeline de despliegue incluye un tokenizer y detokenizer convertidos a formato OpenVINO. La model card advierte que, si el tokenizer incluido es mas reciente que el runtime de OpenVINO activo, el script de exportacion reconvierte `openvino_tokenizer` y `openvino_detokenizer` con el paquete OpenVINO Tokenizers activo; sin este paso, el elemento `gvagenai` de DLStreamer falla al cargar el tokenizer. Los archivos originales del tokenizer se conservan en `qwen3_5_2b_int4_ov/original_tokenizer/`.

## Capacidades

- Generacion de texto descriptivo a partir de imagenes (frames de video) y prompts en lenguaje natural.
- Comprension de escenas visuales: identificacion de vehiculos, peatones, flujo de trafico y actividad en calles.
- Descripcion de video en tiempo real mediante procesamiento por stride de frames (el ejemplo usa `FRAME_STRIDE = 15`).
- Respuesta a preguntas visuales en formato conversacional (visual question answering) sobre feeds de camara.
- Capacidades multilingues limitadas al ingles segun la model card.
- Integracion con OpenVINO GenAI (`VLMPipeline`) y con Intel DLStreamer para pipelines de analitica de video.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, modo thinking, audio ni matematicas avanzadas.

## Casos de uso

- Vigilancia de ciudad inteligente: el modelo procesa streams de camaras de trafico y genera descripciones en lenguaje natural de intersecciones y flujo urbano, adecuado por su tamano compacto y su ejecucion sobre CPU/GPU de borde con OpenVINO.
- Triaje y monitorizacion de incidentes: deteccion y descripcion automatica de eventos anormales en escenas callejeras, integrable en pipelines de DLStreamer que superponen leyendas sobre los frames de video.
- Analisis de trafico: registro multimodal de densidad de vehiculos, flujo de peatones y actividad en pasos de cebra, usando prompts especificos por frame.
- Asistencia a operadores: preguntas y respuestas visuales conversacionales sobre feeds de camara en vivo, permitiendo a un operador consultar el estado de una escena en lenguaje natural.
- Analitica de video en el borde: despliegue en hardware Intel sin GPU de datacenter, gracias a la cuantizacion INT4 (1,99 GB) y al soporte de CPU y GPU en OpenVINO.
- Anotacion automatica de video: generacion de leyendas de texto para clips grabados (por ejemplo, el clip de prueba de 10 segundos incluido) que pueden superponerse como banner o exportarse como metadatos.
- Prototipado rapido de VLM: el paquete pre-cuantizado permite ejecutar un VLM de 2B sin pasos de exportacion ni cuantizacion local, util para validar casos de uso antes de escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos INT4 ocupan aproximadamente 1,99 GB; el consumo total depende de la cache KV y del contexto, no especificado en la informacion disponible.
- GPU recomendadas: no se detallan modelos concretos; la model card indica soporte para GPU y CPU mediante OpenVINO, con NPU no soportada.
- Cabe en GPU de consumo: probablemente si, dado el tamano de pesos de 1,99 GB en INT4, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: OpenVINO GenAI (`VLMPipeline`) e Intel DLStreamer (elemento `gvagenai`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo usa `max_new_tokens = 40` y procesa frames con stride de 15, pero no se aportan cifras de latencia o throughput.
- Requisitos de software: Python 3.11+, FFmpeg para transcodificar el video de ejemplo, y el runtime de OpenVINO con soporte de tokenizers.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos de la misma categoria.

## Limitaciones y advertencias

- El modelo solo soporta ingles segun la model card; no se garantiza calidad en otros idiomas.
- No hay soporte para NPU; solo CPU y GPU mediante OpenVINO.
- La informacion disponible no detalla sesgos conocidos, tasas de alucinacion ni limitaciones de contexto; se recomienda validacion en el dominio de despliegue.
- Riesgo de alucinacion inherente a los VLM: las descripciones generadas pueden incluir elementos no presentes en la escena, especialmente con prompts ambiguos o frames de baja calidad.
- La licencia es MIT, lo que permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5-2B de Alibaba para el uso derivado.
- El tokenizer incluido puede ser incompatible con runtimes de OpenVINO mas antiguos; es necesario reconvertirlo si el runtime activo es anterior, o el elemento `gvagenai` falla.
- El ejemplo de codigo trunca la generacion a 40 tokens nuevos y limita la leyenda a dos lineas, lo que puede recortar descripciones largas.
- El modelo esta orientado a descripcion de video de escenas urbanas; su rendimiento en otros dominios visuales no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/open-edge-platform/qwen3.5-2B-int4-ov-dls
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Build INT4 OpenVINO de referencia: https://huggingface.co/OpenVINO/Qwen3.5-2B-int4-ov
- Documentacion de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
