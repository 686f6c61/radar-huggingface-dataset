# tahamajs/qwen-2.5-0.5b-gqa-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-gqa-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (tahamajs) ha sustituido quirurgicamente 18 de las 24 capas de atencion del transformer original por el operador `gqa_attention` de la libreria NeuralOps, con un patron hibrido 3:1, y ha aplicado despues una destilacion de conocimiento en dos etapas sobre WikiText-2. El objetivo no es competir con el modelo base en calidad, sino servir como banco de pruebas reproducible de "attention surgery": medir cuanto se degrada un modelo pequeno al cambiar su mecanismo de atencion y cuanto se recupera mediante destilacion.

El modelo conserva la arquitectura Qwen2 (494 M parametros de base, 24 capas, dimension oculta 896, 14 cabezas de consulta y 2 cabezas KV, RoPE con theta 1.000.000) y la licencia MIT. Su resultado principal es que la perplexity en WikiText-2 pasa de 579.546,96 inmediatamente despues del transplante a 126,42 tras la destilacion, frente a los 15,38 del profesor original: una recuperacion del 99,98 % respecto al pico post-quirurgico, pero todavia muy lejos del modelo sin modificar.

Es relevante para investigadores interesados en atencion subcuadratica, destilacion de representaciones ocultas y metodologias de evaluacion de operadores de atencion alternativos en modelos de menos de 1.000 M de parametros, donde el coste de experimentacion es bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen2 con atencion hibrida: 18/24 capas con `gqa_attention` (NeuralOps) y 6/24 capas con GQA softmax nativa de Qwen2 |
| Parametros totales | 535.364.224 (metadatos del Hub); 494 M en el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens, pero la model card no lo declara para este checkpoint) |
| Tipos de cuantizacion | No disponible; los pesos se publican en FP16 completo (1021,18 MB) mas un adaptador |
| Idiomas soportados | Ingles (etiqueta `language: en` en la model card) |
| Licencia | MIT |
| Formato de pesos | Safetensors |
| Libreria de inferencia | `neuralops` |
| Tamano del repositorio | 1,3 GB |
| Disposicion hibrida | 3:1 (18 capas transplantadas: indices [0,1,2,4,5,6,8,9,10,12,13,14,16,17,18,20,21,22]; 6 capas nativas: [3,7,11,15,19,23]) |
| RoPE | Si, theta = 1.000.000 |
| Dispatch de kernels | CUDA / Triton / PyTorch (3 niveles) |

## Arquitectura y entrenamiento

El punto de partida es `Qwen/Qwen2.5-0.5B`, un transformer causal denso con 24 bloques decodificadores, D=896, H_q=14 cabezas de consulta, H_kv=2 cabezas KV y dimension por cabeza d_h=64. Sobre esa base se aplica una "cirugia de atencion" determinista con ratio `hybrid_3_1`: tres de cada cuatro capas se sustituyen por el operador `GroupedQueryAttention` de NeuralOps, que es causal, consciente de la cache KV y acelerado con SDPA, mientras que las capas 3, 7, 11, 15, 19 y 23 mantienen la atencion softmax GQA original como anclas de recuperacion contextual. Cada capa transplantada hereda los tensores preentrenados `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansion de cabezas KV de 2 a 14 y sin proyecciones de salida duplicadas, lo que evita el colapso por inicializacion aleatoria.

El entrenamiento posterior es una destilacion de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB mediante la arquitectura de cache offline de representaciones de NeuralOps, con 0 MB de VRAM dedicada al profesor. La etapa 1 (30 % del presupuesto, 118 pasos) congela el backbone y entrena solo modulos de atencion y normalizaciones de capa, con pesos maestros FP32, AMP FP16 con `GradScaler`, AdamW (lr=2,0e-4, weight decay 0,01, gradient clipping 1,0) y una perdida por capa de MSE mas 0,25 por (1 - coseno) entre estados ocultos del estudiante y del profesor. La etapa 2 (70 % del presupuesto, 270 pasos) realiza destilacion de representaciones de extremo a extremo; la model card describe el objetivo como "tightened layer-w..." y el texto disponible se corta en ese punto, por lo que el detalle completo no esta disponible.

## Capacidades

- Generacion de texto autoregresiva causal en ingles, heredada del modelo base Qwen2.5-0.5B.
- Conversacion multi-turno (etiqueta `conversational` en el Hub), aunque la calidad tras la cirugia y la destilacion esta muy degradada.
- Razonamiento basico, codigo y matematicas elementales: capacidades residuales del modelo base, no verificadas en esta ficha.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; la perplexity de 126,42 en WikiText-2 sugiere que no es fiable para tareas de varios pasos.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidad especial: no dispone de modo thinking, vision ni audio. Su interes es metodologico (operador de atencion alternativo y protocolo de destilacion), no funcional.

## Casos de uso

- Investigacion sobre atencion subcuadratica: el checkpoint permite reproducir la sustitucion de capas de atencion en un modelo de 0,5 B con coste de entrenamiento inferior a una GPU de consumo (RTX 3090), y comparar la perplexity frente al profesor para validar nuevos operadores.
- Banco de pruebas de destilacion de representaciones ocultas: la model card documenta el protocolo en dos etapas (alineamiento de subespacio con backbone congelado y destilacion de extremo a extremo) y las cifras antes y despues (579.546,96 frente a 126,42), lo que lo convierte en una referencia reproducible para calibrar recetas de destilacion.
- Desarrollo de la libreria NeuralOps: sirve como ejemplo de integracion del operador `gqa_attention` con el adaptador `QwenAttentionAdapter`, util para depurar el dispatch de kernels CUDA/Triton/PyTorch en un modelo pequeno.
- Estudio de layouts hibridos: con 18 capas transplantadas y 6 nativas en indices fijos, permite experimentar con la posicion de las capas ancla (por ejemplo, mover los indices [3,7,11,15,19,23]) y medir el impacto en la perplejidad.
- Prototipado de pipelines de evaluacion: la metrica de perplexity en WikiText-2 a longitud de secuencia 512 con batch 8 y acumulacion de gradiente 4 esta completamente especificada, lo que facilita montar un arnes de evaluacion automatizado en CI para comparar checkpoints.
- Docencia y formacion: un modelo de 0,5 B cabe en cualquier GPU de consumo y permite explicar en practicas conceptos de GQA, cache KV, RoPE y destilacion sin necesidad de infraestructura grande.
- Inferencia de bajo coste en entornos con recursos limitados: solo si la aplicacion tolera una perplejidad de 126,42 en texto en ingles, lo que descarta practicamente cualquier uso en produccion orientado al usuario final.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente; el campo `verified` es `false`). Evaluacion sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`, split de validacion), longitud de secuencia 512, `batch_size=8`, `grad_accum=4`, en una NVIDIA GeForce RTX 3090 de 24 GB.

