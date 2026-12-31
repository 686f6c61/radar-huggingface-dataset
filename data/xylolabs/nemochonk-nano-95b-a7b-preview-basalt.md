# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Basalt

## Resumen
NemoChonk-Nano-95B-A7B-Preview-Basalt es el empaquetado cuantizado publicado por Xylolabs del modelo Mistral 5 Nano Preview (familia NemoChonk), un Mixture-of-Experts multimodal de 95,2B parámetros totales y 6,7B activos. El autor original es Mistral, que lo codesarolló junto a NVIDIA mediante la Nemotron Coalition. El objetivo es ofrecer capacidades de frontera —razonamiento, código, visión y contexto muy largo— con un coste de inferencia bajo por solicitud y una huella apta para una única GPU de datacenter.

Esta variante "Basalt" es solo una cuantización: reemplaza los pesos MXFP4/BF16 del checkpoint upstream por pesos MXFP4 y MXFP8 optimizados para GPUs NVIDIA Blackwell (64 GB o más de VRAM o memoria unificada), con un tamaño de repositorio de 59,21 GB. Según la model card, la cuantización conserva una divergencia KL media de 0,0036 y un 97,5 % de acuerdo top-1 frente al original. El modelo base destaca por su ventana de 1M tokens, soporte de entrada de texto e imagen, esfuerzo de razonamiento configurable (low/high/max) y ejecución en una sola H100/H200.

Llama la atención su uso industrial:推动作用 de workloads reales como agentes con terminal, generación de código y automatización, y su disponibilidad libre de pesos bajo la licencia Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, multimodal texto+imagen |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4, MXFP8 (formato Basalt propio para Blackwell) |
| Idiomas soportados | Aproximadamente 50 idiomas (según model card; lista no disponible) |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | `.basalt` (formato de peso/ejecución propio de Xylolabs Basalt) |
| Tokenizer | n4-v6, vocabulario ~262k |
| Modalidades | Entrada texto e imagen, salida texto |
| Esfuerzo de razonamiento | low / high / max (por defecto high) |
| Tamaño del repo | 59,21 GB |
| Hardware de referencia | 1x H100 o 1x H200 (FP8 upstream) |

## Arquitectura y entrenamiento
El modelo es un Mixture-of-Experts multimodal (texto e imagen hacia texto) con 95,2B parámetros totales y 6,7B activos por token, lo que reduce el coste computacional por petición en comparación con un denso de tamaño equivalente. La model card no detalla el número de expertos, el número de capas ni la composición del dataset de entrenamiento; tampoco se indica explícitamente el uso de RLHF/DPO, aunque sí menciona que el modelo se preentrenó conjuntamente con NVIDIA a través de la Nemotron Coalition. El tokenizer es n4-v6 con un vocabulario de unos 262 000 tokens, lo que favorece la compresión multilingüe.

La innovación de esta variante concreta reside en la cuantización Basalt de Xylolabs, pensada para el silicio Blackwell: mezcla niveles MXFP4 y MXFP8 y se sirve mediante el runtime Basalt (`basalt serve`), con decodificación especulativa activa por defecto (desactivable con `--spec 0`). La model card reporta métricas de fidelidad contra el checkpoint MXFP4+BF16 upstream medidas en H200: KL 0,0035 en WikiText-2, 0,0026 en chat, 0,0049 en held-out, media 0,0036 y 97,5 % de acuerdo top-1. No se detalla en la información disponible la composición exacta del corpus de entrenamiento ni la receta de destilación o alineamiento del modelo base.

## Capacidades
- Generación de texto, razonamiento de múltiples pasos, código y matemáticas en tareas de nivel de frontera según los benchmarks reportados.
- Entrada multimodal de imagen y texto, con salida de texto (pipeline `image-text-to-text`).
- Esfuerzo de razonamiento configurable por petición: `low` para baja latencia, `high` (por defecto) como equilibrio y `max` para tareas complejas. Internamente emplea las etiquetas think para el modo de razonamiento extendido.
- Contexto de hasta 1M tokens, adecuado para documentos largos y sesiones agénticas prolongadas.
- Soporte de workflows agénticos y llamada a herramientas; la model card recomienda descomponer tareas y definir las herramientas invocables.
- Multilingüismo en aproximadamente 50 idiomas mediante el tokenizer n4-v6.
- Recomendaciones de muestreo: `temperature=1.0`, `top_p=1.0`, `min_p=0.005`.

## Casos de uso
- Automatización con agentes sobre terminal: los benchmarks Terminal-Bench 4.1 (32,8) y AutomationBench-AA (70,2) indican que el modelo está orientado a agentes que ejecutan comandos, navegan sistemas y resuelven tareas de varias etapas con herramientas.
- Copiloto de programación y generación de código en producción: su resultado en FrontierCode 2.0-AA (28,2) y el soporte de razonamiento configurable permiten usarlo en IDE o pipelines de revisión con latencia ajustable por petición.
- Procesamiento de documentos largos y análisis semántico de PDFs: el contexto de 1M tokens permite ingerir contratos, informes o expedientes completos; conviene combinar con GDP.pdf (23,6) como referencia de su rendimiento en comprensión documental.
- Atención al cliente y copilotos conversacionales multilingües: cubre ~50 idiomas con un coste por petición bajo gracias a los 6,7B parámetros activos, y admite ajustar el esfuerzo de razonamiento por conversación.
- Búsqueda y extracción sobre imágenes: al aceptar entrada de imagen, resulta utilizable para lectura de capturas, formularios y clasificación visual acompañada de texto.
- Investigación y fine-tuning local: el empaquetado cabe en una H100/H200 y el modelo base permite experimentación sin depender de infraestructura escalada.
- Routing y clasificación en colas de producción: el modo low permite clasificar o resumir con baja latencia y el modo max delegar en razonamiento intensivo solo cuando el caso lo requiera.

