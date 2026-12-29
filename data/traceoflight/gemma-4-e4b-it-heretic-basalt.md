# TraceofLight/Gemma-4-E4B-it-heretic-Basalt

## Resumen

Gemma-4-E4B-it-heretic-Basalt es un paquete de pesos en FP8 en formato Basalt (un unico archivo de 11,86 GiB) derivado de TraceofLight/Gemma-4-E4B-it-heretic, que a su vez es una variante "abliterated" (sin rechazos) de google/gemma-4-E4B-it, el modelo multimodal de Google DeepMind. El pack agrupa en un solo archivo el modelo de lenguaje, las torres de vision y audio y el drafter MTP de decodificacion especulativa (google/gemma-4-E4B-it-assistant), de modo que la inferencia any-to-any se resuelve con un binario y una ruta.

El modelo resuelve el problema de desplegar un modelo multimodal de Google con la censura eliminada mediante la tecnica Heretic, manteniendo cuantizada en FP8 (E4M3) la atencion, el MLP y la cabeza de salida, mientras conserva en BF16 el embedding de tokens, la tabla PLE y las torres de vision y audio. La decodificacion especulativa con el drafter MTP incluido triplica aproximadamente la velocidad de generacion en texto sobre una RTX 5080.

Es relevante ahora porque el Basalt oficial no soporta Gemma 4 E4B: hace falta una fork mantenida por el autor (rama feature/gemma4-e4b_multimodal, etiqueta e4b-v0.12.0). Ademas, el autor publica metricas de fidelidad frente al BF16 original (KLD medio 0,0068, 97,4% de mismo top token) y una tasa de rechazos de 1 sobre 100 prompts de mlabonne/harmful_behaviors, lo que permite evaluar el compromiso entre calidad y desinhibicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, vision y audio) con drafter MTP para decodificacion especulativa; modelo base Gemma 4 E4B |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) en atencion, MLP y cabeza de salida; PLE con tabla BF16 y proyecciones FP8; embedding de tokens y torres de vision y audio en BF16; drafter MTP en FP8 |
| Idiomas soportados | no disponible (la model card incluye README en coreano, pero no declara lista de idiomas) |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | Basalt: archivo unico Gemma-4-E4B-it-heretic-F8.basalt (11,86 GiB) |
| Tamano del repositorio | 12,7 GB |
| Pipeline | any-to-any |
| Libreria | basalt |
| Descargas / likes | 104 / 0 |
| Creado / actualizado | 2026-12-22 / 2026-12-29 |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 E4B en su variante instruct (google/gemma-4-E4B-it), con capacidad de entrada de imagen, video y audio ademas de texto. Sobre el modelo base, TraceofLight/Gemma-4-E4B-it-heretic aplica la tecnica Heretic (p-e-w/heretic) de eliminacion de comportamiento de rechazo; los prompts utilizados en esa busqueda son los 100 primeros de mlabonne/harmful_behaviors. El pack Basalt anade el drafter MTP (google/gemma-4-E4B-it-assistant) en FP8 para decodificacion especulativa y consolida todas las componentes en un unico archivo.

No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del corpus, uso de RLHF o DPO) ni innovaciones tecnicas mas alla de la decodificacion especulativa MTP y el esquema de cuantizacion mixta FP8/BF16. La cuantizacion aplicada a la atencion, MLP y cabeza de salida con BF16 en los modulos sensibles (embedding, PLE, torres de vision y audio) es el aspecto tecnico central del pack: busca reducir el tamaño sin degradar la fidelidad, medida frente al BF16 de origen con un KLD medio de 0,0068 y un 97,4% de mismo top token en 4.088 posiciones de texto.

## Capacidades

