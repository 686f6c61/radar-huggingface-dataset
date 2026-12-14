# OpenVoiceOS/wakehubert-wakewords

## Resumen

OpenVoiceOS/wakehubert-wakewords es una coleccion de modelos ONNX de deteccion de palabras de activacion (wake words) para asistentes de voz, desarrollada por OpenVoiceOS y entrenada con la herramienta wakeforge. Cada modelo es un pequeno clasificador GRU que consume caracteristicas acusticas extraidas por WakeHuBERT tiny, un extractor de caracteristicas de voz de 0,64 millones de parametros destilado de HuBERT-base. El modelo puntua la ultima ventana de 1,5 segundos de audio (75 tramas de caracteristicas) y emite un logit cuya sigmoid representa la probabilidad de que la ventana contenga la palabra de activacion.

El repositorio agrupa un fichero ONNX por palabra bajo el directorio `models/`, acompanado de un `models.json` que documenta la palabra, el featurizer, la calibracion, el umbral por defecto, el SHA-256 y los resultados medidos de cada modelo. Los metadatos ONNX de cada fichero replican estos datos (palabra, featurizer preentrenado, umbral por defecto, numero de tramas de ventana, licencia, datos de entrenamiento y parametros de calibracion). La coleccion cubre palabras en ingles (jarvis, alexa, hey jarvis, hey marvin, home assistant, okay nabu, hello nabu, hey chatterbox, hey floyd, hey rhasspy, hey robin, marvin, sheila, stop, android, hey computer, hey k9, hey scout, wake up, hey ziggy, hey potato, hey stemcom, computer, hey mycroft) y tambien en espanol (despierta), aleman (aufwachen), neerlandes (wakker worden) e italiano (sveglia).

Su relevancia actual reside en que ofrece deteccion de wake words lista para produccion, ejecutable localmente en el navegador o en dispositivos de borde, con cuantizacion int8 y un featurizer causal que permite inferencia en streaming por bloques de 80 ms. Esto lo hace adecuado para asistentes de voz embebidos, domotica y aplicaciones de privacidad estricta donde el audio no debe salir del dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador GRU sobre caracteristicas de WakeHuBERT tiny (extractor destilado de HuBERT-base) |
| Parametros totales | No disponible para el clasificador; featurizer base de 0,64 M de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 1,5 s de audio (75 tramas de caracteristicas) |
| Tipos de cuantizacion | int8 (mayoria de modelos); float32 (modelo `wakehubert_computer`) |
| Idiomas soportados | Ingles, espanol, aleman, neerlandes, italiano |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Cada modelo de la coleccion es un clasificador GRU compacto que opera sobre las caracteristicas producidas por WakeHuBERT tiny, un extractor de caracteristicas de voz de 0,64 M de parametros destilado de HuBERT-base. El clasificador recibe 75 tramas de caracteristicas correspondientes a la ultima ventana de 1,5 s de audio y produce un unico logit; la sigmoid de ese logit es la probabilidad de que la ventana contenga la palabra de activacion. Los modelos calibrados incluyen parametros de calibracion (`calib_a` y `calib_b`) que ajustan el umbral por defecto a cada palabra.

El entrenamiento se realizo con wakeforge sobre un conjunto de datasets sinteticos de wake words alojados en TigreGotico (por ejemplo, `synthetic-wakeword-jarvis`, `synthetic-wakeword-alexa`, `synthetic-wakeword-ok_nabu`, `synthetic-wakeword-despierta`, `synthetic-wakeword-aufwachen`, entre otros), complementados con un dataset de audio que no contiene wake words (`not-wake-words-speech-en`) para ejemplos negativos. La innovacion tecnica destacable es la variante streaming: el dispositivo ejecuta el featurizer como un grafo con estado (`wakehubert_int8_stream.onnx`, revision `343b26ea`) que conserva el pasado de cada capa causal entre bloques de 80 ms y calcula solo las 4 tramas nuevas, igualando las tramas del flujo completo featurizado de una vez. Los modelos `_streaming` se entrenan especificamente sobre estas caracteristicas para evitar la perdida de recall que sufren los modelos estandar al refeaturizar la ventana completa en cada bloque.

## Capacidades

- Deteccion de palabras de activacion (keyword spotting) binaria sobre audio en tiempo real: emite una probabilidad calibrada por ventana de 1,5 s.
- Soporte multilingue: palabras en ingles, espanol (`despierta`), aleman (`aufwachen`), neerlandes (`wakker worden`) e italiano (`sveglia`).
- Inferencia en streaming por bloques de 80 ms con el featurizer causal stateful, disenada para dispositivos de borde.
- Ejecucion local en navegador mediante ONNX Runtime Web (Space de demostracion con microfono y fichero subido).
- Umbrales por defecto calibrados por palabra (por ejemplo, 0,57 para `jarvis`, 0,44 para `alexa`, 0,05 para `hey robin`), ajustables por el integrador.
- Metadatos ONNX autocontenidos (palabra, featurizer, umbral, ventana, licencia, datos de entrenamiento) que facilitan el descubrimiento y la validacion automatica de modelos.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes: es exclusivamente un clasificador de audio.

