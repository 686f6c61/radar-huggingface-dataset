# YuvrajSingh9886/mathy-smollm2-sft-k0

## Resumen

`mathy-smollm2-sft-k0` es un ajuste fino completo (full fine-tuning) del modelo `HuggingFaceTB/SmolLM2-360M-Instruct`, desarrollado por YuvrajSingh9886 dentro del proyecto Mathy. El modelo se ha entrenado sobre el conjunto de datos `openai/gsm8k` con el objetivo de que un modelo instruct pequeno de 362 millones de parametros genere respuestas matematicas estructuradas mediante etiquetas `think` y `<answer>`. El entrenamiento se realizo en Apple Silicon (MPS) con TRL `SFTTrainer` en precision `bf16`.

La relevancia de esta ficha es acotada: se trata de un experimento de post-entrenamiento reproducible, con logs, estudios de HPO (Optuna) y evaluaciones publicadas, mas que de un modelo listo para produccion. Su valor principal es metodologico: permite comparar full fine-tuning frente a LoRA, y distintos valores de `k` (demos few-shot en entrenamiento), sobre un modelo base muy pequeno y con una tarea acotada como GSM8K.

El modelo solo declara soporte para ingles, tiene una licencia Apache 2.0 y un tamano de repositorio de 4,3 GB. El pipeline no esta declarado en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de SmolLM2-360M-Instruct) |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento usa `max_length=512`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `SmolLM2-360M-Instruct`, un transformer decoder-only de 362 millones de parametros. El ajuste es full-parameter (todos los pesos se actualizan, sin adaptadores LoRA), realizado con el `SFTTrainer` de TRL en `bf16` sobre MPS (Apple Silicon). El dataset de entrenamiento es `openai/gsm8k` (7.473 ejemplos de train, 1.319 de test), con `k=0` demos few-shot en el conjunto de entrenamiento y semilla 7.

La configuracion de entrenamiento publicada incluye: learning rate `1.575e-4` (mejor valor obtenido por busqueda Optuna), batch efectivo 2 (`bs=1`, `ga=2`), 4 epocas con seleccion del mejor checkpoint por `eval_loss`, `max_length=512` y `packing=false`. El formato objetivo de salida son etiquetas `think` y `<answer>` cerradas, con el razonamiento paso a paso dentro de la primera y la respuesta final dentro de la segunda. No se documentan tecnicas adicionales como RLHF, DPO o decodificacion especulativa.

## Capacidades

- Generacion de texto en ingles con formato estructurado de razonamiento matematico (`think` + `<answer>`).
- Resolucion de problemas aritmeticos de varios pasos del estilo GSM8K.
- Cumplimiento del formato de etiquetas: 97,4 % de respuestas con ambas etiquetas presentes y cerradas en la evaluacion publicada.
- Soporte de chat mediante `apply_chat_template` con mensaje de sistema que instruye el formato.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso fuera del dominio matematico.
- Capacidades multilingues: no disponibles; el modelo solo declara ingles.

## Casos de uso

- Evaluacion comparativa de metodos de post-entrenamiento: el modelo sirve como referencia full-FT con `k=0` para comparar frente a variantes LoRA y frente a otros valores de `k` dentro del mismo proyecto Mathy, con metricas reproducibles (strict, flex, proper tags).
- Generacion de cadenas de razonamiento matematico en formato estructurado: util para construir datasets sinteticos de problemas aritmeticos donde se requiere separar el razonamiento de la respuesta final en etiquetas parseables.
- Investigacion sobre modelos pequenos en dispositivos Apple Silicon: el modelo se entreno y evaluo en MPS, por lo que es un punto de partida adecuado para experimentos de fine-tuning local en hardware consumer de Apple.
- Prototipado de pipelines de evaluacion GSM8K: las recetas de `lm-eval` publicadas (`max_gen_toks=1024`, `batch_size=32`, `float16`) permiten reproducir el harness de evaluacion en entornos de investigacion.
- Docencia y formacion en SFT: el proyecto incluye logs, estudio Optuna y WORKLOG en GitHub, lo que lo hace util como ejemplo didactico de un ciclo completo de fine-tuning supervisado.
- Baseline para destilacion o ajuste posterior: al ser un modelo de 362 millones de parametros con licencia Apache 2.0, puede usarse como punto de partida para experimentos de destilacion o para ajustes adicionales en tareas matematicas mas especificas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre GSM8K test (`n=1319`, decodificacion greedy, 3 semillas `{7, 42, 1234}`):

| Metrica | Valor |
|---|---|
| strict (`exact_match,strict-match`) | 0.1653 ± 0.0000 |
| flex (`exact_match,flexible-extract`) | 0.1653 ± 0.0000 |
| Proper tags | 97.4 ± 0.0 % |
| `eval_loss` | 0.4668 |

Comparativa dentro de la familia Mathy (SmolLM2-360M-Instruct):

