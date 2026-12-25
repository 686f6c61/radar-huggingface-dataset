# shafire/Quantumfied-Qwen-0.5B-GGUF

## Resumen

Quantumfied-Qwen-0.5B-GGUF es una publicacion experimental de investigacion de shafire (ResearchForumOnline), consistente en un fine-tune de LoRA de rango 8 sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, orientado a conversacion sobre computacion cuantica y, muy concretamente, sobre el ecosistema "Quantumfied" y su lenguaje ZMath. El modelo se distribuye en formato GGUF cuantizado a Q4_K_M para ejecucion en CPU con llama.cpp, sin runner personalizado ni privilegios de hardware cuantico.

El interes no reside en una mejora de capacidades generales, sino en su caracter de estudio de caso: el autor documenta explicitamente que el ajuste se realizo con 360 pasos de AdamW sobre 821 ejemplos en una RUN de Kaggle con GPU T4, y publica los fallos observados (citas erroneas, respuesta inventada a preguntas de temperatura cita o agenda, fallos en CHSH y recuento de hardware). Es, por tanto, un preview de investigacion con solapamiento entre entrenamiento y evaluacion, no un modelo listo para produccion.

Su relevancia es metodologica: muestra el ciclo completo de adaptacion de un modelo pequeno de 0,5B con LoRA, fusion de adaptadores y cuantizacion GGUF para despliegue en CPU, junto con una evaluacion honesta de los limites de la memoria parametrica en un modelo tan pequeno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), adaptado con LoRA de rango 8 en proyecciones query y value de las ultimas 16 capas |
| Parametros totales | No disponible en la informacion proporcionada; modelo base Qwen2.5-0.5B-Instruct (recuento exacto de parametros sin verificar en la ficha fuente) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de ejecucion usa `-c 2048` como configuracion de llama.cpp. El modelo base Qwen2.5-0.5B-Instruct soporta un contexto declarado por su autor no especificado en esta ficha |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado); cuantizador llama.cpp con tipos fallback en 144 de 290 tensores por restricciones de dimension |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (derivado de FP16 tras fusionar 32 actualizaciones de proyeccion en Qwen) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct, un transformer causal denso, y anade un adaptador LoRA de rango 8 aplicado a las proyecciones query y value de las ultimas 16 capas. El entrenamiento se ejecuto en una instancia privada de Kaggle con una GPU T4, con lotes de tamano 4, optimizador AdamW y 360 pasos sobre un conjunto de 821 ejemplos que incluyen lecciones del proyecto, prompts sinteticos, ejemplos de abstencion, referencias y copia de extractos de 25 paginas de tres papers del proyecto.

Un elemento tecnico peculiar es el uso del ejecutable ZMath, que proceso un programa de vocabulario ZMB compilado: 31 codigos V14 con signo almacenaban pesos de adaptador escalados por fila. Tras decodificarlos, las 32 actualizaciones de proyeccion se fusionaron en Qwen, se convirtio a GGUF en FP16 y se cuantizo a Q4_K_M. No hay decodificacion especulativa ni atencion lineal; la inferencia es convencional en CPU con llama.cpp. El SHA-256 del archivo GGUF publicado es `e7ff5c3d9d5e5aeb7bc825e9ec6dab86ff93e1a5f19a8f91ec8760bdcbb77512`.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat embebida.
- Recuerdo de contenidos del proyecto Quantumfied: distingue geometria sintetica de datos de planta en el estudio de West Burton, identifica el lenguaje ZMath y el formato ZMB, y recuerda un pulso raised cosine simulado de 12 ns con la necesidad de verificacion en hardware.
- Ejemplos de abstencion incluidos en el entrenamiento (aunque, segun el autor, fallan en algunos prompts largos).
- Copia de extractos de papers cuando se le proporcionan en el prompt (no equivale a recuperacion fiable).
- No dispone de lectura de PDF, acceso a datos en vivo ni conexion a hardware cuantico.
- No se documenta soporte de tool calling ni function calling, ni modo de razonamiento extendido, ni capacidades de vision o audio.

## Casos de uso