## Casos de uso

- Asistentes de voz embebidos en dispositivos de borde: el modelo clasifica ventanas de 1,5 s con un featurizer de 0,64 M de parametros y cuantizacion int8, lo que permite ejecutarlo en microcontroladores o SBC sin enviar audio a la nube.
- Domotica y activacion de rutinas: palabras como `home assistant`, `okay nabu` o `hello nabu` permiten despertar automatizaciones locales en Home Assistant u otros sistemas domoticos, con umbrales calibrados para reducir falsos positivos.
- Deteccion de comandos de parada (`stop`, `wake up`): integrable en reproductores o asistentes para interrumpir la reproduccion o cancelar una accion mediante voz, con umbrales bajos (0,14 para `stop`) que priorizan la sensibilidad.
- Aplicaciones de privacidad estricta: al ejecutarse en el navegador via ONNX Runtime Web o en local, el audio nunca abandona el dispositivo, lo que encaja en entornos sanitarios, legales o industriales con requisitos de confidencialidad.
- Personalizacion de asistentes por marca o producto: la coleccion incluye palabras como `hey stemcom`, `hey k9`, `hey scout` o `hey ziggy`, pensadas para integrarse en productos concretos sin reentrenar el featurizer.
- Asistentes multilingues en Europa: las variantes en espanol, aleman, neerlandes e italiano permiten desplegar un mismo pipeline de deteccion en varios mercados con umbrales especificos por idioma.
- Investigacion en keyword spotting: el repositorio documenta resultados medidos, calibracion y SHA-256 por modelo, lo que facilita la reproducibilidad y la comparacion de tecnicas de cuantizacion y streaming.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio indica que `models.json` incluye "measured results" por modelo, pero los valores concretos no se detallan en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: minima; el featurizer tiene 0,64 M de parametros y los clasificadores GRU son de tamano reducido, con pesos int8 en la mayoria de variantes.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, RTX 4090) es sobredimensionada para este modelo.
- Cabe en GPU consumer y en dispositivos de borde (SBC, microcontroladores con runtime ONNX); el modelo base esta pensado para ejecucion local.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web para navegador), integracion con OpenVoiceOS y pipelines de wakeforge; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el diseno streaming procesa bloques de 80 ms y calcula solo 4 tramas nuevas por bloque.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| OpenVoiceOS/wakehubert-wakewords | Featurizer de 0,64 M + GRU | Ventana de 1,5 s (75 tramas) | en, es, de, nl, it | Apache 2.0 | ONNX |
| TigreGotico/wakehubert-tiny | 0,64 M (featurizer) | No aplica (extractor) | No disponible | No disponible en la informacion | ONNX |
| Alternativas comerciales de wake word (Alexa, Google) | No disponible | No disponible | Multiples | Propietaria | No disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es exclusivamente un clasificador de wake words; no genera texto ni realiza tareas de razonamiento, codigo o vision.
- Los modelos estandar refeaturizan la ventana completa de 1,5 s en cada bloque y pierden recall sobre caracteristicas en streaming; para ese escenario deben usarse las variantes `_streaming`.
- Los umbrales por defecto estan calibrados por palabra y pueden no transferirse bien a dominios acusticos distintos (ruido de fondo, microfonos, acentos); se recomienda revalidarlos en produccion.
- El entrenamiento se basa en datasets sinteticos de wake words, lo que puede introducir sesgos hacia las condiciones de sintesis y limitar la generalizacion a voces reales diversas.
- Riesgo de falsos positivos y falsos negativos inherente a la deteccion binaria; el umbral debe ajustarse segun el coste relativo de cada error.
- La cobertura linguistica se limita a las palabras incluidas (en, es, de, nl, it); no hay soporte para otras lenguas ni para palabras arbitrarias sin reentrenar.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y la atribucion correspondiente.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVoiceOS/wakehubert-wakewords
- Modelo base (featurizer): https://huggingface.co/TigreGotico/wakehubert-tiny
- Revision del grafo streaming: `343b26ea` en TigreGotico/wakehubert-tiny
- Herramienta de entrenamiento wakeforge: https://github.com/TigreGotico/wakeforge
- OpenVoiceOS: https://openvoiceos.org
- Space de demostracion: https://huggingface.co/spaces/OpenVoiceOS/wakehubert-wakewords-space
