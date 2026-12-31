# tyzhu/Ouro-2.6B-TOFU-LoopNPO-seed0

## Resumen
Ouro-2.6B-TOFU-LoopNPO-seed0 es un checkpoint derivado de ByteDance/Ouro-2.6B que aplica desaprendizaje automatico (machine unlearning) sobre el subconjunto forget10 del dataset TOFU (Toxic Opinions Forgetting). Lo publica Tongyao Zhu (perfil `tyzhu`) como parte del trabajo "Shared Weights, Uneven Forgetting: Unlearning in Looped Language Models", y su foco es estudiar como un transformer con pesos compartidos entre bucles olvida informacion de manera desigual segun el bucle.

El metodo, denominado LoopNPO, promedia la perdida NPO (Negative Preference Optimization) evaluada en los bucles 1, 2, 3 y 4 de la arquitectura recurrente de Ouro. El entrenamiento consta de 130 pasos con semilla 0. Tras el desaprendizaje, se reajusta unicamente la compuerta de salida (exit gate, una capa lineal) para que su distribucion de salida coincida con la del modelo original.

Es relevante para investigadores en graphically privacidad y seguridad de modelos, no como un modelo de produccion: sus propios autores indican que los checkpoints son artefactos de investigacion para estudiar desaprendizaje y que no estan pensados para despliegue.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente con bucles y pesos compartidos (looped transformer, arquitectura Ouro) |
| Parametros totales | 2.667.974.657 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; pesos almacenados en FP32 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True`); repo de 10,7 GB |

## Arquitectura y entrenamiento
El modelo base, ByteDance/Ouro-2.6B, emplea una arquitectura looped transformer: a diferencia de un Transformer estandar, iterra un bloque con pesos compartidos durante N bucles (1 a 4) antes de producir la salida. Este diseño reduce el numero de parametros y permite interpretar cada bucle como un paso de computo adicional. Sobre ese modelo preentrenado, este checkpoint aplica desaprendizaje fina-tuneando con `locuslab/TOFU` forget10.

El proceso de desaprendizaje es el siguiente: se entrena durante 130 pasos con LoopNPO, que promedia las perdidas NPO de los cuatro bucles por separado, y con semilla 0. Despues del entrenamiento se refita la compuerta de salida (una capa lineal) para alinear su distribucion de salida con la del modelo original sin modificar el resto de pesos. Los autores reportan la fraccion de conocimiento residual sobre el conjunto forget: 0,001 en el bucle 1, 0,024 en el bucle 2, 0,028 en el bucle 3 y 0,033 en el bucle 4 (un bucle se considera "limpiado" cuando la media entre semillas es <=0,10). No se especifican detalles sobre datos de preentrenamiento, RLHF ni DPO del modelo base.

## Capacidades
- Generacion de texto en ingles (pipeline `text-generation`).
- Lectura de la salida en cada bucle individual (1 a 4) mediante la funcion `readouts` del paquete `looped-unlearning`.
- Capacidad de desaprendizaje verificable: las metricas de conocimiento residual indican que el modelo ha olvidado la informacion del conjunto forget10 con ratios entre 0,001 y 0,033 segun el bucle.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- El modelo usa codigo personalizado del release original de Ouro; se probo con `transformers==4.57.1`.

## Casos de uso
- Investigacion en desaprendizaje de lenguajes: el checkpoint sirve como sujeto de estudio para medir como se distribuye el olvido a lo largo de los bucles 1 a 4 en arquitecturas con pesos compartidos, comparando con el resto de checkpoints de la familia.
- Evaluacion de metodos NPO frente a NPO en un bucle (NPO4): comparar `Ouro-2.6B-TOFU-NPO4-seed0` con `Ouro-2.6B-TOFU-LoopNPO-seed0` permite aislar el efecto de promediar la perdida entre bucles.
- Reproduccion de resultados del paper: el checkpoint forma parte del conjunto de artefactos liberados para reproducir las mediciones de "Shared Weights, Uneven Forgetting" con la semilla 0.
- Estudio de la compuerta de salida: al haberse refit la exit gate sin cambiar pesos internos, el modelo es adecuado para experimentos sobre calibracion de salida y distribucion de salida en transformers recurrentes.
- Validacion de protocolos de privacidad: util como pieza negativa o de control en pipelines que evaluan si un modelo ha olvidado contenido concreto (ratio de conocimiento residual bajo umbrales de 0,10).
- Analisis de estabilidad entre semillas: junto a `seed1` y `seed2` de NPO4, y a `LoopNPO-seed1`, permite medir la varianza de los resultados entre semillas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos son los ratios de conocimiento residual del conjunto forget en TOFU:

| Metrica | Valor |
|---|---:|
| Conocimiento residual, bucle 1 | 0,001 |
| Conocimiento residual, bucle 2 | 0,024 |
| Conocimiento residual, bucle 3 | 0,028 |
| Conocimiento residual, bucle 4 | 0,033 |

## Requisitos de hardware
- VRAM estimada para inferencia con ~2,67B parametros en FP32: aproximadamente 10,7 GB para los pesos, mas memoria de activaciones y cache KV segun secuencia. En BF16 se reduce a ~5,3 GB.
- El ejemplo de uso de la model card ejecuta el modelo en una GPU tambien `device="cuda"`, con `torch.bfloat16`; no se especifican GPUs minimas.
- Cabida en GPUs de consumo: con cuantizacion o BF16 puede caber en GPUs con 8 a 12 GB de VRAM, pero no existen cuantizaciones GGUF/AWQ/GPTQ publicadas ni verificadas para este checkpoint.
- Opciones de despliegue: `transformers==4.57.1` con `trust_remote_code=True`, y el paquete `looped-unlearning` (funciones `load_model`, `load_tokenizer`, `readouts`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Advertencia: los pesos se almacenan en FP32 y el repo pesa 10,7 GB; esto incrementa el coste de almacenamiento y descarga.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `tyzhu/Ouro-2.6B-TOFU-LoopNPO-seed0` | 2,67B | no disponible | Apache 2.0 | Desaprendizaje con LoopNPO, 130 pasos, semilla 0 |
| `tyzhu/Ouro-2.6B-TOFU-NPO4-seed0` | ~2,67B | no disponible | Apache 2.0 | Mismo modelo base, desaprendizaje NPO4 sin promediar entre bucles |
| `tyzhu/Ouro-2.6B-TOFU-retain90` | ~2,67B | no disponible | Apache 2.0 | Control de retencion sobre TOFU retain90 |
| `tyzhu/Ouro-2.6B-TOFU-original` | ~2,67B | no disponible | Apache 2.0 | Modelo base sin desaprendizaje |
| `ByteDance/Ouro-2.6B` | 2,67B | no disponible | no disponible | Modelo base de ByteDance |

No se dispone de datos de rendimiento que permitan comparar estos checkpoints mas alla de las metricas de conocimiento residual del apartado anterior.

## Limitaciones y advertencias
- Los autores indican explicitamente que se trata de artefactos de investigacion para estudiar desaprendizaje y que no estan destinados a despliegue.
- El modelo solo soporta ingles; no hay datos de otros idiomas.
- Longitud de contexto, datos de preentrenamiento y procedimiento de alineacion del modelo base no estan disponibles.
- El reajuste de la exit gate cambia la salida ponderada por la compuerta y la salida adaptativa respecto al run original del paper; solo la salida en bucles fijos 1 a 4 coincide con el run de LoopNPO.
- Requiere codigo personalizado (`trust_remote_code=True`) y una version concreta de `transformers`, lo que introduce riesgo de incompatibilidad con versiones futuras.
- Los pesos se almacenan en FP32, con un tamaño de repositorio de 10,7 GB, poco practico para despliegue en memoria.
- TOFU describe autores ficticios; las metricas de olvido se refieren a ese conjunto sintetico y no garantizan olvido de datos del mundo real.
- El checkpoint tiene semilla 0 y un unico run de 130 pasos; no hay garantia de que el comportamiento se generalice a otros conjuntos forget o a otros dominios.
- No se han publicado benchmarks de calidad general (MMLU, HumanEval, etc.), por lo que no se puede evaluar la degradacion de capacidades fuera del conjunto forget.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-LoopNPO-seed0
- Paper: https://arxiv.org/abs/2612.49111
- Repositorio de codigo: https://github.com/tongyao-zhu/looped-unlearning
- Checkpoint original: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-original
- Checkpoint retain90: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-retain90
- Checkpoint NPO4 seed0: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-NPO4-seed0
- Checkpoint NPO4 seed1: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-NPO4-seed1
- Checkpoint NPO4 seed2: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-NPO4-seed2
- Checkpoint LoopNPO seed1: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-LoopNPO-seed1
- Modelo base: https://huggingface.co/ByteDance/Ouro-2.6B
- Dataset TOFU: https://huggingface.co/datasets/locuslab/TOFU
