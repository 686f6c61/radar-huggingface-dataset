# Phoonnx/styletts2-pt_pt_x_lisbon-tuga_kokoro

## Resumen

StyleTTS2 pt-PT-x-lisbon es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura StyleTTS2, empaquetado en formato ONNX por Phoonnx para su uso con su libreria de inferencia `phoonnx`. El modelo deriva del proyecto upstream `logus2k/kokoro_tts_eu_pt` y esta especializado en la variante dialectal del portugues europeo de Lisboa (pt-PT-x-lisbon). Su entrada de texto no es texto plano directo, sino fonemas en alfabeto IPA generados por el fonemizador `tugaphone`, que cubre los dialectos lusofonos pt-PT, pt-BR, pt-AO, pt-MZ y pt-TL.

El modelo resuelve el problema de la sintesis de voz en portugues europeo con control de estilo, algo poco cubierto en el ecosistema open source, donde predominan los modelos centrados en ingles o en portugues de Brasil. Su empaquetado como ONNX y su integracion con `phoonnx` y el asistente OVOS lo orientan a despliegues ligeros en entornos de produccion y asistentes de voz embebidos.

La relevancia actual radica en su licencia Apache 2.0, que permite uso comercial sin restricciones adicionales, y en su tamano de repositorio de 0,3 GB, que lo hace viable en hardware modesto. No se dispone de informacion publica sobre el numero de parametros ni sobre el volumen de datos de entrenamiento en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (sintesis de voz neuronal con modelado de estilo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | portugues, variante pt-PT-x-lisbon |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas IPA generados por tugaphone |
| Tamano del repositorio | 0,3 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura StyleTTS2, un sistema de sintesis de voz neuronal que combina un generador acustico con modelado de estilo y un vocoder, y que en la practica permite controlar la prosodia y el timbre mediante vectores de estilo. La version distribuida aqui esta exportada a ONNX para inferencia portable y se ejecuta a traves de la libreria `phoonnx`, que gestiona la carga del modelo, la seleccion de voces y la sintesis a WAV.

El modelo upstream es `logus2k/kokoro_tts_eu_pt`, del que hereda los pesos y la licencia Apache 2.0. La cadena de procesamiento textual delega en `scriptconv`, que normaliza el texto y lo convierte a fonemas IPA mediante `TugaphonePhonemizer` (del extra `scriptconv[pt-phonemizers]`), apoyado en el fonemizador `tugaphone` para dialectos lusofonos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Sintesis de voz a partir de texto en portugues europeo, variante de Lisboa (pt-PT-x-lisbon).
- Conversion texto-a-fonemas mediante tugaphone en alfabeto IPA, con cobertura de dialectos lusofonos (pt-PT, pt-BR, pt-AO, pt-MZ, pt-TL).
- Modelado de estilo propio de StyleTTS2, que permite variar prosodia y timbre segun el vector de estilo.
- Multiples voces empaquetadas: `logus2k/tts_eu_pt`, `logus2k/tts_eu_pt-am_adam`, `logus2k/tts_eu_pt-pm_alex` y `logus2k/tts_eu_pt-pm_santa`.
- Salida directa a fichero WAV mediante `voice.synthesize_wav`.
- Integracion con el asistente OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Soporte de tool calling / function calling: no aplica (modelo TTS).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingues: limitadas al portugues y sus variantes dialectales.

## Casos de uso

- Asistentes de voz en portugues europeo: el modelo se integra en OVOS mediante `ovos-tts-plugin-phoonnx`, de modo que un asistente domestico puede responder en pt-PT con la variante de Lisboa seleccionando la voz en `mycroft.conf`.
- Lectura de contenidos y articulos: la cadena `scriptconv` + `tugaphone` normaliza el texto y genera fonemas IPA, lo que permite convertir articulos o documentacion a audio con prosodia controlada por el vector de estilo.
- Locucion para audiolibros y narracion: la disponibilidad de varias voces (`am_adam`, `pm_alex`, `pm_santa`) permite asignar timbres distintos a personajes o secciones dentro de una misma produccion.
- Accesibilidad para personas con discapacidad visual: sintesis local en ONNX con un repositorio de 0,3 GB, desplegable en equipos sin GPU dedicada, para leer pantallas o documentos en portugues.
- Generacion de avisos y notificaciones en aplicaciones: la inferencia ONNX y la API de `phoonnx` permiten generar WAV bajo demanda en servicios backend para mensajes cortos en pt-PT.
- Prototipado de interfaces conversacionales en portugues: el modelo sirve para validar flujos de voz en productos dirigidos a Portugal sin depender de APIs comerciales, gracias a la licencia Apache 2.0.
- Investigacion en sintesis de voz lusofona: al estar empaquetado en ONNX y con fonemizador abierto, facilita experimentos de comparacion de dialectos y de control de estilo sobre StyleTTS2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,3 GB y la inferencia es en ONNX, por lo que es probable que funcione en CPU, aunque no se confirma en la documentacion.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; por el tamano del modelo es plausible en GPUs de consumo, pero no hay datos oficiales.
- Opciones de despliegue: libreria `phoonnx` (Python) y plugin `ovos-tts-plugin-phoonnx` para OVOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS ONNX).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/styletts2-pt_pt_x_lisbon-tuga_kokoro | StyleTTS2 | pt-PT-x-lisbon | Apache 2.0 | ONNX | Hugging Face |
| logus2k/kokoro_tts_eu_pt (upstream) | Kokoro / StyleTTS2 (segun model card) | portugues | Apache 2.0 | no disponible | Hugging Face |
| Otros modelos de la coleccion StyleTTS2 de Phoonnx | StyleTTS2 | segun variante | Apache 2.0 | ONNX | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo cubre portugues, y en concreto la variante pt-PT-x-lisbon; no es un modelo multilingue.
- La entrada debe ser texto en portugues que el fonemizador `tugaphone` pueda convertir a IPA; textos con caracteres o idiomas no soportados pueden producir fonemas incorrectos o fallos.
- No se dispone de informacion sobre sesgos de generacion, calidad de voces o comportamiento en dominios especializados (medico, legal, tecnico).
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si puede haber errores de pronunciacion o prosodia en palabras fuera del vocabulario de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la cadena de licencias del upstream `logus2k/kokoro_tts_eu_pt` antes de un despliegue en produccion.
- El modelo depende de la libreria `phoonnx` en version preliminar (`pip install --pre phoonnx`) y del extra `scriptconv[pt-phonemizers]`; la API puede cambiar.
- No hay datos publicos de benchmarks, latencia ni calidad subjetiva (MOS), lo que dificulta una evaluacion objetiva previa a produccion.
- El numero de descargas (174) y de likes (0) es bajo, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/styletts2-pt_pt_x_lisbon-tuga_kokoro
- Modelo upstream: https://huggingface.co/logus2k/kokoro_tts_eu_pt
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Fonemizador tugaphone: https://github.com/TigreGotico/tugaphone
- Coleccion StyleTTS2 de Phoonnx: https://huggingface.co/collections/Phoonnx/styletts2-6af8ea97037f3d7eaf4b89c7
