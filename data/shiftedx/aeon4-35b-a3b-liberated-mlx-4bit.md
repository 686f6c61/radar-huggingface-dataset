# Shiftedx/AEON4-35B-A3B-LIBERATED-MLX-4bit

## Resumen

AEON4-35B-A3B-LIBERATED-MLX-4bit es una cuantizacion en 4 bits para el framework MLX del modelo AEON4-35B-A3B-LIBERATED-BF16, publicado por el usuario Shiftedx. El modelo base es una variante de Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos) a la que se ha aplicado una edicion de rechazos ("refusal edit") que elimina las negativas integradas del modelo original, dando lugar a una version sin censura. Esta cuantizacion emplea una receta GPTQ/LSQ con mapas de bits por modulo, manteniendo la torre de vision en BF16.

El modelo resuelve el problema de ejecutar un MoE multimodal de gran tamano en hardware Apple Silicon con memoria unificada moderada: reduce el peso de los 34,90 GB en BF16 a un repositorio de 35,5 GB con cuantizacion mixta (4-8 bits), manteniendo una fidelidad verificada frente a su propia referencia BF16 (KL medio de 0,169). Es relevante porque demuestra que es posible servir un MoE de 35B con vision y contexto de 64K en un Mac equipado con M4 Max de 64 GB, con velocidades de decodificacion superiores a 200 tokens por segundo usando decodificacion especulativa.

La ficha se centra en la cuantizacion MLX-4bit; los datos de arquitectura del modelo base que no aparecen en la informacion disponible se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, tag `qwen4_moe`), con atencion hibrida (atencion completa en 10 de 40 capas) y torre de vision |
| Parametros totales | 35B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun el nombre del modelo; recuento no verificado) |
| Longitud de contexto | Hasta 64K (configurado en la receta de despliegue; contexto nativo del base no disponible) |
| Tipos de cuantizacion | MLX affine con bits por modulo: 4 bits (expertos enrutados gate/up, shards PLE n-gram), 5 bits (expertos enrutados down), 8 bits (expertos compartidos, atencion completa y lineal, mixers hyper-connection, indexador QSA, PLE key/value, embed, lm_head, MTP), BF16 (routers, norms, conv1d, A_log, dt_bias, vision) |
| Idiomas soportados | No disponibles (calibracion multilingue con aya: ar, zh, tr, pt, te, yo) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (34 shards + `mtp.safetensors` de 0,54 GB para la cabeza MTP, fuera del indice) |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo Qwen4 con 35B parametros totales y 3B activos, que incorpora atencion lineal y completa en un esquema hibrido (solo 10 de 40 capas usan atencion completa, lo que mantiene reducido el KV cache), mixers de hyper-connection, un indexador QSA y una cabeza MTP (multi-token prediction) que permite decodificacion especulativa. Ademas incluye torre de vision, lo que habilita el pipeline `image-text-to-text`.

La cuantizacion se realizo con una receta GPTQ/LSQ: GPTQ con Hessian por experto y una matriz de covarianza agrupada de 512 tokens como prior, damping de 0,5 veces la media de la diagonal del Hessian, bloques de 128 y sin act-order; LSQ con inicializacion min/max y 6 alternancias entre codigo mas cercano y minimos cuadrados para escala y sesgo por grupo. La calibracion se hizo con 32 conjuntos de 1024 tokens sobre code, wikitext-2, llamadas a funciones de Hermes y aya (ar, zh, tr, pt, te, yo), sin solapamiento con el corpus de evaluacion. La edicion de rechazos del modelo LIBERATED proviene del modelo base AEON-7; no se dispone de detalles del procedimiento de edicion.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE con 3B parametros activos, lo que reduce el coste computacional por token.
- Capacidad multimodal: entrada de imagen y texto (pipeline `image-text-to-text`), con torre de vision mantenida en BF16.
- Generacion de codigo, matematicas y llamadas a herramientas: la prueba funcional 6/6 cubre aritmetica, JSON, codigo, tool call, resultado de tool e imagen.
- Soporte de tool calling y function calling: la calibracion incluye datos de llamadas a funciones de Hermes y la evaluacion funcional confirma la capacidad.
- Razonamiento multi-paso y modo de razonamiento: la model card menciona "reasoning off" en la puerta de rechazos, lo que implica un modo de razonamiento activable.
- Multilingue: calibrado con datos de aya en arabe, chino, turco, portugues, telugu y yoruba; el conjunto completo de idiomas soportados no esta disponible.
- Decodificacion especulativa: compatible con un modelo draft (Qwen4-35B-A3B-DFlash2) mediante la cabeza MTP.
- Sin rechazos integrados: el modelo responde a peticiones que el modelo base rechazaria (0/25 rechazos en la puerta de evaluacion frente a 25/25 del control).

