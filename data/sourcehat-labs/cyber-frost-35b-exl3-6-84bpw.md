# SourceHat-Labs/Cyber-Frost-35B-EXL3-6.84bpw

## Resumen

Cyber-Frost-35B-EXL3-6.84bpw es una cuantizacion EXL3 del checkpoint post-entrenado Cyber-Frost-35B, publicada por SourceHat-Labs. El modelo base, desarrollado por Blackfrost-AI, es un transformer de tipo mixture-of-experts (MoE) con arquitectura Qwen4, orientado a tareas de ciberseguridad y con una ventana de contexto nativa de 1.048.576 tokens. Esta release cambia unicamente la precision de los pesos: no anade entrenamiento, ajuste de seguridad ni ediciones de comportamiento respecto al modelo original.

La cuantizacion aplica 6,0 bits por peso (bpw) a los expertos enrutados y mantiene en BF16 original los tensores densos, de atencion, la cabeza de salida, el modulo MTP y la vision. El resultado es un payload efectivo de 6,842 bpw con 64 ficheros safetensors que suman 73,55 GB, lo que reduce de forma significativa el espacio frente al checkpoint BF16 completo y permite desplegar el modelo en configuraciones de 48 y 64 GiB de KV cache en Q8.

El modelo es relevante para quienes necesitan un LLM especializado en ciberseguridad con contexto ultralargo y quieren desplegarlo en hardware de gama alta sin recurrir al checkpoint completo. Al ser un paquete EXL3, requiere un runtime compatible con exllamav3 y con el layout de shards de expertos enrutados de Qwen4; no es un checkpoint de Transformers, GGUF, AWQ ni GPTQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 conditional MoE) |
| Parametros totales | 36.769.245.843 (~36,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M, nativo) |
| Tipos de cuantizacion | EXL3; expertos enrutados a 6,0 bpw (6,039 bpw almacenado), 6,842 bpw efectivo; densos, atencion, cabeza de salida, MTP y vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, 64 ficheros, 73,55 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con arquitectura Qwen4, que emplea enrutamiento condicional de expertos. Esta release conserva sin cambios la configuracion del modelo, el RoPE, el tokenizer y la ventana nativa de 1.048.576 tokens. La cuantizacion EXL3 actua sobre los expertos enrutados (6,0 bpw antes del overhead de escalas) y deja en BF16 el resto de componentes: capas densas, atencion, cabeza de salida, modulo MTP (multi-token prediction) y vision.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original. La model card indica explicitamente que esta release no anade entrenamiento ni ajuste de seguridad: es puramente una conversion de precision. El paquete incluye soporte para decodificacion especulativa mediante MTP con profundidad dos y cabeza/expertos draft en INT8, y requiere un runtime EXL3 que soporte MoE condicional de Qwen4; la variante K7 necesita ademas soporte de grouped-MoE para sus tiles Mul1 de 112 palabras.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento y tareas de ciberseguridad, ambito declarado del modelo base.
- Capacidades de vision (los tensores de vision se conservan en BF16).
- Decodificacion especulativa via MTP (profundidad dos) para acelerar la inferencia.
- Soporte de tool calling y function calling (la model card reporta cero fallos de forma de herramienta en las pruebas).
- Uso de cache de prefijos (prefix caching) verificado en las pruebas de capacidad.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de codigo y deteccion de vulnerabilidades: el modelo puede procesar repositorios completos o ficheros de gran tamano gracias a su ventana de 1M tokens, identificando patrones inseguros en una sola pasada sin trocear el contexto.
- Triaje de alertas de seguridad: con tool calling puede consultar APIs de SIEM o fuentes de inteligencia y encadenar varios pasos de razonamiento para clasificar y priorizar incidentes.
- Analisis de logs y trazas de red de gran volumen: la ventana de contexto permite ingerir lotes extensos de registros y correlacionar eventos a lo largo de periodos largos.
- Asistente de respuesta a incidentes: conversaciones multi-turno con memoria de contexto amplia para mantener el hilo de una investigacion compleja y ejecutar acciones mediante herramientas.
- Revision de configuraciones y politicas de infraestructura: el modelo puede comparar ficheros de configuracion extensos contra politicas de seguridad y senalar desviaciones.
- Generacion de informes tecnicos de seguridad: a partir de hallazgos y trazas, redactar resumenes estructurados con contexto suficiente para no perder detalles.
- Analisis de documentos tecnicos y normativa: procesar manuales, RFCs o marcos de cumplimiento de cientos de miles de tokens y responder preguntas con retrieval sobre el propio contexto.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Si reporta mediciones de capacidad y comportamiento en hardware CMP 170HX con AmpWeave, KV en Q8, MTP profundidad dos y cabeza/expertos draft en INT8:

