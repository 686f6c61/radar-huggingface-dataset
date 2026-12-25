# WaveCut/NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer-all

## Resumen

NemoChonk Nano 95B-A7B Preview MXFP4 para NInfer-all es una conversión del modelo NemoChonk Nano 95B-A7B Preview, un modelo multimodal de tipo mezcla de expertos (MoE) de 95,2B parámetros totales y 6,7B parámetros activos por token, desarrollado conjuntamente por Mistral AI y NVIDIA y publicado bajo la licencia mistral-5-ecosystem-open-weight-license. WaveCut distribuye esta conversión en formato nativo del motor de inferencia NInfer v4, preservando los expertos enrutados en precisión MXFP4 original.

El modelo resuelve la necesidad de ejecutar un MoE de gran tamaño con capacidades image-text-to-text en una única GPU NVIDIA, mediante un formato de pesos optimizado que mantiene la cuantización de 4 bits en los expertos y reduce el peso en disco a 56,91 GiB. Es relevante ahora porque combina una arquitectura MoE de última generación con un runtime especializado (NInfer-all) que permite residencia de expertos en RAM del host o en disco, ampliando el acceso a modelos de 95B a hardware de consumo y servidores con una sola GPU.

La ficha se centra en esta conversión concreta, no en el modelo original de Mistral AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con codificador de imagen Pixtral y borrador MTP |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B por token |
| Longitud de contexto | 65.536 tokens por defecto; hasta 1.048.576 en modo documento largo |
| Tipos de cuantizacion | MXFP4 en expertos enrutados; MXFP8 (E4M3) en 112 matrices con escala por cada 32 valores; BF16/FP32 sin cambios en el resto; Q4_0 en la matriz de salida del borrador MTP |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `other`) |
| Formato de pesos | `.ninfer` (NInfer v4), 56,91 GiB; el repositorio completo ocupa 312,3 GB |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE de 95,2B parámetros con 6,7B activados por token, coentrenado por Mistral AI y NVIDIA, con modalidad image-text-to-text. Incorpora el codificador de imagen Pixtral para entrada visual, un tokenizador Tekken v15 y un borrador MTP (multi-token prediction) que actúa como mecanismo de decodificación especulativa. La conversión de WaveCut preserva los códigos MXFP4 originales y su escala E8M0 en cada bloque de expertos, reordena los nibbles empaquetados para el motor NInfer, y almacena como MXFP8 las 112 matrices que en el checkpoint de Mistral tienen una escala por cada 32 valores. Los tensores BF16 y FP32 restantes conservan su precisión; las matrices BF16 densas con bloques de 256 valores se almacenan a 12 bits por valor.

No se han publicado en la información disponible detalles sobre la composición del dataset de entrenamiento, el número de tokens vistos durante el preentrenamiento ni sobre fases de RLHF o DPO. La model card incluye la plantilla de chat con los formatos v15 de tool calls y respuestas de mistral-common.

## Capacidades

- Generación de texto multimodal: el pipeline es image-text-to-text, con codificador de imagen Pixtral integrado.
- Razonamiento y modo de pensamiento: la CLI expone `--reasoning-effort` (por ejemplo, `low`), lo que indica soporte de modo de razonamiento configurable.
- Predicción multi-token (MTP): incluye un borrador MTP con la matriz de salida copiada en Q4_0 para decodificación especulativa.
- Tool calling y function calling: la plantilla de chat soporta los formatos v15 de llamadas a herramientas de mistral-common.
- Servidor compatible con API de OpenAI y Anthropic mediante `ninfer-serve`.
- Capacidad de contexto extendido: hasta 65.536 tokens por defecto y 1.048.576 en modo documento largo.
- Ejecución con expertos en GPU, en RAM del host o en disco local SSD, con cómputo de expertos siempre en GPU.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno que incluyan imágenes adjuntas (capturas, fotos de producto) gracias al codificador Pixtral y a una ventana de 65.536 tokens, suficiente para hilos largos con historial.
- Análisis de documentos extensos: con contexto de hasta 1.048.576 tokens en modo documento largo, es adecuado para resumir, extraer datos y responder preguntas sobre informes largos o expedientes completos.
- Asistentes con tool calling en producción: la plantilla de chat v15 de mistral-common y el servidor `ninfer-serve` compatible con OpenAI/Anthropic permiten integrar el modelo en agentes que invocan herramientas y APIs externas.
- Generación de código asistida con razonamiento: el parámetro `--reasoning-effort` permite activar modo de razonamiento para tareas de programación y depuración, ajustando coste y latencia según el caso.
- Procesamiento por lotes de imágenes y texto: el formato `.ninfer` de 56,91 GiB permite desplegar el modelo en una única GPU para tareas batch de clasificación o descripción de imágenes a escala.
- Despliegue en entornos con RAM amplia y GPU limitada: el modo `--expert-residency host` mantiene 44,6 GiB de expertos en RAM fijada y solo 5,6 GiB de pesos de texto fijos en GPU, habilitando el modelo en equipos con poca VRAM pero mucha memoria del sistema.
- Despliegue en equipos con almacenamiento rápido: el modo `--expert-residency disk` en un SSD local permite ejecutar el modelo en máquinas sin RAM suficiente para los 44,6 GiB de expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una tabla de "Tested setup" con tiempos de petición por GPU y modo de residencia de expertos, pero el contenido de esa tabla está truncado en la información proporcionada.

