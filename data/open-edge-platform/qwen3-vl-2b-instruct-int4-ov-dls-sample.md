# open-edge-platform/qwen3-vl-2B-instruct-int4-ov-dls-sample

## Resumen

El modelo `open-edge-platform/qwen3-vl-2B-instruct-int4-ov-dls-sample` es una exportación cuantizada a INT4 del modelo vision-language Qwen3-VL-2B-Instruct de Alibaba, preparada por Intel (open-edge-platform) para su uso con OpenVINO GenAI y DLStreamer en hardware Intel Core Ultra (CPU e iGPU integrada). No es un modelo nuevo: es un artefacto de despliegue optimizado que convierte los pesos originales en formato OpenVINO IR y los comprime a 4 bits para inferencia en el borde.

El objetivo es habilitar comprensión de vídeo e imagen en tiempo real sobre plataformas de bajo consumo (PCs con Core Ultra, edge devices), generando descripciones libres de escenas como peatones, vehículos y actividad en vídeo de calle, con superposición de subtítulos sobre el fotograma. El repositorio incluye scripts de exportación, ejemplos de inferencia con OpenVINO Runtime y con DLStreamer (pipeline GStreamer).

Es relevante ahora porque demuestra un flujo completo y reproducible de cuantización INT4 de un VLM de 2B parámetros para inferencia local en Intel, con un IR de aproximadamente 1,7 GiB en disco y soporte para vídeo mediante muestreo de fotogramas (por defecto cada 15 frames).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base Qwen3-VL-2B-Instruct); exportada a OpenVINO IR |
| Parametros totales | 2B (según el modelo base Qwen3-VL-2B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (compresión de pesos) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (exportado desde safetensors/PyTorch vía Optimum Intel) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-VL-2B-Instruct, un transformer multimodal de tipo vision-language que acepta imágenes y texto y genera texto. Esta ficha corresponde a una exportación a OpenVINO IR con compresión de pesos INT4 realizada con Optimum Intel 2.2.0, Transformers 5.0.0 y NNCF 3.4.0. El script `export_and_quantize.sh` descarga los pesos originales de Qwen, los exporta y cuantiza a INT4, generando el directorio `qwen3_vl_2b_instruct_int4_ov/`.

No se proporcionan datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información disponible. La innovación técnica destacable de este artefacto es el pipeline de despliegue: inferencia con OpenVINO GenAI (`VLMPipeline`) y con DLStreamer (`gvagenai` sobre GStreamer), con soporte para CPU e iGPU de Intel Core Ultra, y un ejemplo de procesamiento de vídeo con muestreo de fotogramas (`FRAME_STRIDE = 15`) y superposición de subtítulos generados.

## Capacidades

- Comprensión de imagen y texto (pipeline `image-text-to-text`).
- Comprensión de vídeo mediante muestreo de fotogramas y generación de descripciones de escena.
- Generación de texto libre en formato de subtítulos/captions.
- Procesamiento de escenas con múltiples objetos (peatones, vehículos, actividad) según el ejemplo incluido.
- Inferencia en CPU e iGPU de Intel Core Ultra mediante OpenVINO.
- Integración en pipelines de vídeo con DLStreamer/GStreamer.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Análisis de vídeo de vigilancia urbana: el modelo genera descripciones de peatones, vehículos y actividad en escenas de calle, superponiendo los captions sobre el vídeo de salida; es adecuado por su bajo consumo y su integración con OpenVINO en hardware Intel.
- Procesamiento de vídeo en el borde (edge AI): al ejecutarse en CPU/iGPU de Core Ultra con pesos INT4, permite desplegar comprensión visual en dispositivos sin GPU dedicada.
- Pipelines de vídeo con GStreamer/DLStreamer: el ejemplo `dlstreamer_sample.py` muestra cómo insertar el VLM como elemento `gvagenai` en un pipeline de vídeo, útil para sistemas de analítica de medios.
- Generación automática de subtítulos descriptivos para vídeo: el muestreo cada 15 fotogramas y la superposición de texto permiten producir vídeos anotados con descripciones de escena.
- Prototipado de asistentes visuales locales: con OpenVINO GenAI (`VLMPipeline`) se puede construir un asistente que responda preguntas sobre imágenes en un PC con Core Ultra.
- Evaluación y benchmarking de cuantización INT4: el repositorio sirve como referencia reproducible para medir el impacto de la compresión INT4 en un VLM de 2B sobre hardware Intel.
- Clasificación y descripción de contenido visual en aplicaciones de accesibilidad: generar descripciones textuales de escenas para usuarios con discapacidad visual en dispositivos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el IR ocupa aproximadamente 1,7 GiB en disco (tamaño en disco, no requisito de memoria); el consumo en ejecución no se especifica.
- GPU recomendadas: iGPU integrada de Intel Core Ultra (probada); CPU de Intel Core Ultra (soportada con `DEVICE = "CPU"`).
- Cabe en GPU consumer: sí, en iGPU de Intel Core Ultra; no se indica compatibilidad con GPU NVIDIA/AMD.
- Opciones de despliegue: OpenVINO GenAI (`VLMPipeline`), DLStreamer 2026.2.0 con plugin `gvagenai` sobre GStreamer; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo usa `max_new_tokens = 40` y muestreo cada 15 fotogramas.
- Requisitos de software: Python 3.11 o superior, FFmpeg, `curl`, driver OpenCL de Intel; pila probada OpenVINO 2026.4.1 con GenAI y Tokenizers 2026.4.1.0; exportación con Optimum Intel 2.2.0, Transformers 5.0.0 y NNCF 3.4.0. La imagen oficial de DLStreamer 2026.2.0 y la NPU no fueron probadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| open-edge-platform/qwen3-vl-2B-instruct-int4-ov-dls-sample | 2B | no disponible | OpenVINO IR INT4 | MIT | Exportación cuantizada para Intel Core Ultra |
| Qwen/Qwen3-VL-2B-Instruct | 2B | no disponible | PyTorch/safetensors | no disponible en esta ficha | Modelo base original |
| Otros VLM de 2B (p. ej. familia Qwen2-VL-2B) | 2B | no disponible | varios | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Es un artefacto de despliegue, no un modelo entrenado desde cero; su rendimiento depende del modelo base Qwen3-VL-2B-Instruct.
- La cuantización INT4 puede degradar la calidad de las descripciones frente a los pesos originales en precisión completa; no se aportan métricas de degradación.
- Hardware validado limitado a Intel Core Ultra (CPU e iGPU); la NPU y la imagen oficial de DLStreamer 2026.2.0 no fueron probadas.
- El ejemplo de DLStreamer advierte de que los metadatos de caption pueden no llegar inmediatamente en clips cortos.
- Riesgo de alucinación inherente a los VLM; no se documentan sesgos conocidos.
- Idiomas soportados no disponibles; el prompt de ejemplo está en inglés.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-VL-2B-Instruct.
- Dependencias de versión estrictas (Transformers 5.0.0, Optimum Intel 2.2.0, NNCF 3.4.0); versiones más nuevas de Transformers pueden ser rechazadas.
- El tamaño de 1,7 GiB es en disco, no un requisito de memoria en ejecución.

## Enlaces

- Hugging Face: https://huggingface.co/open-edge-platform/qwen3-vl-2B-instruct-int4-ov-dls-sample
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Guía de instalación de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
