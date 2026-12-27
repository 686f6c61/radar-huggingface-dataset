# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-GGUF

## Resumen
NVIDIA-Nemotron-3-Nano-30B-A3B GGUF es una cuantización en formato GGUF (concretamente un Q4_K_M de 22,422 GB) del modelo NVIDIA Nemotron-3 Nano 30B-A3B-BF16, desarrollado por NVIDIA Corporation y empaquetada por Xylolabs para su uso con llama.cpp. El modelo original es un LLM entrenado desde cero, con arquitectura híbrida basada en Mamba2 (según las etiquetas del repositorio), diseñado como modelo unificado para tareas de razonamiento y no razonamiento, con 31.577.940.288 parámetros totales y aproximadamente 3B parámetros activos (indicado por el sufijo A3B), lo que sugiere una arquitectura de mezcla de expertos (MoE) o similar de activación dispersa.

La relevancia de esta publicación radica en que ofrece una alternativa de despliegue local optimizada: según la model card, su divergencia KL es inferior a la del Q4_K_M de ggml-org del mismo tamaño tanto en WikiText-2 como en texto reservado (0,0093 frente a 0,0099 en WikiText-2; 0,0114 frente a 0,0119 en held-out), lo que se traduce en una mayor fidelidad respecto al modelo BF16 original. El repositorio ocupa 22,5 GB y admite ejecución directa con `llama-cli` mediante `--hf`, lo que simplifica su prueba en hardware de consumo y estaciones de trabajo con GPU.

Los idiomas declarados en los metadatos del Hub son inglés y coreano (en, ko), la licencia es la NVIDIA Nemotron Open Model License y el modelo está etiquetado como `text-generation` con capacidades conversacionales y compatibilidad con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida basada en Mamba2 (etiqueta `mamba2`); probablemente MoE por el sufijo A3B |
| Parametros totales | 31.577.940.288 (metadatos del Hub) |
| Parametros activos | No disponible (el sufijo "A3B" sugiere ~3B activos, dato no confirmado en la informacion proporcionada) |
| Longitud de contexto | No disponible en la model card; el ejemplo de ejecución usa `-c 8192` y se menciona soporte de 32K con offload parcial o completo |
| Tipos de cuantizacion | GGUF Q4_K_M (22,422 GB); otros tipos no indicados |
| Idiomas soportados | Inglés y coreano (en, ko según metadatos del Hub; la model card solo lista en) |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | GGUF (llama.cpp); modelo base en BF16 (safetensors) |

## Arquitectura y entrenamiento
El modelo base NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 es un LLM entrenado desde cero por NVIDIA Corporation entre septiembre y diciembre de 2025. Las etiquetas del repositorio indican una arquitectura híbrida con componentes Mamba2, combinada con mecanismos de atención propios de los transformers modernos. El sufijo "A3B" del nombre apunta a activación dispersa de aproximadamente 3.000 millones de parámetros sobre un total de 31.577.940.288, lo que encaja con un diseño de mezcla de expertos (MoE), aunque la model card disponible no detalla la configuración exacta de expertos ni el número de capas.

El modelo está diseñado como un modelo unificado para razonamiento y no razonamiento: genera primero una traza de razonamiento y después la respuesta final, y este comportamiento se puede configurar mediante un flag en la plantilla de chat para desactivar las trazas intermedias. Las fechas de corte de datos son el 25 de junio de 2025 para el preentrenamiento y el 28 de noviembre de 2025 para el postentrenamiento. Los conjuntos de datos de preentrenamiento y postentrenamiento están publicados por NVIDIA en colecciones de Hugging Face. No se detalla en la información disponible si hubo RLHF o DPO, ni el número exacto de tokens de entrenamiento.

La versión GGUF de Xylolabs es una cuantización Q4_K_M de 22,422 GB obtenida con el método imatrix (etiqueta `imatrix`). Según la model card, su divergencia KL es inferior a la del Q4_K_M de ggml-org del mismo tamaño en ambos conjuntos evaluados, lo que indica una reconstrucción más fiel del modelo BF16. La build fue reemplazada el 4 de diciembre de 2026 por los pesos actuales de 22,42 GB.

