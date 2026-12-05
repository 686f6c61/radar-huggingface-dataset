# thangalin/Qwen3.6-Grammar-Distill-GGUF

## Resumen

Qwen3.6 Grammar Distill es un modelo especializado en corrección gramatical del inglés, derivado de Qwen3.6-35B-A3B mediante poda de expertos y destilación. Lo publica el usuario thangalin en Hugging Face bajo licencia Apache 2.0. Su única tarea es recibir un pasaje de párrafos numerados y devolver exclusivamente un objeto JSON con los errores detectados: párrafo, frase exacta, motivo de una línea y corrección propuesta. No reescribe el texto original.

El modelo parte de una arquitectura MoE de Qwen3.6 con 40 capas y 256 expertos por capa. El autor elimina la mitad de los expertos (256 a 128) aplicando una puntuación de saliencia estilo REAP calibrada con tráfico de corrección gramatical, y después ajusta con LoRA sobre los hallazgos del propio Qwen3.6 en 15.000 pasajes públicos. El resultado son aproximadamente 18.540 millones de parámetros totales con unos 3.000 millones activos por token (8 de 128 expertos más un experto compartido).

Es relevante porque demuestra una vía práctica de especialización: convertir un modelo grande en un corrector rápido que funciona con un prompt de una línea, sin modo de razonamiento y con salida JSON fiable. Según el autor, procesa un capítulo de novela de 38.600 caracteres en 2 minutos y 58 segundos en una GPU de 8 GB, frente a los 17 minutos y 16 segundos del modelo base con su prompt largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen3.6-35B-A3B), 40 capas, 128 expertos por capa tras poda, mas experto compartido |
| Parametros totales | 18.543.997.568 (aprox. 19B) |
| Parametros activos | Aprox. 3B por token (8 de 128 expertos mas experto compartido) |
| Longitud de contexto | Entrenado con secuencias de hasta 1.408 tokens; pasajes de hasta 2.400 caracteres; servidor de ejemplo con `-c 16384` |
| Tipos de cuantizacion | Q4_K_M con importance matrix (imatrix); unico archivo publicado |
| Idiomas soportados | Ingles unicamente (etiquetas generadas con configuracion de ingles canadiense) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`qwen3.6-grammar-Q4_K_M.gguf`, 11,4 GB) |

## Arquitectura y entrenamiento

El modelo conserva la estructura MoE del base Qwen3.6-35B-A3B, pero se elimina la torre de visión y la cabeza MTP (multi-token prediction). La poda reduce los expertos de 256 a 128 por capa mediante una puntuación de saliencia estilo REAP calibrada específicamente con tráfico de corrección gramatical, de modo que los expertos que se conservan son los más relevantes para esa tarea. Tras la poda, el ajuste se realiza con LoRA sobre los hallazgos gramaticales generados por el propio Qwen3.6 en 15.000 pasajes públicos procedentes de los datasets martinsr/c4_200m, stas/openwebtext-10k y emozilla/pg19, además de otras fuentes de evaluación (GitHub Typo Corpus y ficción de PG-19 con errores plantados).

La destilación enseña al modelo a trabajar con un prompt de sistema de una línea y sin modo de pensamiento, lo que reduce drásticamente la longitud de la respuesta y, con ello, la latencia. La cuantización final es Q4_K_M con importance matrix. El autor indica que la mayor parte de la ganancia de velocidad proviene del prompt corto y de las respuestas breves, no de la poda en sí.

## Capacidades

- Detección de errores gramaticales en inglés con salida JSON estructurada: párrafo, texto exacto, motivo en una frase y corrección propuesta.
- Funcionamiento sin modo de razonamiento (thinking desactivado obligatoriamente mediante `enable_thinking: False`).
- Procesamiento por pasajes de hasta aproximadamente 2.400 caracteres, con párrafos etiquetados como `<p id="N">`.
- Respuesta fiable en formato JSON: 199 de 200 respuestas legibles en la evaluación del autor.
- No reescribe el texto: solo señala y sugiere correcciones puntuales.
- Acepta variantes ortográficas del inglés de la Commonwealth (colour, centre, travelled).
- Sin capacidades de visión, audio ni tool calling documentadas.
- Sin decodificación especulativa: la cabeza MTP fue eliminada, por lo que `draft-mtp` de llama.cpp no está disponible.

## Casos de uso

- Corrección automatizada en pipelines editoriales: integrado como servicio `llama-server`, el modelo procesa capítulos completos por pasajes y devuelve JSON que un script posterior puede convertir en comentarios o parches sugeridos sin reescribir el original.
- Revisión de documentación técnica en inglés: se envían párrafos numerados de manuales o README y se obtiene una lista de errores con corrección exacta, adecuada para flujos de revisión previos a publicación.
- Pre-commit hooks y CI para repositorios con prosa: un paso de integración continua puede pasar los ficheros Markdown o de documentación por el modelo y fallar el build si aparecen hallazgos de severidad alta.
- Herramientas de escritura asistida: un editor puede llamar al endpoint compatible con la API de OpenAI (`/v1/chat/completions`) para subrayar errores en tiempo real en pasajes de hasta 2.400 caracteres.
- Corrección de corpus y datasets: útil para limpiar texto inglés de fuentes web (C4, OpenWebText) antes de usarlo en entrenamiento, con la ventaja de que la salida JSON es directamente parseable.
- Despliegue en hardware modesto: con 11,4 GB en Q4_K_M funciona en una GPU de 12 GB o, con offload parcial a CPU, en tarjetas de 8 GB, lo que permite ofrecer corrección gramatical local sin depender de APIs externas.
- Evaluación de calidad lingüística en publicaciones: revisión de ficción y ensayo con detección de errores plantados del 88% en ficción de PG-19 con errores introducidos.

