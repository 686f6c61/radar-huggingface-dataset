# Saystroke/moonshine-base-ja-gguf

## Resumen

Moonshine Base Japanese es un modelo de reconocimiento automático del habla (ASR) para japones, derivado de la familia Moonshine de Moonshine AI y publicado en el Hub por Saystroke como redistribucion en formato GGUF. El modelo original es `UsefulSensors/moonshine-base-ja`, una variante en japones del modelo base de Moonshine, con 61.513.920 parametros de pesos y orientado a transcripcion de audio en local.

Esta ficha corresponde a la conversion a GGUF en cuantizacion Q8_0 (77,5 MB en disco, repositorio de 0,1 GB), pensada para ejecutarse con el runtime `transcribe.cpp` dentro de la aplicacion Saystroke. El caso de uso principal es la transcripcion de grabaciones finalizadas ("transcription after recording") en japones, con inferencia local sin depender de la nube.

Su relevancia practica reside en el tamano reducido (62M de parametros) y en el formato GGUF, que permite ejecutar ASR japones en equipos de consumo, con una tasa de error de caracteres reportada del 11,11% en FLEURS ja segun mediciones upstream. La licencia es la Moonshine Community License, con uso no comercial por defecto y requisitos de registro y elegibilidad para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR de la familia Moonshine; detalles de arquitectura no figuran en la informacion proporcionada) |
| Parametros totales | 61.513.920 (62M) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica publicada en este repositorio) |
| Idiomas soportados | japones (ja) |
| Licencia | moonshine-community-license |
| Formato de pesos | GGUF (`moonshine-base-ja-Q8_0.gguf`), runtime transcribe.cpp |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo: no se especifica si emplea un encoder-decoder transformer, atencion lineal u otra variante, ni se documentan el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron etapas de RLHF/DPO. El modelo se describe como un sistema de reconocimiento automatico del habla (`automatic-speech-recognition` / `speech-to-text`) con 62M de parametros, derivado de `UsefulSensors/moonshine-base-ja`, que a su vez pertenece a la familia Moonshine AI.

La unica innovacion o dato tecnico verificable en la informacion disponible es la redistribucion en GGUF Q8_0 realizada originalmente por Handy (`handy-computer/moonshine-base-ja-gguf`) y redistribuida sin cambios por Saystroke para su uso en `transcribe.cpp`. El fichero Q8_0 publicado incluye el hash SHA-256 `097c88175904208e0f22311212b9d95dee70cd84882a2a4fc04fa3f5a1165654` para verificacion de integridad.

## Capacidades

- Reconocimiento automatico del habla en japones (transcripcion de audio a texto).
- Transcripcion tras la grabacion: el flujo de la aplicacion Saystroke procesa el audio una vez detenida la grabacion y devuelve la transcripcion.
- Inferencia local en el equipo del usuario, sin envio de audio a servicios externos.
- Ejecucion mediante el runtime `transcribe.cpp` y pesos en formato GGUF.
- No se documentan capacidades de traduccion, diarizacion de hablantes, puntuacion o marcas de tiempo.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues: el unico idioma soportado es japones.

## Casos de uso

- Transcripcion de reuniones y notas de voz en japones: el modelo convierte grabaciones finalizadas en texto ejecutandose en local, adecuado para equipos que no pueden subir audio a servicios en la nube por confidencialidad.
- Subtitulado de contenido en japones: a partir de ficheros de audio grabados, generar transcripciones base para subtitulos, con la ventaja de un modelo de 62M y 77,5 MB apto para equipos modestos.
- Asistentes de voz en aplicaciones de escritorio: integracion con Saystroke o con `transcribe.cpp` para dictado y transcripcion en aplicaciones locales en japones.
- Archivado y busqueda de audio: transcripcion por lotes de grabaciones historicas en japones para indexar y buscar contenido, aprovechando el bajo coste computacional del modelo.
- Prototipado de sistemas ASR en investigacion: base pequena y cuantizada para experimentar con pipelines de reconocimiento del habla en japones antes de escalar a modelos mayores.
- Transcripcion en entornos con recursos limitados: portatiles o equipos sin GPU dedicada, dado el tamano reducido del fichero GGUF y la posibilidad de ejecucion en CPU mediante `transcribe.cpp`.
- Evaluacion comparativa de cuantizaciones: punto de partida para medir degradacion de calidad frente al modelo original `UsefulSensors/moonshine-base-ja`.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible corresponden a la tasa de error de caracteres (CER) en FLEURS japones para esta cuantizacion, segun mediciones upstream; Saystroke indica que no las ha reproducido de forma independiente.