## Capacidades
- Generación de texto conversacional y multimodalidad textual (pipeline `text-generation`), con soporte para diálogo multi-turno.
- Modo de razonamiento configurable: el modelo puede generar una traza de razonamiento antes de la respuesta final, o responder directamente sin trazas si se ajusta la plantilla de chat.
- Modelo unificado para tareas de razonamiento y no razonamiento, según la descripción del modelo base.
- Soporte multilingüe limitado a inglés y coreano según los metadatos del Hub.
- Ejecución compatible con llama.cpp (build cd959ba o posterior) y con endpoints (etiqueta `endpoints_compatible`).
- Capacidades de agente según el quickstart de la model card, que propone lanzar el modelo desde un agente de programación con el prompt indicado; no se detallan más capacidades de tool calling o function calling.
- Capacidades de visión, audio y generación de código o matemáticas: no disponibles en la información proporcionada.

## Casos de uso
- Despliegue local en estaciones de trabajo con GPU de 24-32 GB: la cuantización Q4_K_M permite ejecutar el modelo con llama.cpp en un contexto de 8K con offload completo (99 capas en GPU, según el ejemplo `-ngl 99`) y en 32K con offload parcial en 24 GB o completo en 32 GB, lo que lo hace adecuado para prototipos y uso personal.
- Asistentes conversacionales de ámbito doméstico o interno: el modelo admite conversaciones multi-turno y la etiqueta `conversational`, por lo que se puede emplear en interfaces de chat con plantilla Jinja (`--jinja`) sin depender de APIs externas.
- Sustitución de cuantizaciones menos fieles en pipelines existentes: con un KL de 0,0093 en WikiText-2 y un 95,5% de acuerdo Top-1 frente al BF16, los equipos que ya usan el GGUF de ggml-org pueden cambiar a esta versión sin ajustar prompts ni evaluaciones.
- Evaluación y benchmarking de modelos localmente: el soporte de endpoints y llama.cpp facilita integrar el modelo en arneses de evaluación propios (por ejemplo, comparar trazas de razonamiento con y sin modo de razonamiento activado mediante la plantilla de chat).
- Aplicaciones multilingües inglés-coreano: aunque el vocabulario cubierto es reducido, el modelo declara soporte para ambos idiomas y puede usarse en tareas de traducción o atención al cliente, en un ámbito bilingüe entre esos dos idiomas.
- Investigación en arquitecturas híbridas Mamba2: al tratarse de un modelo con componentes Mamba2 y de pesos abiertos (bajo la licencia de NVIDIA), resulta útil para experimentar con arquitecturas de estado espacial y comparar su comportamiento frente a transformers clásicos de tamaño similar.
- Automatización de flujos de programación mediante agentes: el quickstart de la model card propone lanzar el modelo desde un agente de código; esto encaja con tareas de generación y revisión de código asistida en local, siempre que el contexto requerido se mantenga dentro de las ventanas prácticas.

## Benchmarks y rendimiento
Los únicos datos de benchmarks publicados en la información disponible corresponden a la fidelidad de la cuantización frente al BF16, medidos con WikiText-2 y un conjunto de texto reservado (held-out):

| Métrica | Xylolabs Q4_K_M | ggml-org Q4_K_M |
|---|---:|---:|
| Tamaño (GB) | 22,422 | 22,422 |
| WikiText-2 KL | 0,0093 | 0,0099 |
| WikiText-2 Top-1 | 95,5% | 95,3% |
| Held-out KL | 0,0114 | 0,0119 |
| Held-out Top-1 | 95,4% | 95,0% |

