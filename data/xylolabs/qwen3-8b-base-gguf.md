# Xylolabs/Qwen3-8B-Base-GGUF

## Resumen

Xylolabs/Qwen3-8B-Base-GGUF es una cuantizacion en formato GGUF del modelo base Qwen/Qwen3-8B-Base, publicada por Xylolabs para su uso con llama.cpp y otros motores compatibles con GGUF. El modelo original lo desarrolla el equipo de Qwen (Alibaba) y tiene 8.190.735.360 parametros en BF16; la version publicada por Xylolabs lo convierte y cuantiza, con especial atencion al fichero Q4_K_M de 5,028 GB.

El modelo resuelve la necesidad de ejecutar un transformer de ~8B en hardware de consumo (GPUs de 8 GB o superiores y Apple Silicon) manteniendo una fidelidad alta respecto a los pesos BF16 de referencia. La cuantizacion Q4_K_M reportada obtiene una divergencia KL de 0,022178 en WikiText-2 (91,779% top-1) y 0,011114 en el conjunto held-out (94,539% top-1).

Es relevante ahora porque permite desplegar localmente un modelo de 8B con ventana de hasta 32K tokens en GPUs de gama media, y porque la reconstruccion de 2026-12-06 del Q4_K_M utiliza bloques OBS/GPTQ e imatrix, lo que mejora la calidad frente a cuantizaciones genericas. Al ser un modelo base, esta pensado para continuacion de texto y fine-tuning, no para dialogo con plantillas de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, modelo base); detalles de capas y atencion no disponibles |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 32K tokens segun la model card (en Q4_K_M) |
| Tipos de cuantizacion | GGUF cuantizado; Q4_K_M confirmado (5,028 GB); otros niveles disponibles en el repo (BENCHMARKS.md) |
| Idiomas soportados | en, ko (segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos originales en BF16 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo original Qwen3-8B-Base: se indica que es un modelo base (no instruct) del que Xylolabs ha convertido los pesos BF16 a GGUF y los ha cuantizado. No se publican en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO (tratandose de un modelo base, lo habitual es que no haya alineamiento por preferencias, pero no se confirma en esta ficha).

La innovacion tecnica destacable del repositorio es el proceso de cuantizacion. La version Q4_K_M de 5,03 GB se reconstruyo el 2026-12-06 con bloques OBS/GPTQ y usa imatrix (tag `imatrix`), con evaluacion de fidelidad frente a los pesos BF16 de referencia mediante KL divergence en WikiText-2 y en un conjunto held-out. El repo ocupa 5,0 GB e incluye graficos de KL y top-1 por tamano de fichero, ademas de un BENCHMARKS.md comparando con cuantizaciones rivales.

## Capacidades

- Generacion de texto y continuacion de prompts (modelo base, sin plantilla de chat).
- Razonamiento y generacion de codigo derivados de su naturaleza de LLM de ~8B (no hay benchmarks en la informacion disponible que lo cuantifiquen aqui).
- Capacidad multilingue limitada segun metadatos: ingles (en) y coreano (ko); el tag `conversational` aparece en el Hub, aunque al ser base no esta ajustado a dialogo.
- Soporte de tool calling / function calling: no disponible (no es un modelo instruct).
- Soporte de agentes y multi-step reasoning: no disponible como capacidad nativa; el quickstart propone usar un agente de codigo para ejecutar el modelo en llama.cpp.
- Modo "thinking": no disponible (no es un modelo instruct ni razonador).
- Vision y audio: no disponible.
- Ejecucion con llama.cpp mediante `llama-completion -m ... -f prompt.txt -no-cnv`, compatible con endpoints.

## Casos de uso

- Continuacion de texto offline en portatil con GPU de 8 GB: cargando Q4_K_M (5,0 GB) en llama.cpp se puede ejecutar generacion autoregresiva de prompts largos sin conexion, con hasta 32K tokens de contexto.
- Fine-tuning o adaptacion de dominio: al ser un modelo base, sirve como punto de partida para ajuste supervisado (SFT) en tareas especificas antes de cuantizar de nuevo.
- Generacion de codigo en local para entornos con requisitos de privacidad: el modelo corre en una RTX 4060/4070 o Mac con Apple Silicon sin enviar datos a la nube.
- Prototipado de pipelines de NLP en investigacion: evaluar el impacto de la cuantizacion Q4_K_M frente a BF16 usando las metricas KL y top-1 publicadas antes de decidir el nivel de cuantizacion en produccion.
- Servicios embebidos de completado de texto en aplicaciones de escritorio: el fichero de 5,0 GB cabe en memoria de GPU consumer y permite completar campos o sugerencias en tiempo casi interactivo.
- Evaluacion de cuantizaciones rivales: el repositorio incluye BENCHMARKS.md y graficos de KL frente a tamano, util para elegir el punto de equilibrio tamano/calidad en despliegues con VRAM limitada.
- Despliegue via endpoints compatibles: los tags `endpoints_compatible` y `llama-cpp` permiten integrarlo en servidores de inferencia que acepten GGUF.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion Q4_K_M frente a los pesos BF16 de referencia:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q4_K_M | 5,028 GB | 0,022178 | 91,779% | 0,011114 | 94,539% |

No se han publicado en la informacion disponible resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) para esta cuantizacion. El repositorio remite a BENCHMARKS.md para comparativas con cuantizaciones rivales, pero los valores concretos no aparecen en la model card.