| Modelo / etapa | Perplexity (WikiText-2 val) | Notas |
|---|---:|---|
| Profesor `Qwen/Qwen2.5-0.5B` | 15,38 | Referencia con atencion GQA softmax causal exacta |
| Estudiante zero-shot tras transplante (pre-KD) | 579.546,96 | Inmediatamente despues de sustituir 18/24 capas |
| Estudiante destilado (post-KD) | 126,42 | Tras destilacion de representaciones en dos etapas |
| Delta absoluto | -579.420,54 | Cambio de perplexity logrado con la destilacion |
| Reduccion relativa | 99,98 % | Recuperacion respecto al pico post-quirurgico |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otras tareas estandar; la unica metrica reportada es la perplexity en WikiText-2.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP16 ocupan 1021,18 MB, por lo que se necesita aproximadamente 1,5-2 GB de VRAM contando cache KV y overhead del runtime para secuencias moderadas.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente; el autor uso una NVIDIA GeForce RTX 3090 (24 GB) para la destilacion, pero la inferencia cabe en GTX 1650, RTX 3050, RTX 4060 y superiores.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna; tambien es viable en CPU para pruebas puntuales.
- Opciones de despliegue: la libreria declarada es `neuralops`, que implementa el operador `gqa_attention` con dispatch CUDA/Triton/PyTorch. No hay informacion sobre conversion a GGUF, soporte en llama.cpp, Ollama, vLLM o TGI; al tratarse de un checkpoint con capas sustituidas por un operador no estandar, la carga en runtimes genericos de transformers no esta garantizada sin el codigo de NeuralOps.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-gqa-attention-wikitext2` | 535.364.224 | No disponible | PPL 126,42 en WikiText-2 val | MIT | Hugging Face, libreria `neuralops` |
| `Qwen/Qwen2.5-0.5B` (modelo base) | 494 M | Hasta 32.768 tokens | PPL 15,38 en WikiText-2 val (medido por el autor) | Apache 2.0 (segun el modelo base; no confirmado en esta ficha) | Hugging Face, transformers, llama.cpp, vLLM, Ollama |
| `Qwen/Qwen2.5-0.5B-Instruct` | 494 M | Hasta 32.768 tokens | No disponible en la informacion proporcionada | Apache 2.0 (segun el modelo base; no confirmado en esta ficha) | Hugging Face, transformers, llama.cpp, vLLM, Ollama |

La comparativa relevante es frente al propio modelo base: el checkpoint quirurgico multiplica por 8,2 la perplexity del profesor (126,42 frente a 15,38) a cambio de un mecanismo de atencion experimental en el 75 % de las capas. Frente a otros modelos de 0,5 B no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion severa de calidad: la perplexity de 126,42 frente a 15,38 del modelo base implica una perdida sustancial de fluidez y coherencia; no es apto para uso en produccion orientado a usuarios.
- Riesgo de alucinacion elevado: con esa perplejidad, la generacion de hechos y la coherencia a largo plazo son poco fiables.
- Evaluacion limitada: solo se reporta perplexity en WikiText-2 (split de validacion) y el resultado esta marcado como no verificado (`verified: false`); no hay evaluaciones en tareas generativas, codigo ni matematicas.
- Idioma: la model card declara unicamente ingles; el comportamiento en castellano no esta caracterizado.
- Longitud de contexto: no declarada para este checkpoint; no debe asumirse la ventana de 32.768 tokens del modelo base sin verificacion.
- Dependencia de la libreria `neuralops`: las capas sustituidas usan un operador no estandar (`gqa_attention` con `QwenAttentionAdapter`), por lo que la carga en transformers, vLLM, llama.cpp u Ollama no esta soportada de forma documentada.
- Licencia MIT: permisiva para uso comercial, pero la licencia del modelo base Qwen2.5-0.5B debe verificarse por separado antes de redistribuir o desplegar.
- Caveat de reproducibilidad: el protocolo de destilacion se describe parcialmente (el texto de la etapa 2 aparece truncado en la model card), y no se publican hiperparametros completos ni el dataset de destilacion mas alla de WikiText-2.
- Sesgos: no se documentan sesgos especificos; al derivar de Qwen2.5-0.5B y entrenarse sobre WikiText-2 (texto enciclopedico en ingles), es previsible que herede los sesgos del corpus y del profesor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-gqa-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador `gqa_attention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/modern/gqa_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
