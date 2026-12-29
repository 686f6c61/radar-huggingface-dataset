# ulmentflam/gpt2-124m-fineweb-nvfp4-mojo

## Resumen

GPT-2 124M fineweb nvfp4 mojo es un modelo de generacion de texto de 124 millones de parametros entrenado desde cero (inicializacion aleatoria, sin warm-start de los pesos originales de GPT-2) sobre el muestreo clasico de 10.000 millones de tokens del dataset FineWeb. Lo desarrolla el usuario ulmentflam como artefacto de una ejecucion de entrenamiento y referencia de reproducibilidad, utilizando llm.mojo, un port en Mojo/MAX del proyecto llm.c de Andrej Karpathy.

El modelo emplea la arquitectura GPT-2 clasica de 12 capas, 12 cabezas de atencion y 768 canales de embedding, con una ventana de contexto de 1024 tokens (la estandar de GPT-2). Su relevancia no reside en la capacidad final —a este presupuesto de datos y escala GPT-2 produce texto localmente coherente pero no especialmente capaz— sino en dos aspectos: la precision NVFP4 (e2m1 con escalado por bloques) aplicada a las GEMM del MLP con redondeo estocastico, y la correccion de un defecto silencioso en el kernel de gradiente de sesgos que invalidaba una version anterior del checkpoint.

El autor lo describe explicitamente como una referencia de reproducibilidad, no como un modelo de ultima generacion. Se distribuye en formato safetensors compatible con `GPT2LMHeadModel` de transformers y como checkpoint crudo en formato llm.c/llm.mojo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT-2 (12 capas, 12 cabezas, 768 canales) |
| Parametros totales | 124.439.808 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens (estandar de GPT-2; no se indica otro valor en la model card) |
| Tipos de cuantizacion | NVFP4 (e2m1 con escalado por bloques) en las GEMM del MLP hacia delante; parametros almacenados en bf16 con backward en bf16 y optimizador en fp32 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT + NO CLAUDE (MITNC-1.0), licencia source-available con exclusion explicita de Anthropic |
| Formato de pesos | `model.safetensors` (export compatible con `GPT2LMHeadModel`) y `model_22345.bin` (formato crudo llm.mojo/llm.c) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estandar de GPT-2 de 124 millones de parametros, con el tokenizador BPE de GPT-2. No incorpora atencion lineal, SSM ni decodificacion especulativa; es la arquitectura clasica a la que se aplican innovaciones de precision numerica.

El entrenamiento comprende una epoca completa sobre el muestreo `sample-10BT` de FineWeb, equivalente a 22.345 pasos de optimizador con un batch de 458.752 tokens por paso (7 rangos con acumulacion de gradiente). El learning rate sigue un coseno con pico de 6e-4, 700 pasos de warmup y decaimiento a cero, con weight decay de 0,1. La innovacion tecnica principal es el uso de NVFP4 (e2m1 con escalado por bloques) en las GEMM del MLP en la pasada hacia delante de los bloques intermedios, combinado con redondeo estocastico y transformada de Hadamard aleatorizada; el backward permanece en bf16, los parametros en bf16 y el optimizador en fp32. La ejecucion se llevo a cabo en 7x RTX PRO 6000 Blackwell Max-Q con paralelismo de datos ZeRO-1, con un rendimiento medido de aproximadamente 649.137 tokens por segundo (706,7 ms por paso, mediana sobre los ultimos 500 pasos).

El checkpoint publicado reemplaza una version anterior defectuosa: un desbordamiento de scratch-buffer en el kernel fusionado de gradiente de sesgos hacia que varios tensores de sesgo no recibieran gradiente en ningun paso, y el sesgo quedaba bit a bit en cero tras los 22.345 pasos. El kernel se corrigio y esta es una re-ejecucion completa; el export ahora rechaza cualquier checkpoint cuyos sesgos de matmul sean todos cero. Los pesos anteriores siguen accesibles en el historial de commits del repositorio.

## Capacidades

- Generacion de texto autoregresiva en ingles, con coherencia local en frases y parrafos.
- Modelo base sin ajuste por instrucciones: no dispone de RLHF ni DPO, por lo que no es un asistente conversacional.
- Continuacion de texto y completado de prompts.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Solo idioma ingles.
- No hay capacidades de vision, audio ni modo de pensamiento.
- Sirve como referencia de reproducibilidad del pipeline de entrenamiento llm.mojo.

## Casos de uso

- Reproduccion de entrenamientos a escala educativa: el modelo acompanha el codigo exacto de llm.mojo y las flags de launcher, lo que permite reproducir los resultados (loss 3,3135 de validacion) en equipos con 7 GPUs Blackwell y verificar la implementacion permetiendo los hiperparametros.
- Referencia para precisión NVFP4 en entrenamiento: investigadores que vallan a usar NVFP4 en GEMM del MLP pueden comparar contra este checkpoint cuantizado en bf16 y validar que la tecnica de redondeo estocastico mas Hadamard produce un entrenamiento estable a este escala.
- Verificacion de correcciones de kernels: el bug de gradiente de sesgos y su deteccion (sesgos bit a bit en cero) convierte este modelo en un ejemplo documentado de como validar kernels fusionados antes de lanzar entrenamientos largos.
- Prototipado de pipelines de inferencia en transformers: al ser un `GPT2LMHeadModel` compatible con `transformers`, se puede usar para probar integrar un checkpoint llm.c/llm.mojo en codebases de llama.cpp, vLLM o TGI mediante conversiones estandar sin necesidad de GPU de gran capacidad.
- Generacion de texto corto en entornos de bajo presupuesto: con 124 millones de parametros puede distribuirse en una unica GPU consumer o incluso en CPU llama.cpp para experimentos de generacion en tiempo real con prompts cortos.
- Ensenanza de arquitectura transformer: por su tamano reducido y su training desde cero sobre un dataset publico (FineWeb), sirve como material didactico para mostrar el pipeline completo de entrenamiento (tokenizacion, preprocesado, scheduling, evaluacion).
- Evaluacion comparativa de calidad textual sobre FineWeb: usar el checkpoint como baseline "GPT-2 clasico" para contrastar mejoras de tecnicas de datos o de precision numerica en futuros experimentos con el mismo dataset y presupuesto.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Loss de validacion final | 3,3135 |
| Loss de entrenamiento final | 3,3445 |
| HellaSwag (acc_norm) | 2982/10042 = 29,70 % (IC 95 % de Wilson [28,8 %, 30,6 %]) |
| Throughput de entrenamiento | ~649.137 tokens/s (706,7 ms/paso, mediana de los ultimos 500 pasos) |
| Pasos de optimizador | 22.345 |

