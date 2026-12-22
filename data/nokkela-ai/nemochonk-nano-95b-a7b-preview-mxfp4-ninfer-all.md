# nokkela-ai/NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer-all

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer-all es una conversión cuantizada en formato MXFP4 del modelo Mistral 5 Nano Preview, un modelo MoE (Mixture of Experts) de 95.200 millones de parámetros totales con 6.700 millones activos por token, desarrollado conjuntamente por Mistral AI y NVIDIA. Esta versión, publicada por nokkela-ai como fork de la conversión original de WaveCut, empaqueta los pesos en el formato propietario NInfer v4 para su ejecución con el motor NInfer-all, que requiere CUDA y está disponible para Linux y Windows.

El modelo está orientado a tareas de imagen-texto (pipeline image-text-to-text), e incluye el codificador de imagen Pixtral, el tokenizador Tekken v15 y un drafter MTP (Multi-Token Prediction) para decodificación especulativa. La cuantización MXFP4 preserva los expertos enrutados en 4 bits con escalas E8M0, mientras que las matrices densas BF16 y los tensores FP32 mantienen su precisión original.

Su relevancia radica en que permite ejecutar un modelo MoE de ~95B en una única GPU NVIDIA con residencia de expertos en RAM del host o en disco, reduciendo el requisito de VRAM a unos 6,3 GiB para pesos fijos de texto, a costa de transferencias de expertos y de depender exclusivamente del runtime NInfer-all.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con codificador de imagen Pixtral y drafter MTP |
| Parametros totales | 95.2B |
| Parametros activos | 6.7B por token |
| Longitud de contexto | Hasta 65.536 tokens en pruebas publicadas (contexto máximo del modelo base no disponible) |
| Tipos de cuantizacion | MXFP4 para expertos enrutados; BF16/FP32 para tensores densos; Q4_0 para la copia de la matriz de salida del drafter MTP |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | NInfer v4 (.ninfer), 57.79 GiB; repo total 61.1 GB |

## Arquitectura y entrenamiento

El modelo base es un MoE de 95.2B parámetros con 6.7B activos por token, preentrenado conjuntamente por Mistral AI y NVIDIA. La arquitectura combina un transformer con capas de expertos enrutados (routing por token) y un codificador de visión Pixtral que habilita la entrada multimodal imagen-texto. Incluye además un drafter MTP (Multi-Token Prediction) que actúa como mecanismo de decodificación especulativa, con una copia Q4_0 de la matriz de salida para acelerar la generación.

La conversión a NInfer v4 modifica únicamente el orden de los nibbles empaquetados de los expertos MXFP4 para adaptarlos al motor; cada bloque conserva los 32 códigos de 4 bits originales y su escala E8M0. Las matrices densas BF16 se almacenan con bloques de 256 valores a 12 bits por valor, manteniendo la precisión bit a bit. El paquete incluye el tokenizador Tekken v15, la plantilla de chat con los formatos de tool calls y respuestas de mistral-common v15, y el codificador de imagen Pixtral. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo de esfuerzo de razonamiento configurable (`--reasoning-effort`, con valores como `low`).
- Procesamiento multimodal imagen-texto mediante el codificador Pixtral integrado.
- Tool calling y function calling con los formatos de mistral-common v15.
- Decodificación especulativa mediante drafter MTP incluido en el paquete.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Razonamiento multi-paso y uso en agentes: no confirmado explícitamente en la información disponible.

## Casos de uso

