# Saystroke/moonshine-tiny-ar-gguf

## Resumen

Moonshine Tiny Arabic es la version en arabe del modelo de reconocimiento automatico del habla (ASR) Moonshine Tiny, desarrollado por Moonshine AI y publicado originalmente por el usuario UsefulSensors en Hugging Face. Esta ficha concreta corresponde a la redistribucion en formato GGUF cuantizado en Q8_0 que hace Saystroke (repo `Saystroke/moonshine-tiny-ar-gguf`), pensada para ejecutarse localmente con el runtime transcribe.cpp dentro de la aplicacion Saystroke.

El modelo resuelve la transcripcion de voz a texto en arabe con un tamano muy reducido: 27 millones de parametros y un fichero GGUF de aproximadamente 35,5 MB en disco. Es relevante porque permite inferencia local en equipos modestos, sin depender de APIs en la nube, lo que facilita casos de uso centrados en privacidad y funcionamiento sin conexion.

La ficha documenta essencialmente una conversion de cuantizacion de un modelo preexistente: no introduce cambios de arquitectura ni reentrenamiento. La distribucion se realiza bajo la Moonshine AI Community License, con uso no comercial por defecto y requisitos de registro y elegibilidad para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Moonshine Tiny, arquitectura concreta no detallada en la informacion disponible) |
| Parametros totales | 27.092.736 (aprox. 27M) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica version publicada en este repo) |
| Idiomas soportados | arabe (codigo `ar`) |
| Licencia | Moonshine AI Community License (uso no comercial por defecto; registro y elegibilidad para uso comercial) |
| Formato de pesos | GGUF (`moonshine-tiny-ar-Q8_0.gguf`) |

Otros datos relevantes del repo: pipeline `automatic-speech-recognition`, runtime `transcribe.cpp`, tamano del repo 0,0 GB (el fichero individual ocupa unos 35,5 MB), SHA-256 del fichero `6fefb5fd1a1bad78f1f2e946996313d5e343c902ddb5c4d42e6e42d2599ca953`.

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Moonshine Tiny Arabic ni los datos de entrenamiento (numero de tokens, composicion del dataset, si hubo RLHF o DPO). Lo unico documentado es que se trata de una conversion a GGUF en cuantizacion Q8_0 realizada por Handy y redistribuida sin cambios por Saystroke a partir de `UsefulSensors/moonshine-tiny-ar`, con un total de 27M de parametros.

Al ser una conversion de cuantizacion, no hay innovaciones tecnicas introducidas en este repo mas alla del propio formato GGUF y su compatibilidad con el runtime transcribe.cpp. Cualquier detalle de arquitectura o proceso de entrenamiento debe consultarse en el modelo original de UsefulSensors o en la documentacion de Moonshine AI.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) en arabe.
- Transcripcion tras grabacion: el flujo previsto en Saystroke es grabar audio y obtener la transcripcion al detener la grabacion.
- Inferencia local en el equipo del usuario mediante transcribe.cpp.
- Funcionamiento sin conexion a la nube (al ser un GGUF local).
- No se documentan capacidades de traduccion, diarizacion de hablantes, puntuacion, marcas de tiempo ni streaming en la informacion disponible.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la propia transcripcion.

## Casos de uso

- Notas de voz personales en arabe: el usuario graba una nota en Saystroke y obtiene la transcripcion en local con un fichero de 35,5 MB, sin enviar audio a servidores externos.
- Aplicaciones de dictado en escritorio para hablantes de arabe: integracion del GGUF con transcribe.cpp permite transcripcion offline con huella de memoria muy reducida.
- Prototipado de pipelines ASR en arabe: util como baseline ligero para comparar cuantizaciones o para validar flujos de audio antes de pasar a modelos mayores.
- Escenarios con requisitos de privacidad: al ejecutarse localmente, el audio no sale del dispositivo, lo que encaja en entornos con datos sensibles siempre que se cumplan los terminos de la licencia.
- Educacion e investigacion no comercial: la licencia comunitaria permite uso no comercial, adecuado para proyectos academicos y pruebas de concepto.
- Integracion en herramientas de accesibilidad de bajo consumo: con 27M de parametros y cuantizacion Q8_0, puede ejecutarse en equipos con recursos limitados para subtitular o transcribir audios cortos en arabe.

