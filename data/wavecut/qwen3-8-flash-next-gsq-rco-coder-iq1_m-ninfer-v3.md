# WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-NInfer-v3

## Resumen

Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-NInfer-v3 es una conversión al formato propietario NInfer v4 realizada por WaveCut a partir del build GSQ-RCO Coder de ISTA-DASLab, derivado a su vez de Qwen3.8-Flash-Next de Qwen. Se trata de un modelo MoE multimodal (texto e imagen) especializado en código y uso agéntico de herramientas, con poda de expertos enrutados: conserva 256 de los 512 expertos por capa, seleccionados precisamente por su relevancia para código, tool calling, visión y razonamiento espacial. El modelo base mantiene la torre de visión y el modelo se empaqueta junto a un drafter DFlash2 de incoai y un bloque MTP para decodificación especulativa, todo en un único archivo de 30,75 GiB.

El dato más relevante es la compresión: la etiqueta IQ1_M hace referencia a los 1,89 bits por parámetro resultantes respecto al modelo original, aunque ningún tensor se almacena en ese tipo. Los expertos enrutados se guardan a unos 3,5 bits por peso, lo que permite ejecutar el modelo en una única GPU de 24 GB manteniendo los expertos en memoria host o en disco. Esto lo convierte en una opción interesante para entornos con hardware de consumo que quieran un modelo de código multimodal con decodificación especulativa.

El modelo está sujeto a la licencia qwen-community-license-1.0 y su ejecución depende exclusivamente del runtime NInfer-all (versión 2026-12-17.1 o posterior, y 2026-12-24.3 para las comprobaciones publicadas). No es portable a vLLM, llama.cpp ni Ollama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal con torre de visión, drafter DFlash2 y bloque MTP para decodificación especulativa |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (256 de 512 expertos enrutados por capa tras la poda de ISTA-DASLab) |
| Longitud de contexto | 32.768 tokens (valor usado en los comandos de ejemplo `--max-context 32768`) |
| Tipos de cuantización | IQ1_M (etiqueta global de 1,89 bits por parámetro del original), expertos a ~3,5 bits por peso, n-gram table en FP8, MTP en Q8_0 compartido, drafter DFlash2 en Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (campo `license: other`) |
| Formato de pesos | `.ninfer` (formato NInfer v4), empaquetado en un único archivo de 30,75 GiB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) multimodal de Qwen3.8-Flash-Next, con torre de visión para entrada image-text-to-text. ISTA-DASLab aplicó una poda de expertos que elimina la mitad de los 512 expertos enrutados de cada capa (se conservan 256), reteniendo los que contribuyen a código, uso agéntico de herramientas, visión y razonamiento espacial. Los expertos supervivientes se almacenan a aproximadamente 3,5 bits por peso, lo que da lugar a la denominación global IQ1_M (1,89 bits por parámetro respecto al modelo original), aunque ningún tensor usa ese tipo concreto.

Sobre esa base, WaveCut empaqueta tres componentes adicionales: la torre de visión, el drafter DFlash2 de incoai (en cuantización Q4_0 de nazeshinjite) y un bloque MTP de predicción multi-token (Q8_0 compartido de Unsloth). La decodificación especulativa combina ambos bloques de borrador para acelerar la generación. El repositorio ha actualizado los pesos a la segunda compilación de ISTA-DASLab (octubre de 2026), que según el autor reduce el bucle repetitivo y mejora las puntuaciones de código frente a la primera; el archivo `...-ninfer-v3.ninfer` se mantiene por compatibilidad con lanzadores antiguos. No hay información pública en la model card sobre número de tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento general con sesgo claro hacia código.
- Generación y razonamiento sobre código; el ajuste GSQ-RCO Coder selecciona explícitamente expertos orientados a programación.
- Uso agéntico de herramientas (tool calling / function calling) y razonamiento multi-paso.
- Capacidad multimodal image-text-to-text: entrada de imágenes combinada con texto, con torre de visión conservada.
- Razonamiento espacial y visión integrados (los expertos retenidos se eligieron también por estas capacidades).
- Decodificación especulativa mediante DFlash2 y MTP para reducir latencia en inferencia autoregresiva.
- Ejecución en una única GPU de 24 GB con expertos residentes en host o en disco.
- Capacidad multilingüe: no disponible.

## Casos de uso

