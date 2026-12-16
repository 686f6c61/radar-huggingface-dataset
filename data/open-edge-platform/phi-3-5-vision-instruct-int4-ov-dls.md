# open-edge-platform/phi-3.5-vision-instruct-int4-ov-dls

## Resumen

`open-edge-platform/phi-3.5-vision-instruct-int4-ov-dls` es una distribucion pre-cuantizada y pre-exportada a OpenVINO IR del modelo multimodal Phi-3.5-vision-instruct de Microsoft, publicada por Intel (open-edge-platform) para despliegue en el borde (edge) con OpenVINO GenAI y DLStreamer. El artefacto por defecto esta en INT4 y soporta CPU y GPU; existe un artefacto separado en NF4 optimizado para NPU.

El caso de uso principal es la descripcion automatica de video en entornos de ciudad inteligente (smart city): a partir de un flujo de camara de trafico y un prompt en lenguaje natural, el modelo genera subtitulos continuos describiendo vehiculos, peatones y flujo de trafico. Incluye scripts de ejemplo (`openvino_sample.py`, `export_and_quantize.sh`) y un video de muestra de 10 segundos.

Es relevante porque evita al desarrollador exportar y cuantizar el modelo localmente: el IR ya viene listo para inferencia en hardware Intel (CPU, GPU integrada y NPU), lo que reduce la barrera de entrada para despliegues de vision por computador en produccion. El modelo base es un VLM de Microsoft con comprension nativa de video multifotograma, razonamiento sobre graficos y comprension de documentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (base: Phi-3.5-vision-instruct de Microsoft); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo DLStreamer usa `pipeline-config=MAX_PROMPT_LEN=4096`) |
| Tipos de cuantizacion | INT4 (CPU/GPU), NF4 (NPU) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (pre-exportado, sin necesidad de exportacion local) |
| Framework de inferencia | OpenVINO GenAI; DLStreamer (solo CPU/GPU) |
| Hardware soportado | OpenVINO GenAI: GPU, CPU, NPU; DLStreamer: GPU, CPU |
| Pipeline | image-text-to-text |
| Tamano del repo | 0.0 GB (segun metadatos de Hugging Face) |

## Arquitectura y entrenamiento

El artefacto es una conversion a OpenVINO IR del modelo Phi-3.5-vision-instruct de Microsoft, un modelo vision-language que combina un codificador visual con un modelo de lenguaje para tareas de comprension imagen-texto y video-texto. La model card no detalla la arquitectura interna (numero de capas, dimensiones, tipo de atencion) ni los datos de entrenamiento del modelo base; esa informacion corresponde a la model card original de Microsoft, no a este repositorio.

Lo especifico de este artefacto es el proceso de optimizacion: exportacion a OpenVINO IR y cuantizacion a INT4 para CPU/GPU, con una variante NF4 para NPU. La model card indica que ambos artefactos son IR pre-exportados y no requieren exportacion ni cuantizacion local. Se menciona que la validacion previa uso la pila de desarrollo RC1 y que el ejemplo DLStreamer 2026.2.0 paso una prueba de humo separada con el artefacto NF4, el tokenizer IR reconvertido para 2026.2 y `MAX_PROMPT_LEN=4096`; una compilacion nativa de DLStreamer 2026.2.0 con OpenVINO 2026.4.1 tambien paso con el tokenizer IR original y el mismo limite de prompt.

## Capacidades

