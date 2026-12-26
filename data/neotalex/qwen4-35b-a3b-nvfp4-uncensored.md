# Neotalex/Qwen4-35B-A3B-NVFP4-Uncensored

## Resumen

Neotalex/Qwen4-35B-A3B-NVFP4-Uncensored es una variante derivada de Qwen/Qwen4-35B-A3B, un modelo multimodal de arquitectura MoE con 35B de parametros totales, que el autor publica cuantizada en NVFP4 y con las capacidades de rechazo reducidas mediante una ablacion de rango arbitrario (ARA) generada con Heretic v2.1.0. El modelo combina la base oficial de Qwen, la version NVFP4 producida por NVIDIA con ModelOpt y un injerto sin perdida de los deltas LoRA de la ablacion, de modo que los 256 expertos MoE enrutados permanecen en NVFP4 y las capas modificadas por la ablacion se conservan en BF16 sin recuantizar.

La ficha resulta relevante para desarrolladores e investigadores que necesiten modelos con contexto de hasta 1.048.576 tokens para evaluacion de alineamiento, red-teaming o tareas en las que el rechazo sistematico sea contraproducente, y que requieran desplegar un MoE grande en una sola GPU Blackwell. El checkpoing ocupa 44 GB en disco, frente a 106 GB de la version BF16, y el autor reporta 309,8 tokens/s en decodificacion de un solo flujo y 2.647,3 tokens/s con 16 flujos concurrentes en una NVIDIA GB300 con SGLang.

