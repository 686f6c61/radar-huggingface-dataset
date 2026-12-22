# Xylolabs/Raon-1-mini-MLX-4bit

## Resumen

Raon-1-mini MLX 4-bit es una cuantización en 4 bits del modelo KRAFTON/Raon-1-mini, publicada por Xylolabs y empaquetada en formato MLX para su ejecución en Apple Silicon mediante la librería `mlx-lm`. El modelo base es una arquitectura Mixture-of-Experts (MoE) orientada a generación de texto y conversación, con soporte nativo para coreano e inglés, y con un modo de razonamiento activado por defecto (etiquetas think) que puede desactivarse mediante configuración de plantilla de chat.

La relevancia de esta variante radica en que reduce el tamaño de los pesos a 19,90 GB, lo que permite ejecutar un modelo MoE de gran tamaño en equipos con memoria unificada de Apple (Mac Studio, MacBook Pro de gama alta) sin necesidad de GPUs dedicadas. Xylolabs publica métricas de fidelidad de la cuantización (divergencia KL y acuerdo top-1 frente a los pesos MXFP8 de referencia de KRAFTON), lo que facilita evaluar el impacto de la compresión en 4 bits antes de desplegarlo.

La ficha se basa únicamente en la información disponible en la model card y los metadatos de Hugging Face; los datos no publicados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer (según etiqueta `moe`; detalles internos no disponibles) |
| Parametros totales | no disponible (el recuento de parámetros figura como no verificado en los metadatos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); el autor publica también una variante MLX 8-bit |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors); requiere `mlx` y `mlx-lm` |

## Arquitectura y entrenamiento

El modelo base, KRAFTON/Raon-1-mini, es un modelo de tipo Mixture-of-Experts según las etiquetas del repositorio. Xylolabs no ha publicado en esta ficha el número de expertos, la dimensión de las capas, la ventana de contexto ni el volumen de tokens de entrenamiento; toda esa información corresponde al repositorio del modelo base y no está disponible en la información proporcionada.

La contribución de esta variante es exclusivamente de cuantización: Xylolabs convirtió los pesos MXFP8 de KRAFTON a 4 bits en formato MLX. El repositorio incluye `raon_mlx_model.py` (código de KRAFTON con sus avisos en `NOTICE`) y un registro de cambios que indica que el 2026-12-02 se reemplazaron los pesos de 4 bits, reduciendo la KL en el conjunto held-out de 0,0193 a 0,0138. Según la model card, el modelo "piensa" por defecto (etiquetas think) y puede configurarse para responder directamente con `--chat-template-config '{"enable_thinking": false}'`.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Modo de razonamiento activado por defecto (etiquetas think), desactivable por configuración de plantilla de chat.
- Soporte nativo de coreano e inglés.
- Arquitectura MoE, lo que en principio reduce el coste de inferencia respecto a un modelo denso del mismo tamaño total (los parámetros activos no están publicados).
- Ejecución local en Apple Silicon mediante `mlx-lm` (`mlx_lm.generate` y `mlx_lm.chat`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: con 19,90 GB de pesos en 4 bits, el modelo puede ejecutarse en equipos Apple con memoria unificada alta usando `mlx_lm.chat`, ofreciendo un asistente privado sin conexión a la nube para usuarios coreano-hablantes o bilingües ko/en.
- Razonamiento asistido con modo think: para tareas que requieren cadena de razonamiento (análisis de problemas, explicaciones paso a paso), el modo de pensamiento activado por defecto permite obtener respuestas más elaboradas; para consultas simples se puede desactivar y reducir latencia.
- Prototipado de aplicaciones bilingües ko/en: el soporte nativo de coreano e inglés lo hace adecuado para demos de chatbots, resúmenes o generación de contenido en mercados coreanos sin depender de APIs externas.
- Evaluación de cuantizaciones en pipelines de investigación: las métricas publicadas (KL y acuerdo top-1 frente a MXFP8) permiten usar esta variante como referencia para estudiar el impacto de la cuantización 4-bit en modelos MoE.
- Generación de texto por lotes en estaciones de trabajo Apple: mediante `mlx_lm.generate` se pueden procesar prompts de forma programática para tareas de etiquetado, reescritura o generación de borradores en local.
- Desarrollo y pruebas de integración con `mlx-lm`: el repositorio documenta versiones exactas (`mlx==0.32.4`, `mlx-lm==0.32.2`, `transformers==5.20.1`), lo que facilita reproducir el entorno en CI o en entornos de desarrollo reproducibles.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización (divergencia KL y acuerdo top-1) frente a los pesos MXFP8 de KRAFTON desquantizados a BF16:

| Cuantización | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 19,90 GB | 0,044341 | 91,51% | 0,014744 | 94,24% | 0,013776 | 93,90% |
| Xylolabs MLX 8-bit | 30,599402 GB | 0,009532 | 95,420% | 0,004958 | 96,550% | 0,003637 | 96,470% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos en 4 bits ocupan 19,90 GB; se necesita memoria adicional para el contexto KV y el runtime de MLX (no cuantificada en la información disponible).
- Plataforma: MLX está diseñado para Apple Silicon (memoria unificada); no se documenta ejecución en GPUs NVIDIA o AMD.
- GPU recomendadas: no disponible; el formato MLX no está orientado a GPUs discretas.
- Cabe en GPU de consumo: no aplica en el sentido habitual; requiere un Mac con memoria unificada suficiente (el tamaño del repo, 19,9 GB, da una cota inferior).
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`, `mlx_lm.chat`) con `mlx==0.32.4`, `mlx-lm==0.32.2` y `transformers==5.20.1`. No se documentan vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/Raon-1-mini-MLX-4bit | no disponible (MoE) | no disponible | KL held-out 0,013776; top-1 93,90% frente a MXFP8 | Apache 2.0 | MLX safetensors, 19,90 GB |
| Xylolabs/Raon-1-mini-MLX-8bit | no disponible (MoE) | no disponible | KL held-out 0,003637; top-1 96,470% | Apache 2.0 | MLX safetensors, 30,60 GB |
| KRAFTON/Raon-1-mini (base, MXFP8) | no disponible (MoE) | no disponible | referencia de las métricas KL | no disponible en la información proporcionada | MXFP8 (referencia) |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización 4-bit introduce pérdida de fidelidad frente a los pesos MXFP8: KL de 0,044341 en WikiText-2 y acuerdo top-1 del 91,51%, inferior a la variante 8-bit (KL 0,009532, top-1 95,420%).
- El recuento de parámetros figura como no verificado en los metadatos; no deben inferirse tamaño de pesos ni requisitos de VRAM a partir de él.
- Idiomas limitados a coreano e inglés; el rendimiento en castellano no está documentado.
- El modo de razonamiento está activado por defecto, lo que incrementa la latencia y el consumo de tokens si no se desactiva explícitamente.
- Ejecución restringida al ecosistema MLX (Apple Silicon); no hay pesos GGUF ni soporte documentado para vLLM, llama.cpp u Ollama.
- Licencia Apache 2.0: permite uso comercial con atribución y avisos; el repositorio incluye `LICENSE` y `NOTICE` con avisos de KRAFTON que deben conservarse.
- Riesgo de alucinación: no se han publicado evaluaciones específicas en la información disponible.
- Sesgos conocidos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-MLX-4bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Variante 8-bit: https://huggingface.co/Xylolabs/Raon-1-mini-MLX-8bit
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/raon-1-mini-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
