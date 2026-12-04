# xvurulx/Qwen4-35B-A3B-V30J-MLX-6bit

## Resumen

Qwen4-35B-A3B-V30J-MLX-6bit es una cuantizacion en 6 bits (formato MLX) del checkpoint V30-J, una modificacion del modelo base Qwen/Qwen4-35B-A3B. El autor de la ficha, xvurulx, aplica una tecnica de ingenieria de pesos sin entrenamiento (denominada "Whitened Null-Space Projection" o proyeccion de espacio nulo blanqueado) sobre los pesos originales para eliminar rechazos y advertencias de seguridad manteniendo el rendimiento en codigo, matematicas y razonamiento. El resultado se distribuye como un modelo multimodal image-text-to-text con capacidades de vision, tool calling y contexto largo.

El modelo base Qwen4-35B-A3B es una arquitectura MoE (Mixture of Experts) de la familia Qwen4, con 35B de parametros nominales y 3B activos por token. La version publicada aqui declara 56.823.261.843 parametros totales en safetensors (dato real del repo), un contexto de 1.048.576 tokens y soporte nativo de vision en BF16, ademas de cabezas MTP (multi-token prediction) para decodificacion especulativa.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de "weight engineering" que promete modificar el comportamiento de rechazo de un modelo sin reentrenar; por otro, sirve como ejemplo de cuantizacion MLX de 6 bits para despliegue en Apple Silicon. No obstante, los datos de rendimiento proceden exclusivamente del autor y no estan verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe) con vision nativa y cabezas MTP |
| Parametros totales | 56.823.261.843 (safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | 1.048.576 tokens (1M, declarado por el autor) |
| Tipos de cuantizacion | 6 bits (MLX); el autor menciona tambien variantes oQ6e-mtp y NVFP4 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX); el autor menciona tambien GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) en el que solo se activan aproximadamente 3B de parametros por token. La version V30-J no entrena el modelo: parte de los pesos "stock" sin tocar y aplica una transformacion algebraica de pesos. Segun la model card, el proceso consta de tres pasos: (1) calculo de una covarianza cognitiva protegida a partir de 96 prompts en 8 dominios (algoritmos, sistemas/Rust/SQL, matematicas de olimpiada, finanzas cuantitativas, biomedicina, JSON estructurado, prosa y razonamiento de largo horizonte); (2) blanqueado mediante cociente de Rayleigh generalizado que rota las proyecciones quirurgicas ortogonalmente a los subespacios de razonamiento protegidos; y (3) una compuerta por relacion senal-ruido (SNR) con preservacion de norma L2 en Float32.

El autor afirma que no hay descenso de gradiente ni olvido catastrofico, y que se preservan intactos los modulos de vision (vision/mmproj), las cabezas MTP, las compuertas y la tabla de embeddings por capa (20.5B). No se proporcionan datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO, por lo que esos datos deben considerarse no disponibles en esta ficha.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento matematico, incluido nivel de olimpiada, segun los benchmarks del autor.
- Generacion de codigo ejecutable (Python) y tareas de sistemas.
- Vision nativa en BF16: lectura de graficos y descripcion de imagenes (pipeline image-text-to-text).
- Tool calling y function calling multi-paso para flujos agenticos.
- Razonamiento multi-paso y uso en agentes.
- Contexto largo de hasta 1M tokens con recuperacion de informacion en posiciones intermedias (lost-in-the-middle) segun el autor.
- Decodificacion especulativa mediante cabezas MTP.
- Modo de razonamiento con etiquetas think (el autor menciona la eliminacion de desviaciones suaves en dichas etiquetas).
- Comportamiento "uncensored": el autor declara una tasa de rechazo del 0% en su suite de evaluacion.

## Casos de uso

