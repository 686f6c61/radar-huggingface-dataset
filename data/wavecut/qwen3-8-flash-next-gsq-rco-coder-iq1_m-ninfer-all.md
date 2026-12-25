# WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-NInfer-all

## Resumen

Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-NInfer-all es una conversión en formato NInfer v4, realizada por WaveCut, del build GSQ-RCO Coder que ISTA-DASLab derivó de Qwen3.8-Flash-Next (modelo MoE multimodal de Qwen). La variante combina poda de expertos enrutados (se conservan 256 de los 512 expertos por capa, seleccionados por su utilidad para código, uso agéntico de herramientas, visión y razonamiento espacial) con almacenamiento de pesos a unos 3,5 bits por peso, lo que arroja una media efectiva de 1,89 bits por parámetro del modelo original.

El paquete integra en un único archivo el modelo de texto con torre de visión, el drafter DFlash2 de incoai y un bloque MTP de decodificación especulativa. Su objetivo es ejecutar un modelo MoE grande en una sola GPU de 24 GB manteniendo los expertos en memoria de host o en disco, una técnica de offloading selectivo que reduce drásticamente el requisito de VRAM a costa de ancho de banda de CPU/PCIe.

Es relevante ahora porque el formato IQ1_M agresivo con poda de expertos permite inferencia local de un modelo de la clase Qwen3.8-Flash en hardware de consumo, y porque el runtime NInfer-all aporta decodificación especulativa (DFlash2 + MTP) y una tabla n-gram FP8 auxiliar para reducir la penalización de latencia derivada del offloading.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (texto + torre de visión), con poda de expertos y cuantización mixta GSQ-RCO |
| Parámetros totales | No disponible (el repo ocupa 66,0 GB; el archivo NInfer v4 pesa 30,75 GiB) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible en la model card; los ejemplos de ejecución usan `--max-context 32768` |
| Tipos de cuantización | IQ1_M nominal (1,89 bits/parámetro efectivos), expertos a ~3,5 bits/peso, cuantización mixta GSQ-RCO, tabla n-gram FP8, drafter Q4_0, MTP shared-Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Qwen-Community-License-1.0 (`license: other`) |
| Formato de pesos | NInfer v4 (`.ninfer`), derivado de GGUF |

## Arquitectura y entrenamiento

El modelo origen es Qwen3.8-Flash-Next, un transformer de mezcla de expertos con 512 expertos enrutados por capa y capacidades de visión (pipeline `image-text-to-text`). ISTA-DASLab aplicó un proceso GSQ-RCO que retiene 256 expertos por capa —los relevantes para código, uso agéntico de herramientas, visión y razonamiento espacial— y los almacena con cuantización mixta a ~3,5 bits por peso. WaveCut realiza la conversión a NInfer v4 e incorpora tres componentes de aceleración: el drafter DFlash2 de incoai (en GGUF Q4_0 de nazeshinjite), un bloque MTP shared-Q8_0 de Unsloth y una tabla n-gram FP8 externa (Edge0-ngram-table-FP8, 48,38 GiB) necesaria para el runtime.

No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en esta ficha. ISTA-DASLab reporta para su segundo build (octubre de 2026) menos bucles repetitivos y mejores puntuaciones de código respecto al primer build; los archivos v3 se conservan en el repositorio exclusivamente por compatibilidad con lanzadores antiguos.

## Capacidades

- Generación de texto y razonamiento de propósito general.
- Generación y comprensión de código, con especialización declarada del proceso de poda en tareas de programación.
- Uso agéntico de herramientas (tool calling / function calling) y razonamiento multi-paso.
- Comprensión de imágenes y razonamiento espacial mediante torre de visión integrada.
- Decodificación especulativa con drafter DFlash2 y bloque MTP para acelerar la generación.
- Capacidad multilingüe: no disponible (no se documentan idiomas soportados).
- Modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación local: el modelo puede autocompletar, refactorizar y explicar código en una estación de trabajo con una única GPU de 24 GB, manteniendo los expertos en RAM de host o en disco.
- Agentes autónomos con tool calling: al soportar function calling y razonamiento multi-paso, es adecuado para pipelines de agentes que encadenan llamadas a APIs y herramientas en entornos locales sin coste de API.
- Revisión de código asistida en CI/CD: integrado detrás de un servidor NInfer, puede analizar diffs y sugerir correcciones antes del merge, con el contexto configurado a 32K tokens.
- Análisis de capturas de pantalla y diagramas: la torre de visión permite interpretar interfaces, diagramas de arquitectura o gráficos de error en flujos de depuración.
- Generación de código a partir de especificaciones con imagen: por ejemplo, convertir un mockup o diagrama UML en esqueleto de código merced a la entrada image-text-to-text.
- Experimentación en investigación sobre cuantización extrema: el paquete sirve como banco de pruebas para estudiar el impacto de IQ1_M con poda de expertos en calidad de código y alucinación.
- Despliegue en entornos con VRAM limitada: el modo `--expert-residency disk` permite ejecutar el modelo con menos RAM de host, útil en máquinas con poca memoria pero SSD rápido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona mejoras cualitativas de ISTA-DASLab en el segundo build (menos bucles, mayores puntuaciones de código) pero no incluye cifras de MMLU, HumanEval, GSM8K ni de otros conjuntos.