- Demostracion educativa de fine-tuning con LoRA y conversion a GGUF: sirve como plantilla reproducible del flujo adaptador, fusion, FP16 GGUF y cuantizacion Q4_K_M en una GPU T4 de Kaggle.
- Prototipado de asistentes de dominio muy acotado sobre CPU: el archivo Q4_K_M se ejecuta con llama-cli en modo conversacion (`-cnv --temp 0 -c 2048`), util para validar la viabilidad de un chatbot especializado sin GPU.
- Evaluacion comparativa base frente a fine-tune: el autor publica `tuned.json`, `control.json` y `recall.json` con la misma cuantizacion y sistema por defecto, lo que permite reproducir la comparacion y detectar sobreajuste.
- Investigacion sobre memorizacion y alucinacion en modelos de 0,5B: los fallos documentados (cita erronea al paper de terminal frame, respuestas inventadas a preguntas de temperatura y agenda, errores en CHSH y normalizacion) son material util para estudiar como un modelo pequeno confunde memoria de entrenamiento con conocimiento verificado.
- Base para experimentos de fusion de adaptadores: los 31 codigos V14 con signo y las 32 actualizaciones de proyeccion fusionadas documentan un metodo alternativo de serializacion de pesos que puede replicarse con otros adaptadores.
- Banco de pruebas de cuantizacion: el uso de tipos fallback en 144 de 290 tensores por dimensiones ofrece un caso concreto para analizar el impacto de la cuantizacion Q4_K_M en modelos de menos de 1B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor aporta unicamente comprobaciones de desarrollo con solapamiento de entrenamiento y 12 preguntas dirigidas; no constituyen una medida de precision general ni de superioridad frente al modelo base.

| Prompt | Resultado observado por el autor |
|---|---|
| What was the West Burton study about? | Distinguio correctamente geometria sintetica de datos de planta |
| What is ZMath Code? | Identifico el lenguaje y el formato ZMB |
| best pulse | Recordo un raised cosine simulado de 12 ns y la necesidad de comprobacion en hardware |
| Which pulse passed in the Quantumfied simulation? | No acerto el resultado |
| Which paper covers terminal frame? | Cita erronea; la referencia correcta es Quantumfied-QF1, pagina 9 |
| Preguntas de temperatura y agenda | Invento respuestas en ambos prompts largos; el modelo base se nego a responder |

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El autor ejecuto el archivo Q4_K_M en CPU con llama.cpp server, decodificacion greedy y 82 tokens nuevos por respuesta; el tamano del repositorio es de 0,4 GB, lo que acota el orden de magnitud del archivo.
- GPU recomendadas: el modelo esta pensado para CPU; no se recomienda una GPU concreta. Cualquier GPU consumer (RTX 4090, etc.) puede alojarlo con holgura por su tamano, aunque no hay datos de latencia disponibles.
- Cabe en GPU consumer: si, por tamano, segun el modelo base de 0,5B y la cuantizacion Q4_K_M; el autor no publica cifras de VRAM ni de rendimiento en GPU.
- Opciones de despliegue: llama.cpp (llama-cli con plantilla de chat embebida; llama.cpp server), ecosistema GGUF compatible. No se menciona soporte verificado en vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. El unico dato es la ejecucion en CPU a 82 tokens nuevos por respuesta con decodificacion greedy; no se indica tiempo por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quantumfied-Qwen-0.5B-GGUF | No disponible en la ficha; base Qwen2.5-0.5B | No disponible (ejemplo con `-c 2048`) | Comprobaciones cualitativas de desarrollo, sin benchmarks generales | Apache-2.0 | Hugging Face, GGUF Q4_K_M |
| Qwen/Qwen2.5-0.5B-Instruct | Recuento exacto no disponible en esta ficha | No disponible en esta ficha | Benchmarks oficiales publicados por Qwen en su model card | Apache-2.0 | Hugging Face, safetensors |
| Quantumfied-Chat-v2-GGUF | No disponible | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Es un preview experimental de investigacion: el autor advierte de que inventa numeros, referencias de papers y explicaciones con frecuencia.
- Riesgo alto de alucinacion: errores confirmados en citas bibliograficas (paper de terminal frame), CHSH, normalizacion, recuento de hardware y respuestas inventadas a preguntas de temperatura y agenda.
- Las comprobaciones publicadas tienen solapamiento con el entrenamiento; no establecen precision general ni superioridad frente al modelo base.
- Solo soporta ingles.
- No lee PDF, no accede a datos en vivo ni a hardware cuantico; los extractos de papers aportados en el prompt no ensenan recuperacion fiable.
- La reformulacion de una pregunta puede cambiar por completo la respuesta; el autor recomienda prompts cortos y temperatura 0.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la naturaleza experimental y el riesgo de invencion desaconsejan cualquier uso en produccion o en decisiones de ingenieria.
- No usar para decisiones de ingenieria ni para citar contenidos sin verificar las fuentes originales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shafire/Quantumfied-Qwen-0.5B-GGUF
- Software Quantumfied: https://github.com/ResearchForumOnline/Quantumfied
- Tiny Chat v2: https://huggingface.co/shafire/Quantumfied-Chat-v2-GGUF
- Preprints fuente (DOI): https://doi.org/10.5281/zenodo.25619128
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
