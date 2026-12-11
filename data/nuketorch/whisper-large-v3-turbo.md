# NukeTorch/whisper-large-v3-turbo

## Resumen

NukeTorch/whisper-large-v3-turbo es un paquete de distribución del modelo Whisper large-v3-turbo de OpenAI, empaquetado por el autor NukeTorch para su uso con el runtime propietario NukeTorch 1.0.5 en Apple Silicon. No se trata de un fine-tuning ni de una modificación de los pesos: la model card indica explícitamente que "nothing in the weights is changed", y los safetensors provienen de la revisión `41f01f3fe87f28c78e2fbf8b568835947dd65ed9` del repositorio oficial `openai/whisper-large-v3-turbo`. El bundle añade tres ficheros auxiliares (vocabulario, tabla de filtros mel de 128 bandas y configuración de decodificación) para que el servidor pueda abrir la carpeta con un solo comando.

El modelo resuelve el problema de despliegue de ASR (reconocimiento automático del habla) en Macs con chip M4 Max o M5 Max, integrándose como modelo auxiliar "hear-model" junto a un modelo de texto en el servidor `nuketorch-serve`. El repositorio ocupa 1,6 GB y contiene 808.878.080 parámetros en safetensors, coherentes con la arquitectura Whisper large-v3-turbo. La licencia del bundle es MIT, heredada de Whisper.

Su relevancia es acotada: es un artefacto de empaquetado para un runtime concreto, no un modelo nuevo. Resulta útil únicamente si se va a utilizar NukeTorch en hardware Apple Silicon compatible, y su valor depende enteramente de ese ecosistema.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo de OpenAI) |
| Parámetros totales | 808.878.080 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, según Whisper) |
| Tipos de cuantización | no disponible (el bundle distribuye safetensors sin cuantizar) |
| Idiomas soportados | inglés únicamente (según la model card: "English only") |
| Licencia | MIT |
| Formato de pesos | safetensors (+ vocab.bin, mel128.bin, decoding.json) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper large-v3-turbo de OpenAI, un transformer encoder-decoder con atención estándar diseñado para transcripción de audio. El bundle no modifica los pesos ni el entrenamiento: se limita a redistribuir el checkpoint oficial junto con tres ficheros de soporte generados a partir de los propios datos de Whisper (vocabulario como tabla única, filtro mel de 128 bandas y configuración de tokens de inicio, fin y supresión, sin timestamps). No hay información en la model card sobre el número de tokens de entrenamiento, composición del dataset ni procesos de RLHF o DPO, ya que esos detalles pertenecen al modelo original de OpenAI y no se reproducen aquí.

La innovación del bundle es de ingeniería de despliegue, no de modelado: agrupa en una sola descarga todo lo que el runtime NukeTorch 1.0.5 necesita para abrir la carpeta del modelo. La decodificación se configura sin timestamps y con salidas en formato `json` o `text`. El modelo de habla se ejecuta en paralelo a un modelo de texto y comparte el servidor HTTP, con prioridad para las peticiones de texto: una transcripción espera mientras se está generando una respuesta de chat.

## Capacidades

- Transcripción de audio a texto en inglés, con salida en `json` o `text`.
- Soporte de formatos de audio WAV, MP3, M4A, FLAC, AIFF y CAF.
- Sin marcas de tiempo en la salida (la configuración de decodificación las excluye explícitamente).
- Integración como modelo auxiliar de escucha (`--hear-model`) junto a un modelo de texto en `nuketorch-serve`.
- Endpoint compatible con la API de transcripciones (`/v1/audio/transcriptions`).
- Sin soporte de tool calling, agentes, visión ni audio generation.
- Sin capacidades multilingües: solo inglés.

## Casos de uso

- Transcripción de reuniones en local: el modelo procesa grabaciones M4A o MP3 y devuelve texto en inglés a través del endpoint HTTP, sin enviar audio a servicios externos, lo que resulta adecuado para entornos con requisitos de privacidad.
- Dictado por voz en aplicaciones de escritorio para macOS: se integra en un servidor local junto a un modelo de texto para convertir voz en texto y encadenar la respuesta del LLM en el mismo proceso.
- Subtitulado sin timestamps de material en inglés: útil para generar transcripciones planas que luego se alinean con herramientas externas, dado que el bundle no produce marcas temporales.
- Procesamiento por lotes de archivos de audio en un Mac con M5 Max o M4 Max: el throughput medido de 89,2× tiempo real permite transcribir horas de audio en minutos con un solo flujo.
- Prototipado de pipelines ASR+LLM en Apple Silicon: sirve como componente de escucha en demos de asistentes conversacionales que necesitan entender audio y responder con un modelo de texto.
- Evaluación de la viabilidad de NukeTorch como stack de inferencia local: el bundle permite medir el rendimiento real del runtime en tareas de transcripción antes de comprometerse con una licencia comercial.