- Inferencia multimodal en una sola GPU de consumo o workstation: el modelo puede ejecutarse en una RTX PRO 6000 Blackwell con residencia de expertos en RAM del host (44,6 GiB en RAM fijada) o en disco SSD, manteniendo solo ~6,3 GiB de pesos fijos de texto en VRAM. Adecuado para entornos con VRAM limitada pero RAM abundante.
- Asistentes de visión para documentos: gracias al codificador Pixtral y a un contexto de hasta 65.536 tokens, el modelo puede procesar documentos largos con imágenes y responder preguntas sobre su contenido en una sola pasada.
- Generación de código con tool calling: la plantilla de chat v15 con formatos de tool calls permite integrar el modelo en pipelines que invocan funciones externas, compiladores o APIs.
- Razonamiento con esfuerzo configurable: el parámetro `--reasoning-effort` permite ajustar el coste computacional según la tarea, útil para entornos donde la latencia importa.
- Investigación sobre cuantización MXFP4 y decodificación especulativa: el paquete es un caso de estudio reproducible de conversión de pesos MoE a 4 bits con preservación de precisión en tensores densos.
- Despliegue en estaciones de trabajo con Windows o Linux: NInfer-all ofrece binarios nativos y una imagen Docker (`ghcr.io/iamwavecut/ninfer-all`), lo que facilita la puesta en marcha sin infraestructura de servidor dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona pruebas en una RTX PRO 6000 Blackwell Workstation Edition a 600 W con contexto de 65.536 tokens y 128 tokens nuevos, pero los resultados numéricos de esas pruebas no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: ~6,3 GiB para pesos fijos de texto con expertos en RAM del host; 52,4 GiB si todos los expertos residen en GPU.
- RAM del sistema: ~44,6 GiB adicionales en modo `--expert-residency host`; alternativa con `--expert-residency disk` sobre SSD local rápido.
- GPU probada: RTX PRO 6000 Blackwell Workstation Edition a 600 W por defecto.
- GPU de consumo: no se confirma compatibilidad con GPUs de consumo en la información disponible; el requisito de CUDA y el tamaño del modelo sugieren GPUs de gama alta o workstation.
- Opciones de despliegue: exclusivamente NInfer-all 2026-12-18.7 o posterior (binarios Linux/Windows o imagen Docker `ghcr.io/iamwavecut/ninfer-all`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer-all | 95.2B totales / 6.7B activos | Hasta 65.536 en pruebas | mistral-5-ecosystem-open-weight-license | NInfer v4 (.ninfer) | Requiere NInfer-all; fork de WaveCut |
| NemoChonk-Nano-95B-A7B-Preview (Mistral AI) | 95.2B totales / 6.7B activos | No disponible | mistral-5-ecosystem-open-weight-license | Safetensors MXFP4 | Pesos originales, tokenizador Tekken |
| NemoChonk-Nano-95B-A7B-Uncensored-MXFP4-NInfer-all | 95.2B totales / 6.7B activos | No disponible | No disponible | NInfer v4 | Variante sin censura del mismo paquete |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Dependencia exclusiva del runtime NInfer-all: el formato `.ninfer` no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y la integración en infraestructuras estándar.
- Requisito de versión mínima: NInfer-all 2026-12-18.7 o posterior; versiones anteriores no cargarán el archivo.
- Requisitos de memoria: aunque la VRAM fija es baja (~6,3 GiB), el modo host exige ~44,6 GiB de RAM fijada más espacio para el sistema operativo, activaciones, caché KV, transferencias de expertos y caché de dispositivo.
- Licencia restrictiva: `mistral-5-ecosystem-open-weight-license` (other), con condiciones específicas que deben revisarse antes de uso comercial.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación: no evaluado en la información disponible; como todo modelo generativo, requiere validación en producción.
- Sesgos: no documentados en la información proporcionada.
- Es una versión Preview: el modelo base está marcado como preview, lo que implica posible inestabilidad o cambios en versiones futuras.
- Fork de terceros: publicado por nokkela-ai a partir de la conversión de WaveCut; no es una publicación oficial de Mistral AI ni de NVIDIA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nokkela-ai/NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer-all
- Conversión original (WaveCut): https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer-all
- Pesos originales Mistral AI: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante OpenUncensored: https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-Uncensored-MXFP4-NInfer-all
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Guía de configuración para Nano: https://iamwavecut.github.io/ninfer-all/docs/mistral5.html
- Contacto del autor: https://selit.ski/#contact
