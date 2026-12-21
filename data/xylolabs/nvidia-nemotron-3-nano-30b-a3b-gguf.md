# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-GGUF

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-GGUF es la version cuantizada en formato GGUF del modelo NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, un LLM desarrollado por NVIDIA Corporation y empaquetado por Xylolabs para su uso con llama.cpp. El modelo original se entrena desde cero como un modelo unificado para tareas de razonamiento y no razonamiento, con una arquitectura hibrida de tipo Mixture-of-Experts (MoE) que combina capas Mamba2 y mecanismos de atencion, con unos 31.577.940.288 parametros totales y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B).

El modelo responde generando primero una traza de razonamiento y despues una respuesta final, aunque este comportamiento puede configurarse mediante una bandera en la plantilla de chat para desactivar el razonamiento intermedio. Esta version GGUF se distribuye en cuantizacion Q4_K_M (22.422 GB) con tokenizador y plantilla de chat originales, e incluye una matriz de importancia (imatrix) para mejorar la precision de la cuantizacion.

Su relevancia radica en que permite ejecutar un modelo MoE de ~31.6B parametros totales en GPUs de consumo con 24 GB o 32 GB de VRAM, manteniendo una calidad cercana al BF16 original (top-1 agreement del 95.534% en WikiText-2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid MoE (Mamba2 + atencion), transformer híbrido |
| Parametros totales | 31.577.940.288 (~31.6B) |
| Parametros activos | ~3B (sufijo A3B) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | Q4_K_M (22.422 GB); BF16 disponible en el modelo base |
| Idiomas soportados | en, ko |
| Licencia | other (NVIDIA Nemotron Open Model License) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida Mixture-of-Experts (MoE) que combina capas Mamba2 con mecanismos de atencion (segun los tags y la descripcion de la model card, la arquitectura consta de 23 bloques, aunque el detalle completo no esta disponible en la informacion proporcionada). El modelo fue entrenado desde cero por NVIDIA como un modelo unificado para razonamiento y no razonamiento.

Los datos de post-entrenamiento tienen fecha de corte del 28 de noviembre de 2025, y los de pre-entrenamiento del 25 de junio de 2025. La model card menciona colecciones publicas de datasets de pre-entrenamiento y post-entrenamiento de Nemotron, pero no se detalla el numero exacto de tokens ni la composicion del dataset en la informacion disponible. El modelo genera una traza de razonamiento antes de la respuesta final, configurable mediante una bandera en la plantilla de chat.

La version GGUF de Xylolabs se construye con cuantizacion Q4_K_M y una matriz de importancia (imatrix.gguf, 55.326 MB) para preservar la precision. Segun la model card, el Q4_K_M presenta una divergencia KL de 0.009271 en WikiText-2 y un top-1 agreement del 95.534% frente a los pesos BF16.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento configurable: modo con traza de razonamiento (por defecto) o modo sin razonamiento intermedio mediante bandera en la plantilla de chat.
- Capacidades de razonamiento multi-paso (el modelo genera una traza antes de concluir).
- Soporte multilingue limitado a ingles y coreano (en, ko).
- Compatible con llama.cpp mediante plantilla de chat Jinja (`--jinja`).
- No se documenta soporte de tool calling, function calling, vision, audio ni modo de pensamiento con etiquetas think en la informacion disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multi-turno con una ventana de 32K tokens, ejecutandose en una GPU de 24-32 GB con cuantizacion Q4_K_M, lo que lo hace adecuado para despliegues on-premise sin dependencia de la nube.
- Razonamiento en tareas complejas: para prompts que requieren deduccion multi-paso, activar la traza de razonamiento mejora la calidad de la respuesta final, segun indica la model card.
- Generacion de texto en ingles y coreano: util para aplicaciones de traduccion, redaccion o atencion al cliente en esos dos idiomas.
- Prototipado e investigacion en entornos con recursos limitados: al ser un MoE con ~3B parametros activos, ofrece un equilibrio entre calidad y coste computacional, permitiendo experimentar con un modelo de ~31.6B en hardware de consumo.
- Despliegue con llama.cpp: integrable en pipelines locales mediante `llama-cli` o servidores compatibles con la API de llama.cpp, con contexto de 32K y offload completo a GPU (`-ngl 99`).
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas de precision (KL, top-1) frente a BF16, util para validar la perdida de calidad antes de pasar a produccion.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente a los pesos GGUF BF16 del modelo, evaluadas con WikiText-2 en llama.cpp:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q4_K_M | 22.422 GB | 0.009271 | 95.534% | 0.011444 | 95.363% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 22.4 GB para el archivo Q4_K_M con contexto de 32K; con 24 GB es posible hacer offload completo.
- GPU recomendadas: segun la tabla de hardware de la model card, 24 GB (offload, contexto 32K) o 32 GB (archivo Q4_K_M de 22.4 GB, contexto 32K). No se especifican modelos concretos de GPU.
- Cabe en GPU de consumo de 24 GB y 32 GB (por ejemplo, gama RTX con esa VRAM), segun la tabla de hardware.
- Opciones de despliegue: llama.cpp (version cd959ba o posterior), con `llama-cli -m NVIDIA-Nemotron-3-Nano-30B-A3B-Q4_K_M.gguf --jinja -c 8192 -ngl 99`. No se documentan otras opciones (vLLM, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card menciona "rivals" en BENCHMARKS.md, pero no se incluyen sus valores en la informacion disponible.

## Limitaciones y advertencias

- Idiomas soportados limitados a ingles y coreano; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero es inherente a los LLM; se recomienda validacion en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia: NVIDIA Nemotron Open Model License (categoria "other"); es necesario revisar los terminos del archivo LICENSE y las atribuciones de NOTICE antes de uso comercial.
- La cuantizacion Q4_K_M introduce una perdida de precision frente a BF16 (KL de 0.009271 y top-1 del 95.534% en WikiText-2), aceptable para la mayoria de usos pero a considerar en tareas sensibles.
- El modelo genera trazas de razonamiento por defecto, lo que incrementa el consumo de tokens; puede desactivarse mediante bandera en la plantilla de chat con una ligera perdida de precision en prompts complejos.
- Requiere llama.cpp version cd959ba o posterior para un funcionamiento correcto.
- No se documenta soporte de tool calling ni function calling, lo que limita su uso en pipelines de agentes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Model card upstream (commit): https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16/blob/bf77c3174f68ad409e1c2aa60daeb46e32d1c606/README.md
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3-nano-30b-a3b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- llama.cpp (commit cd959ba): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Paper (arXiv 2512.20848): https://arxiv.org/abs/2512.20848
- Paper (arXiv 2512.20856): https://arxiv.org/abs/2512.20856
- Datasets de pre-entrenamiento Nemotron: https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets
- Datasets de post-entrenamiento Nemotron v3: https://huggingface.co/collections/nvidia/nemotron-post-training-v3
- Pagina de desarrollador Nemotron: https://developer.nvidia.com/nemotron
- Chat en build.nvidia.com: https://build.nvidia.com/nvidia/nemotron-3-nano-30b-a3b
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Discord NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