- Generacion de texto libre a partir de imagen o video y un prompt en lenguaje natural.
- Comprension de video multifotograma nativa (multi-frame video understanding).
- Razonamiento sobre graficos (chart reasoning) y comprension de documentos.
- Descripcion continua de escenas de video: vehiculos, peatones, flujo de trafico.
- Preguntas y respuestas visuales conversacionales sobre flujos de camara en directo.
- Deteccion y descripcion automatica de eventos anormales en escenas de calle (segun los casos de uso listados en la model card).
- Soporte de inferencia en CPU, GPU y NPU mediante OpenVINO GenAI; CPU y GPU mediante DLStreamer.
- Capacidades de tool calling, agentes o modo de razonamiento explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Vigilancia de ciudad inteligente: el modelo recibe el flujo de una camara de trafico y un prompt en lenguaje natural y genera subtitulos continuos describiendo vehiculos, peatones y flujo de trafico, superpuestos sobre los fotogramas del video.
- Triaje y monitorizacion de incidentes: descripcion automatica de eventos anormales en escenas de calle para priorizar la intervencion de operadores humanos.
- Analisis de trafico: registro multimodal de densidad de vehiculos, flujo de peatones y actividad en pasos de cebra, util para informes y analitica urbana.
- Asistencia a operadores: preguntas y respuestas visuales conversacionales sobre flujos de camara en directo, permitiendo al operador consultar el contenido de una escena sin revisar el video manualmente.
- Despliegue en el borde con NPU: uso del artefacto NF4 en dispositivos Intel con NPU para inferencia local sin depender de la nube, con OpenVINO GenAI.
- Integracion en pipelines de video con DLStreamer: procesamiento del mismo video de ejemplo (Pexels smart-city street video) con superposicion de subtitulos sobre los fotogramas, como base para pipelines de analitica de video en produccion.
- Comprension de documentos y graficos: el modelo base soporta razonamiento sobre graficos y comprension de documentos, aplicable a extraccion de informacion de imagenes tecnicas o informes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada (el artefacto esta cuantizado a INT4 para CPU/GPU y NF4 para NPU, lo que reduce el consumo de memoria frente al modelo en precision completa, pero no se indican cifras).
- GPU recomendadas: no se especifican modelos concretos; la model card indica soporte generico de GPU mediante OpenVINO GenAI y DLStreamer.
- Soporte en NPU: si, mediante el artefacto NF4 separado (`OpenVINO/Phi-3.5-vision-instruct-nf4-ov`) y OpenVINO GenAI; DLStreamer no anade soporte NPU en este ejemplo.
- Cabe en GPU de consumo: no disponible (no se especifican modelos de GPU de consumo).
- Opciones de despliegue: OpenVINO GenAI (CPU, GPU, NPU) y DLStreamer (CPU, GPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisitos de software: Python 3.11+, FFmpeg (para transcodificar el video de muestra), OpenVINO GenAI y DLStreamer Ubuntu (con drivers de dispositivo y dependencias Python).
- Prueba de humo NPU con DLStreamer 2026.2.0: paso con el artefacto NF4, tokenizer IR reconvertido y `MAX_PROMPT_LEN=4096`; tambien paso con compilacion nativa DLStreamer 2026.2.0 + OpenVINO 2026.4.1 y tokenizer IR original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| open-edge-platform/phi-3.5-vision-instruct-int4-ov-dls | no disponible | no disponible (`MAX_PROMPT_LEN=4096` en ejemplo DLStreamer) | MIT | OpenVINO IR (INT4/NF4) | Distribucion edge de Intel con ejemplos DLStreamer y OpenVINO GenAI |
| microsoft/Phi-3.5-vision-instruct | no disponible | no disponible | MIT (modelo base) | PyTorch/Transformers | Modelo base original de Microsoft; requiere exportacion y cuantizacion local |
| OpenVINO/Phi-3.5-vision-instruct-int4-ov | no disponible | no disponible | MIT | OpenVINO IR (INT4) | IR INT4 de referencia para CPU/GPU, sin los scripts de ejemplo de DLStreamer |
| OpenVINO/Phi-3.5-vision-instruct-nf4-ov | no disponible | no disponible | MIT | OpenVINO IR (NF4) | IR NF4 optimizado para NPU |

## Limitaciones y advertencias

- Idioma: solo ingles (`en`); no se declara soporte multilingue en este artefacto.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta en la model card; al ser un modelo generativo de descripcion visual, debe validarse en produccion.
- Restricciones de licencia: licencia MIT, lo que permite uso comercial con atribucion; consultar el archivo LICENSE del repositorio.
- DLStreamer no soporta NPU en este ejemplo; el soporte NPU es exclusivo de OpenVINO GenAI con el artefacto NF4.
- La validacion previa uso la pila de desarrollo RC1; conviene verificar compatibilidad con las versiones estables de OpenVINO GenAI y DLStreamer.
- El ejemplo DLStreamer requiere `pipeline-config=MAX_PROMPT_LEN=4096` para funcionar con el artefacto NF4.
- El tamano del repositorio aparece como 0.0 GB en los metadatos de Hugging Face; los pesos se descargan mediante el script `export_and_quantize.sh` desde los repositorios OpenVINO correspondientes.
- No se proporcionan datos de benchmarks, latencia, throughput ni requisitos exactos de VRAM; cualquier decision de despliegue debe basarse en mediciones propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/open-edge-platform/phi-3.5-vision-instruct-int4-ov-dls
- Repositorio de ejemplo (sample): https://huggingface.co/open-edge-platform/phi-3.5-vision-instruct-int4-ov-dls-sample
- Modelo base: https://huggingface.co/microsoft/Phi-3.5-vision-instruct
- IR INT4 (CPU/GPU): https://huggingface.co/OpenVINO/Phi-3.5-vision-instruct-int4-ov
- IR NF4 (NPU): https://huggingface.co/OpenVINO/Phi-3.5-vision-instruct-nf4-ov
- Guia de instalacion de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guia de instalacion de DLStreamer Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Inferencia con OpenVINO GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- FFmpeg: https://ffmpeg.org/