Los datos provienen de la model card del autor. No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks de capacidad general en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 250 MB en bf16 (124 millones de parametros x 2 bytes) mas las activaciones y cache KV. Con cuantizacion de 4 bits, del orden de 70-80 MB de pesos.
- GPU recomendadas: cualquiera con al menos 1-2 GB de VRAM para inferencia en transformers; las 7x RTX PRO 6000 Blackwell Max-Q se usaron unicamente para entrenamiento, no para servir el modelo.
- Cabe en cualquier GPU consumer actual (RTX 3060 6 GB, RTX 4090, etc.) con amplio margen, y tambien en CPU mediante llama.cpp una vez convertido a GGUF.
- Opciones de despliegue: `transformers` (via `model.safetensors` como `GPT2LMHeadModel`), llama.cpp (descargando o convirtiendo el checkpoint `.bin` al formato GGUF), TGI (el tag `text-generation-inference` esta presente), Ollama si se empaqueta, vLLM no consta soportado para este formato en la informacion disponible. El propio `infer_gpt2.mojo` puede cargar el repo via `--hf ulmentflam/gpt2-124m-fineweb-nvfp4-mojo`.
- Latencia y throughput de inferencia: no disponible para el formato servido en el repo. El throughput indicado (649.137 tokens/s) corresponde exclusivamente al entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HellaSwag | Licencia | Comentario |
|---|---|---|---|---|---|
| GPT-2 124M (OpenAI) | 124M | 1024 | no disponible en la info | no disponible en la info | Checkpoint original; este repo parte de inicializacion aleatoria, no de warm-start |
| gpt2-124m-fineweb-nvfp4-mojo (este) | 124M | 1024 | 29,70 % (acc_norm) | MITNC-1.0 | Entrenado desde cero sobre FineWeb 10BT |
| Modelos de 125-160M tipo Pythia-160M o SmolLM | 125-160M | 1024-2048 | no disponible en la info | licencias variables (Apache/MIT) | Alternativas de la misma clase de tamano; no se comparan datos en la model card |

Los datos de comparacion de los modelos alternativos no constan en la informacion proporcionada; solo se presenta el valor publicado de HellaSwag para este checkpoint. No se afirma superioridad o inferioridad frente a ninguno.

## Limitaciones y advertencias

- Modelo base sin instrucciones ni RLHF/DPO: responde por continuacion, no como asistente; puede repetir, divagar o producir texto incoherente en prompts largos.
- Capacidad de razonamiento muy limitada: el propio autor advierte de que "a este escala y presupuesto de datos GPT-2 produce texto localmente coherente pero no altamente capaz".
- Solo ingles; no se ha entrenado ni evaluado en castellano.
- Contexto corto (1024 tokens, estandar de GPT-2) que limita conversaciones multiturno y documentos largos.
- Riesgo de alucinacion y de generar texto factualmente incorrecto: se trata de un LM sin filtrado, sin post-entrenamiento de seguridad y sin alineamiento.
- Sesgos de genero, raza, religion y otros artefactos heredados del corpus FineWeb, sin mitigacion documentada.
- Licencia MITNC-1.0: no es una licencia OSI; restringe explicitamente el uso con herramientas de Anthropic, aunque los usuarios independientes conservan su eleccion de herramientas segun la Seccion 2(c). Verificar el texto de LICENSE antes de usar comercialmente.
- FineWeb y los ficheros de tokenizador de terceros mantienen sus terminos y requisitos de atribucion originales; esta licencia no relicencia esos materiales.
- Es un checkpoint de 22.345 pasos; no se espera que iguale a modelos modernos de la misma familia de parametros entrenados con mas datos.
- El HellaSwag publicado (29,70 %) es con `acc_norm` y un IC del 95 % de [28,8 %, 30,6 %], por lo que la estimacion tiene un margen considerable.
- Existe historial de un defecto silencioso en una version previa del checkpoint; si se usa una copia antigua del repositorio, los sesgos pueden estar en cero. Recomendable verificar la version del commit antes de emplear pesos descargados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ulmentflam/gpt2-124m-fineweb-nvfp4-mojo
- Repositorio de codigo llm.mojo: https://github.com/ulmentflam/llm.mojo
- Documento del bug de gradiente de sesgos: https://github.com/ulmentflam/llm.mojo/blob/main/docs/ai/dbias_scratch_overrun_silent_zero_bug.md
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Repositorio llm.c (origen del port): https://github.com/karpathy/llm.c
- Licencia del modelo: https://huggingface.co/ulmentflam/gpt2-124m-fineweb-nvfp4-mojo/blob/main/LICENSE