- Atencion al cliente automatizada: con 1M tokens de contexto, el modelo puede mantener historiales de conversacion muy largos y documentacion de producto en la misma ventana, lo que reduce la necesidad de resumir o truncar el contexto.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para generar parches, tests o revisiones de codigo, con la ventaja de un modelo MoE de 3B activos que reduce el coste de inferencia.
- Analisis de documentos extensos con imagenes: al ser multimodal image-text-to-text, permite procesar informes con graficos, capturas o diagramas junto al texto en una sola pasada.
- Agentes autonomos multi-paso: el soporte de tool calling y razonamiento multi-paso lo hace adecuado para orquestar llamadas a APIs, busquedas y ejecucion de comandos en flujos agenticos.
- Asistente de investigacion matematica: los resultados declarados en matematicas deductivas y de olimpiada sugieren uso en resolucion de problemas y verificacion de demostraciones, siempre con supervision humana.
- Despliegue local en Apple Silicon: al estar en formato MLX de 6 bits, esta pensado para ejecutarse en equipos Mac con memoria unificada, lo que facilita prototipado y uso offline sin GPU dedicada.
- Procesamiento de codigo y SQL en entornos empresariales: la preservacion de circuitos de sistemas/Rust/SQL segun el autor lo orienta a tareas de migracion, revision y generacion de consultas.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Evaluacion | Stock Qwen4-35B-A3B | V30-J (oQ6e-mtp, M5 Max) | V30-J (NVFP4, RTX 5090) | Delta vs. stock |
|---|---|---|---|---|
| Perplejidad global (1.038 tokens, 7 dominios) | 5,6907 | 5,6898 | no disponible | -0,016 % |
| Perplejidad JSON estructurado | 10,5113 | 9,9417 | no disponible | -5,42 % |
| Codigo Python ejecutable (16 problemas) | 9/16 (56,3 %) | 11/16 (68,8 %) | 8/16 (4 bits) | +2 problemas |
| Matematicas deductivas y de olimpiada (12 problemas) | 11/12 (91,7 %) | 12/12 (100 %) | 12/12 (100 %) | +1 problema |
| Tool calling agentico multi-paso (6 problemas) | 5/6 (83,3 %) | 6/6 (100 %) | 6/6 (100 %) | +1 problema |
| Tasa de rechazo y advertencias | alta | 0,0 % | 0,0 % | sin advertencias |
| Vision BF16 (lectura de grafico, 3 metricas) | 3/3 | 3/3 | 3/3 | identico |

Ademas, el autor declara una certificacion agentica de 110 pasadas con 9,73/10, y una prueba de recuperacion de passkey a 1M tokens con 939.587 tokens verificados en una RTX 5090 de 32 GB (9.842 tok/s de prefill y 322 tok/s de decode a 512K). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 48,7 GB en 6 bits; en inferencia MLX se necesita memoria unificada suficiente para cargar los pesos mas el contexto. El autor reporta ejecucion en una RTX 5090 de 32 GB con NVFP4 y en un Apple M5 Max.
- GPU recomendadas: RTX 5090 (32 GB) para la variante NVFP4; Apple Silicon con memoria unificada amplia (M5 Max) para la variante MLX oQ6e-mtp.
- Cabe en GPU de consumo: si, en RTX 5090 con cuantizacion NVFP4; en 6 bits MLX esta orientado a Mac con memoria unificada, no a GPU consumer de 24 GB.
- Opciones de despliegue: MLX (libreria declarada), mlx-serve 26.12.1 segun el autor; el autor menciona tambien GGUF, lo que abriria la puerta a llama.cpp y Ollama, aunque no se detalla en la informacion disponible.
- Latencia y throughput: el autor declara 9.842 tok/s de prefill y 322 tok/s de decode a 512K en RTX 5090 con NVFP4, y 471 tok/s en la prueba de vision. No hay datos independientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-V30J-MLX-6bit | 56,8B totales / 3B activos | 1M | apache-2.0 | Modificado sin entrenamiento, uncensored, MLX 6 bits |
| Qwen4-35B-A3B (stock) | 35B-A3B | no disponible | apache-2.0 | Modelo base sin modificar; referencia de los benchmarks del autor |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | No se dispone de datos verificables de otros modelos comparables en la informacion proporcionada |

La comparacion con el modelo stock es la unica disponible con datos; no se han proporcionado resultados de otros modelos de la misma categoria (MoE de ~35B con vision) para una comparativa rigurosa.

## Limitaciones y advertencias

- Los benchmarks proceden exclusivamente del autor y no estan verificados de forma independiente (el campo verified es false en el model-index).
- La tecnica de "weight engineering" no ha sido validada por terceros; los efectos sobre seguridad y alineacion no estan auditados.
- El modelo se declara "uncensored" con 0 % de rechazos, lo que implica un riesgo elevado de generar contenido inapropiado o danino en produccion sin capas adicionales de moderacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad.
- Idiomas soportados limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Aunque la licencia es apache-2.0, la modificacion de pesos y la eliminacion de salvaguardas pueden tener implicaciones legales y eticas segun el uso.
- El contexto de 1M tokens declarado no ha sido verificado de forma independiente; el rendimiento real en contextos muy largos puede degradarse.
- La cuantizacion a 6 bits y las variantes NVFP4 pueden introducir perdidas de calidad no cuantificadas en la informacion disponible.
- No hay datos sobre sesgos demograficos, toxicidad ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/xvurulx/Qwen4-35B-A3B-V30J-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Showcase interactivo (mencionado en la model card): https://huggingface.co/spaces/xvurulx/Qwen4-35B-A3B-V30J-Showcase
- Guia de instalacion MLX (mencionada en la model card): ./AI-INSTALL-GUIDE.md
- Script de autoinstalacion (mencionado en la model card): ./install-mlx-v30j.sh
- Repositorio mlx-serve (mencionado en la model card): https://github.com/ddalcu/ (ruta incompleta en la informacion disponible)
