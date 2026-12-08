# open-edge-platform/internvl2-2B-int4-ov-dls

## Resumen

InternVL2-2B INT4 (OpenVINO) es una distribucion optimizada del modelo vision-lenguaje InternVL2-2B de OpenGVLab, empaquetada por open-edge-platform (Intel) como representacion intermedia (IR) de OpenVINO con pesos comprimidos a INT4 mediante NNCF. El modelo resuelve la tarea de descripcion libre de contenido de video en lenguaje natural a partir de un prompt textual, orientada a casos de vigilancia urbana y analitica de trafico en el borde (edge).

La relevancia de esta variante reside en su eficiencia: el IR INT4 ocupa aproximadamente 1,44 GB, se ejecuta directamente con OpenVINO GenAI sin pasos adicionales de exportacion o cuantizacion local, y funciona tanto en CPU como en GPU (sin soporte de NPU). Esto lo hace adecuado para despliegues en hardware de consumo o equipos de borde donde no hay aceleradores de datacenter.

El modelo base InternVL2-2B es un transformer vision-lenguaje de 2 mil millones de parametros. Esta ficha se centra en la distribucion OpenVINO INT4 tal como se documenta en su model card, que incluye ejemplos de integracion con OpenVINO GenAI y con Intel DLStreamer para procesamiento de video en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (InternVL2, base OpenGVLab) |
| Parametros totales | 2B (modelo base InternVL2-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (compresion de pesos con NNCF); solo se distribuye INT4 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (INT4, pesos comprimidos por NNCF) |
| Framework de inferencia | OpenVINO GenAI |
| Hardware soportado | CPU y GPU (NPU no soportado) |
| Tamano del IR | ~1,44 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es InternVL2-2B de OpenGVLab, un transformer vision-lenguaje que combina un codificador visual con un modelo de lenguaje para tareas de comprension imagen-texto. Esta distribucion concreta no reentrena el modelo: parte del build pre-cuantizado `OpenVINO/InternVL2-2B-int4-ov` y lo empaqueta como IR de OpenVINO con pesos comprimidos a INT4 mediante NNCF (Neural Network Compression Framework).

No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF/DPO) ni innovaciones tecnicas especificas mas alla de la propia cuantizacion INT4 y la integracion con OpenVINO GenAI y DLStreamer. El flujo de uso documentado procesa fotogramas de video con un `FRAME_STRIDE` configurable (15 por defecto) y genera descripciones con un limite de tokens nuevos (40 por defecto en el ejemplo).

## Capacidades

- Descripcion libre de contenido de video e imagen a partir de un prompt en lenguaje natural.
- Generacion de texto descriptivo sobre vehiculos, peatones y flujo de trafico.
- Respuesta a preguntas visuales (visual question answering) sobre fotogramas de camara.
- Procesamiento de secuencias de video con generacion periodica de subtitulos superpuestos.
- Inferencia en CPU y GPU mediante OpenVINO GenAI.
- Integracion con Intel DLStreamer para pipelines de video.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Vigilancia de ciudad inteligente: el modelo procesa el stream de una camara de trafico y genera descripciones continuas de vehiculos, peatones y flujo circulatorio, aprovechando su bajo coste computacional en INT4 para ejecucion en el borde.
- Triaje y monitorizacion de incidentes: analisis automatico de escenas callejeras para detectar y describir eventos anormales, con el modelo generando texto que un operador puede revisar.
- Analitica de trafico: registro multimodal de densidad de vehiculos, flujo de peatones y actividad en pasos de cebra mediante descripciones periodicas de fotogramas.
- Asistencia a operadores: preguntas y respuestas visuales conversacionales sobre feeds de camara en directo, usando el modelo como capa de comprension de la escena.
- Subtitulado automatico de video: superposicion de leyendas descriptivas sobre los fotogramas (como en el ejemplo `openvino_sample.py`) para revision humana o archivo.
- Despliegue en hardware de consumo o borde: al ocupar ~1,44 GB en INT4 y funcionar en CPU/GPU sin NPU, encaja en equipos sin aceleradores de datacenter.
- Prototipado rapido de pipelines VLM: el IR se descarga y ejecuta directamente con OpenVINO GenAI sin exportacion ni cuantizacion local, lo que acelera la puesta en marcha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el IR INT4 ocupa ~1,44 GB; el consumo en GPU sera algo superior por buffers de activacion y cache, aunque no se especifica cifra exacta.
- Hardware soportado: CPU y GPU (NPU explicitamente no soportado).
- GPU recomendadas: no se detallan modelos concretos; al ser un modelo de 2B en INT4, es plausible en GPUs de consumo, pero la model card no lo confirma.
- Cabida en GPU de consumo: probable por tamano, pero no confirmado en la informacion disponible.
- Opciones de despliegue: OpenVINO GenAI (`VLMPipeline`), Intel DLStreamer; se menciona `CACHE_DIR` para cache en GPU.
- Latencia y throughput: no disponibles. El ejemplo usa `FRAME_STRIDE = 15` y `max_new_tokens = 40`, lo que sugiere procesamiento por muestreo de fotogramas mas que por fotograma completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| InternVL2-2B INT4 (OpenVINO) | 2B | no disponible | OpenVINO IR INT4 | MIT | Esta distribucion; CPU/GPU, sin NPU |
| InternVL2-2B (OpenGVLab) | 2B | no disponible | PyTorch/safetensors | no disponible en la informacion | Modelo base original |
| OpenVINO/InternVL2-2B-int4-ov | 2B | no disponible | OpenVINO IR INT4 | no disponible en la informacion | Build pre-cuantizado del que parte esta distribucion |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se documentan otros idiomas.
- No soporta NPU; limitado a CPU y GPU.
- Solo se distribuye en INT4, lo que puede degradar la calidad respecto al modelo base en precision completa; no se aportan metricas de esa degradacion.
- Riesgo de alucinacion inherente a los modelos vision-lenguaje: las descripciones de escenas pueden contener detalles no presentes en la imagen.
- Sesgos conocidos del modelo base no documentados en la informacion disponible.
- Longitud de contexto no especificada; el ejemplo limita la generacion a 40 tokens nuevos, lo que restringe descripciones largas.
- Licencia MIT, lo que permite uso comercial, pero conviene verificar las condiciones del modelo base InternVL2-2B de OpenGVLab, cuya licencia no se detalla aqui.
- El ejemplo procesa un fotograma de cada 15 (`FRAME_STRIDE`), por lo que no analiza el video fotograma a fotograma.
- Validado con un stack de desarrollo RC1 segun la model card; conviene revisar la matriz de soporte de dispositivos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/open-edge-platform/internvl2-2B-int4-ov-dls
- Modelo base: https://huggingface.co/OpenGVLab/InternVL2-2B
- Build pre-cuantizado: https://huggingface.co/OpenVINO/InternVL2-2B-int4-ov
- Documentacion OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
