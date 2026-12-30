# WToner/Hermit-1B

## Resumen

Hermit-1B es un modelo de lenguaje de 1.130 millones de parámetros desarrollado por WToner y entrenado desde cero (no es un fine-tune de un modelo preexistente) para una tarea concreta: traducir instrucciones en inglés a comandos de shell correctos y actuar como agente de terminal en bucle (ejecutar, leer la salida, continuar). Su arquitectura está optimizada para equipos portátiles: atención de ventana deslizante de 512 tokens en tres de cada cuatro capas y atención completa en cada cuarta capa, lo que reduce drásticamente el caché KV y el consumo de memoria.

Su principal diferenciación metodológica es que se preentrenó sobre trazas reales de ejecución generadas en sandboxes desechables con sistemas de ficheros sintéticos: millones de registros (estado del sistema de ficheros, comando, salida) que enseñan al modelo el efecto de los comandos, no solo su sintaxis. La evaluación también es verificada por ejecución en sandbox (stdout o estado final del sistema de ficheros), en lugar de coincidencia de cadenas.

Es relevante porque demuestra que un modelo pequeño entrenado con 100.000 millones de tokens puede superar en su nicho a modelos de hasta 8.000 millones de parámetros en benchmarks de ejecución de comandos de shell, con licencia Apache 2.0 y pesos en safetensors y GGUF para inferencia local offline.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención de ventana deslizante (ventana 512) en 3 de cada 4 capas y atención completa en la cuarta; d_model 2048, 24 capas, 16 cabezas de consulta y 4 cabezas KV (head dim 128), SwiGLU (hidden 5504) |
| Parámetros totales | 1.130.471.424 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens en preentrenamiento |
| Tipos de cuantización | GGUF disponible en el repositorio; no se detallan las variantes concretas |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de 24 capas con dimensión 2048, 16 cabezas de consulta, 4 cabezas KV (GQA con head dim 128) y FFN SwiGLU con dimensión oculta 5504. La elección de ventana deslizante de 512 en tres de cada cuatro capas se realizó mediante ablaciones en modelos de 50M a 350M parámetros, con el objetivo de mantener pequeño el caché KV y permitir inferencia en CPU de portátil.

El preentrenamiento consumió 100.000 millones de tokens en 8 GPU H100 durante aproximadamente 2,5 días, con horario WSD (lr 1,5e-3, warmup de 2000 pasos, decaimiento lineal en el último 20 %), lote de 1M de tokens y contexto de 2048. La mezcla de datos en fase estable fue: fineweb-edu 72 %, código/commits/issues 12 %, scripts de shell 6 %, ficheros de DevOps 3 %, preguntas y respuestas de shell en StackExchange 0,6 % y trazas de ejecución 6 %; en la fase de decaimiento se aumentó shell al 12 %, trazas al 10 % y se añadió un 10 % de tutoriales de shell sintéticos fundamentados. El SFT usó 93.000 ejemplos durante 3 épocas con lr 3e-5; los pesos publicados son la media uniforme de dos semillas. Se añadieron dos conjuntos on-policy para enseñar el bucle de agente: autocorrección (433 tareas con comando fallido y corregido verificado por ejecución) y parada tras éxito (4.565 tareas para evitar que el modelo ejecute un segundo comando innecesario). Una serie de 8 experimentos GRPO con el shell real como recompensa no produjo mejoras sostenidas en evaluación held-out, por lo que la versión publicada no incorpora RL.

## Capacidades

- Generación de comandos de shell (bash) a partir de instrucciones en lenguaje natural.
- Agente de terminal en bucle: ejecutar un comando, leer la salida real y decidir si continuar o detenerse.
- Autocorrección: interpreta errores reales de ejecución y propone una corrección.
- Detención autónoma tras éxito (comportamiento enseñado explícitamente en SFT).
- Generación de texto general en inglés (capacidad conversacional básica).
- Razonamiento limitado sobre estado de sistemas de ficheros sintéticos.
- No se documenta soporte de tool calling, ni capacidades de visión o audio, ni modo de razonamiento extendido.

