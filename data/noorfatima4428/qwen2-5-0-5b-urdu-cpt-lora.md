# noorfatima4428/qwen2.5-0.5b-urdu-cpt-lora

## Resumen

El adaptador `qwen2.5-0.5b-urdu-cpt-lora` es un LoRA de preentrenamiento continuado (continual pre-training, CPT) sobre el modelo base Qwen2.5-0.5B, desarrollado por noorfatima4428 en el marco de un proyecto de la asignatura CS 417 en NUST SEECS. Su objetivo es mejorar la competencia en urdu de un modelo pequeno (0,5 mil millones de parametros) sin destruir su capacidad en ingles, mediante un reparto de datos de 75% urdu y 25% ingles de replay. El adaptador es la primera etapa de un pipeline de dos fases; la segunda es un LoRA de SFT que produce un modelo conversacional.

El modelo resuelve un problema concreto: los modelos base de Qwen2.5 estan poco expuestos al urdu, con una perplejidad de 13,20 en texto urdu de test. Tras el CPT, esa perplejidad baja a 5,13, una reduccion del 61,2%, manteniendo la perplejidad en ingles practicamente intacta (20,78 frente a 20,79 del base). Es relevante como ejemplo reproducible de adaptacion linguistica de bajo coste: el entrenamiento se hizo con LoRA r=64 sobre 30 millones de tokens en 2,6 horas con 2 GPU T4.

Arquitectonicamente hereda el transformer decoder-only de Qwen2.5-0.5B, con atencion causal estandar, RoPE y capas densas (no es MoE). El adaptador en si no es un modelo de chat: es un modelo de continuacion de texto pensado para servir de base a la fase de SFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B) con adaptador LoRA |
| Parametros totales | 0,5 mil millones (modelo base) mas adaptador LoRA r=64 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenado con secuencias de 1024 tokens) |
| Tipos de cuantizacion | no disponible; el autor recomienda mantener bf16 tras el merge |
| Idiomas soportados | urdu (ur), ingles (en) |
| Licencia | research-use-only (other) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Tamano del repo | 0,1 GB |
| Libreria | peft |
| Revision del base | 060db6499f32faf8b98477b0a26969ef7d8b9987 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B, un transformer decoder-only denso con atencion causal y embeddings atados a la capa de salida. El LoRA usa r=64, alpha=128 y dropout 0,05 sobre las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El entrenamiento de CPT se hizo con prediccion del siguiente token sobre 30,0 millones de tokens: 22,5 millones en urdu (corpus propio de la Assignment 1) y 7,5 millones en ingles de replay procedentes de HuggingFaceFW/fineweb. La secuencia de entrenamiento fue de 1024 tokens, 65.536 tokens por paso, 457 pasos, learning rate 0,0002 con 3% de warmup, semilla 1337 y precision mixta fp16 en 2 GPU T4 durante 2,6 horas. El adaptador se fusiono en el base en bf16.

La proporcion del 75% de urdu se eligio mediante un ablation: con 50% la perplejidad urdu baja un 58,9%; con 75% baja un 61,2% manteniendo el ingles dentro del 2% del base; con 100% baja un 62,7% pero el ingles empeora un 13,7%. La innovacion practica es ese compromiso medido entre cobertura linguistica y olvido catastrofico. La segunda fase (SFT, no incluida en este adaptador) entrena ademas las filas de embedding de `<|im_start|>` e `<|im_end|>`, que en Qwen2.5-0.5B base estan sin entrenar, para que el modelo aprenda a cerrar turnos con la capa de salida atada.

## Capacidades

- Continuacion de texto en urdu e ingles: es un modelo preentrenado, no conversacional; completa secuencias en lugar de responder a instrucciones.
- Modelado del lenguaje en urdu: reduccion de perplejidad de 13,20 a 5,13 en texto de test en urdu.
- Mantenimiento del ingles mediante replay: perplejidad en ingles de 20,78 frente a 20,79 del base.
- Base para SFT: sirve como punto de partida del adaptador `qwen2.5-0.5b-urdu-en-sft-lora` y del modelo de chat `qwen2.5-0.5b-urdu-en-chat`.
- Capacidades heredadas de Qwen2.5-0.5B: generacion de texto, comprension lectora basica y traduccion limitada, condicionadas por el tamano reducido del modelo.
- No incluye de forma nativa tool calling, function calling, modo thinking, vision ni audio en la informacion proporcionada.
- Capacidades multilingues limitadas a urdu e ingles en el entrenamiento; otros idiomas no estan cubiertos.

## Casos de uso

- Investigacion en adaptacion linguistica: sirve como referencia reproducible para estudiar el efecto del CPT con LoRA y el reparto de datos entre lengua objetivo y replay, con un ablation documentado sobre la proporcion de urdu.
- Base para fine-tuning conversacional: es la primera etapa del pipeline del autor; un equipo puede partir de este adaptador y aplicar SFT con su propio dataset de instrucciones en urdu para obtener un asistente.
- Modelado de lenguaje en urdu de bajo coste: util para tareas de puntuacion, correccion o completado de texto donde baste un modelo de 0,5B y no se requiera un chat.
- Generacion de texto en entornos con recursos limitados: al caber en una sola GPU consumer tras el merge en bf16, permite experimentar con generacion en urdu sin infraestructura grande.
- Investigacion sobre olvido catastrofico: el par CPT/SFT y las tablas de perplejidad permiten medir como afecta el entrenamiento en una lengua de bajos recursos a la lengua de replay.
- Docencia y proyectos academicos: el modelo documenta hiperparametros, tiempos de entrenamiento y datos, lo que facilita replicar el experimento en cursos de NLP.
- Prototipado de traduccion urdu-ingles: aunque limitado por el tamano, puede servir para validar pipelines de traduccion antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los resultados publicados en la model card son de perplejidad de test (1 millon de tokens por idioma, fp32) y de evaluacion con juez `google/gemma-4-12B-it` en 4 bits sobre 72 prompts (36 en urdu, 36 en ingles), con puntuacion de 1 a 5 en precision, fluidez y seguimiento de instrucciones.

