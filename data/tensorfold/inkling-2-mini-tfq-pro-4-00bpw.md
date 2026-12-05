# TensorFold/Inkling-2-Mini-TFQ-Pro-4.00bpw

## Resumen

Inkling-2-Mini-TFQ-Pro-4.00bpw es una cuantizacion del checkpoint base thinkingmachines/Inkling-2-Mini, un modelo de mezcla de expertos (MoE) con nucleo transformer en bucle ("looped transformer") de 26.400 millones de parametros fisicos. La cuantizacion la publica TensorFold mediante su formato propietario TFQ (TensorFold Quantization), en su variante TFP6 con precision efectiva de 4,00 bits por peso. El objetivo es reducir la huella de memoria del modelo original hasta unos 15,06 GiB de nucleo, de modo que quepa en una unica GPU de 24 GB (RTX 3090/4090) o en un Mac con 24 GB de memoria unificada, manteniendo una fidelidad muy alta respecto al modelo en precision completa.

El modelo base es multimodal (pipeline image-text-to-text), incluye torre de vision y una cabeza nativa de decodificacion especulativa MTP (multi-token prediction). La arquitectura ejecuta 24 capas fisicas con las capas L06..L17 repetidas tres veces, lo que da 48 visitas logicas de transformer por token, con 128 expertos enrutados por capa. Esto lo situa en la categoria de modelos MoE con bucle, orientados a codigo, conversacion y razonamiento con soporte de imagenes.

