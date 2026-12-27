# Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit

## Resumen
Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Qwen/Qwen3-4B-Instruct-2507, publicada por Xylolabs para su ejecución con la librería `mlx-lm` sobre el framework MLX. El modelo base es un transformer denso de ~4.000 millones de parámetros de la familia Qwen3, ajustado para instrucciones y conversación, con una licencia permisiva Apache 2.0.

El artefacto resuelve el problema de ejecutar el modelo en hardware Apple Silicon: el repo ocupa 2,3 GB (frente al estado BF16 de referencia), lo que permite cargarlo en Mac con memoria unificada moderada, algo crítico para desarrollo local sin GPU dedicada. Es relevante porque Xylolabs publica métricas de degradación cuantitativa comparativas (KL y top-1) frente al modelo BF16 de referencia y frente a cuantizaciones alternativas de 3, 6 y 8 bits.

La cuantización se distribuye en formato MLX con pesos safetensors; no es un modelo base independiente, sino una variante cuantizada del modelo oficial de Alibaba/Qwen (Qwen3-4B-Instruct-2507), por lo que sus capacidades y limitaciones heredan las del original.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado en MLX |
| Parámetros totales | ~4B en el modelo base (recuento no verificado en el repo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | 4-bit MLX; existen builds de 3, 6 y 8 bits de la misma serie |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamaño del repo 2,3 GB |

## Arquitectura y entrenamiento
El modelo base es Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parámetros desarrollado por Qwen, ajustado para instrucciones y conversación en la revisión 2507. Xylolabs no reentrena el modelo: aplica una cuantización a 4 bits específica para el runtime MLX de Apple, con pesos empaquetados en safetensors y soporte `mlx-lm`.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF/DPO) del modelo base. El repo incluye un `changelog` que indica que el 1 de diciembre de 2026 se sustituyeron los pesos de 4 bits por una build de 2,32 GB.

## Capacidades
- Generación de texto y conversación en modo instrucciones (pipeline `text-generation`, tag `conversational`).
- Razonamiento y código, heredados del modelo base Qwen3-4B-Instruct.
- Multilingüismo del modelo base Qwen3 (el repo no declara la lista de idiomas).
- Soporte de ejecución local en Apple Silicon mediante `mlx-lm`.
- Capacidad de tool calling / agentes: no confirmada en la información proporcionada para esta ficha.

## Casos de uso
- Asistentes locales en Mac: ejecutar el modelo con `mlx-lm.generate` para prototipar chatbots o asistentes de escritorio completamente offline en Apple Silicon.
- Generación de texto en herramientas CLI: integrar el modelo en scripts de línea de comandos mediante `mlx_lm` para tareas de resumen, reformulación o extracción.
- Desarrollo de pruebas de inferencia cuantizada: comparar la salida del modelo 4-bit frente a las builds de 3, 6 y 8 bits de la misma serie usando las métricas KL y top-1 publicadas.
- Prototipado de aplicaciones de atención al cliente: construir agentes conversacionales de bajo coste en entornos de desarrollo con memoria unificada limitada.
- Automatización de documentación técnica: generar borradores, changelogs o notas técnicas en flujos locales sin enviar datos a la nube.
- Evaluación de pipelines de cuantización: usar los CSV y gráficas de accuracy-by-size del repo para estudiar el compromiso tamaño/precisión en cuantizaciones 4-bit.

## Benchmarks y rendimiento
Métricas publicadas por Xylolabs frente al modelo BF16 de referencia (KL divergence y top-1 agreement):

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 2,32 GB | 0,061853 | 87,95% | 0,051801 | 88,94% | 0,055271 | 88,92% |
| Xylolabs MLX 8-bit | 4,27 GB | 0,000614 | 98,63% | 0,000708 | 98,69% | 0,000567 | 98,96% |
| Xylolabs MLX 6-bit | 3,37 GB | 0,002537 | 97,09% | 0,002420 | 97,57% | 0,002365 | 97,41% |
| Xylolabs MLX 3-bit | 2,04 GB | 0,115213 | 85,83% | 0,116386 | 85,57% | 0,104573 | 86,02% |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K para esta cuantización.

## Requisitos de hardware
- VRAM/memoria estimada: ~2,3 GB de pesos en memoria unificada para la build 4-bit; añadir overhead del runtime MLX y del contexto.
- Plataforma objetivo: Apple Silicon (M1/M2/M3/M4). MLX no está soportado oficialmente en GPUs NVIDIA/AMD.
- Cabe con holgura en Mac con 8 GB de memoria unificada (por ejemplo, MacBook Air M1); recomendable 16 GB para contextos largos y uso concurrente.
- Opciones de despliegue: `mlx-lm` (recomendado por el autor, versión 0.32.2 en el quickstart), `mlx_lm.generate`; no aplica vLLM, llama.cpp u Ollama directamente por el formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit | ~4B (base) | No disponible | KL ~0,06; top-1 ~88% vs BF16 | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit | ~4B (base) | No disponible | KL ~0,0006; top-1 ~98,6% | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-3bit | ~4B (base) | No disponible | KL ~0,115; top-1 ~85,8% | Apache 2.0 | Hugging Face (MLX) |
| Qwen/Qwen3-4B-Instruct-2507 (BF16) | ~4B | No disponible | Referencia | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- La cuantización 4-bit introduce una degradación medible: top-1 agreement de ~88% frente al BF16 de referencia y KL ~0,06, lo que puede afectar tareas sensibles a precisión.
- Riesgo de alucinación inherente a un modelo de ~4B y agravado por la cuantización.
- El modelo solo se ejecuta de forma práctica en Apple Silicon con MLX; no es portable a entornos CUDA sin reconversión.
- La model card no detalla la lista de idiomas ni la longitud de contexto; no se deben asumir sin verificar contra el modelo base Qwen3.
- Licencia Apache 2.0 permisiva para uso comercial, sujeto a las obligaciones de atribución (`LICENSE` y `NOTICE`).
- El repo tiene un recuento de parámetros no verificado; no inferir tamaño real ni VRAM exacta a partir de él.
- No se dispone de pruebas de tool calling ni de modo razonamiento en esta cuantización.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-instruct-2507-mlx-4bit/
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Build 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit
- Build 6-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit
- Build 3-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-3bit
- CSV de accuracy: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit/blob/main/accuracy-by-size.csv
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit/blob/main/BENCHMARKS.md