## Requisitos de hardware

- VRAM estimada para Q4_K_M (5,028 GB de pesos): aproximadamente 6-7 GB en inferencia con contexto moderado; la model card indica que cabe en GPUs de 8 GB o superiores.
- Contexto de hasta 32K tokens con Q4_K_M segun la model card (el consumo de KV cache crece con el contexto y el numero de capas, no cuantificado aqui).
- GPUs recomendadas: cualquier GPU con 8 GB o mas (RTX 3060 8GB, RTX 4060, RTX 4070, A10, L4, etc.); en gama alta (A100, H100, RTX 4090) sobra VRAM y se puede usar mayor contexto o precision.
- Apple Silicon Macs: soportadas explicitamente por la model card con Q4_K_M.
- Opciones de despliegue: llama.cpp (build enlazado o posterior, commit cd959bae), `llama-completion`; compatible con endpoints que acepten GGUF (tag `endpoints_compatible`).
- Latencia y throughput: no disponible (no se publican cifras de tokens por segundo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Xylolabs/Qwen3-8B-Base-GGUF (Q4_K_M) | 8,19B | hasta 32K (Q4_K_M) | KL WikiText-2 0,022178; top-1 91,779% frente a BF16 | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen3-8B-Base (original) | 8,19B | no disponible en la informacion | Referencia BF16 (base de la comparacion anterior) | Apache 2.0 | Hugging Face, safetensors BF16 |
| Otras cuantizaciones rivales del mismo Qwen3-8B-Base | 8,19B | no disponible | Comparadas en BENCHMARKS.md, valores no disponibles en esta ficha | Apache 2.0 | Hugging Face (varios autores) |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada; la comparativa se limita a la cuantizacion de Xylolabs frente al modelo original y a cuantizaciones rivales enlazadas en el repositorio.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no responde bien a instrucciones sin fine-tuning y puede generar continuaciones incoherentes si se usa con plantillas de chat.
- Riesgo de alucinacion inherente a un LLM de 8B sin alineamiento por preferencias; no se documenta mitigation en la model card.
- Idiomas: los metadatos solo listan ingles y coreano; el castellano no esta declarado oficialmente, por lo que la calidad en espanol es incierta.
- Ventana de contexto: la afirmacion de "hasta 32K" corresponde a Q4_K_M; no se documenta el soporte de contexto largo en otras cuantizaciones ni en BF16.
- Licencia Apache 2.0: permite uso comercial, pero al derivar del Qwen3-8B-Base conviene conservar los avisos de licencia y citar la publicacion original si se redistribuye.
- La cuantizacion puede degradar ligeramente la fidelidad respecto a BF16; las metricas KL/top-1 publicadas cuantifican esa perdida solo en WikiText-2 y held-out, no en tareas de generacion abierta.
- La model card no publica throughput, latencia ni requisitos de KV cache por contexto; hay que medir en el hardware objetivo antes de producir.
- La fecha de creacion del repo (2026-11-15) y la reconstruccion del Q4_K_M (2026-12-06) indican que la cuantizacion puede seguir cambiando; fijar una version o revision concreta en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen3-8B-Base
- Informe tecnico Qwen3 (arXiv): https://arxiv.org/abs/2505.09388
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Build de llama.cpp enlazado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-8b-base-gguf/
- Benchmarks del repo: ./BENCHMARKS.md (en el repositorio de Hugging Face)
- Proyecto tensix-bfp-gptq de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
