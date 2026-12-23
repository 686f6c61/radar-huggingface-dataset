# shima-ai/Nanami-3B-v0.1.0-prealpha

## Resumen

Nanami-3B-v0.1.0-prealpha es un modelo de lenguaje de tipo transformer con bucles (*looped transformer*) y salida temprana (*early-exit*), desarrollado por shima-ai como una variante experimental de Nanbeige4.3-3B-Abliterated. La propuesta tecnica se apoya en *deep equilibrium* (DEQ) y compresion de KV-cache, con el objetivo de reducir el coste computacional y de memoria durante la inferencia sin renunciar a la profundidad efectiva del modelo.

El checkpoint se publica en fase pre-alpha, con pesos en safetensors y etiquetas que indican compatibilidad con GGUF. Los metadatos del Hub registran 4.169.800.704 parametros totales y un tamano de repositorio de 8,4 GB. El modelo esta orientado a generacion de texto conversacional y declara soporte para ingles y chino bajo licencia Apache 2.0.

Su relevancia actual es fundamentalmente de investigacion: explora arquitecturas recurrentes en profundidad y mecanismos de salida adaptativa en un modelo de escala 3B, un terreno donde la mayoria de alternativas abiertas siguen siendo transformers densos convencionales. Al tratarse de una version pre-alpha con cero descargas y cero likes en el momento de la consulta, debe considerarse un artefacto experimental y no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), salida temprana y deep equilibrium (DEQ) |
| Parametros totales | 4.169.800.704 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor etiqueta GGUF, sin detallar variantes) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,4 GB); etiqueta GGUF declarada |
| Modelo base | alfiwillianz/Nanbeige4.3-3B-Abliterated |
| Pipeline | text-generation |
| Codigo personalizado | Si (`custom_code` en los tags del Hub) |

## Arquitectura y entrenamiento

