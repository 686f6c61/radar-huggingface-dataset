# YuvrajSingh9886/mathy-smollm2-sft-lora-k0

## Resumen
`mathy-smollm2-sft-lora-k0` es un adaptador LoRA publicado por YuvrajSingh9886 dentro del proyecto Mathy, orientado a mejorar el razonamiento matematico de modelos instruct pequenos mediante ajuste supervisado (SFT) sobre el conjunto de datos GSM8K. El adaptador se aplica sobre `HuggingFaceTB/SmolLM2-360M-Instruct`, un transformer decoder-only de 360 millones de parametros, y ensena al modelo a emitir la respuesta con una estructura fija de etiquetas `reasoning` y `answer`.

El entrenamiento se realizo con TRL `SFTTrainer` en Apple Silicon (MPS, bf16), usando LoRA con rango 16, alpha 128 y dropout 0.05 sobre todas las capas lineales, sin ejemplos few-shot (k=0). El checkpoint publicado corresponde solo al estado final del entrenamiento (4 epocas, seleccion por `eval_loss`), con una tasa de aprendizaje de 2.607e-4 obtenida mediante un estudio de Optuna. El modelo alcanza un 18.35 % de exact-match estricto en GSM8K test (n=1319, decodificacion greedy, 3 semillas) y un 96.6 % de salidas con etiquetas bien formadas.

