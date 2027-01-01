# SLM-Records/SupraLabs__Supra2.1-Ultra

## Resumen

Supra2.1-Ultra es un modelo de lenguaje base de 230 millones de parametros publicado por SupraLabs en el repositorio SLM-Records del Hub de Hugging Face. Forma parte de la familia Supra2.1 y emplea una arquitectura Llama clasica (decoder-only tipo transformer) con 32 capas, 768 dimensiones ocultas y atencion con GQA (4 cabezas KV frente a 12 cabezas de atencion). Se distribuye como un checkpoint de tipo "preview" dentro de la categoria de SLM (small language models).

El modelo se entreno sobre aproximadamente 40.400 millones de tokens procedentes de tres conjuntos publicos: HuggingFaceFW/fineweb-edu, mlfoundations/dclm-baseline-1.0 y HuggingFaceTB/finemath. Su ventana de contexto es de 2.048 tokens y la unica lengua declarada es el ingles. No ha sido alineado ni evaluado en materia de seguridad, por lo que el propio autor advierte de que puede generar texto incorrecto o sesgado.

Su relevancia actual reside en que representa un punto de partida reproducible y de bajo coste para experimentacion con SLMs en hardware muy modesto (una unica GPU A100 SXM fue suficiente para el entrenamiento) y bajo licencia Apache-2.0, lo que facilita su uso en prototipos, investigacion sobre tecnicas de post-entrenamiento y despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama; MLP SwiGLU con activacion SiLU |
| Parametros totales | 229.688.064 (~230 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible en la model card; los pesos se publican en bfloat16 y son compatibles con cuantizacion estandar (GGUF, AWQ, GPTQ) via herramientas de terceros |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

Detalles adicionales de configuracion declarados por el autor:

| Parametro | Valor |
|---|---|
| Capas | 32 |
| Tamano oculto | 768 |
| Tamano intermedio (MLP) | 1.920 |
| Cabezas de atencion | 12 (dimension de cabeza 64) |
| Cabezas KV (GQA) | 4 |
| Tamano de vocabulario | 49.152 |
| RoPE theta | 10.000 |
| Embeddings ligados (tied) | Si |
| Precision | bfloat16 |
| Tokens de entrenamiento | ~40,4 mil millones |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama estandar: un transformer decoder-only con normalizacion previa, atencion multi-cabeza con Grouped Query Attention (12 cabezas de consulta y 4 de clave/valor, con dimension de cabeza de 64), MLP SwiGLU (intermedio de 1.920) y embeddings de entrada/salida ligados con un vocabulario de 49.152 tokens. Se usan embeddings rotatorios (RoPE) con theta de 10.000, coherente con la ventana de contexto de 2.048 tokens.

El entrenamiento consumio unos 40.400 millones de tokens extraidos de tres datasets publicos orientados a calidad educativa y matematicas: `HuggingFaceFW/fineweb-edu`, `mlfoundations/dclm-baseline-1.0` y `HuggingFaceTB/finemath`. El autor no detalla la mezcla exacta de proporciones, el regimen de tasas de aprendizaje, la duracion en pasos ni otras innovaciones tecnicas. Tampoco se menciona el uso de RLHF, DPO ni ninguna fase de alineamiento; el modelo se presenta explicitamente como base, sin alinear y sin evaluacion de seguridad. Todo el entrenamiento se realizo en una unica GPU A100 SXM.

## Capacidades

- Generacion de texto autoregresiva en ingles mediante el pipeline estandar de `transformers` (`AutoModelForCausalLM`).
- Continuacion de texto y modelado causal: al ser un modelo base, su uso mas natural es la continuation de prompts, no la instruccion directa.
- Razonamiento basico y respuesta a preguntas de sentido comun en tareas de eleccion multiple simples (resultados por encima del azar en HellaSwag, PIQA y ARC-Easy, ver tabla de benchmarks).
- Capacidad aritmetica limitada: el autor reporta 38,00 en Arithmark-v3 (0-shot).
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso estructurado.
- Multilingue no: solo ingles.
- No se declara modo de razonamiento (thinking mode), vision, audio ni otras modalidades.

## Casos de uso

- Prototipado y experimentacion en investigacion sobre SLMs: su tamano de 230 M parametros y su licencia Apache-2.0 permiten entrenar LoRA, aplicar SFT o DPO y medir el efecto de tecnicas de post-entrenamiento con un coste de computo minimo, partiendo de un checkpoint ya entrenado en 40B tokens.
- Continuacion de texto y generacion creativa en ingles: el modelo puede usarse para completar prompts, generar borradores o producir texto libre en aplicaciones de demostracion donde no se requiere alta calidad ni alineamiento.
- Clasificacion y puntuacion por perplejidad: al ser un modelo base, puede emplearse para calcular probabilidades de secuencia en tareas de filtrado de datos, deteccion de texto anomalo o reranking ligero, sin necesidad de GPU de gran capacidad.
- Educacion y demostraciones sobre arquitectura Llama: con 32 capas, GQA y SwiGLU, es un ejemplo didactico manejable para ensenar la estructura interna de un transformer moderno y para inspeccionar activaciones y pesos.
- Despliegue en entornos con recursos muy limitados: cabe en GPU de consumo y en CPU, lo que permite ejecutar inferencia local en portatiles o dispositivos edge para pruebas de concepto de generacion de texto en ingles.
- Generacion de baselines en benchmarks de SLM: los resultados publicados (HellaSwag, PIQA, ARC, Arithmark-v3 y Open SLM leaderboard's II) sirven como referencia reproducible para comparar tecnicas nuevas frente a un baseline abierto.
- Generacion de datos sinteticos a pequena escala: puede utilizarse para producir continuaciones o variaciones de texto en ingles que alimenten pipelines de aumento de datos, siempre que se revise la calidad por su falta de alineamiento.

## Benchmarks y rendimiento

Resultados 0-shot reportados por el autor en la model card:

| Benchmark | Shots | acc | acc_norm | Random |
|---|---|---|---|---|
| HellaSwag | 0 | 31,64 | 37,18 | 25,0 |
| PIQA | 0 | 65,78 | 64,91 | 50,0 |
| ARC-Easy | 0 | 57,11 | 50,46 | 25,0 |
| ARC-Challenge | 0 | 25,00 | 26,28 | 25,0 |
| Arithmark-v3 | 0 | 38,00 | 38,20 | - |
| Open SLM leaderboard's II | - | 20,64 | - | - |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otras comparativas frente a modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,46 GB solo para pesos (229,7 M parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica cabe holgadamente en menos de 1 GB.
- En cuantizacion de 8 bits: ~0,23 GB de pesos; en 4 bits: ~0,12 GB. Los pesos se publican en bfloat16, pero son compatibles con cuantizacion mediante llama.cpp/GGUF u otras herramientas estandar.
- GPU recomendadas: cualquier GPU moderna sirve; el autor entreno en una A100 SXM, pero para inferencia son suficientes GPUs de consumo como RTX 3060, RTX 4070, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida.
- Cabe en GPU de consumo sin ninguna duda; tambien es viable en CPU (por ejemplo, con llama.cpp) para pruebas de concepto.
- Opciones de despliegue: `transformers` (compatible con Text Generation Inference segun los tags del Hub y `endpoints_compatible`), llama.cpp/GGUF, Ollama (previa conversion), vLLM y TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo cabe esperar decenas o cientos de tokens por segundo en GPU de consumo, pero no se ha publicado ninguna medicion.

## Comparativa con modelos similares

La informacion disponible no incluye datos comparativos frente a modelos de tamano equivalente (por ejemplo, familias SLM de ~200-300 M parametros). La unica referencia propia es el resultado en el "Open SLM leaderboard's II" (20,64). A continuacion se resume lo que si se conoce:

| Modelo | Parametros | Contexto | Benchmarks publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Supra2.1-Ultra (SupraLabs) | ~230 M | 2.048 | HellaSwag 37,18 acc_norm; PIQA 64,91; ARC-Easy 50,46; ARC-Challenge 26,28; Arithmark-v3 38,20; Open SLM leaderboard's II 20,64 | Apache-2.0 | Hugging Face (SLM-Records/SupraLabs__Supra2.1-Ultra) |
| Alternativas de ~200-300 M parametros | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo base sin alineamiento: el autor advierte explicitamente de que puede generar texto incorrecto o sesgado; no ha pasado por RLHF, DPO ni evaluacion de seguridad.
- Riesgo de alucinacion alto al no estar entrenado para seguir instrucciones ni para citar fuentes; su uso en produccion como asistente conversacional no esta recomendado sin post-entrenamiento.
- Ventana de contexto muy corta (2.048 tokens), lo que limita tareas de lectura larga, resumen de documentos extensos o conversaciones multi-turno prolongadas.
- Solo ingles: no hay soporte declarado para castellano ni otros idiomas; su uso en espanol dara resultados pobres.
- Resultados de benchmark modestos: HellaSwag (37,18 acc_norm) y ARC-Challenge (26,28 acc_norm) estan cerca del nivel aleatorio, lo que refleja la capacidad limitada de un modelo de este tamano sin alineamiento.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion, pero el usuario debe asumir la responsabilidad sobre los contenidos generados y sobre posibles sesgos heredados de los datos de entrenamiento (fineweb-edu, dclm-baseline, finemath).
- Estado "preview": la model card lo etiqueta como preview, por lo que puede tratarse de una version no definitiva; no hay garantia de mantenimiento ni de actualizaciones.
- Sin mediciones de latencia, throughput ni tasas de error en produccion; cualquier despliegue real deberia ir precedido de una evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/SupraLabs__Supra2.1-Ultra
- Modelo referenciado en el ejemplo de la model card: https://huggingface.co/SupraLabs/Supra2.1-Ultra
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset dclm-baseline-1.0: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dataset finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