La arquitectura combina un transformer con pesos compartidos entre iteraciones (looped transformer) con un esquema de *deep equilibrium*, en el que la representacion se refina iterativamente hasta converger a un punto fijo en lugar de aplicar un numero fijo de capas. Sobre ese esquema se anade salida temprana (*early-exit*), de modo que las secuencias mas sencillas pueden abandonar el bucle antes de completar todas las iteraciones, y compresion de KV-cache para reducir la huella de memoria en contextos largos. El modelo parte de Nanbeige4.3-3B-Abliterated, un checkpoint de 3B con modificaciones de *abliteration* (eliminacion de direcciones de rechazo en los pesos).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO u otros metodos de alineamiento en el ajuste. Tampoco se detallan hiperparametros del bucle (numero maximo de iteraciones, criterio de convergencia de DEQ, factor de compresion de KV-cache) ni la receta de cuantizacion a GGUF. La model card dedica la mayor parte de su contenido a estilos CSS y no incluye detalles tecnicos de entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento iterativo en profundidad gracias al esquema de bucle con punto fijo, que permite refinar la representacion interna antes de emitir tokens.
- Salida temprana adaptativa: las peticiones sencillas pueden resolverse con menos iteraciones, reduciendo latencia.
- Compresion de KV-cache orientada a reducir el consumo de memoria en generacion autoregresiva.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el bucle interno podria favorecerlo, pero no hay evidencia publicada.
- Capacidades multilingues: limitadas a los idiomas declarados (en, zh).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en arquitecturas recurrentes en profundidad: el modelo sirve como banco de pruebas para medir convergencia de DEQ, estabilidad del bucle y ganancias reales frente a un transformer denso de tamano comparable.
- Experimentos de salida temprana: permite evaluar politicas de *early-exit* en tareas de distinta dificultad (clasificacion, QA corta, generacion larga) y cuantificar el ahorro de computo por token.
- Prototipado de asistentes conversacionales en ingles y chino: con 4,17B de parametros y pesos safetensors, puede desplegarse en una unica GPU para pruebas internas de dialogo multi-turno.
- Evaluacion de compresion de KV-cache: util para comparar curvas de perplejidad y calidad de generacion con distintos factores de compresion en contextos largos.
- Fine-tuning exploratorio sobre el checkpoint base: al heredar de Nanbeige4.3-3B-Abliterated y publicarse bajo Apache 2.0, permite ajustes especificos de dominio sin restricciones de licencia.
- Docencia y divulgacion tecnica: ejemplo practico de como implementar un transformer con bucles y salida temprana en un modelo de escala 3B, con codigo personalizado incluido en el repositorio.
- Generacion de texto en entornos con memoria limitada: la combinacion de KV-cache comprimido y salida temprana reduce el pico de VRAM frente a un transformer denso equivalente, aunque no hay cifras publicadas que lo confirmen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8,3 GB solo para pesos (4,17B parametros), mas overhead de KV-cache y activaciones; en la practica, entre 10 y 12 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4,5-5 GB de pesos, con pico total en torno a 6-7 GB.
- VRAM estimada en cuantizacion de 4 bits (si se generan variantes GGUF): aproximadamente 2,5-3 GB de pesos, con pico total en torno a 4 GB.
- GPU recomendadas para fp16: A100 40GB, H100, L40S o RTX 4090 (24 GB) para inferencia comoda; A10G o L4 para cuantizacion de 8 bits.
- GPU de consumo: cabe en RTX 4090, RTX 4080 y, con cuantizacion de 4 bits, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: al incluir `custom_code`, la carga requiere `trust_remote_code=True`; vLLM, TGI y llama.cpp dependen de que la arquitectura DEQ/bucle este soportada, lo cual no esta confirmado. La etiqueta GGUF sugiere compatibilidad con llama.cpp/Ollama, pero no se han publicado los ficheros.
- Latencia y throughput: no disponibles; el coste depende del numero de iteraciones del bucle y de la politica de salida temprana, que no se documentan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Estado |
|---|---|---|---|---|---|
| Nanami-3B-v0.1.0-prealpha | 4,17B | No disponible | Looped transformer + DEQ + early-exit | Apache 2.0 | Pre-alpha |
| Nanbeige4.3-3B-Abliterated (base) | ~3B | No disponible | Transformer denso | No disponible | Publicado |
| Qwen2.5-3B | 3,09B | 32.768 tokens | Transformer denso | Apache 2.0 | Estable |
| Llama 3.2 3B | 3,21B | 128.000 tokens | Transformer denso | Llama 3.2 Community License | Estable |

La comparativa con Qwen2.5-3B y Llama 3.2 3B es orientativa: ambos son transformers densos estables, con contexto documentado y benchmarks publicados, mientras que Nanami es un experimento pre-alpha sin datos de rendimiento ni de contexto. La ventaja potencial de Nanami es arquitectonica (profundidad efectiva variable y menor coste de KV-cache), no de calidad demostrada.

## Limitaciones y advertencias

- Estado pre-alpha: cero descargas y cero likes en el Hub en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.
- Ausencia total de benchmarks: no se puede afirmar que el modelo iguale o supere a su base Nanbeige4.3-3B-Abliterated en ninguna tarea.
- Riesgo de alucinacion: al derivar de un checkpoint con *abliteration*, es esperable una menor tendencia al rechazo, lo que puede aumentar la probabilidad de respuestas incorrectas presentadas con confianza.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano.
- Longitud de contexto no documentada, lo que impide planificar despliegues con ventanas largas.
- Requiere `trust_remote_code=True` por el codigo personalizado de la arquitectura DEQ, con el riesgo de seguridad que implica ejecutar codigo del autor.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la cadena de derivacion deberian verificarse antes de un despliegue en produccion.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- La model card incluye principalmente CSS y no documenta hiperparametros, receta de entrenamiento ni instrucciones de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shima-ai/Nanami-3B-v0.1.0-prealpha
- Modelo base (alfiwillianz/Nanbeige4.3-3B-Abliterated): https://huggingface.co/alfiwillianz/Nanbeige4.3-3B-Abliterated
- Repositorio de Nanbeige (referencia de la familia base): no disponible en la informacion proporcionada
- Paper o blog del autor sobre DEQ/looped transformer: no disponible en la informacion proporcionada
- Demo o Space asociado: no disponible en la informacion proporcionada
