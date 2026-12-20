# Xylolabs/hydra-1-flash-Sushi-STQ-2.0bpw

## Resumen

hydra-1-flash-Sushi-STQ-2.0bpw es una cuantización de 2,0 bits por peso (STQ, pack "Sushi" sobre el runtime trellis) del modelo perplexity-ai/hydra-1-flash, publicada por Xylolabs. El modelo base es un MoE de 321.000 millones de parámetros totales con 288 expertos por capa y 8 activos por token, post-entrenado mediante RL puro a partir de GLM-5.3-Flash para investigación web monoagente y multiagente. Esta variante concreta ocupa 85,22 GB en safetensors (79,36 GiB) e incluye el drafter MTP de la capa 45 y la torre de visión.

La relevancia de esta ficha está en que empaqueta un modelo de 321B en un formato por debajo de 4,5 bits por peso pensado para Macs Apple Silicon de 128 GB, un objetivo de despliegue poco habitual para modelos de esta escala. La cuantización se sirve con el runtime sushi (v1.11+, macOS 26.2 o superior) y no con las herramientas estándar de inferencia.

La licencia es MIT, heredada del modelo base, lo que facilita el uso comercial con atribución. El pipeline declarado es image-text-to-text, por lo que el pack conserva capacidad multimodal además de la generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (base GLM-5.3-Flash), con drafter MTP en capa 45 y torre de visión |
| Parametros totales | 321B (modelo base); tamaño del pack cuantizado: 85,22 GB en safetensors (79,36 GiB) |
| Parametros activos | 8 de 288 expertos por token (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ 2,0 bpw (pack Sushi sobre trellis); existen variantes GGUF, NVFP4, MLX 8/6/4/3 bits, Strata y Basalt |
| Idiomas soportados | no disponible (la evaluación de precisión menciona inglés y coreano) |
| Licencia | MIT (con atribución en NOTICE) |
| Formato de pesos | safetensors (pack trellis/Sushi) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 288 expertos por capa y 8 activos por token, derivado de zai-org/GLM-5.3-Flash y post-entrenado por Perplexity con RL puro: LoRA de rango 32, CISPO con centrado top-k de puntuaciones, entrenamiento de esfuerzo mixto y modelado de latencia de ruta crítica más coste de herramientas. No hubo supervisión sobre los mensajes entre agentes. El entrenamiento consumió aproximadamente 212.000 millones de tokens en 12.000 sandboxes sobre 1.000 GPU NVIDIA GB300 durante unos 5 días. Los pesos originales se distribuyen como FP8-GPTQ fusionado.

La innovación del modelo base es su diseño multiagente: varios pares comparten los mismos pesos de política, ejecutan búsquedas web y código en un sandbox JavaScript y se coordinan de forma asíncrona mediante un tablón de mensajes compartido. El harness y CLI están en github.com/perplexityai/hydra. Esta variante de Xylolabs no cambia la arquitectura: aplica una cuantización STQ de 2,0 bpw empaquetada en formato trellis, conservando el drafter MTP de la capa 45 (decodificación especulativa) y la torre de visión, y se sirve con el runtime sushi en Apple Silicon.

## Capacidades

- Generación de texto, razonamiento de largo alcance y ejecución de código en sandbox JavaScript.
- Búsqueda web y coordinación multiagente asíncrona mediante tablón de mensajes compartido (K=1 hasta K=16 pares).
- Modos de esfuerzo de razonamiento `low`, `high` y `max` (entrenamiento de esfuerzo mixto).
- Capacidad multimodal image-text-to-text, con torre de visión incluida en el pack.
- Decodificación especulativa mediante drafter MTP de la capa 45.
- Soporte de tool calling y uso de herramientas dentro del harness (el base usa herramientas de recuperación y sandbox).
- Capacidades multilingües: la evaluación de precisión cubre inglés y coreano; el conjunto completo de idiomas no está declarado.

## Casos de uso

- Investigación web automatizada: el modelo puede lanzar búsquedas, ejecutar código en el sandbox y sintetizar resultados en una sola sesión, aprovechando el post-entrenamiento específico en investigación web.
- Investigación legal asistida: en Legal Research Bench v2 el modelo base alcanza el 55,77% a un coste de 0,09 USD por tarea, por encima de GLM-5.3-Flash (47,60% a 0,23 USD), lo que lo hace adecuado para flujos de revisión documental con herramientas de recuperación.
- Agentes financieros: en Finance Agent v2.1 mejora al base (63,52% a 0,06 USD frente a 60,59% a 0,07 USD), apto para consultas de datos financieros con tool calling.
- Despliegue local en Mac de 128 GB: el pack de 85,22 GB cabe en memoria unificada de Apple Silicon y permite inferencia privada sin GPU dedicada, con el runtime sushi.
- Pipelines multiagente de análisis: con K=4 pares el reward medio sube de 65,5% a 80,6% y la latencia modelada baja de 97 a 69,3 minutos, útil para tareas de investigación paralela.
- Evaluación de cuantizaciones en producción: el pack incluye métricas KL frente al checkpoint FP8/BF16, útil como referencia para decidir el nivel de cuantización en entornos con memoria limitada.
- Procesamiento de documentos con imagen: al conservar la torre de visión, puede extraer información de capturas, gráficos o PDF renderizados dentro de flujos de investigación.

## Benchmarks y rendimiento

Precisión de la cuantización medida en NVIDIA H200 frente al checkpoint FP8/BF16 de referencia (ventanas de 512 tokens, 12 prompts greedy):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs STQ-2.0bpw | 85,22 GB | 0,390913 | 78,55% | 0,531559 | 76,90% | 0,209445 | 83,40% | 12/12 |

Evaluación del modelo base (Perplexity Hydra 1 Flash):

| Benchmark | Resultado |
|---|---|
| WANDR, K=1, esfuerzo alto | Mejora >35 puntos porcentuales sobre GLM-5.3-Flash; supera a Claude Sonnet 5.5 y empata con Claude Opus 5.5 a menor coste |
| WANDR, K=4, esfuerzo alto | Reward medio 80,6% (frente a 65,5% en K=1); latencia modelada 69,3 min (frente a 97 min) |
| Vals AI Legal Research Bench v2 | 55,77% a 0,09 USD (GLM-5.3-Flash: 47,60% a 0,23 USD); #1 open-weight a 16 de diciembre de 2026 |
| Vals AI Finance Agent v2.1 | 63,52% a 0,06 USD (GLM-5.3-Flash: 60,59% a 0,07 USD) |

## Requisitos de hardware

- VRAM/RAM: 85,22 GB de pesos en safetensors (85,24 GB el pack completo); requiere un Mac Apple Silicon de 128 GB de memoria unificada.
- GPU recomendadas: Apple Silicon de 128 GB para esta variante; las mediciones de precisión se hicieron en NVIDIA H200 y el entrenamiento del base en NVIDIA GB300.
- ¿Cabe en GPU consumer? No en GPUs consumer de 24 GB; sí en Mac de 128 GB. Para GPUs NVIDIA existen variantes NVFP4 y GGUF del mismo autor.
- Opciones de despliegue: runtime sushi v1.11+ en macOS 26.2 o superior (`sushi serve --model ...`); el modelo base se sirve con el harness Rust de perplexityai/hydra con API compatible con OpenAI Chat Completions. No se indica compatibilidad con vLLM, llama.cpp o TGI para este pack concreto.
- Latencia y throughput: no disponibles para esta variante; el modelo base reporta latencias modeladas de 97 min (K=1) y 69,3 min (K=4) en tareas WANDR.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hydra-1-flash-Sushi-STQ-2.0bpw (esta ficha) | 321B MoE (8/288 activos), 2,0 bpw, 85,22 GB | no disponible | KL WikiText-2 0,390913; top-1 78,55% | MIT | Hugging Face (Xylolabs) |
| perplexity-ai/hydra-1-flash (base) | 321B MoE (8/288 activos), FP8-GPTQ | no disponible | WANDR K=1 >35 pp sobre GLM-5.3-Flash; Legal Research Bench v2 55,77% | MIT | Hugging Face (Perplexity) |
| zai-org/GLM-5.3-Flash | 321B MoE (8/288 activos) | no disponible | Legal Research Bench v2 47,60%; Finance Agent v2.1 60,59% | no disponible en la información | Hugging Face (zai-org) |
| Claude Sonnet 5.5 / Claude Opus 5.5 | no disponible | no disponible | Referencia en WANDR; Hydra K=1 los supera o empata | propietaria | API |

## Limitaciones y advertencias

- Cuantización agresiva: 2,0 bpw introduce pérdida medible (KL de 0,39 en WikiText-2 y 0,53 en chat) y está pensada para entornos con memoria limitada, no como reemplazo del checkpoint FP8/BF16.
- Runtime restringido: este pack requiere sushi v1.11+ sobre macOS 26.2 o superior en Apple Silicon; no es directamente portable a vLLM, llama.cpp ni TGI.
- Contexto e idiomas no declarados: la longitud de contexto y la lista completa de idiomas no aparecen en la información disponible, lo que dificulta planificar despliegues multilingües.
- Riesgo de alucinación: como todo modelo entrenado con RL para investigación web, puede generar afirmaciones no verificadas si las herramientas de recuperación fallan o no se usan; el harness con búsqueda y sandbox es parte del diseño esperado.
- Dependencia del harness: las capacidades multiagente y de ejecución de código dependen del harness Rust y del tablón de mensajes; fuera de él, el comportamiento puede degradarse.
- Licencia MIT con atribución obligatoria en NOTICE; el uso comercial está permitido, pero conviene revisar los términos del modelo base GLM-5.3-Flash, cuya licencia no se detalla en la información disponible.
- Recuento de parámetros sin verificar: la ficha de Hugging Face advierte que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/Xylolabs/hydra-1-flash-Sushi-STQ-2.0bpw
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Modelo GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash
- Variante GGUF: https://huggingface.co/Xylolabs/hydra-1-flash-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/hydra-1-flash-NVFP4
- Variantes MLX: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-8bit , https://huggingface.co/Xylolabs/hydra-1-flash-MLX-6bit , https://huggingface.co/Xylolabs/hydra-1-flash-MLX-4bit , https://huggingface.co/Xylolabs/hydra-1-flash-MLX-3bit
- Variante Strata: https://huggingface.co/Xylolabs/hydra-1-flash-Strata-tt-model
- Variante Basalt: https://huggingface.co/Xylolabs/hydra-1-flash-Basalt
- Runtime sushi: https://github.com/beamivalice/sushi
- Harness y CLI Hydra: https://github.com/perplexityai/hydra
- Informe técnico: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Vals AI Legal Research Bench v2: https://www.vals.ai/benchmarks/legal_research
- Vals AI Finance Agent v2.1: https://www.vals.ai/benchmarks/fabv2-1
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