- Generacion de texto en modo conversacional (variante instruct) y razonamiento basico.
- Entrada multimodal de imagen, video y audio mediante los modulos de vision y audio; el formato de video y el audio distinto de WAV requieren FFmpeg.
- Salida any-to-any segun el pipeline declarado.
- Decodificacion especulativa con el drafter MTP incluido, con 2 o 4 tokens de borrador.
- Modelo "abliterated/decensored/uncensored": reduce los rechazos en prompts potencialmente sensibles (1 rechazo en los 100 primeros de mlabonne/harmful_behaviors).
- Ejecucion en un unico archivo con el motor Basalt fork (`bin/basalt serve <archivo> --vision dynamic`).
- No se dispone de informacion sobre tool calling, uso de agentes, modo think ni capacidades multilenguaje declaradas.

## Casos de uso

- Analisis de documentos con imagenes: servir imagenes (capturas, fotos de documentos, graficos) junto a texto en una unica llamada para extraccion y resumen, aprovechando la torre de vision en BF16 y la cuantizacion FP8 que mantiene el coste de memoria bajo con 11,86 GiB en disco.
- Transcripcion y analisis de audio: procesar clips de voz de hasta 30 segundos por fragmento (los mas largos se dividen en trozos de 30 s) para resumir, clasificar o generar respuestas en un asistente de voz, con la precaucion de aplicar VAD antes para no procesar silencios.
- Atencion al cliente con entrada multimodal: construir un chatbot que reciba texto, capturas de pantalla e imagenes de productos, ejecutado en un solo contenedor Basalt con el drafter MTP para reducir latencia en produccion.
- Generacion de texto asistida en GPU de consumo: desplegar sobre RTX 5080 y obtener hasta 316,5 tok/s con 4 tokens de borrador en generacion greedy de texto, hasta un 105% mas que sin drafting, adecuado para herramientas interactivas locales.
- Prototipado de modelos sin censura: experimentar con generacion creativa o contenidos que los modelos alineados rechazan, en entornos controlados, sabiendo que la tasa de rechazo es de 1% en la muestra evaluada.
- Investigacion sobre decodificacion especulativa: usar el pack como referencia reproducible para medir el efecto del drafter MTP FP8 (154,8 tok/s sin drafting frente a 292,4 y 316,5 con 2 y 4 tokens) en un modelo cuantizado.
- Evaluacion de cuantizacion FP8: comparar comportamiento del pack frente al BF16 original con la metrica KLD publicada (0,0068) y el 97,4% de coincidencia top token en tareas de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos proporcionados por el autor son de fidelidad, rechazos y velocidad:

| Metrica | Valor | Condiciones |
|---|---|---|
| KLD medio (texto) frente al BF16 de origen | 0,0068 | 4.088 posiciones, respuestas greedy del propio modelo |
| Mismo top token | 97,4% | 4.088 posiciones, frente al BF16 de origen |
| Rechazos | 1 de 100 | 100 primeros prompts de mlabonne/harmful_behaviors, detector de palabras clave Heretic en los primeros 100 tokens, greedy |
| Generacion de texto sin drafting | 154,8 tok/s | RTX 5080, una peticion, greedy |
| Generacion con 2 tokens de borrador | 292,4 tok/s | RTX 5080, una peticion, greedy |
| Generacion con 4 tokens de borrador | 316,5 tok/s | RTX 5080, una peticion, greedy |

## Requisitos de hardware

- Almacenamiento: 11,86 GiB para el archivo `.basalt`; el repositorio completo ocupa 12,7 GB.
- VRAM estimada: no disponible de forma explicita. Por el formato (FP8 en atencion, MLP y cabeza; BF16 en embedding, PLE y torres multimodales) y el tamano del fichero, es previsible que encaje en GPU de 16 GB o superiores, pero no hay cifra publicada.
- GPU de consumo: el rendimiento publicado corresponde a una RTX 5080 en generacion de texto greedy, con soporte FP8 segun la implementacion Basalt de la fork.
- GPUs de datacenter: no se mencionan pruebas en A100, H100 ni otras; no disponible.
- Despliegue: exclusivamente mediante el motor Basalt fork (`feature/gemma4-e4b_multimodal`, etiqueta `e4b-v0.12.0` para Basalt 0.12.0), compilado con `cmake --workflow --preset release`. El Basalt oficial no soporta Gemma 4 E4B. No se indica soporte en vLLM, llama.cpp, Ollama ni TGI.
- Ejecucion: `bin/basalt serve Gemma-4-E4B-it-heretic-F8.basalt --vision dynamic` activa imagen, video y audio; requiere FFmpeg para video y audio no WAV.
- Throughput: 154,8 tok/s sin drafting, 292,4 tok/s con 2 tokens de borrador y 316,5 tok/s con 4 tokens en RTX 5080, una peticion, greedy. Latencia no publicada.