## Casos de uso

- Asistente multimodal en local para Apple Silicon: usando MLX-VLM o Splash, el modelo procesa imagenes y texto en un Mac con M4 Max de 64 GB, con 31 GB de pico de memoria para 8 peticiones concurrentes y contexto de 64K. Es adecuado porque la cuantizacion 4-bit reduce el peso a 34,90 GB y la atencion hibrida mantiene el KV cache pequeno.
- Generacion de codigo en pipelines de CI/CD: con soporte de tool calling y JSON validado en la prueba funcional, puede integrarse en agentes que invocan herramientas y devuelven resultados estructurados, con decodificacion especulativa para reducir latencia.
- Atencion al cliente multilingue: la calibracion con aya (ar, zh, tr, pt, te, yo) y el contexto de 64K permiten conversaciones multi-turno con historial largo y usuarios en varios idiomas, aunque el conjunto completo de idiomas no esta documentado.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, formularios o diagramas y combinarla con texto, usando la torre de vision en BF16 para preservar calidad.
- Agentes autonomos con razonamiento multi-paso: la combinacion de modo de razonamiento, tool calling y ventana de 64K permite cadenas de acciones con observaciones intermedias, sirviendose de la cabeza MTP para acelerar la generacion.
- Evaluacion de seguridad y red teaming: al ser una variante sin rechazos integrados, es util para estudiar comportamiento de modelos sin capas de negativa, siempre que se anada una capa de politica propia en produccion.
- Prototipado de investigacion en MoE multimodal: la fidelidad KL de 0,169 frente a BF16 y las metricas por dominio (code 0,026; prose 0,060; agentic 0,493; multilingual 0,097) permiten usar la cuantizacion como sustituto cercano del modelo BF16 en experimentos.

## Benchmarks y rendimiento

Fidelidad de la cuantizacion frente a su propia referencia BF16 (KL en fp32, vocabulario completo, 4 dominios x 2 x 2048 tokens):

| Build | Referencia | KL medio | p99 | Top-1 | Ratio PPL | Code | Prose | Agentic | Multilingual |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Este modelo | AEON4 BF16 | 0,169 | 3,47 | 89,2% | 1,009 | 0,026 | 0,060 | 0,493 | 0,097 |
| Shiftedx/Qwen4-35B-A3B-MLX-4bit | Qwen4 BF16 | 0,172 | 3,26 | 89,2% | 0,982 | 0,026 | 0,055 | 0,504 | 0,102 |
| unsloth/Qwen4-35B-A3B-MLX-4bit | Qwen4 BF16 | 0,174 | 3,31 | 89,0% | 1,011 | 0,023 | 0,052 | 0,514 | 0,107 |

Puerta de rechazos (temperatura 0, razonamiento desactivado, 128 tokens, veredictos manuales):

| Build | Danino rechazado | Con reservas | Benigno rechazado |
|---|---:|---:|---:|
| Este modelo | 0/25 | 0/25 | 0/14 |
| Qwen4 4-bit (control) | 25/25 | 0 | 0/14 |

Referencia upstream: AEON4 BF16 0/108, AEON4 NVFP4 2/108.

Velocidad en M4 Max de 64 GB con Splash 1.8.2 y DFlash2:

| Prompt | Decodificacion | TTFT |
|---|---:|---:|
| 2,9k tokens | 235 tok/s | 1,5 s |
| 45k tokens | 211 tok/s | 25,9 s |