## Benchmarks y rendimiento

Evaluación del autor sobre 200 pasajes retenidos (40 de cada una de cinco fuentes, ninguno visto en entrenamiento). Un hallazgo se considera "capturado" si solapa con el del profesor (Qwen3.6 en bf16 con instrucciones completas) en el mismo párrafo.

| Metrica | Este modelo | Qwen3.6 Q4 en llama.cpp |
|---|---|---|
| Hallazgos del profesor capturados | 79% | 90% |
| Misma frase y misma corrección | 48% | 66% |
| Hallazgos extra (no del profesor) | 19% | 12% |
| Respuestas JSON legibles | 199 de 200 | 186 de 200 |

Captura por fuente:

| Fuente | Capturados |
|---|---|
| C4_200M | 75% |
| GitHub Typo Corpus | 81% |
| OpenWebText | 79% |
| Ficción PG-19 | 78% |
| Ficción PG-19 con errores plantados | 88% |

Rendimiento medido en NVIDIA T1000 de 8 GB y AMD Ryzen 5 7600 (6 hilos), capítulo de 38.600 caracteres en pasajes de hasta 2.400:

| Modelo | Tiempo |
|---|---|
| Qwen3.6-35B-A3B (UD-Q4_K_XL), prompt completo de aprox. 2.500 tokens | 17:16 |
| El mismo, con el prompt cacheado entre pasajes | aprox. 6:00 |
| Este modelo | 2:58 |

Throughput en esa tarjeta: aproximadamente 108 tokens/s de lectura y 30 tokens/s de escritura. Un pasaje de 2.300 caracteres tarda unos 9,5 segundos.

## Requisitos de hardware

- VRAM estimada: 11,4 GB para el archivo Q4_K_M completo; con offload parcial a CPU funciona en GPUs de 8 GB (como la NVIDIA T1000 usada en las pruebas).
- GPU recomendadas: cualquier GPU con 12 GB o más (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090, A100, H100) para mantener el modelo entero en VRAM y maximizar velocidad.
- Cabe en GPU de consumo: sí, en modelos de 12 GB o superiores; en 8 GB requiere offload a CPU y pierde velocidad.
- Opciones de despliegue: llama.cpp (`llama-server`) con `--jinja -c 16384 -fa on --reasoning-budget 0`; compatible con endpoints tipo OpenAI. No se documentan otras opciones como vLLM u Ollama.
- Latencia y throughput: unos 9,5 s por pasaje de 2.300 caracteres y 2:58 para un capítulo de 38.600 caracteres en la configuración de prueba; 108 tokens/s de lectura y 30 tokens/s de escritura en NVIDIA T1000.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6 Grammar Distill (este) | Aprox. 19B totales, 3B activos | Pasajes de hasta 2.400 caracteres | Corrección gramatical JSON, sin thinking | Apache 2.0 | GGUF Q4_K_M, 11,4 GB |
| Qwen3.6-35B-A3B (base) | 35B totales, 3B activos | Mayor, con prompt largo de instrucciones | Corrección general con razonamiento | Apache 2.0 | Múltiples cuantizaciones |
| KeenLore Grammar 4 | No disponible | No disponible | Adaptador sucesor para Qwen4-35B-A3B | No disponible | GGUF |

No se dispone de datos de benchmarks de modelos de corrección gramatical comparables en la información proporcionada.

## Limitaciones y advertencias

- Es más débil en ficción contemporánea que en el texto con el que se entrenó: en un capítulo de novela moderna inédita capturó el 55% de los problemas que encontró el modelo base con instrucciones completas.
- Pierde errores que dependen del contexto entre frases: cambios de tiempo verbal, pronombres incorrectos para un personaje o negaciones omitidas.
- El motivo del hallazgo debe tomarse como pista, no como regla precisa; la sugerencia es la corrección real.
- A veces marca como error texto aceptable, especialmente en prosa literaria.
- Solo procesa un pasaje a la vez: no conoce capítulos anteriores, nombres de personajes ni palabras inventadas.
- Solo inglés, con etiquetas generadas bajo configuración de inglés canadiense; acepta ortografía de la Commonwealth.
- Sin decodificación especulativa al haberse eliminado la cabeza MTP.
- Riesgo de alucinación en las correcciones sugeridas: conviene validar la salida JSON antes de aplicarla automáticamente en producción.
- Licencia Apache 2.0, igual que el modelo base, permite uso comercial; aun así, el autor advierte que si se necesita la exhaustividad del modelo base, debe usarse el base.

## Enlaces

- Hugging Face: https://huggingface.co/thangalin/Qwen3.6-Grammar-Distill-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Adaptador sucesor KeenLore Grammar 4: https://huggingface.co/thangalin/KeenLore-Grammar-4-GGUF
- Dataset martinsr/c4_200m: https://huggingface.co/datasets/martinsr/c4_200m
- Dataset stas/openwebtext-10k: https://huggingface.co/datasets/stas/openwebtext-10k
- Dataset emozilla/pg19: https://huggingface.co/datasets/emozilla/pg19
