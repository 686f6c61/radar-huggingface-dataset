# open-edge-platform/qwen3.5-0.8B-int4-ov-dls-sample

## Resumen

Qwen3.5-0.8B INT4 (OpenVINO) es una distribución optimizada del modelo vision-lenguaje Qwen3.5-0.8B desarrollado por Alibaba, empaquetada por open-edge-platform (Intel) como representación intermedia (IR) de OpenVINO con pesos cuantizados a INT4 mediante NNCF. El modelo resuelve la inferencia multimodal de bajo coste en dispositivos edge: recibe imágenes o fotogramas de vídeo junto con un prompt en lenguaje natural y genera descripciones textuales del contenido visual.

La relevancia actual del modelo reside en su huella ultraligera (menos de 1 GB en disco, 878 MB para el IR INT4), su capacidad de arranque en frío rápido y su ejecución directa sobre CPU y GPU mediante OpenVINO GenAI sin necesidad de exportación ni cuantización local. Está orientado a casos de ciudad inteligente, como la descripción continua de tráfico urbano desde cámaras de vigilancia, y se integra con el pipeline de Intel DLStreamer para superponer subtítulos sobre los fotogramas de vídeo.

El modelo base es Qwen3.5-0.8B, un VLM de 0,8 mil millones de parámetros con arquitectura transformer multimodal. La distribución aquí descrita es específica para inferencia en OpenVINO, con soporte exclusivo para CPU y GPU (no soporta NPU) y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (VLM); cuantizacion INT4 con NNCF sobre IR de OpenVINO |
| Parametros totales | 0,8 mil millones (modelo base Qwen3.5-0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (compresion de pesos) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (INT4), con tokenizer/detokenizer OpenVINO; no se distribuye en safetensors ni GGUF en este repo |
| Framework de origen | PyTorch (Transformers) |
| Motor de inferencia | OpenVINO GenAI |
| Hardware soportado | CPU y GPU (NPU no soportado) |
| Tamano del IR INT4 | 878 MB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es un VLM transformer multimodal que combina un codificador visual con un modelo de lenguaje de 0,8 mil millones de parámetros. La distribución de open-edge-platform no reentrena el modelo, sino que parte del checkpoint Qwen3.5-0.8B de Alibaba y aplica cuantización de pesos a INT4 mediante NNCF, generando una representación intermedia de OpenVINO lista para OpenVINO GenAI y DLStreamer. El proceso de exportación y cuantización está automatizado en el script `export_and_quantize.sh`, que descarga el IR INT4 pre-cuantizado (`OpenVINO/Qwen3.5-0.8B-int4-ov`) y el vídeo de prueba.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO; estos datos corresponden a la model card del modelo base Qwen3.5-0.8B, no incluida en la información proporcionada. La innovación técnica destacable de esta distribución es la cuantización INT4 con NNCF y el empaquetado como IR de OpenVINO, que elimina pasos de exportación y cuantización en el despliegue y permite ejecución directa en CPU y GPU. El tokenizer se reconvierte con OpenVINO Tokenizers si la versión empaquetada es más reciente que el runtime activo, para evitar fallos del elemento `gvagenai` al cargarlo.

## Capacidades

- Generación de texto descriptivo a partir de imágenes y fotogramas de vídeo (image-text-to-text).
- Descripción libre de contenido visual mediante prompt en lenguaje natural.
- Descripción de escenas de tráfico urbano: vehículos, peatones, flujo de tráfico y actividad en cruces.
- Procesamiento de vídeo por muestreo de fotogramas (el ejemplo usa un stride de 15 fotogramas) con generación periódica de subtítulos.
- Integración con OpenVINO GenAI (`VLMPipeline`) y con Intel DLStreamer para superponer subtítulos sobre vídeo.
- Soporte de prompt en inglés; no se documentan capacidades multilingües.
- No se documentan tool calling, function calling, razonamiento multi-paso ni modo thinking en la información disponible.
- No se documentan capacidades de audio.

## Casos de uso

- Vigilancia de ciudad inteligente: el modelo recibe fotogramas de cámaras de tráfico y genera descripciones continuas de vehículos, peatones y flujo de tráfico, aprovechando su huella inferior a 1 GB para desplegarse en dispositivos edge de baja potencia.
- Triaje y monitorización de incidentes: descripción automática de eventos anómalos en escenas callejeras, con generación de texto que puede registrarse o enviarse a un operador para revisión.
- Análisis de tráfico: registro multimodal de densidad de vehículos, flujo de peatones y actividad en pasos de cebra, usando el modelo como generador de anotaciones textuales sobre el vídeo.
- Asistencia a operadores: pregunta-respuesta visual conversacional sobre feeds de cámara en directo, con el modelo respondiendo en lenguaje natural a consultas sobre lo que aparece en la escena.
- Procesamiento de vídeo en tiempo casi real con DLStreamer: el modelo se integra en el pipeline de Intel para superponer subtítulos sobre los fotogramas, adecuado para paneles de control y monitorización en directo.
- Prototipado y demos de VLM en edge: el IR INT4 pre-cuantizado permite arrancar en frío rápido y probar inferencia multimodal en CPU o GPU sin pasos de exportación ni cuantización local.
- Despliegue en entornos con restricciones de almacenamiento: el tamaño de 878 MB del IR facilita su distribución en dispositivos con espacio limitado y su carga rápida en memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el IR INT4 ocupa 878 MB en disco, por lo que la huella en memoria es reducida y apta para GPU de gama baja.
- GPU recomendadas: no se especifican modelos concretos; el modelo soporta GPU y CPU mediante OpenVINO, con caché de compilación opcional (`CACHE_DIR`) para acelerar arranques posteriores.
- NPU: no soportado.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos ~1-2 GB de memoria libre, dado el tamaño del IR INT4; no se documentan modelos concretos.
- Opciones de despliegue: OpenVINO GenAI (`VLMPipeline`), Intel DLStreamer (elemento `gvagenai`), Python 3.11+ y FFmpeg para transcodificar el vídeo de muestra.
- Latencia y throughput: no disponibles; el ejemplo usa `max_new_tokens = 40` y un stride de 15 fotogramas para generar subtítulos periódicos, pero no se publican cifras de latencia ni de fotogramas por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B INT4 (OpenVINO) | 0,8B | no disponible | MIT | OpenVINO IR INT4 | Distribucion edge para CPU/GPU, sin NPU |
| Qwen3.5-0.8B (base, Alibaba) | 0,8B | no disponible | no disponible en la informacion | PyTorch/Transformers | Modelo original sin cuantizar |
| OpenVINO/Qwen3.5-0.8B-int4-ov | 0,8B | no disponible | no disponible en la informacion | OpenVINO IR INT4 | Build INT4 de referencia usado por esta distribucion |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Contexto: la longitud de contexto no está disponible en la información proporcionada, lo que impide evaluar su idoneidad para conversaciones o vídeos largos.
- Hardware: no soporta NPU; solo CPU y GPU mediante OpenVINO.
- Tokenizer: si el tokenizer empaquetado es más reciente que el runtime de OpenVINO activo, es necesario reconvertirlo con OpenVINO Tokenizers; de lo contrario, el elemento `gvagenai` falla al cargarlo.
- Validación: la validación previa se realizó con el stack de desarrollo RC1, no con una versión final; conviene revisar la matriz de soporte de dispositivos antes de elegir runtime.
- Alucinación: no se documentan tasas de alucinación ni mecanismos de mitigación; en descripción de vídeo, el modelo puede generar contenido no presente en la escena.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Uso comercial: la licencia MIT permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5-0.8B de Alibaba, no incluida en esta información.
- Producción: el repositorio figura con tamaño 0.0 GB y muy pocas descargas (47), lo que sugiere un artefacto de muestra o reciente; conviene validar su estabilidad antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-edge-platform/qwen3.5-0.8B-int4-ov-dls-sample
- Modelo base Qwen3.5-0.8B (Alibaba): https://huggingface.co/Qwen/Qwen3.5-0.8B
- Build INT4 de referencia: https://huggingface.co/OpenVINO/Qwen3.5-0.8B-int4-ov
- Documentación de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