## Comparativa con modelos similares

| Modelo | Formato / cuantizacion | Tamano | Capacidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-it-heretic-Basalt | Basalt FP8/BF16 + MTP | 11,86 GiB (archivo) | Texto, vision, audio, decodificacion especulativa, sin rechazos | apache-2.0 | HF, requiere motor Basalt fork |
| TraceofLight/Gemma-4-E4B-it-heretic | BF16 (modelo base del pack) | no disponible | Texto, vision, audio, sin rechazos | apache-2.0 | HF |
| google/gemma-4-E4B-it | Pesos oficiales Google (formato no indicado) | no disponible | Texto, vision, audio, alineado | Licencia Gemma 4 (Apache-2.0 segun la card) | HF |
| google/gemma-4-E4B-it-assistant | MTP drafter FP8 en este pack | incluido | Solo decodificacion especulativa | Apache-2.0 | HF |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El audio de mas de 30 segundos se parte en fragmentos de 30 s, lo que puede romper coherencia en transcripcion o analisis largos.
- El modelo base puede describir audio en silencio como si contuviera habla; el autor recomienda aplicar deteccion de actividad de voz (VAD) y enviar solo los segmentos con voz.
- El modelo es una variante abliterated/heretic sin control de rechazo (1 rechazo de 100 prompts), lo que implica riesgo de generar contenido danino, sesgado o inadecuado en produccion; no hay evaluaciones de seguridad publicadas.
- Riesgo de alucinacion y sesgos: no se publican evaluaciones al respecto; el proceso de abliteration tiende a degradar la calibracion y la seguridad.
- Licencia declarada apache-2.0, con enlace a la licencia de Gemma 4 de Google; conviene revisar los terminos aplicables al modelo base de Google en uso comercial.
- Dependencia de una fork no oficial del motor Basalt, mantenida por el mismo autor que publica el pack; las etiquetas deben actualizarse con cada version de Basalt.
- No se declara soporte multilingue ni lista de idiomas, aunque el foundational model sea de Google.
- No se publica longitud de contexto, numero de parametros ni requisitos exactos de VRAM.
- La cuantizacion FP8 introduce una desviacion medible frente al BF16 (KLD 0,0068, 97,4% de mismo top token en texto), menor pero no nula; no hay metricas para vision ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TraceofLight/Gemma-4-E4B-it-heretic-Basalt
- Modelo base (BF16): https://huggingface.co/TraceofLight/Gemma-4-E4B-it-heretic
- Modelo original de Google: https://huggingface.co/google/gemma-4-E4B-it
- Drafter MTP incluido: https://huggingface.co/google/gemma-4-E4B-it-assistant
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Basalt (motor original): https://github.com/jesdga95/basalt
- Fork de Basalt con soporte Gemma 4 E4B: https://github.com/TraceofLight/basalt/tree/feature/gemma4-e4b_multimodal
- Etiqueta de compilacion e4b-v0.12.0: https://github.com/TraceofLight/basalt/tree/e4b-v0.12.0
- Guia de compilacion: https://github.com/TraceofLight/basalt/blob/feature/gemma4-e4b_multimodal/docs/building.md
- Heretic (tecnica de abliteration): https://github.com/p-e-w/heretic
- README en coreano: https://huggingface.co/TraceofLight/Gemma-4-E4B-it-heretic-Basalt/blob/main/README.ko.md