Es relevante porque muestra hasta donde puede llegar un ajuste LoRA barato en un modelo de menos de 400 M de parametros para tareas aritmeticas de varios pasos, y porque sirve como inicializador del adaptador SFT para la variante GRPO k=0 del mismo proyecto. Su utilidad practica queda limitada a experimentacion y prototipado: la precision absoluta es baja y el alcance linguistico declarado es solo ingles.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base SmolLM2-360M-Instruct) con adaptador LoRA |
| Parametros totales | 360 millones (modelo base); parametros del adaptador LoRA no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; `max_length` de entrenamiento: 512 tokens |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors) |
| Idiomas soportados | Ingles (`en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA compatible con PEFT) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA sobre el transformer decoder-only SmolLM2-360M-Instruct. El adaptador tiene rango 16, alpha 128 y dropout 0.05 aplicado a todas las capas lineales, y se entreno con TRL `SFTTrainer` en precisión bf16 sobre backend MPS. El dataset es `openai/gsm8k` (7.473 ejemplos de train, 1.319 de test), sin demostraciones few-shot en el entrenamiento (k=0). La configuracion usa batch efectivo 2 (bs=1, ga=2), `packing=false`, `max_length=512`, 4 epocas y seleccion del mejor checkpoint por `eval_loss`. La tasa de aprendizaje, 2.607e-4, proviene de un estudio de optimizacion con Optuna.

La innovacion tecnica del proyecto no esta en la arquitectura sino en el formato de salida: el modelo aprende a escribir un bloque `reasoning` con el paso a paso y despues un bloque `answer` con el numero final, lo que permite extraer la respuesta de forma determinista. Ademas, este adaptador se reutiliza como inicializacion del adaptador SFT en la variante GRPO k=0 del proyecto, lo que lo convierte en un punto de partida para experimentos de refuerzo sobre el mismo modelo base.

## Capacidades
- Generacion de texto en ingles con foco en problemas aritmeticos de varios pasos (estilo GSM8K).
- Produccion estructurada de razonamiento y respuesta final mediante etiquetas `reasoning` y `answer`.
- Seguimiento del formato solicitado por mensaje de sistema: 96.6 % de salidas con ambas etiquetas correctamente cerradas.
- Extraccion determinista de la respuesta final comodada por el bloque `answer`, util para evaluacion automatizada.
- Soporte de chat mediante la plantilla de conversacion del modelo base (`apply_chat_template`).
- Capacidades de tool calling, agentes, vision, audio o razonamiento multi-paso no documentadas en la informacion disponible.

## Casos de uso
- Evaluacion academica de tecnicas de post-entrenamiento: el adaptador sirve como referente LoRA k=0 frente a variantes full-FT y k=1/k=3 del mismo proyecto, con metricas reproducibles (strict, flex y proper tags) sobre GSM8K.
- Educacion basica y tutoria de primaria: el modelo enumera pasos de calculo y entrega un resultado final delimitado, adecuado para ejercicios aritmeticos cortos y de baja dificultad.
- Pipelines de evaluacion automatizada: gracias al bloque `answer` es posible parsear la respuesta final sin heuriticas complejas, lo que simplifica la integracion en harnesses tipo `lm-eval`.
- Inicializacion de experimentos de RLHF/GRPO: el adaptador se uso como init del adaptador SFT para la variante GRPO k=0, por lo que resulta un punto de partida reproducible en investigacion sobre refuerzo aplicado a matematicas.
- Prototipado en hardware modesto: al ser un adaptador sobre un modelo de 360 M, es viable ejecutarlo en portatiles con Apple Silicon o GPUs de consumo para pruebas de formato y decodificacion.
- Generacion de datos sinteticos de razonamiento con formato controlado: las salidas con etiquetas bien formadas pueden filtrarse por el contenido del bloque `answer` para construir conjuntos supervisados adicionales.

## Benchmarks y rendimiento
Evaluacion GSM8K test (n=1319, decodificacion greedy, 3 semillas {7, 42, 1234}, `max_gen_toks=1024`, float16 en MPS):

| Metrica | Resultado |
|---|---|
| Strict (`answer` exact-match) | 0.1835 ± 0.0000 |
| Flex (cualquier numero) | 0.1835 ± 0.0000 |
| Etiquetas correctas | 96.6 ± 0.0 % |
| `eval_loss` | 0.4247 |

Comparativa dentro del proyecto Mathy para SmolLM2-360M-Instruct:

| Modelo | Tipo | k | Strict | Flex | Etiquetas |
|---|---|---:|---:|---:|---:|
| `mathy-smollm2-sft-k0` | Full-FT | 0 | 0.1653 | 0.1653 | 97.4 % |
| `mathy-smollm2-sft-k1` | Full-FT | 1 | 0.1825 | 0.1825 | 99.2 % |
| `mathy-smollm2-sft-k3` | Full-FT | 3 | 0.1660 | no disponible | 99.6 % |
| `mathy-smollm2-sft-lora-k0` | LoRA | 0 | 0.1835 | 0.1835 | 96.6 % |
| `mathy-smollm2-sft-lora-k1` | LoRA | 1 | 0.1676 | 0.1676 | 99.0 % |
| `mathy-smollm2-sft-lora-k3` | LoRA | 3 | 0.1706 | 0.1706 | 99.9 % |
| Base `SmolLM2-360M-Instruct` (prompt k=0) | — | 0 | 0.0000 | 0.0819 | 0.0 % |
| Base `SmolLM2-360M-Instruct` (prompt k=5) | — | 5 | 0.0882 ± 0.0134 | 0.0917 ± 0.0157 | 92.6 ± 0.4 % |

La comparativa del proyecto con Gemma-3-270m-it presente en la model card se corta en los resultados de Gemma y no muestra datos completos para todas las variantes, por lo que no se reproduce en esta ficha.

## Requisitos de hardware
- El modelo son adaptadores LoRA sobre un base de 360 M: el adaptador ocupa del orden de 0.1 GB (tamano del repositorio), mientras que el base en float16 ronda los 0.7 GB de pesos aproximados.
- Viabilidad en GPU de consumo: si; con una GPU de 8 GB o inferior en cuanto a memoria se puede cargar el base en float16/bf16; en cuantizacion GGUF de 4 bits el base cabe incluso en CPU.
- GPUs recomendadas: cualquier GPU con al menos 8 GB para bf16, como RTX 3060, RTX 4070 o RTX 4090; para pruebas rapidas, Apple Silicon mediante MPS como se uso en entrenamiento.
- Opciones de despliegue: la model card proporciona un ejemplo con `transformers` + `peft` (`PeftModel.from_pretrained`). Para servidores, es necesario fusionar el adaptador con el base y exportar a GGUF para usar llama.cpp u Ollama; no se documenta integracion directa con vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento y la evaluacion con `batch_size=32` y `float16` en MPS se mencionan, pero no se reportan cifras de inferencia.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | GSM8K strict | Licencia | Estado |
|---|---|---|---|---|---|
| `mathy-smollm2-sft-lora-k0` | Base 360 M + LoRA | No disponible (train max 512) | 0.1835 | Apache 2.0 | Disponible |
| `mathy-smollm2-sft-lora-k3` | Base 360 M + LoRA | No disponible | 0.1706 | Apache 2.0 | Disponible |
| `mathy-smollm2-sft-k1` | Base 360 M full-FT | No disponible | 0.1825 | Apache 2.0 | Disponible |
| `mathy-gemma-sft-k1` | Gemma-3-270m-it full-FT | No disponible | 0.1064 | No disponible | Disponible |

## Limitaciones y advertencias
- Precision baja en GSM8K: 18.35 % strict es sensiblemente inferior a los modelos instruct de varios miles de millones de parametros; no es apto para uso en produccion donde se exija correccion alta.
- Sesgos conocidos: no hay analisis de sesgos en la informacion disponible; el modelo hereda los sesgos del corpus de SmolLM2 y de GSM8K, que es predominantemente en ingles.
- Riesgo de alucinacion: alto, agravado por el tamano reducido; el bloque `answer` puede contener numeros plausibles pero incorrectos.
- Limitaciones de idioma: la metadata de la model card declara solo ingles; no esta garantizado el comportamiento en castellano.
- Restricciones de licencia: Apache 2.0 tanto del adaptador como del base, lo que permite uso comercial sujeto a las obligaciones de atribucion de la licencia.
- Caveats de produccion: la model card advierte de que esta variante se re-ejecuto con `packing=false` y `eff_bs=2` para coincidir con los demas brazos; no se publicaron checkpoints intermedios (solo `final/`).
- Formato de salida estricto: el rendimiento medido depende de que el modelo respete las etiquetas `reasoning` y `answer`; un prompt de sistema distinto puede degradar el resultado.
- La evaluacion usa un task personalizado de `lm-eval` en lugar de un benchmark estandar, lo que limita la comparacion directa con otros modelos externos.

## Enlaces
- [Modelo en Hugging Face](https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-lora-k0)
- [Modelo base: SmolLM2-360M-Instruct](https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct)
- [Dataset GSM8K](https://huggingface.co/datasets/openai/gsm8k)
- [Dataset del proyecto Mathy](https://huggingface.co/datasets/YuvrajSingh9886/Mathy)
- [Logs y receta de este brazo](https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/sft/smollm2-lora-k0)
- [Estudio de Optuna](https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/optuna/smollm2-sft-lora-k0)
- [Trackio charts y DB](https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/trackio/mathy-smollm2-sft-lora)
- [Coleccion Mathy](https://huggingface.co/collections/YuvrajSingh9886/mathy-6b1ffb436ee1c7bb16e4cfb1)
- [Codigo y WORKLOG](https://github.com/YuvrajSingh-mist/Paper-Replications-and-Experiments/tree/smollm-gsm8k/Post-Training/math/posttrain)
- [Relevo del brazo: `mathy-smollm2-sft-k0`](https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-k0)
- [Relevo del brazo: `mathy-smollm2-sft-k1`](https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-k1)
- [Relevo del brazo: `mathy-smollm2-sft-k3`](https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-k3)
- [Relevo del brazo: `mathy-smollm2-sft-lora-k1`](https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-lora-k1)
- [Relevo del brazo: `mathy-smollm2-sft-lora-k3`](https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-lora-k3)
