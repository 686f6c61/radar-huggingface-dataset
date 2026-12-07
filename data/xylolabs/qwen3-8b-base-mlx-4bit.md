# Xylolabs/Qwen3-8B-Base-MLX-4bit

## Resumen

Qwen3-8B-Base-MLX-4bit es una cuantizacion de 4 bits del modelo base Qwen3-8B-Base de Alibaba Qwen, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion en hardware Apple Silicon. El modelo original es un transformer denso de 8.190.735.360 parametros entrenado desde cero como modelo base (sin ajuste de instrucciones), lo que lo hace adecuado como punto de partida para fine-tuning o para tareas de generacion de texto sin formato conversacional predefinido.

La relevancia de esta publicacion concreta reside en el proceso de cuantizacion: Xylolabs reporta metricas de fidelidad frente a la referencia BF16 (KL divergence de 0,024076 en WikiText-2 y 0,015168 en held-out, con una concordancia top-1 del 92,37% y 94,29% respectivamente) manteniendo el checkpoint en 5,00 GB. Eso permite ejecutar un modelo de 8B en equipos Apple con memoria unificada de 128 GB o superior con una ventana de contexto declarada de 32K tokens.

El repositorio tiene un uso muy limitado (90 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que debe considerarse una alternativa niche frente a las cuantizaciones GGUF mas establecidas. La licencia Apache-2.0 heredada del modelo base facilita su uso comercial, aunque el autor no detalla los idiomas soportados ni la composicion del dataset de entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3, modelo base) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit (MLX); existe variante 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx-lm` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-8B-Base, un transformer denso de la familia Qwen3. La model card de esta cuantizacion no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; al tratarse de un modelo base, es esperable que no incluya ajuste por preferencias, pero este dato no se confirma en la informacion disponible.

La innovacion tecnica de esta publicacion es el pipeline de cuantizacion de Xylolabs (referenciado en su repositorio `tensix-bfp-gptq`), que produce pesos de 4 bits compatibles con MLX y publica metricas de fidelidad frente a BF16: KL divergence y concordancia top-1 sobre WikiText-2 y un conjunto held-out. El checkpoint resultante ocupa 5,00 GB, frente a los 8,70 GB de la variante 8-bit del mismo autor. No se documentan tecnicas de decodificacion especulativa ni mecanismos de atencion alternativos en esta ficha.

## Capacidades

- Generacion de texto autoregresiva sin formato conversacional predefinido (modelo base).
- Punto de partida para fine-tuning supervisado y ajuste de instrucciones.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3-8B-Base (sin garantias especificas documentadas en esta cuantizacion).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no documentadas en esta ficha.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.
- Ejecucion nativa en Apple Silicon mediante `mlx-lm`.

## Casos de uso

- Fine-tuning en Apple Silicon: el checkpoint de 4 bits y 5,00 GB permite iterar sobre un modelo de 8B en equipos con memoria unificada de 128 GB o mas, usando MLX como backend de entrenamiento o como base para LoRA.
- Generacion de texto en local para prototipado: `mlx_lm.generate` con el prompt de ejemplo de la model card permite validar rapidamente la calidad de la cuantizacion antes de comprometerse con un despliegue mayor.
- Evaluacion de fidelidad de cuantizacion: las metricas KL y top-1 publicadas permiten comparar el impacto de 4 bits frente a 8 bits y BF16 en un mismo equipo, util para decidir el compromiso tamano/calidad en produccion.
- Investigacion sobre modelos base: al no tener ajuste de instrucciones, es adecuado para estudiar comportamiento de modelos base y para experimentos de interpretabilidad y probing.
- Generacion de texto offline en portatiles Apple: con 5,00 GB de pesos y contexto de 32K, cabe en un MacBook con 128 GB de memoria unificada y permite trabajar sin conexion.
- Base para pipelines de evaluacion comparativa: la existencia de variantes 4-bit y 8-bit del mismo autor facilita experimentos controlados sobre el efecto de la cuantizacion en tareas downstream.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K):

| Metrica | Xylolabs MLX 4-bit | Xylolabs MLX 8-bit |
|---|---:|---:|
| Tamano | 5,00 GB | 8,703049 GB |
| WikiText-2 KL | 0,024076 | 0,002972 |
| WikiText-2 top-1 | 92,37% | 95,691% |
| Held-out KL | 0,015168 | 0,001163 |
| Held-out top-1 | 94,29% | 97,725% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 5,00 GB solo para pesos; la model card recomienda equipos Apple Silicon con 128 GB, 256 GB o 512 GB de memoria unificada para contexto de 32K.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada; no se documenta soporte para CUDA.
- Cabe en GPU consumer: no aplica en el sentido habitual; el formato MLX esta pensado para Apple Silicon, no para GPUs NVIDIA o AMD.
- Opciones de despliegue: `mlx-lm` (unica via documentada).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Xylolabs/Qwen3-8B-Base-MLX-4bit | 8,19B | 32K | MLX 4-bit | Apache-2.0 | Foco Apple Silicon |
| Xylolabs/Qwen3-8B-Base-MLX-8bit | 8,19B | 32K | MLX 8-bit | Apache-2.0 | Mayor fidelidad, 8,70 GB |
| Qwen/Qwen3-8B-Base | 8,19B | no disponible | safetensors BF16 | Apache-2.0 | Modelo original sin cuantizar |

No se dispone de datos de benchmarks de tareas para comparar rendimiento entre estas variantes; la unica comparacion publicada es la de fidelidad de cuantizacion recogida en la seccion anterior.

## Limitaciones y advertencias

- Es un modelo base: no esta ajustado para seguir instrucciones ni para formato conversacional; requiere prompting cuidadoso o fine-tuning previo.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingue.
- La cuantizacion a 4 bits introduce degradacion medible (KL de 0,024076 en WikiText-2 frente a 0,002972 en 8 bits); para tareas sensibles a la fidelidad, considerar la variante 8-bit.
- Dependencia exclusiva del ecosistema MLX: no es portable directamente a vLLM, llama.cpp, Ollama o TGI sin reconversion.
- Adopcion muy baja (90 descargas, 0 likes) y publicacion reciente; no hay evidencia de uso en produccion.
- Licencia Apache-2.0 permite uso comercial, pero el autor remite a la licencia del modelo base y a las notas en `NOTICE`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-8bit
- MLX: https://github.com/ml-explore/mlx
- Repositorio de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- CSV de accuracy por tamano: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-4bit/blob/main/accuracy-by-size.csv
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-4bit/blob/main/BENCHMARKS.md
