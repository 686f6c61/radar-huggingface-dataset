# Saystroke/whisper-small.en-gguf

## Resumen

Whisper Small English en formato GGUF es una redistribución cuantizada (Q8_0) del modelo de reconocimiento automático de voz `openai/whisper-small.en`, publicada por el usuario Saystroke para su uso en la aplicacion Saystroke y en el runtime `transcribe.cpp`. El modelo original es un transformer encoder-decoder de OpenAI especializado en transcripcion de audio en ingles, con 241,75 millones de parametros, y esta version lo empaqueta en un unico archivo GGUF de 269,7 MB que puede ejecutarse en local sin GPU dedicada.

La relevancia de esta ficha es practica: permite transcribir audio en ingles en el propio equipo del usuario con una huella de disco inferior a 300 MB y sin depender de APIs externas. La licencia Apache 2.0 del modelo base permite uso comercial, aunque se trata de una redistribucion no verificada independientemente por el publicador (el propio autor indica que no ha reproducido las metricas de calidad).

No es un modelo de proposito general: solo genera transcripciones (con marcas de tiempo) en ingles, no traduce a otros idiomas ni acepta instrucciones de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small) |
| Parametros totales | 241.750.624 (242M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en Whisper; no detallada en la ficha) |
| Tipos de cuantizacion | Q8_0 (unica variante publicada en el repo) |
| Idiomas soportados | Ingles (codigo `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`whisper-small.en-Q8_0.gguf`) |

Otros datos: tamano del repositorio 0,3 GB; runtime objetivo `transcribe.cpp`; pipeline `automatic-speech-recognition`; caracteristica adicional: marcas de tiempo (timestamps).

## Arquitectura y entrenamiento

El modelo base `openai/whisper-small.en` es un transformer encoder-decoder de tipo sequence-to-sequence entrenado por OpenAI para reconocimiento de voz. El encoder procesa espectrogramas Mel de audio y el decoder genera tokens de texto, incluyendo tokens especiales de marca de tiempo. La variante `.en` esta entrenada exclusivamente con datos en ingles, lo que suele ofrecer mejor precision en ese idioma que los modelos multilingues del mismo tamano.

Esta publicacion no aporta informacion sobre el corpus de entrenamiento, el numero de tokens, el uso de RLHF/DPO ni innovaciones tecnicas adicionales; unicamente aplica una cuantizacion Q8_0 al modelo original mediante la conversion GGUF de Handy y la redistribuye sin modificaciones. El autor declara explicitamente que no ha reproducido de forma independiente las metricas de calidad del modelo.

## Capacidades

- Transcripcion de audio a texto en ingles (ASR).
- Generacion de marcas de tiempo en la transcripcion.
- Procesamiento local: la inferencia se ejecuta en el equipo del usuario, sin llamadas a servicios externos.
- Integracion con la aplicacion Saystroke (catalogo de modelos, descarga y seleccion desde la interfaz).
- Ejecucion mediante el runtime `transcribe.cpp` sobre archivos GGUF.
- No soporta traduccion a otros idiomas ni deteccion de idioma (la variante `.en` esta restringida a ingles).
- No soporta tool calling, function calling ni comportamiento de agente conversacional.
- No soporta vision ni entrada de texto como prompt de instrucciones.

## Casos de uso

- Transcripcion de reuniones en ingles: grabar una reunion y dejar que Saystroke transcriba automaticamente al detener la grabacion, con marcas de tiempo para localizar intervenciones.
- Notas de voz personales: convertir grabaciones cortas de movil o portatil en texto editable en local, sin subir audio a la nube por privacidad.
- Subtitulado rapido de videos en ingles: usar las marcas de tiempo generadas para alinearsubtitulos en editores de video para contenido interno o prototipos.
- Busqueda sobre audio archivado: transcribir grabaciones historicas (entrevistas, podcasts internos) y despues indexar el texto resultante en un motor de busqueda.
- Prototipado de aplicaciones de voz: integrar `transcribe.cpp` en una app de escritorio o servicio local ligero para validar un flujo de dictado antes de invertir en modelos mayores.
- Documentacion clinica o legal en ingles (con revision humana): dictado de notas que se transcriben localmente para reducir exposicion de datos sensibles, dado que el modelo pesa menos de 300 MB y no requiere red.
- Evaluacion educativa de pronunciacion o ejercicios orales: transcribir respuestas habladas de estudiantes y compararlas con un texto de referencia en un pipeline propio.

## Benchmarks y rendimiento

Datos proporcionados por la model card (medicion upstream de la cuantizacion, no reproducida de forma independiente por Saystroke):

| Evaluacion | Word error rate |
|---|---:|
| LibriSpeech test-clean | 3,09 % |

No se han publicado mas resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un modelo de 242M de parametros en Q8_0 (269,7 MB en disco), cabe holgadamente en memoria de CPU; en GPU el uso de VRAM seria de aproximadamente 0,3-0,5 GB sumando pesos y buffers, aunque no se publican mediciones.
- GPU recomendadas: el modelo esta pensado para inferencia local en CPU con `transcribe.cpp`; cualquier GPU consumer reciente (RTX 3060, RTX 4090, etc.) tendria capacidad de sobra, pero no se documenta soporte GPU especifico en la ficha.
- Cabe en GPU consumer: si, con margen amplio; tambien funciona solo con CPU y RAM (el autor recomienda memoria adicional para el motor y los buffers de audio).
- Opciones de despliegue: aplicacion Saystroke (flujo descrito en la model card) y `transcribe.cpp`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Saystroke/whisper-small.en-gguf (esta ficha) | 242M | en | GGUF Q8_0 | Apache 2.0 | Redistribucion de Handy/openai, runtime `transcribe.cpp`, timestamps |
| openai/whisper-small.en | 242M | en | PyTorch/safetensors (formato original) | Apache 2.0 | Modelo upstream; requiere transformers o whisper.cpp para ejecucion local |
| handy-computer/whisper-small.en-gguf | 242M | en | GGUF | Apache 2.0 (segun origen) | Conversion GGUF de origen, de la que deriva esta ficha sin cambios |
| openai/whisper-small (multilingue) | 244M | multilingue | PyTorch | Apache 2.0 | Mismo tamano aproximado; cubre mas idiomas con posible coste en precision por idioma |

No se dispone de comparativas adicionales con otros modelos ASR (por ejemplo, variantes de Wav2Vec2 o modelos de terceros) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: la variante `.en` no transcribe ni traduce otros idiomas; el campo `language` del Hub es `en`.
- Rendimiento variable fuera de LibriSpeech: la unica metrica publicada (3,09 % WER) corresponde a audio limpio de lectura (test-clean); en audio con ruido, acentos marcados o solapamiento de hablantes el error puede aumentar notablemente, aunque no se aportan cifras.
- Riesgo de alucinacion en audio no verbal o silencios: los modelos Whisper pueden generar texto plausible en segmentos sin voz; conviene revisar transcripciones en produccion.
- Cuantizacion Q8_0: introduce una perdida minima, pero las cifras de calidad no han sido verificadas de forma independiente por Saystroke.
- Licencia dual/encadenada: el modelo es Apache 2.0, pero la aplicacion Saystroke tiene licencia MIT propia; el autor advierte de que el modelo tiene licencia separada de la aplicacion. El uso comercial del modelo esta permitido por Apache 2.0; revisar la NOTICE del repositorio para atribuciones.
- Modelo recien publicado (descargas 0, likes 0): sin validacion de la comunidad ni evidencia de mantenimiento.
- Ventana de audio: no se documenta en la ficha el tratamiento de audios largos (Whisper procesa ventanas de 30 s); el comportamiento con grabaciones extensas depende del runtime `transcribe.cpp`.
- Marcas de tiempo: disponibles segun la ficha, pero sin precision documentada.
- No apto para tareas generativas generales: no admite prompts de texto, tool calling ni razonamiento conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Saystroke/whisper-small.en-gguf
- Descarga directa del GGUF: https://huggingface.co/Saystroke/whisper-small.en-gguf/resolve/main/whisper-small.en-Q8_0.gguf?download=true
- Licencia en el repositorio: https://huggingface.co/Saystroke/whisper-small.en-gguf/blob/main/LICENSE
- Creditos (NOTICE): https://huggingface.co/Saystroke/whisper-small.en-gguf/blob/main/NOTICE
- Modelo original: https://huggingface.co/openai/whisper-small.en
- Convertidor GGUF de origen (Handy): https://huggingface.co/handy-computer/whisper-small.en-gguf/blob/41b0f75fd44415ba127a5356c5ba9ed450c1debd/README.md
- Perfil del autor: https://huggingface.co/Saystroke
- Catalogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
- SHA-256 del archivo: `9614e6b7fda2d26018e4f268aece8ca25a83296ea0b534169a585b740bfd71ef`