Datos de memoria y configuración sí disponibles:

| Configuración | GPU (pesos de texto fijos) | RAM del host (expertos) | Disco |
|---|---|---|---|
| Expertos en GPU | 51,7 GiB | No aplica | No aplica |
| `--expert-residency host` | ~5,6 GiB | 44,6 GiB fijados | No aplica |
| `--expert-residency disk` | ~5,6 GiB | Menor que en modo host | SSD local rápido |

Además, la tabla de pruebas documenta peticiones greedy con 128 tokens nuevos, contexto de 65.536 tokens y de 1.048.576 para el documento de un millón de tokens.

## Requisitos de hardware

- VRAM: 51,7 GiB con todos los expertos en GPU; aproximadamente 5,6 GiB de pesos de texto fijos más espacio para activaciones, caché KV, transferencias de expertos y caché de dispositivo en modo host.
- RAM del host: 44,6 GiB de expertos enrutados fijados en modo `--expert-residency host`, más espacio para el sistema operativo, activaciones y caché KV.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; el runtime distribuye imágenes Docker para CUDA 13.4 y CUDA 12.9 (esta última para Pascal y Volta).
- GPU de consumo: no es posible confirmar compatibilidad porque no se indica en la información disponible.
- Despliegue: exclusivamente NInfer-all 2026-12-18.10 o posterior; las versiones anteriores rechazan el archivo. Disponible como binario para Linux y Windows o como imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (y `cuda12.9` para Pascal y Volta). El servidor `ninfer-serve` expone API compatible con OpenAI y Anthropic en el puerto 8080.
- Latencia y throughput: no disponibles; la tabla de pruebas está truncada en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk Nano 95B-A7B Preview MXFP4 (NInfer-all) | 95,2B | 6,7B | 65.536 (hasta 1.048.576 en modo documento largo) | mistral-5-ecosystem-open-weight-license | Hugging Face, 192.763 descargas |
| NemoChonk Nano 95B-A7B Preview (original Mistral) | 95,2B | 6,7B | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |
| NemoChonk Nano 95B-A7B Uncensored MXFP4 (NInfer-all) | 95,2B | 6,7B | No disponible | No disponible | Hugging Face; variante sin censura con adaptador LoRA de 1,85 MB GGUF |

Rendimiento comparado: no disponible, al no haber métricas publicadas en la información proporcionada.

## Limitaciones y advertencias

- Bloqueo de runtime: el archivo solo funciona con NInfer-all 2026-12-18.10 o posterior; las versiones anteriores lo rechazan. No es compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Licencia: `mistral-5-ecosystem-open-weight-license` (etiqueta `other`). Las restricciones concretas para uso comercial no se detallan en la información disponible y deben consultarse en el archivo LICENSE.md del repositorio.
- Idiomas: la información disponible no especifica qué idiomas soporta el modelo.
- Sesgos y alucinaciones: no se han publicado advertencias al respecto en la información disponible; conviene asumir riesgo de alucinación como en cualquier modelo generativo en producción.
- Tamaño en disco: el repositorio completo ocupa 312,3 GB, aunque el archivo `.ninfer` individual pesa 56,91 GiB.
- Estado preview: el modelo base está marcado como "Preview", por lo que su calidad y soporte pueden cambiar.
- Requisitos de memoria: el modo host necesita 44,6 GiB de RAM fijada, además del sistema operativo, activaciones y caché KV, lo que es un requisito significativo.
- Modelo derivado: esta ficha describe una conversión de terceros (WaveCut) y no la versión oficial de Mistral AI.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer-all
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Pesos NInfer v4: https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-Preview-MXFP4-NInfer-all/blob/main/NemoChonk-Nano-95B-A7B-Preview-MXFP4-ninferall-v4.ninfer
- Variante OpenUncensored: https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-Uncensored-MXFP4-NInfer-all
- Adaptador LoRA OpenUncensored (GGUF, 1,85 MB): https://huggingface.co/WaveCut/NemoChonk-Nano-95B-A7B-OpenUncensored-LoRA-NInfer-all
- Runtime NInfer-all (repositorio): https://github.com/iamwavecut/ninfer-all
- Release NInfer-all 2026-12-18.10: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-18.10
- Guía de configuración para texto, imágenes, MTP y colocación de expertos: https://iamwavecut.github.io/ninfer-all/docs/mistral5.html
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all:cuda13.4 (y `cuda12.9` para Pascal y Volta)
- Contacto para patrocinio: https://selit.ski/#contact