## Requisitos de hardware

- VRAM estimada: el modelo está diseñado para una sola GPU NVIDIA de 24 GB; con `--expert-residency host` se reservan aproximadamente 25,1 GB de memoria de host para fijar los expertos en RAM, manteniendo en GPU los más usados.
- Modo alternativo: `--expert-residency disk` reduce el uso de RAM de host, pero los expertos se leen del archivo, lo que aumenta la latencia.
- GPU recomendadas: no hay una lista oficial; el requisito declarado es una GPU NVIDIA de 24 GB (por ejemplo, RTX 3090, RTX 4090, RTX A5000 o L4/L40S con memoria suficiente). El runtime es CUDA (imagen Docker `cuda13.4`).
- Cabida en GPU de consumo: sí, en tarjetas de 24 GB con offloading de expertos a host o disco.
- Opciones de despliegue: NInfer-all (runtime obligatorio, versión 2026-12-17.1 o posterior para leer archivos v4; verificado con 2026-12-24.3), binarios para Linux y Windows, imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`. No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Dependencia adicional obligatoria: la tabla n-gram FP8 Edge0-ngram-table-FP8-NInfer-all (48,38 GiB) debe descargarse aparte y pasarse con `--ngram-table`.
- Latencia y throughput: no disponibles. La decodificación especulativa (DFlash2 + MTP) está orientada a mitigar la penalización de latencia del offloading.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-NInfer-all (esta ficha) | No disponible (repo 66 GB, archivo 30,75 GiB) | No disponible (ejemplos a 32K) | Sin benchmarks publicados | Qwen-Community-License-1.0 | Hugging Face, runtime NInfer-all |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF (base de esta conversión) | Misma base GSQ-RCO | No disponible | Sin benchmarks publicados | No disponible en la información | Hugging Face, formato GGUF |
| incoai/Qwen3.8-Flash-Next-DFlash2 (drafter) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Qwen/Qwen3.8-Flash-Next (modelo original) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

La comparativa entre alternativas equivalentes no está disponible con datos verificables en esta información; el elemento diferencial de esta ficha es el empaquetado en un solo archivo NInfer con drafter y MTP incluidos y el requisito de 24 GB de VRAM mediante offloading.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: la propia model card señala que el primer build presentaba bucles y puntuaciones de código inferiores; el segundo build reduce dichos bucles, pero la cuantización a 1,89 bits efectivos introduce degradación de calidad no cuantificada.
- La poda descarta 256 de los 512 expertos por capa, lo que puede penalizar dominios fuera de código, uso agéntico, visión y razonamiento espacial.
- Restricción de licencia: Qwen-Community-License-1.0 no es una licencia de código abierto permisiva estándar; es necesario revisar `LICENSE` para uso comercial.
- Compatibilidad de runtime restringida: el archivo `.ninfer` v4 solo lo lee NInfer-all 2026-12-17.1 o posterior; no funciona con herramientas GGUF estándar.
- Verificar la versión del archivo: `Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-ninfer-v3.ninfer` procede del primer build de ISTA-DASLab y no debe confundirse con `ninferall-v4.ninfer`.
- Requisito de almacenamiento y memoria significativo: ~30,75 GiB del modelo más 48,38 GiB de la tabla n-gram, además de hasta ~25,1 GB de RAM de host en modo `host`.
- Idiomas soportados no especificados en la documentación.
- Longitud máxima de contexto no especificada fuera de los ejemplos de configuración (32.768 tokens).

## Enlaces

- Hugging Face del modelo: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Coder-IQ1_M-NInfer-all
- Modelo base GGUF (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-Coder-GGUF
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Drafter DFlash2 (incoai): https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Drafter DFlash2 en Q4_0 GGUF (nazeshinjite): https://huggingface.co/nazeshinjite/Qwen3.8-Flash-Next-DFlash2-GGUF
- MTP shared-Q8_0 (Unsloth): https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Tabla n-gram FP8 requerida: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Guía de configuración de Qwen3.8-Flash-Next en NInfer: https://iamwavecut.github.io/ninfer-all/docs/qwen3-8-flash-next.html
- Contacto del autor: https://selit.ski/#contact
- Referencias arXiv citadas en las etiquetas: arxiv:2604.18556, arxiv:2605.00649