## Benchmarks y rendimiento

La model card reporta resultados medidos con el benchmark integrado de NukeTorch 1.0.5 en un M5 Max con 48 GB, sobre los dos conjuntos de test estándar de LibriSpeech (5.559 enunciados, una petición a la vez, normalizador de texto inglés de Whisper):

| LibriSpeech | Word error rate | Velocidad |
|---|---:|---:|
| test-clean (2.620 enunciados) | 2,01 % | 93,8× tiempo real |
| test-other (2.939 enunciados) | 3,92 % | 84,9× tiempo real |
| Ambos | 2,97 % | 89,2× tiempo real |

Memoria añadida: 1,8 GB. La velocidad junto al modelo de texto de 35B no se midió. No hay comparación directa con otros modelos en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: Mac con chip M5 Max o M4 Max y macOS 27.2 o posterior.
- Memoria añadida por el modelo: 1,8 GB (medido en M5 Max con 48 GB).
- No es compatible con GPU NVIDIA, AMD ni con Macs de otras generaciones de chip según la model card.
- Despliegue exclusivamente mediante NukeTorch 1.0.5 (`nuketorch-serve http`), con el modelo de habla como `--hear-model` junto a un modelo de texto.
- No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 89,2× tiempo real en M5 Max; latencia por petición no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Runtime | Contexto de audio |
|---|---|---|---|---|---|
| NukeTorch/whisper-large-v3-turbo (este bundle) | 808,9 M | inglés | MIT | NukeTorch en Apple Silicon | 30 s por segmento |
| openai/whisper-large-v3-turbo | 809 M (aprox.) | multilingüe | MIT | transformers, faster-whisper, etc. | 30 s por segmento |
| openai/whisper-large-v3 | 1.550 M (aprox.) | multilingüe | MIT | transformers, faster-whisper, etc. | 30 s por segmento |

La diferencia principal frente al modelo original de OpenAI es el empaquetado y el runtime: este bundle solo funciona con NukeTorch en Apple Silicon y solo en inglés, mientras que el checkpoint oficial es multilingüe y ejecutable en múltiples frameworks. No se dispone de datos de benchmarks comparativos entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Solo transcribe inglés; no admite otros idiomas pese a que el modelo base de OpenAI es multilingüe.
- No genera timestamps, lo que limita su uso en subtitulado sincronizado.
- Requiere hardware muy específico (M4 Max o M5 Max) y una versión concreta de macOS (27.2 o posterior), lo que restringe drásticamente su portabilidad.
- Depende de un runtime propietario: NukeTorch es gratuito para uso personal, educativo y para organizaciones con menos de 10 millones de USD de ingresos y menos de 250 personas en hasta 250 máquinas; el resto debe evaluarlo 30 días y adquirir licencia comercial. Las entidades gubernamentales y organizaciones internacionales quedan excluidas del uso gratuito.
- El modelo de habla no se sirve solo: necesita un modelo de texto companion, lo que añade complejidad y consumo de recursos al despliegue.
- Las transcripciones esperan mientras el modelo de texto genera, lo que puede aumentar la latencia en cargas concurrentes.
- Riesgo de alucinación inherente a Whisper en pasajes con ruido o silencios largos; no se documentan mitigaciones específicas en este bundle.
- Sesgos: no se documentan sesgos concretos en la model card; al ser un modelo entrenado principalmente con datos en inglés, puede rendir peor con acentos no nativos.
- El repositorio no tiene descargas ni likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/NukeTorch/whisper-large-v3-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Informe de benchmark: https://nuketorch.ai/reports/whisper_large_v3_turbo_M5.pdf
- Repositorio de NukeTorch: https://github.com/NukeTorch/nuketorch
- Licencia de NukeTorch 1.0.5: https://github.com/NukeTorch/nuketorch/blob/1.0.5/LICENSE.md
- Instalador de NukeTorch 1.0.5: https://github.com/NukeTorch/nuketorch/releases/download/1.0.5/install.sh
- Contacto comercial: contact@nuketorch.ai
