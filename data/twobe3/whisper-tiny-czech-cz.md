# twobe3/whisper-tiny-czech-cz

## Resumen

Whisper Tiny CZ es un ajuste fino en checo de openai/whisper-tiny, publicado por el usuario twobe3 (Libor Kovář) en diciembre de 2026. El modelo toma la arquitectura encoder-decoder estándar de Whisper, con 37,76 millones de parámetros y 4 capas en el encoder y 4 en el decoder, y está especializado en transcripción automática de voz en checo (cs). Su propósito es resolver un problema concreto: el modelo original de OpenAI apenas funciona en checo, con un WER superior al 80 %; el ajuste lo reduce a en torno al 27 % en la misma evaluación.

Su relevancia actual radica en que ofrece una alternativa ligera y local para ASR checo sin necesidad de hardware especializado: el repositorio ocupa 0,2 GB y los pesos en safetensors solo 151,1 MB, lo que permite ejecutarlo en CPU o en GPU de consumo. Está entrenado en el supercomputador LUMI con aceleradores AMD Instinct MI250X y se plantea como herramienta para pruebas locales y transcripciones con revisión posterior.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder), 4 capas de encoder y 4 de decoder |
| Parámetros totales | 37.760.640 (37,76 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio de entrada hasta 30 segundos por clip (límite estándar de Whisper); contexto de texto no disponible |
| Tipos de cuantización | No se documentan cuantizaciones precompiladas; los pesos se distribuyen en float32 y el código sugiere dtype fp32. Por el formato safetensors, serían compatibles cuantizaciones posteriores pero no están verificadas |
| Idiomas soportados | Checo (cs) |
| Licencia | whisper-tiny-czech-cz-1.0 (licencia propia, no estándar) |
| Formato de pesos | safetensors (model.safetensors, 151,1 MB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de openai/whisper-tiny: un transformer encoder-decoder con 4 capas en cada bloque y 37,76 millones de parámetros, diseñado para procesar audio mono a 16 kHz y generar texto. La entrada se procesa con el WhisperProcessor estándar y la generación se realiza con `language="cs"` y `task="transcribe"`. El autor muestra una configuración de decodificación con beam search de tamaño 4, `repetition_penalty=1.08`, `no_repeat_ngram_size=5` y `max_new_tokens=444` que emplea en sus evaluaciones.

El ajuste fino se realizó en el supercomputador LUMI sobre AMD Instinct MI250X. La model card cita como datasets de entrenamiento ufal/parczech4speech-segmented, google/fleurs, espnet/yodas-granary y facebook/voxpopuli, aunque no detalla el número exacto de tokens, la composición por fuente ni si se usaron técnicas de RLHF o DPO (no disponible). El modelo es un fine-tune directo de openai/whisper-tiny, sin cambios de arquitectura declarados.

## Capacidades

- Transcripción automática de voz en checo con diacríticos, a partir de audio mono de 16 kHz.
- Procesamiento de clips de hasta 30 segundos; los audios más largos deben dividirse por pausas.
- Decodificación con beam search y parámetros de control de repetición (según la receta de evaluación del autor).
- Especialización en registro parlamentario y telefónico; el autor advierte que en respuestas cortas y voz telefónica se necesitan más correcciones.
- No se documentan capacidades de traducción, timestamps (`return_timestamps=False` en el ejemplo), tool calling, visión, audio multiidioma ni modo de razonamiento.
- Capacidad multilingüe: no, entrenado y evaluado únicamente en checo.

## Casos de uso

- Transcripción de actas parlamentarias: el modelo se evaluó precisamente sobre datos de ParCzech y logra un WER del 15,3 % en la muestra reservada, por lo que encaja en la digitalización de sesiones con revisión humana posterior.
- Archivo de audio con recursos limitados: al ocupar 151,1 MB en safetensors y funcionar en CPU, se puede desplegar para transcribir lotes de grabaciones cortas sin GPU dedicada.
- Prototipado local de aplicaciones ASR en checo: la receta de Python con transformers 5.17.0 y PyTorch 2.11.0 permite cargar el modelo y probar transcripciones sin servicio en la nube.
- Transcripción de llamadas de corta duración con control de calidad: aunque el autor avisa de que la voz telefónica requiere más correcciones, el tamaño reducido permite ejecutar el modelo en servidores modestos y aplicar un umbral de confianza o revisión humana.
- Investigación comparativa y línea base: su comparación directa con whisper-tiny (WER de 80,23 % a 27,26 %) lo convierte en un punto de partida para evaluar técnicas de adaptación del modelo a checo.
- Ejecución sin conexión: la documentación muestra que con `HF_HUB_OFFLINE=1` el modelo se carga desde caché, útil en entornos aislados o de borde.
- Pre-segmentación en pipelines de ASR: como paso intermedio para dividir audios en clips de 30 segundos antes de pasar a modelos mayores.

## Benchmarks y rendimiento

Datos aportados por el autor en la model card. Los tres primeros valores de comparación no están verificados (`verified: false`).

| Evaluación | Dataset | WER (%) | WER con normalización de números (%) | CER (%) |
|---|---|---|---|---|
| Desarrollo (comparación con openai/whisper-tiny) | 4 409 grabaciones checas, 29 899 palabras de referencia | 27,38 | 27,26 | 10,17 |
| Conjunto amplio | czech-asr-max-broad, 5 fuentes, 4 229 clips, 42 922 palabras | 25,57 | 25,38 | 8,59 |
| Conjunto reservado | czech-asr-max-reserve, 4 326 clips, 67 220 palabras (mayoría parlamentario) | 15,39 | 15,30 | 4,59 |

Referencia declarada para el modelo base openai/whisper-tiny en el mismo conjunto de desarrollo: WER con normalización de números 80,23 %, WER estándar 80,28 % y CER 30,33 %. El autor indica que el conjunto de desarrollo se usó también para seleccionar el modelo, de modo que los resultados pueden ser más favorables que en datos nuevos. El conjunto reservado contiene 3 746 clips de ParCzech, 453 de VoxPopuli y 127 de Common Voice, con predominio de discurso parlamentario y los mismos 55 grupos de hablantes registrados en mediciones anteriores, por lo que no es representativo de reuniones ordinarias ni de hablantes desconocidos.

## Requisitos de hardware

- VRAM estimada: el modelo en float32 ocupa aproximadamente 151 MB de pesos; la memoria adicional para activaciones y decodificación con haz 4 es pequeña (cifra exacta no disponible).
- Cabe en GPU de consumo: cualquiera con al menos ~1 GB libres; el código oficial también funciona en CPU.
- GPU de entrenamiento citadas: AMD Instinct MI250X en el supercomputador LUMI (no requeridas para inferencia).
- Despliegue: la model card documenta transformers (versión probada 5.17.0 con PyTorch 2.11.0 y soundfile). No se publica una versión GGUF ni guías para llama.cpp, Ollama, vLLM o TGI (no disponible para este modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | WER en checo (según autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper Tiny CZ (este modelo) | 37,76 M | 30 s por clip | 27,26 % en desarrollo; 25,38 % en conjunto amplio; 15,30 % en reservado | whisper-tiny-czech-cz-1.0 | Hugging Face, transformers |
| openai/whisper-tiny | 37,76 M | 30 s por clip | 80,23 % (mismo conjunto de desarrollo) | Licencia de OpenAI (consulta en su repositorio) | Hugging Face, transformers |
| Otros ajustes en checo de Whisper | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

No se han encontrado en la información disponible otros modelos comparables con datos verificables de WER en checo, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- Registro restringido: el conjunto reservado está dominado por discurso parlamentario y los grupos de hablantes ya aparecían en mediciones previas; el autor advierte que el resultado no se puede extrapolar a reuniones normales ni a voces desconocidas.
- Datos de evaluación: el conjunto de desarrollo sirvió para seleccionar el modelo, así que el rendimiento publicado (27,26 % de WER) puede ser optimista respecto a datos nuevos.
- Rendimiento modesto: un WER del 25 % en el conjunto amplio implica que aproximadamente uno de cada cuatro tokens debe revisarse; para respuestas cortas y telefonía el autor recomienda contar con corrección frecuente.
- Límite de entrada de 30 segundos: los audios más largos requieren segmentación manual o previa, lo que puede introducir errores en los límites de las frases.
- Licencia no estándar: descarga y uso interno gratuito en toda la empresa, pero si los clientes pagan principalmente por el modelo o por la transcripción se requiere consentimiento previo por escrito del autor; conviene revisar el texto completo de LICENSE antes de uso comercial.
- Modelo de autor único, con pocas descargas y sin verificación de los benchmarks (`verified: false`); no hay evidencia de evaluación independiente.
- Idiomas: entrenado únicamente para checo; no debe esperarse calidad en otros idiomas pese a la arquitectura heredada de Whisper.
- Sesgos: no se documentan análisis de sesgos en la model card; debe considerarse el sesgo de los datos incluidos (parlamento, VoxPopuli, Common Voice).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/twobe3/whisper-tiny-czech-cz
- Pesos safetensors: https://huggingface.co/twobe3/whisper-tiny-czech-cz/blob/main/model.safetensors
- Licencia: https://huggingface.co/twobe3/whisper-tiny-czech-cz/blob/main/LICENSE
- Configuración de decodificación de evaluación: https://huggingface.co/twobe3/whisper-tiny-czech-cz/blob/main/beam4_safe.json
- Discusión sobre consentimiento comercial: https://huggingface.co/twobe3/whisper-tiny-czech-cz/discussions
- Modelo base: https://huggingface.co/openai/whisper-tiny/tree/169d4a4341b33bc18d8881c4b69c2e104e1cc0af
- Supercomputador LUMI: https://www.lumi-supercomputer.eu/
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Datasets citados: https://huggingface.co/datasets/ufal/parczech4speech-segmented, https://huggingface.co/datasets/google/fleurs, https://huggingface.co/datasets/espnet/yodas-granary, https://huggingface.co/datasets/facebook/voxpopuli