La relevancia de esta ficha es practica: es una de las cinco variantes de cuantizacion publicadas por TensorFold para este modelo (Micro, Compact, Balanced, Pro y Ultra), y la variante Pro es el punto de equilibrio entre calidad y memoria, con una divergencia KL de 0,004024 frente al modelo de referencia y un top-1 del 98,18% en la evaluacion del autor. La licencia del checkpoint es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con nucleo transformer en bucle (looped transformer); 24 capas fisicas, L06..L17 ejecutadas 3 veces (48 visitas logicas); 128 expertos enrutados por capa; H = 2304, I = 1152; torre de vision; cabeza MTP de decodificacion especulativa |
| Parametros totales | 1.927.460.352 en el fichero safetensors publicado; el modelo base se describe como MoE de 26,4B |
| Parametros activos | no disponible (el autor no publica el conteo de parametros activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ Pro a 4,00 bpw en formato TFP6 (int8 nativo con signo, zero-LUT, ALU pura); soporta ejecucion de activaciones int8 (tfp6_a8, Hadamard 128x128) y BF16 (tfp6_a16); matrices MoE cuantizadas en rango 3,0-6,0 bpw; resto de componentes sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (24 shards MoE verificados con XXH64) + fichero opcional mtp.safetensors; repo de 16,8 GB |

## Arquitectura y entrenamiento

El modelo base es un MoE con nucleo en bucle: 24 capas fisicas, de las cuales el tramo L06..L17 se recorre tres veces por token, generando 48 visitas logicas de transformer. Cada capa enruta entre 128 expertos, con dimension oculta H = 2304 y dimension intermedia I = 1152. El vocabulario activo es de 200.058 tokens con final_logit_softcapping = 30,0, e incorpora una torre de vision y una cabeza MTP para decodificacion especulativa. El checkpoint base combina capas L00..L19 en NVFP4 nativo y L20..L23 en MXFP8 nativo.

La cuantizacion TFQ Pro aplica calibracion consciente del bucle de tres pasadas: ejecuta el forward exacto de 48 visitas (con diferencia maxima absoluta de 0,00000000 frente a la implementacion oficial Inkling2LoopForCausalLM) y acumula hessianos aditivos ponderados por w² (H_up y H_down tras cuantizacion) junto con sensibilidades jacobianas del SwiGLU con softcapping en las tres pasadas, de modo que el nucleo en bucle recibe automaticamente mas bits (+0,10 a +0,24 bpw sobre preambulo y cola). Las 9.216 matrices MoE enrutadas (24 capas x 128 expertos x {gate, up, down}) se cuantizan con LDLQ-H de dos etapas y pulido de coordenadas en dos pasadas. Todo el resto (atencion, DeltaNet con puerta, attn_res, torre de vision, embeddings, lm_head, 3,59 GiB) y la cabeza MTP (0,59 GiB) permanecen intactos respecto al original. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y resolucion de problemas, incluido modo de pensamiento del modelo base (etiquetas think).
- Generacion de codigo, con etiqueta explicita de codigo en el modelo.
- Capacidades matematicas.
- Procesamiento de imagenes y texto (pipeline image-text-to-text, torre de vision incluida).
- Soporte de tool calling y function calling (el autor evalua dominios de tool calls).
- Razonamiento agente multi-paso.
- Decodificacion especulativa nativa mediante cabeza MTP opcional.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Ejecucion en Apple Silicon, CUDA y ROCm segun las etiquetas del repo.

## Casos de uso

- Asistente de codigo en local: con 15,06 GiB de nucleo cabe en una RTX 4090 o 3090, lo que permite desplegar un asistente de autocompletado y refactorizacion en una estacion de trabajo sin depender de la nube. La fidelidad del 98,18% en top-1 respecto al modelo completo reduce el riesgo de degradacion en sugerencias.
- Atencion al cliente automatizada: el modelo mantiene conversaciones multi-turno y tool calling, de modo que puede consultar APIs internas de pedidos o incidencias dentro de un flujo de agente; su huella reducida permite instanciarlo por tenant en hardware modesto.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede extraer datos de capturas, formularios escaneados o diagramas y responder preguntas sobre ellos, integrado en pipelines de digitalizacion.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision automatica de parches, generacion de tests o explicacion de errores de compilacion, con la ventaja de que el checkpoint es Apache 2.0 y puede autoalojarse.
- Agente de razonamiento multi-paso en estaciones de trabajo: con la cabeza MTP activada, la decodificacion especulativa acelera la generacion en tareas de planificacion y descomposicion de problemas, util para asistentes de investigacion que encadenan busquedas y calculos.
- Prototipado e investigacion en Mac: al residir completamente en memoria unificada de 24 GB, permite a investigadores probar el modelo en un MacBook o Mac Studio sin GPU dedicada, con soporte ROCm y CUDA para trasladar el mismo checkpoint a servidores.
- Evaluacion de cuantizaciones: la variante Pro sirve como referencia de calidad para comparar con las variantes Micro, Compact, Balanced y Ultra del mismo autor, util en estudios de compromiso entre bits y fidelidad.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente al modelo de referencia, no benchmarks de tareas estandar. Se evaluan 50 x 2.048 = 102.350 predicciones de siguiente token, de las cuales 46.262 son tokens de texto del asistente, sobre cinco dominios estrictamente reservados (chat, codigo, matematicas, prosa y tool calls).

| Metrica | Valor (variante Pro, 4,00 bpw) |
|---|---|
| KL modelo-texto (A8) | 0,004024 |
| Top-1 | 98,18% |
| Top-5 | 99,998% |
| Delta de perplejidad | -0,079% |
| Paradas prematuras | 0 de 46.262 (0,000%) |
| Shards verificados | 24/24 XXH64 |

Comparativa interna de la lineup TFQ del mismo modelo:

| Variante | bpw | Nucleo / total con MTP | KL | Top-1 | Delta PPL | Encaje |
|---|---:|---:|---:|---:|---:|---|
| Micro | 2,00 | 9,37 / 9,96 GiB | 0,070282 | 92,62% | +4,686% | GPU 12 GB / Mac 16 GB |
| Compact | 2,50 | 10,79 / 11,38 GiB | 0,024393 | 95,44% | +1,205% | GPU 12-16 GB / Mac 16 GB |
| Balanced | 3,00 | 12,21 / 12,80 GiB | 0,014582 | 96,49% | +0,497% | GPU 16 GB / Mac 24 GB |
| Pro | 4,00 | 15,06 / 15,65 GiB | 0,004024 | 98,18% | -0,079% | GPU 24 GB / Mac 24 GB |
| Ultra | 4,50 | 16,48 / 17,08 GiB | 0,002631 | 98,56% | +0,009% | GPU 24 GB / Mac 24-32 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 15,06 GiB de nucleo sin MTP; 15,65 GiB con la cabeza MTP de 0,59 GiB. El repo completo ocupa 16,8 GB en disco.
- GPU recomendadas: RTX 3090 o RTX 4090 de 24 GB (con 8,3-8,9 GiB de margen para KV cache); RTX 5090 de 32 GB (con mas de 16 GiB de margen).
- Apple Silicon: Mac con 24 GB o 32 GB de memoria unificada, donde el modelo reside al 100% en memoria.
- Compatibilidad de plataformas segun etiquetas: CUDA, ROCm y Apple Silicon.
- Opciones de despliegue: el autor no especifica backends compatibles en la informacion disponible; el formato TFQ con decodificacion int8 nativa zero-LUT sugiere ejecucion mediante el runtime TFQ del proyecto, no mediante llama.cpp, vLLM u Ollama estandar, pero este dato no esta confirmado.
- Latencia y throughput: no disponibles. La cabeza MTP opcional esta pensada para decodificacion especulativa y deberia reducir la latencia de generacion, pero el autor no publica cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar del modelo base ni de modelos competidores en la informacion proporcionada, por lo que la comparativa se limita a la lineup interna del mismo autor.

| Modelo | Parametros | Contexto | Formato | Licencia | Encaje en hardware |
|---|---|---|---|---|---|
| Inkling-2-Mini TFQ Pro (este) | 26,4B fisicos MoE | no disponible | safetensors TFQ TFP6 4,00 bpw | Apache 2.0 | GPU 24 GB / Mac 24 GB |
| Inkling-2-Mini TFQ Balanced | 26,4B fisicos MoE | no disponible | safetensors TFQ 3,00 bpw | Apache 2.0 | GPU 16 GB / Mac 24 GB |
| Inkling-2-Mini TFQ Ultra | 26,4B fisicos MoE | no disponible | safetensors TFQ 4,50 bpw | Apache 2.0 | GPU 24 GB / Mac 24-32 GB |
| Inkling-2-Small TFQ Compact (587B) | 587B | no disponible | safetensors TFQ 2,32 bpw | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia medible frente al modelo completo: KL de 0,004024 y top-1 del 98,18%, lo que implica que aproximadamente 1,8 de cada 100 predicciones de siguiente token difieren del modelo de referencia. Aunque el delta de perplejidad es ligeramente negativo (-0,079%), no equivale a una reproduccion exacta.
- El modelo base puede alucinar; la cuantizacion no corrige ese comportamiento y en tareas de codigo o matematicas conviene validar las salidas.
- No hay informacion sobre sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones de seguridad del modelo base.
- Los idiomas soportados no estan documentados; no se puede garantizar calidad fuera del ingles o de los idiomas mayoritarios sin verificacion previa.
- La longitud de contexto no esta publicada, lo que impide planificar despliegues con ventanas largas sin medir empiricamente.
- El formato TFQ es propietario de TensorFold y requiere su runtime; no es directamente compatible con llama.cpp, vLLM u Ollama, lo que limita la portabilidad frente a cuantizaciones GGUF o AWQ.
- El checkpoint incluye la cabeza MTP como fichero opcional separado; omitirla reduce memoria pero desactiva la decodificacion especulativa.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del modelo base thinkingmachines/Inkling-2-Mini antes de un uso comercial, ya que la informacion disponible no detalla condiciones adicionales.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad sobre las metricas declaradas.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-Pro-4.00bpw
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Variante Micro (2,00 bpw): https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-Micro-2.00bpw
- Variante Compact (2,50 bpw): https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-Compact-2.50bpw
- Variante Balanced (3,00 bpw): https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-Balanced-3.00bpw
- Variante Ultra (4,50 bpw): https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-Ultra-4.50bpw
- Inkling-2-Small TFQ Compact (587B): https://huggingface.co/TensorFold/Inkling-2-Small-TFQ-Compact-2.32bpw
