# open-edge-platform/gemma-3-4b-it-int4-ov-dls

## Resumen

Gemma-3-4b-it-int4-ov-dls es un artefacto OpenVINO pre-cuantizado a INT4 del modelo vision-lenguaje Gemma 3 4B Instruct de Google, publicado por el equipo open-edge-platform de Intel. No se trata de un modelo nuevo entrenado desde cero, sino de una exportación a formato OpenVINO IR con compresión de pesos INT4, empaquetada junto con ejemplos de código y un vídeo de muestra para demostrar la descripción automática de escenas urbanas (smart city) mediante DLStreamer y OpenVINO GenAI.

El modelo resuelve el caso de uso de generación de descripciones en lenguaje natural a partir de fotogramas de vídeo de cámaras de tráfico: identificación de vehículos, peatones, flujo de tráfico y eventos anómalos en intersecciones. Al estar pre-exportado y cuantizado, elimina la necesidad de realizar la conversión y cuantización localmente, lo que simplifica el despliegue en hardware Intel (CPU, GPU y NPU).

Es relevante ahora porque permite ejecutar un VLM multimodal de 4B parámetros en dispositivos de borde con aceleración OpenVINO, sin depender de GPUs de datacenter. El artefacto por defecto cubre CPU y GPU; para NPU existe una variante separada (gemma-3-4b-it-int4-cw-ov) alojada en el espacio OpenVINO de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (vision-lenguaje), base Gemma 3 4B Instruct |
| Parametros totales | 4B (modelo base gemma-3-4b-it) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT4 (compresion de pesos), artefacto pre-exportado a OpenVINO IR |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (no safetensors ni GGUF en este repo) |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 3 4B Instruct de Google, un transformer decoder-only multimodal que combina un codificador de visión con un modelo de lenguaje para tareas image-text-to-text. La model card de este artefacto no detalla la composición del dataset de entrenamiento, el número de tokens ni si se aplicaron técnicas de RLHF o DPO; esa información correspondería a la model card original de google/gemma-3-4b-it.

La innovación de este repositorio no está en el entrenamiento, sino en el empaquetado: los pesos se han exportado a OpenVINO IR y comprimido a INT4 para inferencia eficiente en CPU, GPU y NPU mediante OpenVINO GenAI. Se incluyen dos artefactos: el por defecto (CPU/GPU) y uno optimizado para NPU (gemma-3-4b-it-int4-cw-ov). El ejemplo de DLStreamer procesa un vídeo de 10 segundos de una calle smart-city, aplica un frame stride de 15 y superpone subtítulos generados sobre los fotogramas. El pipeline usa un GenerationConfig con max_new_tokens = 40 para descripciones cortas y continuas.

## Capacidades

- Generación de descripciones en lenguaje natural de contenido de vídeo (vehículos, peatones, flujo de tráfico).
- Comprensión image-text-to-text y respuesta a preguntas visuales (VQA) sobre fotogramas.
- Seguimiento de instrucciones en inglés para prompts de descripción libre.
- Integración con OpenVINO GenAI (VLMPipeline) y con DLStreamer para pipelines de vídeo.
- Ejecución en CPU, GPU y NPU (NPU solo con el artefacto específico y OpenVINO GenAI; DLStreamer no soporta NPU en este ejemplo).
- Capacidades de tool calling, agentes o modo thinking: no disponibles en la información proporcionada para este artefacto.
- Capacidades multilingües: limitadas a inglés según la model card.

## Casos de uso

- Vigilancia smart city: el modelo recibe fotogramas de cámaras de tráfico y genera descripciones continuas de la escena, adecuado por su naturaleza multimodal y su despliegue en hardware Intel de borde.
- Triaje de incidentes: detección y descripción automática de eventos anómalos en la calle (por ejemplo, aglomeraciones o vehículos detenidos) mediante prompts en lenguaje natural sobre el flujo de vídeo.
- Análisis de tráfico: registro multimodal de densidad de vehículos, flujo de peatones y actividad en pasos de cebra, con salida textual continua.
- Asistencia a operadores: preguntas y respuestas visuales conversacionales sobre feeds de cámara en directo, usando el pipeline VLMPipeline de OpenVINO GenAI.
- Procesamiento de vídeo en el borde con DLStreamer: integración en pipelines GStreamer/DLStreamer que superponen subtítulos generados sobre los fotogramas, sin necesidad de GPU de datacenter.
- Prototipado rápido de aplicaciones VLM: el artefacto pre-exportado y el script export_and_quantize.sh permiten descargar modelo y vídeo de muestra y ejecutar el ejemplo en minutos, útil para validar casos de uso antes de invertir en infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ser INT4 con 4B parámetros, el peso comprimido ronda los 2-3 GB, aunque la model card no lo confirma.
- Hardware soportado: OpenVINO GenAI en GPU, CPU y NPU; DLStreamer solo en GPU y CPU.
- NPU: requiere el artefacto separado gemma-3-4b-it-int4-cw-ov (gated en Hugging Face, requiere aceptar condiciones y autenticarse).
- GPU recomendadas: no especificadas en la información; el ejemplo usa DEVICE = "GPU" con CACHE_DIR para acelerar la carga.
- Cabe en GPU consumer: no confirmado en la información proporcionada.
- Opciones de despliegue: OpenVINO GenAI (VLMPipeline), DLStreamer, y el script export_and_quantize.sh para descarga de artefactos.
- Latencia y throughput: no disponibles; el ejemplo limita max_new_tokens a 40 y usa frame stride 15 para descripciones periódicas.
- Requisitos de software: Python 3.11+, FFmpeg, y el stack de runtime OpenVINO indicado en la documentación del repositorio (validado con RC1 del stack de desarrollo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-4b-it-int4-ov-dls (este) | 4B | no disponible | MIT | OpenVINO IR INT4 | Hugging Face, pre-exportado |
| google/gemma-3-4b-it | 4B | no disponible | Gemma Terms | safetensors | Hugging Face |
| OpenVINO/gemma-3-4b-it-int4-ov | 4B | no disponible | MIT (artefacto) | OpenVINO IR INT4 | Hugging Face |
| OpenVINO/gemma-3-4b-it-int4-cw-ov | 4B | no disponible | MIT (artefacto) | OpenVINO IR INT4 (NPU) | Hugging Face, gated |

## Limitaciones y advertencias

- El artefacto está orientado a inglés; no se declaran capacidades multilingües.
- Es una exportación cuantizada a INT4: puede haber degradación de precisión frente al modelo original en FP16/BF16, aunque no se documenta el delta.
- La model card no detalla sesgos conocidos ni tasas de alucinación; al ser un VLM de descripción de escenas, existe riesgo de describir objetos o eventos no presentes en el fotograma.
- DLStreamer no soporta NPU en este ejemplo; solo CPU y GPU.
- El artefacto NPU está gated y requiere autenticación en Hugging Face.
- La licencia es MIT para el artefacto, pero el modelo base Gemma 3 tiene sus propios términos de uso que conviene revisar para uso comercial.
- La validación se realizó con un stack RC1 de desarrollo; puede haber cambios de compatibilidad con versiones posteriores de OpenVINO.
- El vídeo de muestra es de 10 segundos y las descripciones se limitan a 40 tokens nuevos por generación, lo que restringe la profundidad del análisis.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-edge-platform/gemma-3-4b-it-int4-ov-dls
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Artefacto OpenVINO CPU/GPU: https://huggingface.co/OpenVINO/gemma-3-4b-it-int4-ov
- Artefacto OpenVINO NPU: https://huggingface.co/OpenVINO/gemma-3-4b-it-int4-cw-ov
- Documentación OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