| Modelo | Metodo | k | strict | flex | Proper tags |
|---|---|---:|---:|---:|---:|
| `mathy-smollm2-sft-k0` (este modelo) | Full-FT | 0 | 0.1653 ± 0.0000 | 0.1653 ± 0.0000 | 97.4 ± 0.0 % |
| `mathy-smollm2-sft-k1` | Full-FT | 1 | 0.1825 ± 0.0031 | 0.1825 ± 0.0031 | 99.2 ± 0.2 % |
| `mathy-smollm2-sft-k3` | Full-FT | 3 | 0.166 ± 0.002 | no disponible | 99.6 % |
| `mathy-smollm2-sft-lora-k0` | LoRA | 0 | 0.1835 ± 0.0000 | 0.1835 ± 0.0000 | 96.6 ± 0.0 % |
| `mathy-smollm2-sft-lora-k1` | LoRA | 1 | 0.1676 ± 0.0027 | 0.1676 ± 0.0027 | 99.0 ± 0.3 % |
| `mathy-smollm2-sft-lora-k3` | LoRA | 3 | 0.1706 ± 0.0023 | 0.1706 ± 0.0023 | 99.9 ± 0.1 % |

Referencia del modelo base `SmolLM2-360M-Instruct` con prompting: k=0 strict 0.0000 / flex 0.0819 (0.0 % tags); k=5 strict 0.0882 ± 0.0134 / flex 0.0917 ± 0.0157 (92.6 ± 0.4 % tags).

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, etc.) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo (362 M de parametros), en `float16`/`bf16` los pesos ocupan aproximadamente 0,7 GB, y en `float32` alrededor de 1,4 GB, a lo que hay que sumar la memoria de activaciones y el contexto.
- GPU recomendadas: no se documentan GPU concretas; el entrenamiento y la evaluacion se realizaron en Apple Silicon (MPS) en `bf16`/`float16`.
- Cabe en GPU consumer: si, por el tamano de pesos; no se especifican modelos concretos de GPU en la informacion proporcionada.
- Opciones de despliegue: la model card solo documenta uso con `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`, `device_map="auto"`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni pesos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K strict | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mathy-smollm2-sft-k0` (este modelo) | 361.821.120 | no disponible | 0.1653 | apache-2.0 | Hugging Face |
| `mathy-smollm2-sft-lora-k0` | misma base (SmolLM2-360M) | no disponible | 0.1835 | apache-2.0 | Hugging Face |
| `mathy-gemma-sft-k0` | base Gemma-3-270m-it | no disponible | 0.0660 | no disponible en la informacion | Hugging Face |
| `SmolLM2-360M-Instruct` (base, k=0 prompting) | 361.821.120 | no disponible | 0.0000 (flex 0.0819) | apache-2.0 | Hugging Face |

En la comparativa publicada, la variante LoRA con `k=0` obtiene un strict ligeramente superior (0.1835 frente a 0.1653) y la variante full-FT con `k=1` tambien supera a este modelo (0.1825). Las variantes sobre Gemma-3-270m-it obtienen resultados inferiores en el mismo harness.

## Limitaciones y advertencias

- Rendimiento matematico bajo en terminos absolutos: strict y flex de 0.1653 en GSM8K, lejos de ser util para aplicaciones reales de resolucion de problemas.
- Sesgos conocidos: no se documentan sesgos especificos; al derivar de SmolLM2-360M-Instruct hereda las limitaciones del modelo base.
- Riesgo de alucinacion: alto en un modelo de 362 M de parametros; las respuestas pueden contener razonamientos plausibles pero incorrectos.
- Limitaciones de contexto e idioma: solo ingles; la longitud de contexto no esta documentada en la informacion proporcionada, y el entrenamiento se limita a `max_length=512`.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantias y con el aviso de que es un experimento de investigacion.
- Caveats para produccion: el pipeline no esta declarado en el Hub; no hay pesos cuantizados ni integraciones con servidores de inferencia documentadas; el modelo esta disenado para un formato de etiquetas concreto y puede degradarse fuera de ese formato.
- El modelo tiene un uso muy limitado (49 descargas, 0 likes) y no cuenta con validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-smollm2-sft-k0
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset y logs del proyecto Mathy: https://huggingface.co/datasets/YuvrajSingh9886/Mathy
- Logs y receta de este brazo: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/sft/smollm2-full-k0
- Estudio Optuna: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/optuna/smollm2-sft-full-k0
- Trackio charts y DB: https://huggingface.co/datasets/YuvrajSingh9886/Mathy/tree/main/trackio/mathy-smollm2-sft
- Coleccion Mathy: https://huggingface.co/collections/YuvrajSingh9886/mathy-6b1ffb436ee1c7bb16e4cfb1
- Codigo y WORKLOG en GitHub: https://github.com/YuvrajSingh-mist/Paper-Replications-and-Experiments/tree/smollm-gsm8k/Post-Training/math/posttrain