## Casos de uso

- Asistente de línea de comandos local: traducir peticiones como "borra los logs de más de siete días en este directorio" a comandos bash verificables, ejecutando en la propia máquina sin conexión.
- Automatización de DevOps en CI/CD: generar secuencias de comandos para tareas repetitivas (gestión de ficheros, inspección de directorios, filtros con find o grep) con capacidad de leer el stdout y corregir ante error.
- Formación y soporte a usuarios de terminal: explicar y producir el comando equivalente a una descripción en inglés, aprovechando que el modelo ha visto trazas reales de ejecución.
- Agente empaquetado en herramientas de escritorio: al caber en CPU de portátil y en GGUF, puede integrarse como componente offline en scripts propios o terminales aumentadas.
- Generación de scripts de shell en pipelines de pruebas: el modelo puede proponer un comando, ejecutarlo en sandbox y comprobar estado de ficheros como criterio de corrección.
- Prototipado de agentes pequeños en entornos educativos o de investigación: modelo barato de entrenar (2,5 días en 8 H100) y de ejecutar para estudiar bucles de ejecución, autocorrección y recompensa basada en entorno.

## Benchmarks y rendimiento

InterCode-Bash (verificación por ejecución, 194 tareas; `valid_v2` = 160 tareas con referencia reproducible):

| Modelo | Parámetros | InterCode all | InterCode valid_v2 |
|---|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct | 1.5B | 0.273 | 0.200 |
| Qwen3-1.7B | 1.7B | 0.289 | 0.206 |
| Qwen3-8B | 8B | 0.351 | 0.306 |
| Hermit-1B (1 comando) | 1.1B | 0.381 | 0.338 |
| Hermit-1B (hasta 3, autocorrección) | 1.1B | 0.381 | 0.338 |

HermitBench v1 test (854 tareas held-out; all / state / stdout / tldr con herramientas held-out):

| Modelo | all | state | stdout | tldr |
|---|---|---|---|---|
| Qwen3-0.6B | 0.213 | 0.542 | 0.031 | 0.134 |
| SmolLM2-1.7B-Instruct | 0.331 | 0.580 | 0.184 | 0.329 |
| Qwen3-1.7B | 0.390 | 0.705 | 0.182 | 0.512 |
| Qwen2.5-Coder-1.5B-Instruct | 0.407 | 0.799 | 0.192 | 0.305 |
| Qwen3-8B | 0.596 | 0.899 | 0.395 | 0.720 |
| Hermit-1B (1 comando) | 0.961 | 0.993 | 0.969 | 0.805 |
| Hermit-1B (hasta 3, autocorrección) | 0.965 | 0.993 | 0.971 | 0.829 |

NL2Bash held-out testbed (606 tareas, juzgadas por ejecución):

| Modelo | all | state | stdout |
|---|---|---|---|
| Qwen3-0.6B | 0.102 | 0.206 | 0.060 |
| Qwen2.5-Coder-1.5B | 0.213 | 0.389 | 0.142 |
| Qwen3-1.7B | 0.215 | 0.286 | 0.186 |
| Qwen3-8B | 0.323 | 0.429 | 0.281 |
| Hermit-1B (1 comando) | 0.325 | 0.394 | 0.297 |
| Hermit-1B (hasta 3, autocorrección) | 0.360 | 0.411 | 0.339 |

Habilidad general (zero-shot, log-likelihood, acc_norm):

