# Xylolabs/Ornith-1.5-9B-MLX-6bit

## Resumen

Ornith-1.5-9B-MLX-6bit es una cuantizacion en 6 bits del modelo Ornith-1.5-9B de ornith-ai, convertida y optimizada por Xylolabs para ejecutarse con MLX, el framework de aprendizaje automatico de Apple para sus chips de silicio. El modelo base es un transformer denso de 9.000 millones de parametros disenado para despliegue en una sola GPU y, gracias a su cuantizacion, en dispositivos Apple con memoria unificada.

La relevancia de esta version reside en su equilibrio entre huella de memoria y fidelidad numerica: con 7,566 GB de pesos en disco, mantiene una divergencia KL de 0,005471 frente a la referencia BF16 en WikiText-2 y un 96,83% de acuerdo top-1, lo que la situa entre la cuantizacion de 4 y la de 8 bits en calidad, con un ahorro de mas de 2 GB respecto a esta ultima. La cuantizacion emplea precision diferenciada: capas de atencion, MLP y embeddings en 6 bits afines con group_size=64, mientras que normalizaciones y parametros de GatedDeltaNet permanecen en BF16/FP32.

Incluye ademas un drafter MTP de 8 bits (model-mtp.safetensors, 290 MB) para decodificacion especulativa en oMLX, lo que permite acelerar la generacion en equipos Apple sin sacrificar calidad. La licencia MIT, heredada del modelo base, facilita su integracion en proyectos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion GatedDeltaNet (lineal/hibrida) y MTP |
| Parametros totales | 9.000 millones (segun el nombre del modelo; no verificado en la informacion disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits afines (group_size=64) en embeddings, lm_head, atencion y MLP; BF16/FP32 en normalizaciones y parametros de GatedDeltaNet |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX), mas model-mtp.safetensors para decodificacion especulativa |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B es un transformer denso de 9.000 millones de parametros que hereda de Qwen3.5 y Gemma4, con preentrenamiento continuado, mid-training y post-training adicionales. Su innovacion principal, segun la model card, es un bucle de auto-mejora de extremo a extremo que optimiza conjuntamente la generacion de tareas, la construccion de scaffolds y los rollouts de soluciones mediante aprendizaje por refuerzo: en lugar de depender de tareas fijas curadas por humanos, el modelo genera continuamente nuevas tareas de entrenamiento y descubre estrategias para resolverlas. El detalle de la composicion del dataset, el numero de tokens y el uso de RLHF/DPO no esta disponible.

La capa de atencion combina atencion estandar con bloques GatedDeltaNet (atencion lineal/hibrida), y el modelo incluye un drafter MTP (multi-token prediction) para decodificacion especulativa. La cuantizacion de Xylolabs aplica 6 bits afines con group_size=64 a embeddings, lm_head (no atado), proyecciones q/k/v/o de atencion, capas linear_attn y proyecciones gate/up/down del MLP; las normalizaciones, A_log, dt_bias y conv1d de GatedDeltaNet se conservan en BF16 o FP32.

## Capacidades

- Generacion de texto conversacional y de proposito general en tarea de text-generation.
- Razonamiento, codigo y matematicas segun las capacidades heredadas del modelo base Ornith-1.0 (desarrollado sobre Qwen3.5 y Gemma4).
- Soporte de decodificacion especulativa mediante MTP en oMLX >= 0.8.6rc1 (mtp_enabled = true).
- Optimizado para inferencia en Apple Silicon a traves de MLX y mlx-lm.
- Integracion con agentes de codigo via instrucciones de arranque rapido.
- Capacidades multilingues: no disponible.

## Casos de uso

- Ejecucion local en Mac: el modelo cabe en memoria unificada de equipos Apple de gama alta (7,566 GB de pesos), lo que permite inferencia privada sin conexion para resumen y redaccion en portatiles y como sobremesa.
- Prototipado rapido con mlx-lm: sirve como base para desarrolladores que quieren probar modelos de 9B en local sin infraestructura GPU, con un unico comando de arranque.
- Generacion asistida de codigo con agentes: el modelo incluye un drafter MTP que acelera la generacion en oMLX, adecuado para entornos de desarrollo donde la latencia interactiva importa.
- Aplicaciones conversacionales con contexto largo: aunque la longitud de contexto no esta publicada, la arquitectura GatedDeltaNet esta orientada a atencion eficiente en secuencias largas; util para asistentes multi-turno en local.
- Despliegue en CI/CD o pipelines de evaluacion: al ser una cuantizacion verificada con metricas KL frente a BF16, es apta para pruebas de regresion de calidad y comparativas de cuantizaciones.
- Investigacion sobre cuantizacion: el repo documenta la precision por capa, los archivos de 3, 4, 6 y 8 bits y sus curvas KL/top-1, lo que lo convierte en un caso de estudio reproducible para estudiar el compromiso precision-memoria.

