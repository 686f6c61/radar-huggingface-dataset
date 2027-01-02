# szmanz/surjo

## Resumen

Surjo (সূর্য) es un ajuste fino mediante LoRA del modelo `google/gemma-4-E4B-it-qat-q4_0-unquantized` de Google, publicado por el usuario szmanz en Hugging Face. Su propósito es concreto: actuar como asistente de estudio para los libros de texto de los cursos 9 y 10 del currículo NCTB de Bangladés, respondiendo en bengalí o en inglés según el idioma de la pregunta y citando los pasajes del libro que sustentan cada respuesta.

El modelo está diseñado para ejecutarse offline en teléfonos Android con 8 GB de RAM o más, en un flujo de generación aumentada por recuperación (RAG): la aplicación busca hasta cuatro pasajes numerados `[1]` a `[4]` y el modelo responde únicamente a partir de ellos. Se distribuye como un único archivo GGUF de aproximadamente 5,05 GB con una cuantización híbrida personalizada (Q5_K_M con la tabla de embeddings por capa en Q4_K).

Es relevante porque demuestra un caso de ajuste fino de bajo coste (LoRA de rango 16 sobre 14.236 preguntas) orientado a un dominio educativo y a un despliegue en dispositivo móvil, con métricas de comportamiento publicadas y verificables frente al modelo base. Los pesos completos declarados en los metadatos del Hub ascienden a 7.463.013.674 parámetros, con un repositorio de 10,1 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer, basada en Gemma 4 E4B (el autor no detalla variantes internas de atención); no disponible el detalle arquitectónico completo |
| Parámetros totales | 7.463.013.674 (metadatos del Hub) |
| Parámetros activos | No disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de despliegue usa `-c 8192` en llama-server |
| Tipos de cuantización | GGUF: un único archivo con 309 tensores en Q5_K, 34 en Q6_K, 1 en Q4_K (tabla de embeddings por capa) y 322 en F32 |
| Idiomas soportados | Bengalí (bn) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`previews/run-a/surjo-run-a-step1780-Q5_K_M-ple-q4_k.gguf`, 5.052.398.496 bytes) |

## Arquitectura y entrenamiento

El modelo parte de la variante de instrucciones de Gemma 4 E4B entrenada con cuantización con conciencia de cuantización (QAT) para Q4_0. Sobre esa base se aplicó un LoRA de rango 16 con tasa de aprendizaje 2e-4, iterando sobre 14.236 preguntas en lotes de 8, de modo que cada pregunta aparece una sola vez en una de sus dos formulaciones. El entrenamiento cubrió un total de 1.780 pasos y la pérdida de validación descendió de 1,409 antes del ajuste a 0,481 en el paso 1.780, su mínimo, con comprobaciones cada 100 pasos. La pérdida de entrenamiento en ese punto fue similar, lo que, según el autor, indica que no se memorizaron las respuestas de entrenamiento.

Los datos de entrenamiento se generaron a partir del texto OCR de los libros de texto de NCTB de los cursos 9 y 10, en sus ediciones en bengalí e inglés: un modelo local Gemma 4 31B redactó los pares pregunta-respuesta y una pasada de evaluación filtró los que estaban fundamentados en los pasajes. El conjunto incluye respuestas con citas obligatorias a los pasajes, rechazos en una frase fija cuando los pasajes no contienen la respuesta, peticiones sobre las ilustraciones del libro y conversaciones de dos turnos. Los capítulos se dividieron en conjuntos de entrenamiento, validación y prueba, de modo que ningún capítulo de prueba aparece en entrenamiento. El adaptador se fusionó en float32, se convirtió a GGUF f32 y después se cuantizó con llama.cpp b13435.

## Capacidades

