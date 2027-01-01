# SLM-Records/UniversalComputingResearch__Atom2.7m

## Resumen
Atom2.7m es un modelo de lenguaje causal de 2,74 millones de parametros desarrollado por UniversalComputingResearch (publicado en el Hub bajo la cuenta SLM-Records). Su propuesta es un experimento de investigacion sobre tokenizacion consciente de aritmetica: mantiene un BPE a nivel de byte para texto general, pero trata los digitos como tokens atomicos, aísla los operadores y emite las secuencias numericas empezando por el digito menos significativo, ademas de inyectar caracteristicas derivadas de posicion decimal y rol. Con ello busca dotar a un modelo diminuto de un sesgo inductivo alineado con la aritmetica entera elemental.

El resultado destacado por el autor es un 69,24 % de accuracy en ArithMark 2.0, por encima de modelos mucho mayores como SmolLM2-1.7B (66,12 %) y Qwen2.5-0.5B (63,04 %) en esa misma prueba. El autor insiste en que la comparacion se limita a ArithMark 2.0 y que el modelo no es un asistente conversacional ni un sistema de razonamiento matematico general.

La relevancia de Atom2.7m es, por tanto, metodologica: sirve como banco de pruebas para experimentos de tiny-LM, diseno de tokenizadores y evaluacion en entornos de recursos muy limitados. Su ventana de contexto es de 512 tokens, la arquitectura es un GPT decoder-only de 5 capas y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT decoder-only (transformer causal) con grouped-query attention, RoPE y proyeccion XSA |
| Parametros totales | 2.738.880 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de entrenamiento; el tokenizador anuncia model_max_length=548 para evaluacion |
| Tipos de cuantizacion | no disponible (el autor menciona uso en bfloat16 para evaluacion; no se publican recetas de cuantizacion) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Detalles adicionales de arquitectura:

| Componente | Valor |
|---|---|
| Capas | 5 |
| Dimensión oculta | 192 |
| Cabezas de atencion | 4 |
| Cabezas KV | 2 |
| Vocabulario | 4.096 tokens |
| Embeddings de entrada/salida | compartidos (tied) |
| place_vocab_size | 66 |
| role_vocab_size | 12 |

## Arquitectura y entrenamiento
Atom2.7m es un transformer causal decoder-only de 5 capas, dimension oculta 192 y 4 cabezas de atencion con 2 cabezas KV, es decir, atencion grouped-query. La atencion es causal con rotarion posicional (RoPE) y una proyeccion XSA descrita en la model card. Los embeddings de entrada y salida estan compartidos y el vocabulario es de 4.096 tokens.

La innovacion tecnica principal esta en la representacion de numeros. El tokenizador conserva comportamiento BPE a nivel de byte para texto general, pero aplica una ruta estructurada a los tramos sensibles a aritmetica: los digitos `0`-`9` son atomicos y nunca se fusionan por BPE, los operadores `+ - * / = ( )` se aislan como tokens atomicos, los espacios se aíslan del texto y las secuencias de digitos se emiten comenzando por el digito menos significativo. Las caracteristicas derivadas de posicion decimal y de rol (`place_ids` y `role_ids`, con tamanos de vocabulario 66 y 12 respectivamente) son derivadas por el propio modelo a partir de los IDs de token en tiempo de inferencia, de modo que la inferencia generica solo necesita `input_ids` y `attention_mask`.

La model card lista como datasets de entrenamiento openbmb/Ultra-FineWeb, HuggingFaceFW/fineweb-edu, HuggingFaceTB/finemath y HuggingFaceTB/smollm-corpus. No se detalla el numero total de tokens de entrenamiento, la composicion exacta por fuente ni si hubo fases de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

Un detalle operativo relevante: como las caracteristicas aritmeticas se recalculan sobre la secuencia completa, el checkpoint usa `use_cache=False` por defecto en `model.generate(...)`. Activar la cache KV acelera la generacion, pero puede degradar las continuaciones aritmeticas si el llamante no actualiza correctamente `place_ids` y `role_ids`.

## Capacidades
- Generacion de texto causal y continuacion de secuencias en ingles.
- Aritmetica entera de continuacion: el modelo esta disenado para completar expresiones del tipo `12 + 34 = 46` con un sesgo inductivo especifico sobre digitos y operadores.
- Tokenizacion consciente de aritmetica con digitos atomicos, operadores aislados y orden de digitos menos significativo primero.
- Soporte de codigo remoto (custom code): requiere `trust_remote_code=True` para cargar `AtomTokenizer` y el wrapper del modelo.
- Evaluacion con lm-evaluation-harness mediante tareas de multiple choice y scoring por verosimilitud (hellaswag, arc_easy, arc_challenge, piqa).
- Compatibilidad con scripts de benchmark propios (`benchmark_atom_arithmark.py`).
- No soporta tool calling ni function calling: no disponible / no declarado.
- No soporta agentes ni razonamiento multi-paso: no disponible / no declarado.
- Capacidad multilingue limitada al ingles.
- Sin modalidad de vision, audio ni modo de razonamiento explicito: no disponible.

