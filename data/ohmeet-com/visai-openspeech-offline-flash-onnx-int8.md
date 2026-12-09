# ohmeet-com/visai-openspeech-offline-flash-onnx-int8

## Resumen

VISAI OpenSpeech Offline Flash es un modelo de reconocimiento automatico del habla (ASR) desarrollado originalmente por VISAI AI. Esta ficha concreta, publicada por ohmeet-com, es una conversion a ONNX con cuantizacion dinamica int8 de los grafos fp32 originales, pensada para ejecutarse en local dentro de OhMeet, una aplicacion macOS de notas de reunion. El modelo resuelve el problema de la transcripcion de voz multilingue sin conexion, con soporte para tailandes, ingles y chino.

La relevancia de esta version radica en su empaquetado: un repositorio de apenas 0,4 GB que contiene los grafos ONNX listos para ONNX Runtime, con pesos int8 en las multiplicaciones matriciales y convoluciones en fp32. No se ha reentrenado ni modificado ningun peso; la unica transformacion es la cuantizacion dinamica aplicada sobre los grafos del modelo base.

La arquitectura subyacente combina un encoder con salida CTC para el modo Flash y un decodificador con atencion cruzada para el modo Normal, con un modulo de alineamiento temporal CTC. No se dispone de datos publicos sobre el numero de parametros, la longitud de contexto ni el volumen de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder CTC (Flash) + decoder con atencion cruzada y alineamiento CTC (Normal); grafos ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamica (pesos de MatMul y embeddings por canal de salida); convoluciones en fp32 |
| Idiomas soportados | tailandes (th), ingles (en), chino (zh) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (encoder5.int8.onnx, cross_kv3.int8.onnx, dec_lean_argmax.int8.onnx, ctc_lp.fp32.onnx, tokenizer.model) |

## Arquitectura y entrenamiento

El modelo base de VISAI AI emplea una arquitectura de dos modos sobre grafos ONNX. El modo Flash lee etiquetas CTC codiciosas directamente del encoder, lo que permite una transcripcion rapida en una sola pasada. El modo Normal divide el decodificador en dos piezas: cross_kv3, que se ejecuta una vez por fragmento de audio, y dec_lean_argmax, por el que pasan el prompt y cada token de texto sin el grafo de prefill. El modulo ctc_lp se encarga de alinear en el tiempo los tokens producidos por el decodificador.

En esta copia concreta no se ha reentrenado ningun peso. La conversion aplica quantize_dynamic de ONNX Runtime 1.32.0 (onnx 1.23.2) sobre los grafos fp32 de VISAI: los pesos de MatMul del encoder y del decodificador pasan a int8 por canal de salida, las convoluciones del encoder se mantienen en fp32 y la proyeccion de salida atada del decodificador se convierte en inicializador para poder cuantizarla tambien. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Reconocimiento automatico del habla en tailandes, ingles y chino.
- Transcripcion offline: los grafos se ejecutan en local sin dependencia de servicios en la nube.
- Dos modos de inferencia: Flash (CTC codicioso, una pasada) y Normal (decodificador con atencion cruzada).
- Alineamiento temporal de tokens mediante el modulo CTC, util para subtitulos sincronizados.
- Ejecucion sobre ONNX Runtime 1.28.2 en macOS, segun el caso de uso declarado por el publicador.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Notas de reunion en local: OhMeet usa estos grafos para transcribir reuniones en macOS sin enviar audio a la nube, gracias al modo Flash para transcripcion rapida y al modo Normal para mayor precision.
- Subtitulado con marcas de tiempo: el modulo ctc_lp alinea los tokens en el tiempo, lo que permite generar subtitulos sincronizados a partir de la transcripcion.
- Transcripcion multilingue de contenido audiovisual: el soporte de tailandes, ingles y chino cubre material grabado en esos idiomas sin necesidad de conexion.
- Procesamiento por lotes en servidores sin GPU dedicada: los grafos int8 reducen el peso del modelo a 0,4 GB y pueden ejecutarse en CPU mediante ONNX Runtime.
- Integracion en aplicaciones de escritorio: el formato ONNX permite incrustar el modelo en apps nativas macOS o Windows con el runtime de Microsoft.
- Archivado y busqueda de audio: la transcripcion offline facilita indexar grabaciones almacenadas localmente sin exponer datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 0,4 GB, por lo que la huella en memoria es reducida y apta para ejecucion en CPU.
- GPU recomendadas: no disponible; el publicador declara ejecucion sobre ONNX Runtime en macOS, sin especificar GPU.
- Compatibilidad con GPU de consumo: probable por el tamano del repositorio, pero no confirmada en la informacion disponible.
- Opciones de despliegue: ONNX Runtime (version 1.28.2 citada por el publicador); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR en ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Solo cubre tailandes, ingles y chino; no se documenta soporte de castellano.
- La cuantizacion int8 puede introducir una perdida de precision frente a los grafos fp32 originales; no se publican metricas de esa degradacion.
- Al ser una copia de terceros, las correcciones y mejoras deben buscarse en el modelo base de VISAI AI, no en este repositorio.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia.
- Riesgo de alucinacion y errores de transcripcion en audio con ruido, acentos no cubiertos o vocabulario tecnico; no se documentan tasas de error.
- No se dispone de informacion sobre sesgos del modelo original.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ohmeet-com/visai-openspeech-offline-flash-onnx-int8
- Modelo base: https://huggingface.co/VISAI-AI/visai-openspeech-offline-flash-preview
- Perfil del autor original: https://huggingface.co/VISAI-AI
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