Un KL menor indica una coincidencia más cercana con el GGUF BF16; Top-1 es la frecuencia con la que ambos eligen el mismo token. La model card del modelo base Nemotron-3-Nano-30B-A3B-BF16 incluye un gráfico de precisión (`accuracy_chart.png`), pero los valores numéricos no están disponibles en el texto proporcionado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada: el archivo Q4_K_M pesa 22,422 GB, por lo que la inferencia requiere al menos ~24 GB de VRAM para contexto corto con offload completo; para contexto de 32K hacen falta ~32 GB si se hace offload completo.
- GPU recomendadas: el rango práctico abarca GPUs de 24 GB (por ejemplo, RTX 4090 en offload parcial para 32K) y de 32 GB o más (tipo A100 40 GB, H100 80 GB o equivalentes) para offload completo y contextos largos. No se proporcionan recomendaciones explícitas de modelos concretos en la información disponible.
- ¿Cabe en GPU de consumo? Sí, en GPUs de gama alta con 24 GB o más; para 32K de contexto se indica offload parcial con 24 GB o completo con 32 GB.
- Opciones de despliegue: llama.cpp (build cd959ba o posterior) mediante `llama-cli -hf` o el servidor de llama.cpp; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints HTTP; no se mencionan vLLM, Ollama, Text Generation Inference ni otras herramientas en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento de cuantización (KL WikiText-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs NVIDIA-Nemotron-3-Nano-30B-A3B GGUF Q4_K_M | 31.577.940.288 (aproximadamente 3B activos según nombre) | No disponible; probado a 8K y soporte de 32K | 0,0093 | NVIDIA Nemotron Open Model License | Hugging Face, llama.cpp |
| ggml-org NVIDIA-Nemotron-3-Nano-30B-A3B GGUF Q4_K_M | 31.577.940.288 (mismo modelo base) | No disponible | 0,0099 | NVIDIA Nemotron Open Model License | Hugging Face, llama.cpp |
| NVIDIA Nemotron-3-Nano-30B-A3B-BF16 | 31.577.940.288 | No disponible | Referencia BF16 | NVIDIA Nemotron Open Model License | Hugging Face (modelo base nativo en safetensors) |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de información sobre modelos comparables de otros desarrolladores en el material proporcionado. Frente al Q4_K_M de ggml-org, la versión de Xylolabs obtiene una menor divergencia KL (0,0093 frente a 0,0099) y mayor acuerdo Top-1 (95,5% frente a 95,3%) con el mismo tamaño de archivo.

## Limitaciones y advertencias
- Idiomas limitados: solo inglés y coreano; la model card original del modelo base solo lista inglés, por lo que el rendimiento en castellano u otros idiomas no está garantizado y no hay evaluación disponible.
- Riesgo de alucinación: como cualquier LLM generativo, puede producir contenido plausible pero incorrecto; no se han publicado tasas de alucinación ni evaluaciones de seguridad en la información disponible.
- Sesgos: no se documentan en la información disponible; los sesgos heredados de los datos de preentrenamiento y postentrenamiento (cortes de 25 de junio y 28 de noviembre de 2025) no están analizados.
- Licencia: la NVIDIA Nemotron Open Model License es una licencia "other" con condiciones propias; aunque el repositorio incluye el archivo LICENSE y un NOTICE, no se detallan en la información disponible las restricciones exactas para uso comercial o redistribución, que conviene revisar antes de producción.
- Etiquetas de razonamiento: la plantilla de chat del modelo base utiliza etiquetas think para delimitar la traza de razonamiento; hay que asegurarse de que el cliente de inferencia las procese correctamente.
- La cuantización Q4_K_M introduce una pérdida de fidelidad frente al BF16 (KL de 0,0093 en WikiText-2); para tareas que requieran máxima precisión numérica o razonamiento complejo, conviene validar con evaluaciones propias.
- La versión Q4_K_M fue reemplazada el 4 de diciembre de 2026; si se descargaron pesos anteriores, es necesario verificar el tamaño (22,42 GB) para usar la build actual.
- El repositorio pertenece a un tercero (Xylolabs) sobre el modelo base de NVIDIA; la responsabilidad de la cuantización y de los archivos recae en Xylolabs, no en NVIDIA.

## Enlaces
- Repositorio GGUF: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Guía de ejecución de Model Zoo: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3-nano-30b-a3b-gguf/
- Benchmarks detallados: ./BENCHMARKS.md (en el repositorio)
- Licencia: ./LICENSE y ./NOTICE (en el repositorio)
- Build de llama.cpp utilizada en el ejemplo: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Paper 1: https://arxiv.org/abs/2512.20848
- Paper 2: https://arxiv.org/abs/2512.20856 (referencia arxiv:2512.20856 en los metadatos; no se indica título)
- Cuantización de ggml-org: https://huggingface.co/ggml-org/NVIDIA-Nemotron-3-Nano-30B-A3B-GGUF
- Página de chat de NVIDIA: https://build.nvidia.com/nvidia/nemotron-3-nano-30b-a3b
- Datasets de preentrenamiento: https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets
- Datasets de postentrenamiento: https://huggingface.co/collections/nvidia/nemotron-post-training-v3
- Página del desarrollador: https://developer.nvidia.com/nemotron
- Licencia NVIDIA Nemotron Open Model: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