| Variante | KV Q8 48 GiB / slots | KV Q8 64 GiB / slots | Estado |
|---|---:|---:|---|
| K6 (6,84 bpw efectivo) | 1.267.456 tokens / 2 | 2.559.488 tokens / 4 | recomendada |
| K7 (7,76 bpw efectivo) | 949.504 tokens / 2 | 2.313.216 tokens / 4 | referencia |
| K8 (8,68 bpw efectivo) | 700.672 tokens / 2 | 1.945.344 tokens / 3 | referencia |

En la suite agregada estandar, cada ejecucion valida completo 22 peticiones con cero fallos de peticion, senales de bucle de 8-gramas repetidos, respuestas vacias o solo de longitud en modo herramienta, fallos de forma de herramienta, fallos de retrieval, fallos de cache de prefijos ni fallos de concurrencia. Una prueba adicional de cuatro casos con contextos de 95K-120K tokens supero retrieval, codigo y decodificacion restringida para K6 y K8 (3 de 4); todas las variantes fallaron el mismo caso de aritmetica multi-salto deliberadamente dificil. La model card advierte que son mediciones locales acotadas y no una afirmacion de equivalencia general de calidad entre cuantizaciones.

## Requisitos de hardware

- VRAM estimada: el payload de pesos ocupa 73,55 GB; a ello hay que sumar la KV cache. Con KV en Q8, la variante K6 soporta 1.267.456 tokens de capacidad compartida con 2 slots en 48 GiB de KV, o 2.559.488 tokens con 4 slots en 64 GiB de KV.
- GPU recomendadas: las mediciones se realizaron en tarjetas CMP 170HX. Por volumen de pesos y KV cache, se requiere hardware de gama alta con 80 GB o mas por GPU, o configuraciones multi-GPU.
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB) por el tamano del payload.
- Opciones de despliegue: exclusivamente runtimes EXL3 compatibles con exllamav3, MoE condicional de Qwen4 y el layout de shards de expertos enrutados del paquete. No es compatible con Transformers, llama.cpp, Ollama, vLLM, TGI, AWQ ni GPTQ.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo reporta capacidad de contexto y slots simultaneos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Cyber-Frost-35B-EXL3-6.84bpw (K6) | ~36,8 B | 1.048.576 | EXL3 safetensors | Apache 2.0 | Variante recomendada, 6,84 bpw efectivo |
| Cyber-Frost-35B-EXL3 K7 | ~36,8 B | 1.048.576 | EXL3 safetensors | Apache 2.0 | 7,76 bpw efectivo, variante de referencia |
| Cyber-Frost-35B-EXL3 K8 | ~36,8 B | 1.048.576 | EXL3 safetensors | Apache 2.0 | 8,68 bpw efectivo, variante de referencia |
| Cyber-Frost-35B (base) | ~36,8 B | 1.048.576 | BF16 | Apache 2.0 | Checkpoint original, mayor huella de memoria |

No se dispone de datos de benchmarks que permitan comparar el rendimiento con modelos de otras familias; la comparativa se limita a las variantes del mismo modelo publicadas por el autor.

## Limitaciones y advertencias

- Es una cuantizacion: la model card no afirma equivalencia general de calidad con el checkpoint BF16 original; las mediciones son locales y acotadas.
- Dependencia estricta de runtime: solo funciona con runtimes EXL3 que soporten MoE condicional de Qwen4 y el layout de shards del paquete; K7 requiere ademas soporte de grouped-MoE.
- En la prueba de contextos largos (95K-120K tokens), todas las variantes fallaron un caso de aritmetica multi-salto, lo que sugiere debilidad en razonamiento aritmetico complejo sobre contextos muy extensos.
- No se ha publicado informacion sobre sesgos, idiomas soportados ni tasas de alucinacion.
- El modelo base esta orientado a ciberseguridad; su uso en produccion debe acompanarse de validacion y controles propios, ya que esta release no incluye ajuste de seguridad adicional.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la model card del repositorio original de Cyber-Frost para condiciones de atribucion y uso previsto.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de adopcion ni validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/SourceHat-Labs/Cyber-Frost-35B-EXL3-6.84bpw
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Revision fijada del modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B/tree/b29059d794f1d1f6f91ee501f881e16b54a4abd3