- Asistente de programación local en estación de trabajo: con 32.768 tokens de contexto y un único archivo de 30,75 GiB, se puede servir en una GPU de 24 GB para autocompletado, revisión y generación de código sin depender de la nube.
- Agentes de código autónomos: la combinación de tool calling, razonamiento multi-paso y expertos orientados a agentic tool use permite ejecutar bucles de agente (leer archivos, aplicar cambios, ejecutar tests) dentro de un runtime local controlado.
- Automatización de pipelines con entrada de imágenes: al ser image-text-to-text, se puede usar para interpretar capturas de pantalla, diagramas de arquitectura o errores de consola y traducirlos a parches de código o diagnósticos.
- Prototipado en hardware de consumo: la residencia híbrida de expertos (host o disco) permite experimentar con un modelo multimodal grande en GPUs de 24 GB, útil para laboratorios y desarrolladores individuales con presupuesto limitado.
- Asistentes de herramientas internas con function calling: el modelo puede actuar como enrutador de llamadas a APIs internas en un backend local, manteniendo los datos dentro de la infraestructura propia.
- Investigación sobre cuantización extrema y poda de MoE: el repositorio es un caso de estudio reproducible de cómo la poda de expertos y la cuantización mixta afectan al rendimiento en código, útil para quienes trabajan en compresión de modelos.
- Inferencia con decodificación especulativa de bajo coste: los bloques DFlash2 y MTP permiten evaluar técnicas de borrador integradas en un despliegue NInfer sin ingeniería adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona cualitativamente que ISTA-DASLab reporta "menos bucle repetitivo y puntuaciones de código más altas" para la segunda compilación de pesos, pero no aporta cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: 24 GB con los expertos enrutados en memoria host o en disco (la model card indica explícitamente que el modelo corre en una única tarjeta de 24 GB en esa configuración).
- Memoria host: aproximadamente 25,1 GB adicionales si se fija la residencia de expertos en RAM (`--expert-residency host`); con `--expert-residency disk` la huella en RAM es menor, a costa de latencia.
- GPU recomendadas: NVIDIA con CUDA 13.4 y al menos 24 GB de VRAM. El runtime requiere CUDA; la imagen Docker de referencia es `ghcr.io/iamwavecut/ninfer-all:cuda13.4`.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB (categoría RTX 4090 / RTX 3090) siempre que se use residencia host o disco para los expertos. No cabe, en principio, en tarjetas de 16 GB o menos según los requisitos anunciados.
- Opciones de despliegue: exclusivamente NInfer-all 2026-12-17.1 o posterior (para leer archivos v4); 2026-12-24.3 es la versión que pasó las comprobaciones publicadas. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El uso de decodificación especulativa (DFlash2 y MTP) está orientado a mejorar la latencia, pero no se publican cifras.
- Dependencia adicional: se requiere la tabla n-gram `Edge0-ngram-table-FP8` (48,38 GiB) en el mismo directorio de modelos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut Qwen3.8-Flash-Next-GSQ-RCO-Coder IQ1_M NInfer v3 (este) | no disponible (MoE podado, 256/512 expertos por capa) | 32.768 | `.ninfer`, solo NInfer-all | qwen-community-license-1.0 | Hugging Face, 5.182 descargas |
| ISTA-DASLab Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF | no disponible (mismo MoE podado) | no disponible | GGUF | no disponible en la información | Hugging Face |
| incoai Qwen3.8-Flash-Next-DFlash2 | drafter (no es un modelo completo) | no disponible | GGUF (Q4_0) | no disponible | Hugging Face |
| Unsloth Qwen3.8-Flash-Next-GGUF | no disponible | no disponible | GGUF (Q8_0, MTP) | no disponible | Hugging Face |

La comparativa directa con modelos de la misma categoría (MoE multimodal para código en cuantización extrema) no está disponible con datos verificables en la información proporcionada. La diferencia clave frente a los GGUFs del modelo base es el formato propietario `.ninfer` y la dependencia de un runtime concreto; los GGUFs de ISTA-DASLab y Unsloth son, por tanto, la alternativa natural si se necesita compatibilidad con llama.cpp.

## Limitaciones y advertencias

- Dependencia total del runtime NInfer-all: no se puede cargar en vLLM, llama.cpp, Ollama ni TGI, ni es portable a formatos estándar.
- La tabla n-gram `Edge0-ngram-table-FP8` (48,38 GiB) es requerida y ocupa casi el doble que el propio modelo.
- El nombre IQ1_M refleja una media de 1,89 bits por parámetro respecto al original, pero los expertos reales están a ~3,5 bits; es una cuantización agresiva con riesgo de degradación en tareas no cubiertas por el sesgo del coder.
- La poda elimina 256 de los 512 expertos por capa: las capacidades fuera de código, tool calling, visión y razonamiento espacial pueden estar deterioradas.
- Riesgo de bucle repetitivo: el autor documenta que la primera compilación de pesos lo tenía y la segunda lo reduce; conviene usar la versión v4 más reciente y desconfiar del archivo `ninfer-v3.ninfer` heredado.
- El reparto de expertos en host o disco introduce latencia adicional dependiente del ancho de banda PCIe y del disco SSD; el rendimiento real puede degradarse notablemente en configuraciones de disco lento.
- Uso comercial sujeto a la qwen-community-license-1.0: hay que revisar sus términos antes de desplegar en producción.
- El contexto máximo verificado en los ejemplos es de 32.768 tokens; no hay datos sobre degradación de calidad a contextos más largos.
- El autor pide patrocinio para pagar los alquileres de GPU que usa para el desarrollo y las comprobaciones; no es una garantía de soporte a largo plazo del runtime.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-NInfer-v3
- Modelo base GGUF (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF
- Revisión concreta de los GGUFs base: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF/tree/9f47b00b7e93105076cd26ec6bb67c5c2db96d04
- Modelo Qwen3.8-Flash-Next original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Drafter DFlash2 de incoai: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Drafter DFlash2 en GGUF Q4_0 de nazeshinjite: https://huggingface.co/nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF
- MTP en GGUF Q8_0 compartido de Unsloth: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF/tree/766911a6b7369840a91dbcd95f9f997acaab6cd6/MTP
- Pesos NInfer v4: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-NInfer-all/blob/main/Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-ninferall-v4.ninfer
- Tabla n-gram FP8 requerida: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Runtime NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Release 2026-12-24.3 de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-24.3
- Últimas releases: https://github.com/iamwavecut/ninfer-all/releases/latest
- Guía de configuración para Qwen3.8-Flash-Next: https://iamwavecut.github.io/ninfer-all/docs/qwen3-8-flash-next.html
- Artículo arXiv 2604.18556 (referenciado en las etiquetas): https://arxiv.org/abs/2604.18556
- Artículo arXiv 2605.00649 (referenciado en las etiquetas): https://arxiv.org/abs/2605.00649