| Modelo | PPL urdu | PPL ingles | Juez global | Juez urdu | Juez ingles | En el idioma del prompt |
|---|---|---|---|---|---|---|
| Qwen/Qwen2.5-0.5B (base) | 13,20 | 20,79 | 2,24 | 1,27 | 3,21 | 76% |
| Qwen2.5-0.5B-Instruct | 14,18 | 22,15 | 2,65 | 1,40 | 3,93 | 90% |
| Solo CPT | 5,13 | 20,78 | no disponible | no disponible | no disponible | no disponible |
| Este modelo (CPT + SFT) | 5,77 | 23,29 | 3,64 | 3,36 | 3,92 | 100% |
| Solo SFT, sin CPT (ablation) | 8,37 | 23,56 | 3,54 | 3,10 | 4,01 | 100% |

El autor reporta que, frente al mismo SFT sin CPT, la diferencia pareada por prompt es de +0,26 en urdu (intervalo del 95%: +0,05 a +0,49) y de -0,08 en ingles (-0,24 a +0,06), con una perplejidad urdu un 31% menor. La comprobacion humana del juez sobre una muestra ciega esta en curso segun la model card.

## Requisitos de hardware

- VRAM estimada: el modelo base de 0,5B en bf16 ocupa aproximadamente 1 GB de pesos; con el adaptador fusionado y overhead de inferencia, cabe holgadamente en GPUs con 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para entrenamiento el autor uso 2 GPU T4.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas, e incluso en CPU para inferencia con cuantizacion.
- Opciones de despliegue: transformers con PEFT para cargar y fusionar el adaptador; tras el merge, el modelo resultante puede servirse con vLLM, TGI o llama.cpp si se convierte a GGUF (no documentado por el autor).
- Latencia y throughput: no disponible en la informacion proporcionada; el entrenamiento de CPT tardo 2,6 horas en 2 T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Urdu (PPL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (CPT LoRA) | 0,5B | no disponible | 5,13 (solo CPT) | research-use-only | Hugging Face |
| Qwen/Qwen2.5-0.5B (base) | 0,5B | no disponible | 13,20 | Apache-2.0 (Qwen) | Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,5B | no disponible | 14,18 | Apache-2.0 (Qwen) | Hugging Face |
| SFT sin CPT (ablation del autor) | 0,5B | no disponible | 8,37 | research-use-only | Hugging Face |

La comparativa se limita a variantes del mismo modelo base y al ablation del autor; no se dispone de datos de otros adaptadores de urdu comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia research-use-only: no permite uso comercial; el corpus de urdu del CPT incluye texto solo apto para investigacion y no esta publicado.
- No es un modelo de chat: es un modelo de continuacion de texto; para conversacion hay que usar el adaptador SFT o el modelo de chat del mismo autor.
- Perplejidad en ingles ligeramente peor tras el CPT+SFT (23,29 frente a 20,79 del base), aunque el autor atribuye la diferencia al SFT y no al CPT.
- Riesgo de alucinacion elevado por el tamano reducido (0,5B) y por la baja calidad potencial de parte de los datos de SFT generados sinteticamente.
- Sesgos: los datos de SFT incluyen traducciones automaticas (Bactrian-X con Google Translate y respuestas de gpt-3.5-turbo) y autoinstruccion con GPT-4o (urdu-instruct), lo que puede introducir sesgos y artefactos de traduccion.
- Limitacion de contexto: entrenado con secuencias de 1024 tokens; no se documenta la ventana nativa del base en esta ficha.
- Evaluacion limitada: el juez automatico es un modelo de 12B en 4 bits que, segun el autor, lee urdu con menos fiabilidad que ingles; la validacion humana esta pendiente.
- Idiomas: solo urdu e ingles; no hay garantias para otras lenguas.
- Reproducibilidad: depende de una revision concreta del modelo base (`060db6499f32faf8b98477b0a26969ef7d8b9987`) y de un corpus de urdu no publicado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/noorfatima4428/qwen2.5-0.5b-urdu-cpt-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Adaptador SFT: https://huggingface.co/noorfatima4428/qwen2.5-0.5b-urdu-en-sft-lora
- Modelo de chat: https://huggingface.co/noorfatima4428/qwen2.5-0.5b-urdu-en-chat
- Dataset de replay en ingles: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset urdu-instruct: https://huggingface.co/datasets/large-traversaal/urdu-instruct
- Dataset Bactrian-X: https://huggingface.co/datasets/MBZUAI/Bactrian-X
- Dataset XLSum: https://huggingface.co/datasets/csebuetnlp/xlsum
- Dataset Dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Juez de evaluacion: https://huggingface.co/google/gemma-4-12B-it
