# woahdae/s1-mini-minidictate-01-GGUF

## Resumen

MiniDictate 01 es un modelo de limpieza de transcripciones de dictado, distribuido en formato GGUF cuantizado Q4_K_M (397 MB). Se trata de un fine-tune mediante LoRA del modelo S1-mini de Superwhisper (release pública v076, `superwhisper/s1-mini`), que a su vez es un fine-tune de Qwen3-0.6B. El autor del fine-tune es woahdae, y el modelo se emplea en la aplicación MiniDictate como paso posterior al reconocimiento automático de voz (ASR).

El problema que resuelve es concreto: convertir una transcripción literal de dictado en el texto que el hablante realmente quería escribir. Elimina muletillas y arranques falsos, aplica autocorrecciones del tipo "el martes, no, el miércoles", añade puntuación y saltos de párrafo, y genera listas cuando el hablante las dicta. La filosofía de diseño es la edición mínima: cambiar lo menos posible respecto a la entrada.

Con 596 millones de parámetros totales y una ventana de contexto heredada de Qwen3-0.6B, el modelo está pensado para ejecución local de baja latencia (mediana de 44 ms en clips de 30-60 palabras sobre un M4 Max). Es relevante para desarrolladores que construyen pipelines de dictado por voz y necesitan un paso de postprocesado ligero, privado y ejecutable en hardware de consumo, sin depender de APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-0.6B), fine-tune LoRA fusionado |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-0.6B) |
| Tipos de cuantizacion | GGUF Q4_K_M (unico archivo publicado, 396.705.216 bytes) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 con termino adicional de nombrado de S1-mini (`apache-2.0-with-s1-mini-naming-term`) |
| Formato de pesos | GGUF (Q4_K_M); el modelo base safetensors esta disponible en `superwhisper/s1-mini` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 0.6B parametros, heredado de Qwen3-0.6B a traves de S1-mini. El fine-tune se realizo con LoRA sobre 6.198 filas de entrenamiento (150 reservadas para validacion), durante 1,8 epocas (1.395 iteraciones), usando mlx-lm sobre un Apple M4 Max. Los pesos LoRA se fusionaron y se cuantizaron a GGUF Q4_K_M.

Los datos de entrenamiento combinan dictados sinteticos, dictados reales del autor (4,1% de las filas, filtrados para excluir empresas, familiares, personas nombradas y detalles de proyectos propios) y 562 casos de deletreo de nombres inventados, incluidos 247 casos especificos de intercambio de grafia C/K. Los objetivos (targets) fueron generados por DeepSeek V4.1 Flash a partir de una especificacion escrita, como ediciones minimas de la salida del propio modelo base. Se aplicaron guardas de privacidad: sin solapamiento de 8-gramas con ningun conjunto de test, sin nombres de test o sondas, y sin solapamiento de 5-gramas entre los prompts del generador y los conjuntos de test. El modelo no incluye texto escrito por Claude en el conjunto de entrenamiento.

Una innovacion practica destacable es el formato de prompt fijo de una linea de sistema mas una linea de control y la transcripcion como turno de usuario, con modo thinking desactivado y decodificacion greedy. El autor advierte que cualquier otro prompt degrada notablemente el rendimiento, porque un modelo de 0.6B aprende la tarea, no instrucciones.

## Capacidades

- Limpieza de transcripciones de dictado: eliminacion de muletillas, arranques falsos y repeticiones.
- Aplicacion de autocorrecciones del hablante ("Tuesday, no, Wednesday").
- Puntuacion, mayusculas y saltos de parrafo automaticos.
- Generacion de listas cuando el hablante las dicta.
- Estilizado segun control explicito: semi-formal, entre otros valores del prompt de control.
- Conservacion de nombres propios y correccion de deletreos (24 de 29 casos de nombres conservados en la suite del autor).
- Deteccion y respeto de correcciones deletreadas (7 de 10 sondas).
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Sin capacidades de vision ni audio: el modelo opera solo sobre texto.
- Monolingue: unicamente ingles.

## Casos de uso

- Postprocesado en aplicaciones de dictado por voz: el modelo se ejecuta tras el ASR para convertir la transcripcion cruda en texto legible, con latencia mediana de 44 ms en clips de 30-60 palabras, lo que permite limpieza en tiempo real sin salir del dispositivo.
- Notas de reunion y actas: a partir de un dictado largo (clips de hasta 60 s), el modelo aplica puntuacion, parrafos y listas, adecuado para generar borradores de actas con estructura minima.
- Entrada de texto por voz en entornos con requisitos de privacidad: al ejecutarse localmente en GGUF Q4_K_M (397 MB), el contenido dictado no abandona la maquina, lo que encaja en sectores regulados.
- Correos y mensajes dictados: el control de estilo semi-formal produce texto con registro adecuado para comunicaciones profesionales sin reescritura manual.
- Transcripcion de entrevistas y apuntes academicos: la capacidad de conservar nombres propios y aplicar autocorrecciones reduce el trabajo de revision posterior en grabaciones de una sola voz.
- Integracion en pipelines de ASR existentes: el modelo acepta la salida de cualquier motor de reconocimiento de voz y actua como etapa de normalizacion de texto antes de almacenar o publicar.
- Correccion de deletreos dictados: util en captura de nombres, direcciones o terminos tecnicos donde el hablante deletrea y se autocorrige.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. Comparaciones ciegas con dos jueces (Claude Opus y GPT) sobre limpieza de texto completo.

