# roman220220/Dory2.0-4B-gptq-mlx-jang

## Resumen

Dory2.0-4B-gptq-mlx-jang es una cuantizacion en formato MLX del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, publicada por el usuario roman220220 (IPSupport LLC) el 23 de diciembre de 2026. Se trata de un modelo de generacion de texto de 4B parametros con una arquitectura poco habitual: un bloque compartido de 24 capas que se ejecuta entre una y cuatro veces por token (modelo "looped"), de modo que el mismo conjunto de pesos produce respuestas mas elaboradas segun el numero de iteraciones.

La relevancia de esta ficha radica en que reduce el tamano del repositorio a 4,1 GB frente a los 8,2 GB del BF16 original, manteniendo practicamente intacta la perplejidad (variaciones de entre 0,0 % y -0,2 % en wikitext-2 y codigo Python), lo que facilita su ejecucion en hardware Apple Silicon mediante la libreria MLX. El modelo base esta orientado a generacion de texto y conversacion en ingles, con soporte de razonamiento de cadena larga y llamadas a herramientas, y se distribuye bajo licencia OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloque compartido de 24 capas ejecutado en bucle (looped model), 1 a 4 iteraciones por token |
| Parametros totales | 4B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GPTQ mixto: 8 bits en atencion y capas delta, 6 bits en MLP, grupo de 64; embeddings y cabeza de salida a 8 bits con redondeo simple; conditioning del bucle, actualizacion de estado y compuertas de la regla delta en BF16 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors en formato MLX (repositorio de 4,1 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer "looped": dispone de un unico bloque compartido de 24 capas cuyos pesos se reutilizan entre una y cuatro veces por token. Mas iteraciones producen respuestas mejores y razonamientos mas breves usando exactamente los mismos pesos, lo que convierte el numero de bucles en un parametro de inferencia ajustable (por defecto 4; NVIDIA recomienda 2 como punto de partida y 4 para trabajo agentico). La cuantizacion se realizo con GPTQ, asignando 8 bits a las capas de atencion y delta y 6 bits al MLP, con tamano de grupo 64; las estadisticas GPTQ del bloque compartido agregan las entradas de todas las iteraciones, combinando ejecuciones de 2 y 4 bucles. Los escalados y sesgos se redondearon a BF16 antes de elegir los codigos, de forma que GPTQ compensa tambien ese redondeo. La calibracion empleo 128 secuencias de 512 tokens, mitad wikitext-2 de entrenamiento y mitad codigo Python.

No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La validacion del port a MLX frente a la rama de llama.cpp de NVIDIA sobre los pesos BF16 arrojo una divergencia KL de 0,00003 a 0,00005 en fp32 sobre los mismos tokens. Es obligatorio usar el fork de mlx-lm de IPSupport (rama main), ya que la version publicada de mlx-lm no puede cargar Dory 2.0.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento de cadena larga: el modelo razona extensamente antes de responder, a menudo entre 1000 y 3000 tokens incluso en preguntas simples.
- Razonamiento con profundidad ajustable mediante el numero de bucles (1 a 4) por token.
- Soporte de tool calling y function calling; la model card confirma que, cargado con 2 bucles, realizo una llamada a herramienta correcta en una prueba de humo.
- Razonamiento aritmetico basico (resolucion de un prompt aritmetico en la prueba de humo, sin datos de benchmark publicados).
- Capacidad para trabajo agentico cuando se configura con 4 bucles.
- Capacidad de cache de atencion unica entre bucles mediante la opcion `last_loop` (`--recurrent-kv-cache last_loop`), que comparte un solo cache de atencion para todas las iteraciones.

## Casos de uso

- Asistentes conversacionales en local para macOS: gracias al formato MLX y a sus 4,1 GB, el modelo puede servirse con `mlx_lm.server` ofreciendo una API compatible con OpenAI en equipos Apple Silicon sin GPU dedicada, manteniendo los datos en el dispositivo.
- Agentes de codigo que requieren tool calling: el modelo puede insertarse en un bucle de agente que invoque herramientas y encadene pasos multiples, utilizando 4 bucles para maximizar la calidad en tareas de varias decisiones consecutivas.
- Automatizacion de tareas aritmeticas y de calculo sencillo en pipelines offline: la prueba de humo confirma que resuelve prompts aritmeticos basicos, util como componente de validacion de flujos donde la privacidad impide enviar datos a APIs externas.
- Prototipado de investigación sobre modelos en bucle: permite estudiar el efecto del numero de iteraciones por token (1 a 4) en la profundidad del razonamiento sin cambiar de pesos, lo que resulta util para experimentos academicos sobre computacion adaptativa en inferencia.
- Servidores de desarrollo en local integrados con entornos de CI: al exponer una API compatible con OpenAI mediante mlx_lm.server, puede actuar como backend de pruebas en equipos de desarrollo sin coste de API ni dependencia de la nube.
- Analisis y generacion de codigo en entornos locales: el calibrado incluyo codigo Python y la evaluacion de perplejidad sobre la biblioteca estandar de Python muestra resultados practicamente identicos al BF16 (PPL 4,612 frente a 4,615), por lo que es adecuado para asistencia de codigo en local.

## Benchmarks y rendimiento

La model card publica comparativas de perplejidad (PPL) y divergencia KL contra el modelo BF16 original, medidas en el mismo codigo MLX sobre 20 secuencias de 512 tokens de wikitext-2 test y de la biblioteca estandar de Python:

| Bucles | Corpus | PPL BF16 | PPL esta build | Variacion | KL | Mismo token top |
|---|---|---|---|---|---|---|
| 4 | wikitext | 8,528 | 8,528 | 0,0 % | 0,0027 | 96,9 % |
| 4 | codigo | 4,615 | 4,612 | -0,1 % | 0,0028 | 98,1 % |
| 2 | wikitext | 8,818 | 8,817 | 0,0 % | 0,0028 | 96,8 % |
| 2 | codigo | 4,727 | 4,720 | -0,2 % | 0,0028 | 98,3 % |

El port a MLX se comparo frente a la rama de llama.cpp de NVIDIA sobre los pesos BF16, obteniendo una KL de 0,00003 a 0,00005 en fp32. La model card advierte expresamente que la prueba aritmetica y de tool calling realizada con 2 bucles es solo una prueba de humo y no un benchmark, y que las puntuaciones de NVIDIA corresponden al modelo BF16. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de velocidad en Mac en la informacion disponible.

## Requisitos de hardware

- Tamano de pesos: 4,1 GB en este build, frente a 8,2 GB del BF16 original; la variante small ocupa 3,4 GB con un coste de +0,6 a +1,1 % de perplejidad.
- Inferencia orientada a Apple Silicon con memoria unificada: el formato MLX solo se ejecuta en equipos con soporte de MLX (Macs con chip Apple). Como orientacion, 4,1 GB de pesos requieren al menos 8 GB de memoria unificada, aunque la model card no publica una estimacion oficial de VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada; para entornos con GPU NVIDIA existe la variante GGUF Dory2.0-4B-GGUF-jang-imatrix del mismo autor.
- Opciones de despliegue: mlx_lm.server del fork de IPSupport (`pip install "git+https://github.com/ipsupport-llc/mlx-lm.git@main"`), con opciones `--recurrent-loops` (1 a 4, por defecto 4) y `--recurrent-kv-cache last_loop`; LLMTray lo soportara con una actualizacion posterior de su runtime.
- Latencia y throughput: no medidos en Mac segun la model card.
- Nota de memoria: el cache de atencion puede compartirse entre bucles con `last_loop` para reducir el consumo frente a mantener uno por bucle.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / libreria | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Dory2.0-4B-gptq-mlx-jang | 4B | No disponible | MLX, 4,1 GB | PPL practicamente igual al BF16 (variacion 0,0 a -0,2 %) | OpenMDW 1.1 | Hugging Face, fork requerido de mlx-lm |
| Dory2.0-4B-gptq-mlx-jang-small | 4B | No disponible | MLX, 3,4 GB | +0,6 a +1,1 % de perplejidad frente al BF16 | OpenMDW 1.1 | Hugging Face |
| Dory2.0-4B-GGUF-jang-imatrix | 4B | No disponible | GGUF (llama.cpp) | No disponible | OpenMDW 1.1 | Hugging Face |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4B | No disponible | BF16, 8,2 GB | Referencia de perplejidad (8,528 wikitext, 4,615 codigo con 4 bucles) | OpenMDW 1.1 | Hugging Face |

No se dispone de datos en la informacion proporcionada sobre otros modelos de la misma categoria distintos de las variantes del propio Dory 2.0.

## Limitaciones y advertencias

- Idioma: segun la model card, el modelo solo soporta ingles; no hay datos de rendimiento en castellano.
- Razonamiento muy extenso: el modelo razona entre 1000 y 3000 tokens antes de responder incluso a preguntas simples, por lo que hay que reservar un limite de tokens amplio y fijar la temperatura en 1,0 (con top-p 0,95).
- Dependencia critica de software: la version publicada de mlx-lm no puede cargar Dory 2.0; es necesario el fork `ipsupport-llc/mlx-lm` en la rama main. LLMTray solo lo admitira tras una actualizacion de su runtime.
- Compatibilidad de hardware: al estar en formato MLX, no se ejecuta en GPU NVIDIA ni en Linux con CUDA; para esos entornos debe usarse la variante GGUF.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni benchmarks de alucinacion; el modelo razona a longitud sin un modo de pensamiento acotado verificado.
- Benchmarking insuficiente: la validacion publicada se limita a perplejidad, divergencia KL y una prueba de humo; no hay resultados de tareas de razonamiento, codigo o math ni mediciones de latencia.
- Restricciones de licencia: se distribuye bajo OpenMDW 1.1, la misma que el modelo base; el aviso legal del repositorio indica que la cuantizacion se ofrece "tal cual", sin garantia, y que el usuario es responsable de cumplir la licencia del modelo base. No se ofrecen garantias implicitas.
- Autor no oficial: la cuantizacion ha sido realizada por un tercero (roman220220 / IPSupport LLC), no por NVIDIA, que no respalda el build ni sus salidas.
- Sesgos: no se han documentado sesgos conocidos ni analisis de sesgo en la informacion proporcionada.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/roman220220/Dory2.0-4B-gptq-mlx-jang
- Modelo base NVIDIA (BF16): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Fork de mlx-lm requerido: https://github.com/ipsupport-llc/mlx-lm
- Variante small en MLX: https://huggingface.co/roman220220/Dory2.0-4B-gptq-mlx-jang-small
- Variante GGUF: https://huggingface.co/roman220220/Dory2.0-4B-GGUF-jang-imatrix
- LLMTray: https://www.ipsupport.us/llmtray/
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
- Licencia (OpenMDW 1.1): archivo LICENSE del repositorio