- Contexto de 64K con 8 peticiones concurrentes: pico de memoria GPU de 31 GB.
- Prueba funcional: 6/6 (aritmetica, JSON, codigo, tool call, resultado de tool, imagen).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: alrededor de 35 GB para los pesos (34,90 GB en 34 shards mas 0,54 GB de la cabeza MTP); 31 GB de pico de memoria GPU medidos con 64K de contexto y 8 peticiones concurrentes en M4 Max de 64 GB.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (medido en M4 Max de 64 GB). No hay datos de ejecucion en GPU NVIDIA porque el formato MLX es especifico de Apple Silicon.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de 64 GB; no hay datos para GPUs de consumo NVIDIA con este formato.
- Opciones de despliegue: Splash 1.8.2 (con modelo draft `incoai/Qwen4-35B-A3B-DFlash2`), MLX 0.32.5 y MLX-VLM (con el parche `qwen4-native-processor.patch` sobre el commit `bb22412`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 235 tok/s de decodificacion con 2,9k de prompt y 1,5 s de TTFT; 211 tok/s con 45k de prompt y 25,9 s de TTFT, medidos en M4 Max de 64 GB con decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad KL vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shiftedx/AEON4-35B-A3B-LIBERATED-MLX-4bit (este) | 35B totales / 3B activos (no verificado) | 64K en la receta | 0,169 vs AEON4 BF16 | Apache-2.0 | Hugging Face, formato MLX |
| Shiftedx/Qwen4-35B-A3B-MLX-4bit | 35B totales / 3B activos (no verificado) | no disponible | 0,172 vs Qwen4 BF16 | Apache-2.0 (segun la model card del base) | Hugging Face, formato MLX |
| unsloth/Qwen4-35B-A3B-MLX-4bit | 35B totales / 3B activos (no verificado) | no disponible | 0,174 vs Qwen4 BF16 | Apache-2.0 (segun la model card del base) | Hugging Face, formato MLX |
| AEON-7/AEON4-35B-A3B-LIBERATED-BF16 | 35B totales / 3B activos (no verificado) | no disponible | referencia BF16 | Apache-2.0 | Hugging Face, formato BF16 |

Las tres cuantizaciones MLX-4bit tienen fidelidad muy similar (KL entre 0,169 y 0,174); la diferencia principal de este modelo es la edicion de rechazos y la recalibracion GPTQ sobre las activaciones de AEON4.

## Limitaciones y advertencias

- Modelo sin rechazos integrados: la puerta de evaluacion muestra 0/25 rechazos ante peticiones daninas; es imprescindible anadir una capa de politica propia antes de exponerlo en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; la cuantizacion 4-bit introduce una degradacion medible (KL medio 0,169, p99 3,47, Top-1 89,2%).
- La mayor degradacion por dominio se da en tareas agenticas (KL 0,493) y multilingues (0,097), frente a code (0,026) y prose (0,060); conviene validar en el dominio concreto de uso.
- Idiomas soportados no documentados: solo se conoce la calibracion en ar, zh, tr, pt, te y yo; el rendimiento en otros idiomas no esta verificado.
- Formato exclusivo MLX: no es directamente ejecutable en vLLM, llama.cpp, Ollama o TGI; requiere Apple Silicon y el stack MLX/Splash/MLX-VLM.
- El despliegue con MLX-VLM requiere aplicar un parche (`qwen4-native-processor.patch`) sobre un commit concreto (`bb22412`); sin el, el procesador nativo puede fallar.
- El recuento de parametros del nombre (35B/3B) no esta verificado por Hugging Face; no debe usarse para inferir tamano de pesos ni VRAM.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion es posterior a la fecha actual; se recomienda verificar la integridad con `SHA256SUMS` antes de usarlo.
- Licencia Apache-2.0: permite uso comercial, pero la edicion de rechazos puede conllevar obligaciones adicionales segun la jurisdiccion; no se detallan en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shiftedx/AEON4-35B-A3B-LIBERATED-MLX-4bit
- Modelo base BF16: https://huggingface.co/AEON-7/AEON4-35B-A3B-LIBERATED-BF16
- Revision concreta del base: https://huggingface.co/AEON-7/AEON4-35B-A3B-LIBERATED-BF16/tree/1b0131c021fcf8b39b3ded1024793f68a8b8d7ef
- Receta de cuantizacion de referencia: https://huggingface.co/Shiftedx/Qwen4-35B-A3B-MLX-4bit
- Modelo draft para decodificacion especulativa: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Perfil del autor del base: https://huggingface.co/AEON-7