## Casos de uso
- Investigacion en tokenizacion aritmetica: usar Atom2.7m como linea base controlada para medir cuanto aporta una representacion numerica estructurada (digitos atomicos, orden LSB primero, caracteristicas de posicion y rol) frente a un BPE convencional en un modelo de 2,74 M de parametros.
- Experimentos de tiny-LM en entornos academicos: el modelo cabe en cualquier GPU y permited ciclos rapidos de entrenamiento, ablacion y evaluacion con lm-evaluation-harness, lo que lo hace util para ensenar y validar tecnicas de modelado del lenguaje a escala minima.
- Evaluacion de continuacion de operaciones aritmeticas: util como referencia en pipelines de investigacion que evaluan automaticamente completado de sumas, restas, multiplicaciones y divisiones enteras con el script de ArithMark incluido.
- Inferencia en recursos muy limitados: con 2,74 M de parametros y pesos safetensors, se puede ejecutar en CPU o en GPU integrada para pruebas de concepto de generacion de texto en dispositivos sin acelerador dedicado.
- Pruebas de ingenieria de tokenizadores: sirve para validar implementaciones de tokenizadores personalizados y wrappers de codigo remoto en Hugging Face, incluido el manejo de `model_max_length` y `use_cache=False`.
- Validacion de harness de evaluacion: como modelo pequeno y de comportamiento reproducible sin muestreo (`do_sample=False`), resulta adecuado para comprobar integraciones con lm-evaluation-harness y scoring por log-verosimilitud.
- Prototipos de scoring de continuaciones: al puntuar `contexto + continuacion` en una sola pasada, se puede emplear para verificar pipelines de evaluacion por verosimilitud en tareas de opcion multiple.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| ArithMark 2.0 | accuracy | 0,6924 |
| arc_challenge | no disponible (el dato aparece truncado en la model card) | no disponible |

Comparativa publicada por el autor en ArithMark 2.0:

| Modelo | Parametros | ArithMark 2.0 accuracy |
|---|---:|---:|
| Atom2.7m | 2,74 M | 69,24 % |
| SmolLM2-1.7B | 1,7 B | 66,12 % |
| Qwen2.5-0.5B | 0,5 B | 63,04 % |

El autor aclara que esta comparacion se limita a ArithMark 2.0 y no implica que Atom2.7m sea mejor de forma general que modelos de mayor tamano. No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: al ser 2,74 M de parametros, los pesos en bfloat16 o float32 ocupan del orden de decenas de megabytes (el repositorio se lista con un tamano de 0,0 GB); la mayor parte del consumo en producción vendra de la longitud de la secuencia, no de los parametros.
- GPU recomendadas: cualquier GPU moderna sirve; para experimentos rapidos se puede usar desde una GPU de gama baja hasta A100 o H100 si se quiere ejecutar en el mismo entorno que modelos mayores. No es necesaria una GPU de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo e incluso en CPU.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`; lm-evaluation-harness con backend `hf`; el autor no documenta integraciones con vLLM, llama.cpp, Ollama ni TGI, asi que esos despliegues no estan disponibles como ruta soportada.
- Latencia y throughput estimados: no disponible. El autor advierte de que la generacion por defecto usa `use_cache=False`, lo que penaliza la velocidad frente a la generacion con cache KV.
- Nota de evaluacion: para lm-evaluation-harness se recomienda `max_length=548` y `dtype=bfloat16`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ArithMark 2.0 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Atom2.7m | 2,74 M | 512 | 69,24 % | Apache 2.0 | Hugging Face (SLM-Records/UniversalComputingResearch__Atom2.7m) |
| SmolLM2-1.7B | 1,7 B | no disponible en la informacion | 66,12 % | no disponible en la informacion | Hugging Face |
| Qwen2.5-0.5B | 0,5 B | no disponible en la informacion | 63,04 % | no disponible en la informacion | Hugging Face |

La comparativa se limita al benchmark ArithMark 2.0 reportado en la model card. No se dispone de datos de otros modelos de la misma categoria (tiny-LM) ni de resultados en tareas generales de lenguaje en la informacion proporcionada.

## Limitaciones y advertencias
- No es un asistente conversacional: el autor lo describe explicitamente como un modelo de continuacion para investigacion en modelado del lenguaje y tokenizacion aritmetica.
- Riesgo de alucinacion y de generalizacion fragil en tareas fuera de la aritmetica entera de continuacion; el contexto de 512 tokens limita el uso en documentos largos.
- Idioma: solo ingles.
- Restriccion tecnica importante: la ruta aritmetica requiere recalcular `place_ids` y `role_ids` sobre la secuencia completa, por lo que `use_cache=False` es el valor por defecto y la generacion con cache KV puede degradar la calidad si el llamante no actualiza esas caracteristicas.
- Requiere `trust_remote_code=True` para cargar el tokenizador y el wrapper, lo que implica ejecutar codigo del repositorio.
- El `model_max_length` anunciado por el tokenizador es 548 aunque el entrenamiento fue con 512 tokens; la implementacion de RoPE puede puntuar esa ventana algo mayor, pero no debe asumirse como contexto real de entrenamiento.
- Licencia Apache 2.0: permite uso comercial segun los terminos estandar de la licencia, pero no hay garantias ni soporte declarados por el autor.
- Comportamiento reproducible solo en parte: los resultados de generacion dependen de que la inferencia se haga sin muestreo y con la ruta aritmetica activada.
- Un dato de benchmark (`arc_challenge`) aparece truncado en la model card; no se debe asumir ningun valor para esa tarea.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SLM-Records/UniversalComputingResearch__Atom2.7m
- Repositorio del autor (mencionado en la model card): UniversalComputingResearch/Atom2.7m
- Paper de referencia: https://arxiv.org/abs/1706.03762
- Paper de referencia: https://arxiv.org/abs/2603.09078
- Paper de referencia: https://arxiv.org/abs/2405.20671
- Paper de referencia: https://arxiv.org/abs/2405.17399
- Dataset: https://huggingface.co/datasets/openbmb/Ultra-FineWeb
- Dataset: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Script de benchmark incluido en el repo: `benchmark_atom_arithmark.py`
- Tokenizador incluido en el repo: `tokenization_atom.py` (clase `AtomTokenizer`)