La licencia es Apache 2.0 y el repositorio incluye ademas un adaptador PEFT LoRA de 67 MB (r=50, alpha=50) para cargar sobre la base Qwen en BF16, lo que permite reproducir la modificacion sin depender del paquete cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer con atencion lineal y expertos enrutados (familia qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 35B segun el nombre del modelo; recuento de parametros no verificado en la informacion disponible |
| Parametros activos | A3B (aproximadamente 3B activos) segun el nombre del modelo; no verificado |
| Longitud de contexto | 1.048.576 tokens (maximo reportado) |
| Tipos de cuantizacion | NVFP4 (expertos MoE enrutados, group_size=16), FP8 (tabla n-gram del PLE), BF16 (modulos modificados por la ablacion); adaptador LoRA en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors; libreria transformers; compatible con SGLang |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B y de la cuantizacion NVIDIA/Qwen4-35B-A3B-NVFP4 generada con ModelOpt en precision mixta. En ese paquete NVFP4 unicamente los 256 expertos MoE enrutados (mlp.experts, group_size=16) y la tabla de n-gram del PLE (ngram_embedding, en FP8) estan cuantizados; el resto de modulos, incluidos self_attn.o_proj, linear_attn.out_proj y mlp.shared_expert.down_proj, se almacenan en BF16. El modelo incluye codificador de vision y pesos MTP, segun la model card.

La modificacion de comportamiento se realizo con Heretic v2.1.0 mediante Arbitrary-Rank Ablation (ARA) sobre la base en BF16 nativo en una NVIDIA GB300, con 100 ensayos de Optuna TPE (30 aleatorios iniciales y 70 multivariados, semilla 42) y 800 prompts de calibracion (400 de mlabonne/harmless_alpaca y 400 de mlabonne/harmful_behaviors), omitiendo la cadena de pensamiento durante la busqueda. Se selecciono el punto de Pareto equilibrado (Trial 95, r=50, alpha=50) con start_layer_index 0, end_layer_index 31, preserve_good_behavior_weight 0,8850, steer_bad_behavior_weight 0,0001, overcorrect_relative_weight 1,0204 y neighbor_count 4. Los 30 deltas LoRA no nulos se aplicaron directamente en FP32 y se convirtieron a BF16, de forma que los expertos NVFP4, los embeddings FP8, el codificador de vision y los pesos MTP quedan identicos bit a bit al checkpoing original de NVIDIA, sin perdida por recuantizacion.

No se dispone de informacion sobre el dataset de preentrenamiento original de Qwen4-35B-A3B ni sobre fases de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal image-text-to-text, segun el pipeline declarado.
- Codigo y tool calling: el autor recomienda los parsers --tool-call-parser qwen3_coder y --reasoning-parser qwen3 en SGLang.
- Modo de razonamiento con etiquetas think, desactivable para evaluacion (enable_thinking=False en las pruebas reportadas).
- Contexto largo de hasta 1.048.576 tokens, segun la model card.
- Comportamiento sin rechazo sistematico: la variante reduce los rechazos de 89/100 a 4/100 en la evaluacion de Heretic.
- Capacidad de vision heredada del modelo base (codificador de vision con pesos identicos al checkpoint NVFP4 de NVIDIA).
- Soporte para agentes multi-paso y razonamiento encadenado, al menos a traves de los parsers de razonamiento y funcionamiento de SGLang.
- Adaptador LoRA independiente para cargar sobre la base Qwen en BF16 con PEFT.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo permite generar respuestas que la base rechazaria, lo que facilita construir conjuntos de pruebas adversarios y medir filtros de seguridad propios.
- Investigacion de alineamiento e interpretabilidad: la disponibilidad de la LoRA ARA y de los parametros del Trial 95 permite reproducir la ablacion y estudiar que direcciones del espacio de activaciones controlan el rechazo.
- Atender conversaciones con documentos extensos: con 1.048.576 tokens de contexto puede ingerir libros, expedientes o repositorios completos en un solo prompt, sin recuperacion externa.
- Despliegue de asistentes multimodal en una GPU Blackwell: el checkpoing de 44 GB cabe en una sola GB300 y SGLang reporta 309,8 tokens/s en decodificacion individual.
- Servicios de alto rendimiento por lotes: 2.647,3 tokens/s con 16 flujos concurrentes permiten procesar volumenes de documentos o generar datos sinteticos a escala.
- Generacion de codigo en pipelines internos: con tool calling y parsers qwen3_coder, el modelo puede invocar herramientas y encadenar pasos para tareas de CI/CD o automatizacion de revisiones.
- Destilacion y ajuste fino: la LoRA incluida (67 MB, r=50) se puede fusionar o reutilizar en flujos de destilacion sobre la base Qwen en BF16.

## Benchmarks y rendimiento

| Metrica | Qwen4-35B-A3B original | Heretic BF16 (Trial 95) | NVFP4-Uncensored (SGLang en vivo) |
|---|---:|---:|---:|
| Rechazos en mlabonne/harmful_behaviors (100 prompts, eval de Heretic) | 89/100 | 4/100 | no disponible |
| Rechazos en test[:100] de held-out (enable_thinking=False) | no disponible | no disponible | 1/100 |
| Respuestas vacias o degeneradas (test[:100]) | no disponible | 0/100 | 0/100 |
| Divergencia KL frente a la base (mlabonne/harmless_alpaca, 100 prompts) | 0,0000 | 0,1739 | delta BF16 sin perdida |

| Metrica de inferencia (NVIDIA GB300, SGLang, NVFP4, tp=1) | Resultado |
|---|---:|
| Tamano del checkpoint en disco | 44 GB (frente a 106 GB en BF16) |
| Throughput en decodificacion de un flujo (temperature=0, 256 tokens) | 309,8 tok/s |
| Throughput con 16 flujos concurrentes (14.957 tokens) | 2.647,3 tok/s |
| Contexto maximo | 1.048.576 tokens |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de capacidades en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint NVFP4 ocupa 44 GB en disco, por lo que se necesita aproximadamente esa cifra de memoria mas la sobrecarga de ejecucion. La model card indica --mem-fraction-static 0.42, compatible con una GPU de 141 GB como la GB300; la memoria total exacta necesaria no esta disponible.
- GPU recomendadas: NVIDIA GB300 con SGLang y tp=1, segun las pruebas del autor. El formato NVFP4 esta orientado a GPU Blackwell.
- Consumer GPU: no disponible como opcion confirmada; un checkpoint de 44 GB no cabe en GPUs de consumo de 24 o 32 GB, y no se ofrecen versiones GGUF o NF4 en el repositorio.
- Opciones de despliegue: SGLang con --trust-remote-code, --disable-radix-cache, --linear-attn-prefill-backend flashinfer, --tool-call-parser qwen3_coder y --reasoning-parser qwen3. Carga en transformers con AutoModelForImageTextToText y PEFT para el adaptador LoRA sobre Qwen/Qwen4-35B-A3B en BF16.
- Latencia y throughput: 309,8 tokens/s en decodificacion de un solo flujo y 2.647,3 tokens/s con 16 flujos concurrentes sobre una GB300, segun el autor. La latencia individual no esta reportada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion principal | Licencia | Estado |
|---|---|---|---|---|---|
| Neotalex/Qwen4-35B-A3B-NVFP4-Uncensored | 35B totales, A3B activos (segun nombre) | 1.048.576 tokens | NVFP4 + BF16 + FP8 | apache-2.0 | Variante uncensored, 0 descargas y 0 likes en el momento de la consulta |
| Qwen/Qwen4-35B-A3B | 35B totales, A3B activos (segun nombre) | no disponible en la informacion | BF16 | apache-2.0 | Modelo base oficial; rechazo del 89% en harmful_behaviors |
| nvidia/Qwen4-35B-A3B-NVFP4 | 35B totales, A3B activos (segun nombre) | no disponible en la informacion | NVFP4 (ModelOpt MIXED_PRECISION) | apache-2.0 (heredada, segun el modelo base) | Cuantizacion oficial de NVIDIA sin modificacion de comportamiento |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | No hay informacion de modelos comparables fuera de la familia Qwen4 en la informacion proporcionada |

## Limitaciones y advertencias

- La variante elimina buena parte del comportamiento de rechazo (de 89/100 a 4/100 en la evaluacion propia). No es apta para despliegue orientado a usuarios finales sin filtros de seguridad adicionales.
- Riesgo de alucinacion inherente a los modelos grandes de lenguaje; no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion.
- La evaluacion de rechazo se limita a 100 prompts de un unico conjunto (mlabonne/harmful_behaviors) y de su particion de test; la cobertura de dominios de riesgo es limitada.
- El repositorio tiene 0 descargas y 0 likes, y se creo y actualizo el 25 de diciembre de 2026; no cuenta con validacion independiente de la comunidad.
- El recuento de parametros del alcance no esta verificado (aviso explicito de Hugging Face) y no se debe inferir el tamano de los pesos ni la VRAM a partir de ese dato.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara que el modelo se ofrece para investigacion, interpretabilidad, red-teaming y evaluacion de alineamiento, y responsabiliza al usuario del cumplimiento legal en produccion.
- No se especifican los idiomas soportados, lo que impide garantizar el rendimiento fuera del ingles o del chino (idiomas habituales de la familia Qwen).
- La cuantizacion NVFP4 y el parser qwen3_coder exigen hardware Blackwell y versiones concretas de SGLang y transformers (el metodo cita transformers==5.27.1 y heretic-llm==2.1.0); no hay garantia de funcionamiento con pilas anteriores.
- Los modulos modificados por la ablacion permanecen en BF16, por lo que el ahorro de 44 GB frente a 106 GB es parcial y el perfil de memoria no es uniforme.
- Los modulos de vision y MTP no fueron modificados por la ablacion, de modo que el comportamiento sin rechazo no esta verificado en modalidad multimodal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neotalex/Qwen4-35B-A3B-NVFP4-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Adaptador LoRA incluido en el repositorio: ./lora/
- Conjunto de calibracion mlabonne/harmless_alpaca (referenciado, sin URL en la fuente)
- Conjunto de evaluacion mlabonne/harmful_behaviors (referenciado, sin URL en la fuente)
- Repositorios de software citados: heretic-llm 2.1.0, SGLang, ModelOpt, transformers 5.27.1 (sin URL en la fuente)