## Benchmarks y rendimiento

Resultados de la cuantizacion frente a la referencia PyTorch BF16 (8-bit evaluado en fp16) en WikiText-2 (80x512), chat de texto plano (37x512) y prosa retenida (40x512):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---|---|---|---|---|---|---|---|
| Xylolabs MLX 6-bit | 7,566 | 0,005471 | 96,83% | 0,003193 | 97,86% | 0,004809 | 97,25% | 6/7 |
| Xylolabs MLX 8-bit | 9,805 | 0,002737 | 97,41% | 0,001107 | 98,42% | 0,001484 | 98,12% | - |
| Xylolabs MLX 4-bit | 5,431 | 0,046265 | 90,18% | 0,032751 | 92,47% | 0,046145 | 90,61% | 6/7 |
| Xylolabs MLX 3-bit | 4,126 | 0,171576 | 81,87% | 0,137884 | 85,07% | 0,176864 | 82,12% | 6/7 |

Referencia BF16: 6/7 en answer check con decodificacion greedy en mlx-lm. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 7,566 GB de pesos en disco; en ejecucion se necesita espacio adicional para cache KV y activaciones, no cuantificado en la informacion disponible.
- GPU recomendadas: Apple Silicon (M-series) con al menos 16 GB de memoria unificada para margen operativo; el modelo base esta disenado para despliegue en una sola GPU.
- Cabe en GPU consumer: si, en Mac con Apple Silicon de 16 GB o mas; en GPU NVIDIA/AMD no es el formato nativo (requiere MLX, exclusivo de Apple).
- Opciones de despliegue: mlx-lm (comando mlx_lm.generate), oMLX >= 0.8.6rc1 con MTP especulativo (omlx serve), descarga via hf download.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KL frente a BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Ornith-1.5-9B-MLX-6bit | 9B denso | no disponible | WikiText-2 KL 0,005471; top-1 96,83% | MIT | Hugging Face |
| Xylolabs Ornith-1.5-9B-MLX-8bit | 9B denso | no disponible | WikiText-2 KL 0,002737; top-1 97,41% | MIT | Hugging Face |
| Xylolabs Ornith-1.5-9B-MLX-4bit | 9B denso | no disponible | WikiText-2 KL 0,046265; top-1 90,18% | MIT | Hugging Face |
| ornith-ai/Ornith-1.5-9B (base BF16) | 9B denso | no disponible | referencia | MIT | Hugging Face |

## Limitaciones y advertencias

- Modelo exclusivo para MLX: no es ejecutable directamente en vLLM, llama.cpp, Ollama ni TGI sin reconvertir los pesos.
- Sesgos conocidos: no disponible en la informacion proporcionada; el modelo base se entrena con auto-mejora y RL, lo que puede introducir sesgos derivados de las tareas generadas.
- Riesgo de alucinacion: inherente a modelos de 9B; la cuantizacion de 6 bits anade una divergencia KL baja pero no nula (0,005471 en WikiText-2).
- Idiomas y contexto: no se especifican idiomas soportados ni longitud de contexto; no asumir cobertura multilingue sin validacion.
- Licencia MIT: permite uso comercial, pero conviene revisar la licencia del modelo base y las condiciones de los datos de entrenamiento.
- El MTP especulativo requiere oMLX >= 0.8.6rc1 (version release candidate).
- El recuento de parametros de 9B proviene del nombre del modelo y no esta verificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-6bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Cuantizacion 8-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-8bit
- Cuantizacion 4-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-4bit
- Cuantizacion 3-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-3bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/ornith-1.5-9b-mlx-6bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion Tensix BFP-GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Ornith-1.5: https://ornith.ai/ornith_1_5.html
