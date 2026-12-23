# open-edge-platform/gemma-4-e2b-it-int4-ov-dls-sample

## Resumen

Gemma-4-E2B-it INT4 (OpenVINO) es un paquete de inferencia listo para usar que empaqueta el modelo vision-language Gemma-4-E2B-it de Google en formato OpenVINO IR con cuantizacion INT4, orientado a la descripcion automatica de video en entornos de ciudad inteligente. Lo publica open-edge-platform (Intel) como muestra reproducible para OpenVINO GenAI y DLStreamer, de modo que el desarrollador no necesita exportar ni cuantizar el modelo localmente.

El artefacto resuelve un caso concreto: dado un flujo de video de camaras de trafico urbano y un prompt en lenguaje natural, el modelo genera subtitulos continuos que describen vehiculos, peatones y flujo de trafico. Se apoya en la arquitectura de cliente edge de Gemma 4, disenada para razonamiento multimodal en AI PCs modernas, y se distribuye con licencia MIT bajo el identificador `open-edge-platform/gemma-4-e2b-it-int4-ov-dls-sample`.

Es relevante porque demuestra un pipeline completo de VLM de borde sobre hardware Intel (CPU, GPU y, con un artefacto separado, NPU) sin depender de la nube, con ejemplos ejecutables tanto para OpenVINO GenAI como para Intel DLStreamer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (arquitectura Gemma 4 edge client); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (weight-compressed); artefactos pre-exportados en OpenVINO IR |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (pre-exportado); tokenizer y detokenizer en formato OpenVINO |
| Motor de inferencia | OpenVINO GenAI (GPU, CPU, NPU); DLStreamer (GPU, CPU) |
| Modelo base | gemma-4-E2B-it (Google) |
| Tarea | image-text-to-text / descripcion libre de video |
| Repositorio | 0.0 GB (solo scripts y muestras; los pesos se descargan aparte) |
| Descargas / likes | 55 / 0 |
| Fecha de creacion / actualizacion | 2026-11-17 / 2026-12-14 |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma-4-E2B-it, un vision-language model de Google disenado como arquitectura de cliente edge para razonamiento multimodal eficiente en AI PCs. El paquete de open-edge-platform no reentrena ni modifica el modelo: toma la build INT4 pre-cuantizada de OpenVINO (`OpenVINO/gemma-4-E2B-it-int4-ov` para CPU/GPU y `OpenVINO/gemma-4-E2B-it-int4-cw-ov` para NPU) y la integra en dos muestras de inferencia.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas del modelo base en la informacion proporcionada. La contribucion tecnica del paquete es de despliegue: conversion a OpenVINO IR, cuantizacion INT4 de pesos, re-conversion automatica del tokenizer cuando la version empaquetada es mas nueva que el runtime OpenVINO activo, y scripts de descarga que seleccionan el artefacto CPU/GPU o NPU.

## Capacidades

- Descripcion de video en texto libre a partir de un prompt en lenguaje natural (image-text-to-text).
- Comprension visual de escenas urbanas: vehiculos, peatones, flujo de trafico y actividad en cruces.
- Generacion de subtitulos continuos superpuestos sobre fotogramas de video en las muestras.
- Procesamiento de video mediante OpenVINO GenAI (GPU, CPU, NPU) y DLStreamer (GPU, CPU).
- Soporte de cuantizacion INT4 para reducir huella de memoria en dispositivos de borde.
- Ejecucion local sin dependencia de la nube.
- Capacidades de tool calling, agentes, razonamiento multi-paso, matematicas o thinking mode: no disponibles en la informacion proporcionada.
- Capacidades multilingues: solo ingles (`en`).

## Casos de uso