| Metrica | Este modelo | S1-mini v080 |
|---|---|---|
| Suite de comportamiento (65 casos) | 57 | 52 |
| Nombres conservados (29) | 24 | 21 |
| Disfl-QA (1.000 muestras) exact match / F1 | 34,5 / 88,2 | 29,4 / 86,5 |
| LibriSpeech-PC (300 `test-clean`) WER tras limpieza | 1,46 | 1,85 |
| Earnings-22 (21 ventanas de ~60 s) WER tras limpieza | 8,67 | 8,55 |
| Latencia p50 / p95 en caliente (37 clips de 30-60 palabras, M4 Max, ms) | 44 / 145 | 40 / 142 |

Comparacion con S1-mini v076 (archivo Q4_K_M de 484 MB frente a los 397 MB de este modelo), juicios ciegos con prompt neutro:

| Juez | Held-out (150): victoria / empate / derrota | Dictados largos (40) |
|---|---|---|
| Opus | 44 / 85 / 21 | 26 / 2 / 12 |
| GPT | 36 / 97 / 17 | 24 / 6 / 10 |

Comparacion con S1-mini v080:

| Juez | Held-out (150): victoria / empate / derrota | Dictados largos (40) |
|---|---|---|
| Opus | 41 / 78 / 31 | 26 / 2 / 12 |
| GPT | 32 / 92 / 26 | 22 / 2 / 16 |

Todas las celdas frente a v076 son estadisticamente significativas (`p <= 0,034`, binomial bilateral sobre no-empates). Frente a v080, el rendimiento es al menos equivalente en held-out (`p = 0,289` Opus, `p = 0,512` GPT) y superior en dictados largos (`p = 0,034` Opus, `p = 0,418` GPT).

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el archivo Q4_K_M de 397 MB; con overhead de contexto, alrededor de 0,5-1 GB en la practica.
- Cabe en cualquier GPU de consumo reciente (RTX 3060, RTX 4060, RTX 4090) e incluso en GPUs integradas; el autor lo ejecuta en un Ryzen AI Max+ 395 con Vulkan y en un Apple M4 Max.
- Ejecucion en CPU viable: modelo de 0.6B en Q4_K_M, apto para llama.cpp y Ollama.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el autor menciona `dictate-cli` y la aplicacion MiniDictate para Linux y macOS.
- Latencia observada: mediana de 60 ms en dictados held-out y alrededor de 1 s en dictados largos (Ryzen AI Max+ 395, Vulkan); 44 ms de mediana y 145 ms de p95 en caliente sobre M4 Max.
- Throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| MiniDictate 01 (este) | 596 M | no disponible | GGUF Q4_K_M | Apache 2.0 + termino de nombrado S1-mini | Limpieza de dictado |
| S1-mini v080 (Superwhisper) | ~0,6 B | no disponible | safetensors / GGUF | licencia S1-mini | Limpieza de dictado |
| S1-mini v076 (Superwhisper) | ~0,6 B | no disponible | GGUF Q4_K_M (484 MB) | licencia S1-mini | Limpieza de dictado |
| Qwen3-0.6B (Alibaba) | 0,6 B | no disponible | safetensors | Apache 2.0 | Modelo generalista |

Frente a v080, MiniDictate 01 gana en la suite de comportamiento (57 frente a 52), nombres conservados (24 frente a 21), Disfl-QA exact match (34,5 frente a 29,4) y WER en LibriSpeech-PC (1,46 frente a 1,85), y pierde ligeramente en Earnings-22 (8,67 frente a 8,55) y en latencia p50 (44 frente a 40 ms). Frente a v076, las victorias ciegas son significativas en todos los conjuntos evaluados.

## Limitaciones y advertencias

- Solo ingles: no soporta otros idiomas, lo que descarta su uso en castellano sin reentrenamiento.
- Prompt rigido: solo funciona bien con el formato exacto de S1-mini (linea de sistema fija, linea de control y transcripcion, thinking desactivado, decodificacion greedy); otros prompts degradan mucho el resultado.
- Evaluado unicamente en limpieza de texto completo; no se ha evaluado por separado en la ruta de limpieza en vivo por secciones de la aplicacion.
- Correcciones deletreadas: acierta 7 de 10 sondas (frente a 8 de v080) y puede conservar letras abandonadas por el hablante.
- Omite ocasionalmente apartes autointerrumpidos (9 de 150 en held-out, frente a 7 de v080).
- Fusiona algunas palabras compuestas ("pin kiosk" pasa a "Pinkiosk").
- Elimina "I mean" con algo mas de frecuencia que v080.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el diseno de edicion minima reduce pero no elimina la posibilidad de alterar contenido.
- Restriccion de licencia: aunque la base es Apache 2.0, el termino adicional de S1-mini obliga a identificar el modelo como "S1-mini" de "Superwhisper" en todo uso, incluido el comercial; debe conservarse el aviso de atribucion.
- Sesgos: no documentados en la informacion proporcionada.
- El modelo es un fine-tune de una unica tarea; no debe usarse como modelo conversacional generalista.

## Enlaces

- Hugging Face: https://huggingface.co/woahdae/s1-mini-minidictate-01-GGUF
- Modelo base: https://huggingface.co/superwhisper/s1-mini
- Modelo original subyacente: Qwen3-0.6B (Alibaba Cloud)
- Documentacion del prompt y kit de entrenamiento: `docs/models.md` y `training/` del repositorio de MiniDictate (referenciados en la model card)
- Licencia y aviso de atribucion: archivos `LICENSE` y `NOTICE` incluidos en el repositorio
