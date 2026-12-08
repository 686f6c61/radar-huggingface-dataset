# open-edge-platform/qwen3.5-0.8B-int4-ov-dls

## Resumen

Qwen3.5-0.8B INT4 (OpenVINO) es una distribucion optimizada del modelo vision-lenguaje Qwen3.5-0.8B de Alibaba, publicada por open-edge-platform (Intel) como artefacto OpenVINO de precision INT4. El modelo combina comprension de imagen y video con generacion de texto en lenguaje natural, y esta empaquetado especificamente para inferencia en CPU y GPU mediante OpenVINO GenAI, sin necesidad de exportacion ni cuantizacion local adicional. Su caso de uso de referencia es la descripcion automatica de escenas de trafico en entornos de ciudad inteligente.

Con 0,8 mil millones de parametros y un peso de aproximadamente 878 MB tras la compresion INT4 con NNCF, el modelo esta disenado para arranques en frio rapidos y dispositivos de borde de baja potencia. La distribucion se acompana de ejemplos funcionales para OpenVINO GenAI y para Intel DLStreamer, que procesan un video de prueba de 10 segundos y superponen leyendas descriptivas sobre los fotogramas.

Es relevante para desarrolladores que necesitan capacidades de vision-lenguaje en hardware modesto, con un pipeline listo para produccion y sin dependencia de GPU de datacenter. La licencia MIT y el formato IR de OpenVINO facilitan su integracion en despliegues de vigilancia urbana, triaje de incidentes y analisis de trafico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3.5-0.8B (detalle interno no disponible) |
| Parametros totales | 0,8 mil millones (0.8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (compresion de pesos con NNCF) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (INT4), tokenizer y detokenizer OpenVINO |

## Arquitectura y entrenamiento

La model card identifica el modelo base como Qwen3.5-0.8B de Alibaba, un modelo vision-lenguaje, y el artefacto distribuido es la build pre-cuantizada OpenVINO/Qwen3.5-0.8B-int4-ov. La cuantizacion a INT4 se realiza mediante NNCF (Neural Network Compression Framework) y se distribuye como Intermediate Representation de OpenVINO, de modo que el usuario descarga y ejecuta directamente con OpenVINO GenAI sin pasos de exportacion ni cuantizacion local.

No se proporcionan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. Tampoco se especifica la arquitectura interna (tipo de transformer, atencion, mecanismos multimodales) mas alla de su caracter vision-lenguaje. La innovacion tecnica destacable es el empaquetado: pesos INT4 de aproximadamente 878 MB, soporte de inferencia en CPU y GPU (NPU no soportado) y una ruta de conversion del tokenizer cuando este es mas reciente que el runtime activo de OpenVINO, con los ficheros originales preservados en `original_tokenizer/`.

## Capacidades

- Generacion de texto descriptivo a partir de imagenes y video (pipeline image-text-to-text).
- Descripcion libre de contenido de video mediante prompt en lenguaje natural.
- Comprension de escenas urbanas: vehiculos, peatones, flujo de trafico y actividad en intersecciones.
- Respuesta a preguntas visuales conversacionales sobre fotogramas de camaras en directo (operador asistido).
- Procesamiento de secuencias de video con muestreo de fotogramas (el ejemplo usa un stride de 15 fotogramas).
- Generacion de leyendas superpuestas sobre los fotogramas para visualizacion en tiempo real.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles segun la model card.
- Capacidades especiales (modo thinking, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Vigilancia de ciudad inteligente: el modelo recibe fotogramas de camaras de trafico y genera descripciones en lenguaje natural de vehiculos, peatones y flujo circulatorio, adecuado por su tamano reducido para despliegue en nodos de borde.
- Triaje y monitorizacion de incidentes: descripcion automatica de eventos anormales en la via publica, con generacion de texto continuo que puede enviarse a un sistema de alertas.
- Analisis de trafico multimodal: registro textual de densidad de vehiculos, flujo de peatones y actividad en pasos de cebra, procesando el video con muestreo de fotogramas para reducir carga computacional.
- Asistencia a operadores: preguntas y respuestas visuales sobre feeds de camara en directo, usando el pipeline VLM con prompts naturales y limite de tokens de salida configurable (40 en el ejemplo).
- Integracion en pipelines de video con DLStreamer: el elemento `gvagenai` permite encadenar el modelo en flujos GStreamer de Intel para procesamiento de video en tiempo real en CPU o GPU.
- Prototipado rapido en hardware de consumo: con 878 MB de pesos INT4 y soporte de CPU, permite validar casos de vision-lenguaje en equipos sin GPU dedicada antes de escalar a modelos mayores.
- Demostraciones y pruebas de concepto de accesibilidad: generacion de subtitulos descriptivos de escenas para aplicaciones de asistencia visual, dado el bajo coste de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los pesos INT4 ocupan aproximadamente 878 MB, por lo que la huella de memoria del modelo es inferior a 1 GB sin contar activaciones ni cache.
- Dispositivos soportados: CPU y GPU. NPU no esta soportado segun la model card.
- GPU recomendadas: no se especifican modelos concretos; el ejemplo usa `DEVICE = "GPU"` con cache en disco (`CACHE_DIR = "vlm_cache"`).
- GPU de consumo: no se confirma compatibilidad con modelos concretos (RTX 4090, etc.), aunque el tamano reducido sugiere viabilidad en GPUs integradas o de gama baja; no disponible como dato verificado.
- Opciones de despliegue: OpenVINO GenAI (`VLMPipeline`), Intel DLStreamer (elemento `gvagenai`). Otros runtimes (vLLM, llama.cpp, Ollama, TGI) no se mencionan y el formato IR no es directamente compatible con ellos.
- Latencia y throughput: no disponibles. Se destaca optimizacion para arranques en frio rapidos y baja potencia, sin cifras concretas.
- Requisitos de entorno: Python 3.11+, FFmpeg para transcodificar el video de muestra, y runtime OpenVINO con soporte de tokenizers.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; las descripciones en otros idiomas pueden degradarse.
- Es un modelo de 0,8B parametros: la profundidad de razonamiento y la precision en escenas complejas seran limitadas en comparacion con modelos mayores.
- Riesgo de alucinacion en descripciones visuales: puede generar detalles no presentes en el fotograma, especialmente con video de baja calidad o escenas ambiguas.
- La cuantizacion INT4 introduce perdida de precision respecto al modelo base en PyTorch; no se documenta la magnitud de esa degradacion.
- NPU no soportado; el despliegue queda restringido a CPU y GPU.
- El tokenizer incluido puede ser mas reciente que el runtime OpenVINO activo y requerir reconversion; sin ese paso, el elemento `gvagenai` falla al cargar el tokenizer.
- La validacion previa se realizo con el stack de desarrollo RC1, no con una version estable final.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-0.8B de Alibaba, ya que la model card no detalla posibles restricciones adicionales heredadas.
- No hay informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento, lo que dificulta evaluar riesgos de equidad en entornos de vigilancia.
- El caso de uso declarado (vigilancia urbana) implica consideraciones legales y eticas sobre privacidad y tratamiento de imagenes de personas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-edge-platform/qwen3.5-0.8B-int4-ov-dls
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Build INT4 OpenVINO de referencia: https://huggingface.co/OpenVINO/Qwen3.5-0.8B-int4-ov
- Documentacion de OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