- Generación de texto conversacional en bengalí e inglés, respondiendo en el idioma de la pregunta.
- Respuesta fundamentada en contexto: trabaja sobre hasta cuatro pasajes numerados `[1]` a `[4]` que recibe en el turno de usuario.
- Citado explícito de los pasajes utilizados, con referencia numérica a los mismos.
- Rechazo controlado: cuando los pasajes no contienen la respuesta, emite una frase fija de rechazo en lugar de improvisar.
- Peticiones relacionadas con las imágenes del libro de texto (el autor indica que se entrenaron respuestas de este tipo).
- Conversaciones de dos turnos.
- No se documentan soporte de tool calling, función calling, razonamiento multi-paso ni modo de razonamiento extendido.
- No se documentan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Aplicación de estudio offline en Android: el modelo se ejecuta en teléfonos con 8 GB de RAM e infraestructura de búsqueda local; la aplicación recupera pasajes del libro y el modelo responde citándolos, sin conexión a red.
- Resolución de dudas por capítulo en bengalí: el estudiante pregunta en bengalí y el modelo responde en bengalí a partir de los pasajes de su libro de texto NCTB, manteniendo la nomenclatura del currículo.
- Consultas en inglés sobre libros en inglés: los datos de entrenamiento incluyen las ediciones en inglés de los mismos libros, por lo que sirve para estudiantes que cursan la versión inglesa.
- Corrección automática de respuestas abiertas: el formato de respuesta breve (50 tokens de media) y con cita permite evaluar la respuesta contra el pasaje citado.
- Sistemas RAG educativos con presupuesto de memoria reducido: el archivo GGUF de 5,05 GB ocupa menos que un Q4_K_M estándar manteniendo el 93,5% de coincidencia de token siguiente con el modelo fusionado en BF16.
- Aplicaciones de ayuda para secciones no textuales: el modelo fue entrenado para pedir las ilustraciones del libro cuando la respuesta depende de una figura.
- Generación controlada en producción: la métrica de parada limpia alcanza el 100% en la prueba de comportamiento publicada, lo que reduce la necesidad de heurísticas de corte en el cliente.

## Benchmarks y rendimiento

El autor publica dos tablas propias.

En la comparación de cuantizaciones frente a una copia BF16 del modelo fusionado, sobre 12 ventanas de 1.024 tokens de pasajes de prueba, se mide la coincidencia del token más probable y la divergencia KL media:

| Build | Tamaño | Mismo top token | Deriva (KL medio) |
|---|---|---|---|
| Q8_0 | 8.027.790.240 bytes | 98,5% | 0,001 |
| Q6_K | 6.227.143.584 bytes | 95,0% | 0,015 |
| Q5_K_M | 5.779.061.664 bytes | 93,4% | 0,023 |
| Q5_K_M con tabla por capa en Q4_K (este archivo) | 5.052.398.496 bytes | 93,5% | 0,022 |
| Q4_K_M | 5.357.337.504 bytes | 85,9% | 0,127 |
| Q4_0 | 5.210.004.384 bytes | 84,5% | 0,172 |

En la evaluación a ciegas con 88 preguntas de capítulos de prueba, cada una con los cuatro pasajes recuperados por la búsqueda de la aplicación (en 79 de ellas el pasaje con la respuesta estaba entre los cuatro), cuatro evaluadores automáticos puntuaron 2 por respuesta correcta y completa, 1 por parcial y 0 por incorrecta o ausente:

| Modelo | Puntuación | Correctas | Incorrectas | Respuestas con afirmación falsa | Respuestas que se prolongan | Longitud media |
|---|---|---|---|---|---|---|
| Gemma 4 E4B QAT Q4_0 (base), semilla 3407 | 89% | 73 | 5 | 5 | 2 | 75 tokens |
| Gemma 4 E4B QAT Q4_0 (base), semilla 1 | 89% | 73 | 5 | 4 | 1 | 70 tokens |
| Surjo, este archivo, semilla 3407 | 88% | 74 | 7 | 8 | 0 | 50 tokens |
| Surjo, este archivo, semilla 1 | 85% | 69 | 7 | 6 | 0 | 50 tokens |