## Benchmarks y rendimiento

La unica metrica publicada en la informacion disponible es la tasa de error de palabras (WER) reportada por la fuente upstream (Handy) para esta cuantizacion:

| Evaluacion | WER |
|---|---:|
| FLEURS · ar | 26,7% |

Saystroke indica explicitamente que no ha reproducido de forma independiente estas puntuaciones. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks, y no se dispone de comparaciones cuantitativas con modelos similares.

## Requisitos de hardware

- VRAM estimada: muy baja, en el orden de decenas de MB para los pesos (fichero GGUF de 35,5 MB), mas memoria adicional para el motor transcribe.cpp y los buffers de audio, segun advierte la model card.
- GPU recomendadas: no disponible; por tamano, el modelo no requiere GPU dedicada y puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna e incluso en equipos sin GPU dedicada, ya que el cuello de botella no es la capacidad de computo sino el runtime.
- Opciones de despliegue: transcribe.cpp (runtime previsto por el autor) y, previsiblemente, otros runtimes compatibles con GGUF, aunque la informacion disponible solo menciona transcribe.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saystroke/moonshine-tiny-ar-gguf (esta ficha) | 27M | no disponible | WER 26,7% en FLEURS ar (reportado upstream) | Moonshine AI Community License (no comercial por defecto) | GGUF Q8_0 en Hugging Face |
| UsefulSensors/moonshine-tiny-ar (modelo base) | 27M | no disponible | no disponible en esta ficha | Moonshine AI Community License (segun el repo derivado) | Hugging Face |
| handy-computer/moonshine-tiny-ar-gguf (conversion origen) | 27M | no disponible | WER 26,7% en FLEURS ar | Moonshine AI Community License | Hugging Face |

No se dispone en la informacion proporcionada de datos sobre otros modelos ASR en arabe comparables (por ejemplo, Whisper u otros) que permitan una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La licencia es la Moonshine AI Community License: uso no comercial por defecto; el uso comercial requiere verificar los requisitos de registro y elegibilidad. La licencia del modelo es independiente de la licencia MIT de la aplicacion Saystroke.
- El WER reportado en FLEURS ar es del 26,7%, lo que implica un nivel de errores considerable en transcripcion; conviene evaluar en el dominio concreto antes de usarlo en produccion.
- Solo soporta arabe (`ar`); no se documenta multilingue.
- No se documenta la longitud de contexto ni el maximo de duracion de audio admitido.
- No hay datos sobre sesgos, robustez frente a ruido o acentos, ni sobre alucinaciones del modelo.
- Saystroke no ha reproducido las metricas upstream; la calidad efectiva puede variar con el runtime y el hardware.
- El repo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay evidencia comunitaria de uso en produccion.
- Al ser una conversion de cuantizacion, la calidad puede diferir ligeramente del modelo base en precision completa.

## Enlaces

- Repo GGUF: https://huggingface.co/Saystroke/moonshine-tiny-ar-gguf
- Descarga directa del GGUF: https://huggingface.co/Saystroke/moonshine-tiny-ar-gguf/resolve/main/moonshine-tiny-ar-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/moonshine-tiny-ar-gguf/blob/main/LICENSE
- Credits / NOTICE: https://huggingface.co/Saystroke/moonshine-tiny-ar-gguf/blob/main/NOTICE
- Modelo base (UsefulSensors): https://huggingface.co/UsefulSensors/moonshine-tiny-ar
- Conversion origen (Handy): https://huggingface.co/handy-computer/moonshine-tiny-ar-gguf/blob/797a90bdb410bb11bee3fc44f0e13b79836ca93c/README.md
- Perfil de Saystroke: https://huggingface.co/Saystroke
- Catalogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