## Benchmarks y rendimiento

Identificador principal: Artificial Analysis Intelligence Index v5.0.2 (modelo base Mistral 5 Nano Preview en modo Max).

| Benchmark | Mistral 5 Nano Preview (Max)<br>95,2B total, 6,7B activos | Inkling 2 Small<br>594B total, 17B activos | Qwen4 35B A3B (xhigh)<br>35B total, 3B activos | Qwen3.8-Flash-Next<br>125B total, 6B activos |
|---|---:|---:|---:|---:|
| Intelligence Index total | **35,7** | 30,7 | 24,7 | 28,2 |
| AA-Briefcase v1.1 | **54,6** | 51,4 | 49,4 | 53,2 |
| AutomationBench-AA | **70,2** | 45,6 | 57,9 | 55,9 |
| GDP.pdf | 23,6 | **25,2** | 15,6 | 15,6 |
| FrontierCode 2.0-AA | **28,2** | 25,4 | 16,1 | 27,1 |
| Terminal-Bench 4.41 | **32,8** | 13,6 | 21,2 | 24,2 |
| Terminal-Bench-Science 0.1 | **18,1** | 5,7 | 5,2 | 7,1 |
| CritPt v2 Hard | **40,0** | 35,0 | 13,5 | 24 |

Fidelidad de la cuantización Basalt frente al checkpoint MXFP4+BF16 (medida en H200):

| Quant | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Basalt | 59,21 GB | **0,0035** | **0,0026** | **0,0049** | **0,0036** | **97,5 %** |

## Requisitos de hardware
- VRAM/memoria: el empaquetado Basalt ocupa 59,21 GB en disco; la model card indica 64 GB o más de VRAM o memoria unificada, lo que implica que la carga completa en pesos MXFP4 requiere ese mínimo.
- GPU informáticas recomendadas: una única H100 o H200 para el modelo base; las GPUs NVIDIA Blackwell con 64 GB o más son el objetivo declarado de esta variante Basalt.
- Cabe en GPU de consumo? Con 59,21 GB de pesos, no cabe en GPUs de consumo actuales (RTX 4090 24 GB u 5090 32 GB) sin offload a memoria del sistema. Solo podría considerarse en plataformas con memoria unificada de 64 GB o más, no verificadas por la documentación disponible.
- Opciones de despliegue: runtime Basalt de Xylolabs (`basalt serve NemoChonk-Nano-95B-A7B-Preview-MXFP4.basalt --vision dynamic`), con decodificación especulativa por defecto (`--spec 0` la desactiva). No se indica soporte en llama.cpp, Ollama, vLLM o TGI en la información disponible.
- Latencia y throughput: no se han publicado cifras de tokens por segundo ni de latencia en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Intelligence Index (AA v5.0.2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Nano Preview (NemoChonk 95B) — este empaquetado | 95,2B / 6,7B | 1M tokens | 35,7 | Mistral 5 Ecosystem Open-Weight License | Pesos en HF (MXFP4/BF16 upstream y Basalt MXFP4/MXFP8) |
| Inkling 2 Small | 594B / 17B | no disponible | 30,7 | no disponible | no disponible |
| Qwen4 35B A3B (xhigh) | 35B / 3B | no disponible | 24,7 | no disponible | no disponible |
| Qwen3.8-Flash-Next | 125B / 6B | no disponible | 28,2 | no disponible | no disponible |

Comparado con el resto, Mistral 5 Nano obtiene el mejor Intelligence Index pese a no ser el modelo con más activos por token, y destaca especialmente en Terminal-Bench (32,8), AutomationBench (70,2) y Terminal-Bench-Science (18,1). Su punto débil relativo es GDP.pdf (23,6), donde Inkling 2 Small (25,2) le supera. Con 1M tokens de contexto, es el único de los comparados con ventana explícitamente documentada en la información disponible.

## Limitaciones y advertencias
- Riesgo de alucinación: como en cualquier modelo de razonamiento multimodal, los resultados en modo `max` deben validarse en contextos sensibles; la model card recomienda revisión humana y excluye explícitamente diagnóstico médico y asesoría legal.
- Limitaciones de acceso y hardware: la variante Basalt requiere GPUs NVIDIA Blackwell (o 64 GB o más de memoria unificada) y el runtime propio de Xylolabs; no es un empaquetado portable a llama.cpp/Ollama/vLLM según la documentación disponible.
- Licencia: la Mistral 5 Ecosystem Open-Weight License es una licencia "other" con condiciones específicas. Es necesario revisar el archivo LICENSE.md antes de uso comercial o derivados, ya que no es una licencia permisiva tipo Apache o MIT.
- Idiomas: la lista exacta de los ~50 idiomas no está publicada en la información disponible, por lo que el rendimiento fuera de idiomas mayoritarios debe verificarse empíricamente.
- Sesgos: no se publican evaluaciones de sesgo ni de seguridad en la información disponible.
- Integridad numérica: el empaquetado altera los pesos del checkpoint original; aunque el KL frente al original es bajo (0,0036 en KL media), el rendimiento en benchmarks se ha medido sobre el modelo base y no sobre la versión Basalt.
- Detalles de la cuantización: no se especifica la distribución exacta entre capas MXFP4 y MXFP8 ni los tiempos de carga o latencia resultantes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Basalt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/nemochonk-nano-95b-a7b-preview-basalt/
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documento de benchmarks del autor: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Basalt/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Basalt/blob/main/LICENSE.md
- NOTICE: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Basalt/blob/main/NOTICE
- Repositorio de cuantización (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