En la comprobación de comportamiento sobre 320 registros de capítulos de prueba, con la configuración de muestreo indicada (temperatura 0,4, top-k 64, top-p 0,95, penalización de repetición 1,05 sobre los últimos 128 tokens, máximo 400 tokens nuevos) y media de dos semillas:

| Comprobación | Objetivo | Gemma 4 E4B QAT Q4_0 | Surjo, este archivo |
|---|---|---|---|
| Parada limpia | al menos 98% | 97,7% | 100% |
| Cita un pasaje | al menos 90% | 93,3% | 100% |
| La cita apunta a un pasaje mostrado | al menos 98% | 98,4% | 100% |
| Responde en el idioma de la pregunta | no disponible | no disponible | no disponible (dato truncado en la model card) |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 5,05 GB de pesos del archivo GGUF más la caché KV; el autor recomienda 8 GB de RAM en teléfono.
- Almacenamiento libre recomendado: 12 GB, con una descarga única de 5,5 GB para la aplicación completa con el modelo, el modelo de búsqueda y los libros de texto.
- Plataforma objetivo: Android 9 o posterior. Las mediciones se realizaron el 29 de diciembre de 2026 en un emulador Android, no en un teléfono físico.
- GPU de escritorio: no disponible la recomendación del autor; el archivo de 5,05 GB cabe en GPUs con 8 GB o más de VRAM (por ejemplo, RTX 3070/4060 Ti de 8 GB) y holgadamente en RTX 4090, A100 o H100.
- Opciones de despliegue: llama.cpp (el autor indica `llama.cpp b13435` y `llama-server -m surjo-run-a-step1780-Q5_K_M-ple-q4_k.gguf -c 8192`). El tag `endpoints_compatible` está presente en el Hub. No hay confirmación de ficheros para vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en prueba del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| surjo (este modelo) | 7.463.013.674 | no disponible (ejemplo con `-c 8192`) | 85-88% en 88 preguntas; parada limpia 100%; citas 100% | Apache 2.0 | GGUF único de 5,05 GB, preview |
| google/gemma-4-E4B-it-qat-q4_0-unquantized | E4B (no disponible el recuento exacto) | no disponible | 89% sobre las mismas 88 preguntas; parada limpia 97,7%; citas 98,4% | Apache 2.0 | Modelo base en el Hub |
| Prodip (E2B de la misma familia) | E2B (no disponible el recuento exacto) | no disponible | no disponible | Apache 2.0 (por la familia) | Mencionado en la model card, no enlazado |
| Otras alternativas de la misma categoría (asistente educativo en bengalí con RAG offline) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sin pasajes de contexto no es fiable: el autor indica explícitamente que el modelo está entrenado para responder a partir de pasajes, no de memoria.
- Diseñado para un idioma y un dominio concretos (bengalí e inglés, currículo NCTB de cursos 9 y 10); el rendimiento fuera de ese ámbito no está documentado.
- La evaluación global arroja resultados estadísticamente indistinguibles del modelo base (mejor en 14 preguntas, peor en 20 sobre dos semillas), y el modelo produce más respuestas con afirmaciones falsas (8 frente a 5 en la semilla 3407; 6 frente a 4 en la semilla 1).
- Sus respuestas son más cortas (50 tokens frente a 70-75 del base), y el autor señala que donde pierde es porque omite parte de lo que dice el libro.
- Está marcado por el autor como un preview, no como una versión de aplicación publicada; los archivos de `previews/` no se reemplazan y cada versión nueva recibe un nombre nuevo.
- Las mediciones de requisitos de dispositivo se tomaron en emulador Android, no en hardware físico.
- La licencia declarada es Apache 2.0 para este ajuste fino; conviene comprobar las condiciones del modelo base de Google para usos derivados, que no se detallan en la información proporcionada.
- No se publican métricas con la previsión de la cuarta comprobación de comportamiento (respuesta en el idioma de la pregunta), por lo que este punto queda sin verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/szmanz/surjo
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- Archivo GGUF (ruta en el repositorio): `previews/run-a/surjo-run-a-step1780-Q5_K_M-ple-q4_k.gguf`