| Modelo | Tokens de entrenamiento | HellaSwag | ARC-e | ARC-c | PIQA |
|---|---|---|---|---|---|
| Qwen3-0.6B-Base | 36T | 0.537 | 0.593 | 0.385 | 0.699 |
| SmolLM2-360M | 4T | 0.564 | 0.694 | 0.383 | 0.719 |
| Qwen3-1.7B-Base | 36T | 0.665 | 0.695 | 0.450 | 0.757 |
| SmolLM2-1.7B | 11T | 0.714 | 0.747 | 0.477 | 0.779 |
| Hermit-1B base | 0.1T | 0.551 | 0.645 | 0.373 | 0.734 |
| Hermit-1B | 0.1T | 0.563 | 0.657 | 0.381 | 0.735 |

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16): en torno a 2,3 GB para los pesos, más el caché KV, reducido por la ventana deslizante de 512 en 3 de cada 4 capas.
- En cuantización GGUF de 4 bits cabe holgadamente en CPU y en cualquier GPU de consumo; el autor indica que es suficientemente pequeño para un portátil.
- GPU recomendadas: el modelo no las requiere; para lotes altos o entrenamiento fino se usaron 8 H100 en el preentrenamiento.
- Cabe en GPU de consumo (RTX 3060, RTX 4060, RTX 4090) y en Apple Silicon.
- Opciones de despliegue: transformers, text-generation-inference (compatible con endpoints), llama.cpp u Ollama a través del GGUF; no se confirma vLLM en la información disponible.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 4,5 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | InterCode-Bash all | NL2Bash all | Licencia | Formato |
|---|---|---|---|---|---|---|
| Hermit-1B | 1.1B | 2048 | 0.381 | 0.325 / 0.360 con autocorrección | Apache 2.0 | safetensors, GGUF |
| Qwen3-1.7B | 1.7B | no disponible | 0.289 | 0.215 | no disponible en la información | no disponible |
| Qwen2.5-Coder-1.5B-Instruct | 1.5B | no disponible | 0.273 | 0.213 | no disponible en la información | no disponible |
| Qwen3-8B | 8B | no disponible | 0.351 | 0.323 | no disponible en la información | no disponible |

Frente a modelos generalistas de 1,5B a 8B, Hermit-1B obtiene los mejores resultados en las tres evaluaciones de shell, mientras que en habilidad general en inglés (HellaSwag, ARC, PIQA) se sitúa en la banda de un modelo de 0,4-0,6B entrenado con entre 40 y 300 veces más tokens.

## Limitaciones y advertencias

- Modelo especialista: su inglés general es comparable al de un modelo de 0,4-0,6B; no debe usarse como asistente generalista ni para razonamiento complejo fuera del dominio shell.
- Solo inglés: no se documenta soporte de otros idiomas, incluido el castellano.
- Ventana de contexto de 2048 tokens en entrenamiento; las conversaciones o trazas largas pueden degradar el rendimiento.
- El resultado 0,961 en HermitBench es in-distribution (tareas generadas con el mismo tipo de sistemas de ficheros sintéticos que las trazas de preentrenamiento); debe leerse como cota optimista, y la porción más justa es `tldr` (0,805 frente a 0,720 de Qwen3-8B).
- InterCode-Bash se usó como conjunto de desarrollo para elegir la receta de SFT (sin tareas de InterCode en entrenamiento); HermitBench se ejecutó una única vez al final.
- La evaluación con gradación de stdout normaliza la ortografía de rutas (`D/x`, `./x` y `x` equivalentes) en HermitBench y NL2Bash, no en InterCode-Bash.
- Riesgo de alucinación en comandos no familiares; la verificación por ejecución en sandbox es imprescindible antes de ejecutar en producción.
- El bucle de agente autocorrectivo depende de que el entorno proporcione la salida real de los comandos; sin ese feedback, la calidad cae al resultado de un solo comando.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, aunque no se ofrecen garantías de idoneidad.
- Repositorio muy reciente (creado el 27-12-2026), con 3 descargas y 0 likes: ecosistema de usuario prácticamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WToner/Hermit-1B
- Tech report (REPORT.md): https://huggingface.co/WToner/Hermit-1B/blob/main/REPORT.md
- Perfil del autor: https://huggingface.co/WToner
- No se recogen en la información proporcionada otros papers, blogs, repositorios o demos.