- Vigilancia de ciudad inteligente: el modelo recibe el flujo de una camara de trafico y un prompt en ingles, y genera descripciones en tiempo real de vehiculos, peatones y estado de la interseccion, ejecutandose en CPU o GPU Intel sin salida a la nube.
- Triaje de incidentes: ante un evento anormal en la calle, el VLM produce una descripcion textual que un operador puede revisar rapidamente, usando el artefacto INT4 para mantener baja la huella de memoria en el borde.
- Analisis de trafico: registro multimodal de densidad de vehiculos, flujo de peatones y actividad en pasos de cebra, integrable en pipelines de analitica con DLStreamer.
- Asistencia al operador: preguntas y respuestas visuales conversacionales sobre alimentaciones de camara en directo, con el modelo generando respuestas en lenguaje natural a partir de fotogramas.
- Prototipado de aplicaciones VLM en AI PCs: el paquete incluye `openvino_sample.py` y `export_and_quantize.sh`, de modo que un desarrollador puede validar el pipeline completo en minutos sin exportar ni cuantizar el modelo.
- Despliegue en NPU de Intel: cambiando el artefacto a la build `cw-ov` y fijando `DEVICE = "NPU"` en la muestra, se puede ejecutar el VLM en la unidad de procesamiento neuronal para escenarios de bajo consumo.
- Integracion en pipelines de video con DLStreamer: el elemento `gvagenai` permite insertar el modelo en grafos de procesamiento de video existentes sobre CPU o GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explicita; al ser una build INT4 de un modelo de la familia E2B, la huella es reducida, pero no se proporcionan cifras concretas.
- Hardware soportado: OpenVINO GenAI sobre GPU, CPU y NPU; DLStreamer sobre GPU y CPU.
- NPU: requiere el artefacto separado `OpenVINO/gemma-4-E2B-it-int4-cw-ov`; el ejemplo de DLStreamer no anade soporte NPU.
- Compatibilidad DLStreamer en NPU: el artefacto NPU paso una prueba de humo separada con OpenVINO 2026.4.1, pero no con la imagen oficial DLStreamer 2026.2.0.
- Requisitos de software: Python 3.11+, FFmpeg, OpenVINO GenAI y DLStreamer (guia de instalacion en Ubuntu), con drivers de dispositivo y dependencias de Python.
- Opciones de despliegue: OpenVINO GenAI (`openvino_sample.py`) y DLStreamer (elemento `gvagenai`).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de compatibilidad: si el tokenizer empaquetado es mas nuevo que el runtime OpenVINO activo, el script re-convierte `openvino_tokenizer` y `openvino_detokenizer`; sin ese paso, `gvagenai` falla al cargar el tokenizer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| open-edge-platform/gemma-4-e2b-it-int4-ov-dls-sample | no disponible | no disponible | MIT | OpenVINO IR INT4 | Paquete de muestra con scripts y video de ejemplo; descarga los pesos desde OpenVINO |
| OpenVINO/gemma-4-E2B-it-int4-ov | no disponible | no disponible | no disponible | OpenVINO IR INT4 | Build INT4 para CPU/GPU del mismo modelo base; sin scripts de muestra |
| OpenVINO/gemma-4-E2B-it-int4-cw-ov | no disponible | no disponible | no disponible | OpenVINO IR INT4 | Build optimizada para NPU del mismo modelo base |
| google/gemma-4-E2B-it | no disponible | no disponible | no disponible | PyTorch/Transformers | Modelo base original de Google; requiere exportacion y cuantizacion locales |

No se dispone de datos de rendimiento ni de parametros para comparar con modelos de otras familias.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no hay soporte multilingue declarado.
- El paquete es una muestra de despliegue, no un modelo nuevo: las limitaciones del modelo base Gemma-4-E2B-it se heredan sin cambios.
- Riesgo de alucinacion inherente a los VLM al describir escenas: las descripciones generadas deben validarse en contextos criticos.
- Sesgos conocidos del modelo base: no disponibles en la informacion proporcionada.
- El ejemplo de DLStreamer no soporta NPU; para NPU hay que usar OpenVINO GenAI con el artefacto `cw-ov`.
- La prueba de humo NPU con DLStreamer solo paso con OpenVINO 2026.4.1, no con la imagen oficial DLStreamer 2026.2.0.
- Si el tokenizer empaquetado es mas nuevo que el runtime OpenVINO, `gvagenai` falla al cargarlo hasta re-convertirlo.
- El repositorio pesa 0.0 GB porque no incluye los pesos: es obligatorio ejecutar `export_and_quantize.sh` para descargar el modelo y el video de ejemplo.
- La validacion previa se realizo con un stack de desarrollo RC1; no hay garantia de estabilidad en versiones posteriores.
- Licencia MIT declarada en el paquete; verificar los terminos del modelo base de Google antes de uso comercial en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-edge-platform/gemma-4-e2b-it-int4-ov-dls-sample
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Build INT4 CPU/GPU: https://huggingface.co/OpenVINO/gemma-4-E2B-it-int4-ov
- Build INT4 NPU: https://huggingface.co/OpenVINO/gemma-4-E2B-it-int4-cw-ov
- Guia de instalacion de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guia de instalacion de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Documentacion de inferencia con OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