| Evaluacion | Error de caracteres (CER) |
|---|---:|
| FLEURS · ja | 11,11% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no aplican al ser un modelo ASR.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el fichero Q8_0 ocupa 77,5 MB, por lo que el modelo cabe en cualquier GPU de consumo y, en la practica, se recomienda anadir memoria adicional para el motor (`transcribe.cpp`) y los buffers de audio.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer actual (por ejemplo, RTX 3060 o superior) es suficiente.
- Cabe en GPU de consumo: si, dado el tamano de 77,5 MB en Q8_0; tambien es viable en CPU.
- Opciones de despliegue: `transcribe.cpp` (runtime indicado por el autor), aplicacion Saystroke; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moonshine Base Japanese (Q8_0 GGUF, esta ficha) | 62M | no disponible | CER 11,11% en FLEURS ja (upstream) | Moonshine Community License | Hugging Face (Saystroke) |
| UsefulSensors/moonshine-base-ja (original) | 62M | no disponible | no disponible en la informacion | no disponible (modelo base) | Hugging Face |
| handy-computer/moonshine-base-ja-gguf | 62M | no disponible | misma medicion upstream (CES 11,11% FLEURS ja) | no disponible en la informacion | Hugging Face |

No se dispone de datos en la informacion proporcionada sobre otros modelos ASR japoneses (por ejemplo, Whisper u otras alternativas) para realizar una comparativa cuantitativa. Esta version de Saystroke se diferencia de las anteriores por ser una redistribucion sin cambios del GGUF de Handy.

## Limitaciones y advertencias

- Licencia: Moonshine Community License, distinta de la licencia MIT de la aplicacion Saystroke. El uso comercial requiere cumplir requisitos de registro y elegibilidad; por defecto la distribucion es para uso no comercial.
- Reproducibilidad de metricas: el CER del 11,11% en FLEURS ja procede de mediciones upstream y Saystroke no lo ha reproducido de forma independiente.
- Idioma: solo soporta japones; no hay soporte documentado de otros idiomas.
- Alcance funcional: unicamente reconocimiento del habla; no se documentan diarizacion, puntuacion, marcas de tiempo ni traduccion.
- Riesgo de alucinacion y errores de transcripcion: no se documentan tasas de omision o insercion; se desconoce el comportamiento con audio ruidoso o acentos no representados en el entrenamiento.
- Arquitectura y datos de entrenamiento no documentados: no se conocen la composicion del dataset ni posibles sesgos asociados.
- Integridad: el fichero Q8_0 incluye un SHA-256 publicado; se recomienda verificarlo antes de su uso en produccion.
- Rendimiento en produccion: no hay datos de latencia ni throughput publicados, por lo que es necesario medirlos en el entorno objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saystroke/moonshine-base-ja-gguf
- Descarga directa del GGUF: https://huggingface.co/Saystroke/moonshine-base-ja-gguf/resolve/main/moonshine-base-ja-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/moonshine-base-ja-gguf/blob/main/LICENSE
- Creditos (NOTICE): https://huggingface.co/Saystroke/moonshine-base-ja-gguf/blob/main/NOTICE
- Modelo original: https://huggingface.co/UsefulSensors/moonshine-base-ja
- Conversion GGUF de Handy y mediciones upstream: https://huggingface.co/handy-computer/moonshine-base-ja-gguf/blob/1674f5f93b7655000951d25d496dcfac947b3968/README.md
- Catalogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
- Perfil de Saystroke: https://huggingface.co/Saystroke
