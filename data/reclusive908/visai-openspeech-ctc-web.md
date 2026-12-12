# reclusive908/visai-openspeech-ctc-web

## Resumen

visai-openspeech-ctc-web es una version cuantizada del codificador CTC del modelo de reconocimiento automatico del habla VISAI-AI/visai-openspeech-offline-flash-preview, publicada por el usuario reclusive908. El modelo original lo desarrolla VISAI AI y esta orientado a transcripcion de voz en tailandes (codigo de idioma `th`). Esta variante no es un modelo nuevo, sino una conversion a formato ONNX con pesos cuantizados a 4 y 8 bits, pensada para ejecutarse integramente en el navegador mediante onnxruntime-web con los backends WebGPU y WASM.

La relevancia de esta publicacion es practica: empaqueta el codificador CTC en dos ficheros ONNX (uno de 4 bits y otro de 8 bits) con cuantizacion MatMulNBits de bloque 32, e incluye el vocabulario SentencePiece y las constantes de decodificacion necesarias para reconstruir la salida de texto. El repositorio ocupa aproximadamente 0,5 GB, lo que lo hace manejable para descarga desde un cliente web.

El proyecto consumidor es ProfWhisper, una aplicacion que integra este codificador para transcripcion local sin servidor. La licencia es CC BY-SA 4.0, heredada del modelo base, lo que impone condiciones de atribucion y comparticion bajo la misma licencia en obras derivadas. No se dispone de informacion publica sobre arquitectura interna detallada, numero de parametros ni datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador CTC (modo Flash) exportado a ONNX; arquitectura interna no detallada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio variable: `audio` [1, samples] a 16 kHz) |
| Tipos de cuantizacion | 4 bits (q4) y 8 bits (q8), MatMulNBits con bloque 32 |
| Idiomas soportados | tailandes (th) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (`encoder_ctc_q4.onnx`, `encoder_ctc_q8.onnx`), mas `vocab.json` |

## Arquitectura y entrenamiento

El artefacto distribuido es un codificador CTC en formato ONNX derivado del modelo VISAI-AI/visai-openspeech-offline-flash-preview. La model card describe una entrada `audio` con forma [1, samples] muestreada a 16 kHz junto con longitudes `audio_lens`, y una salida compuesta por los identificadores CTC por frame (`ctc_ids`, resultado del argmax por frame) y las longitudes del codificador (`enc_lens`). Esta estructura corresponde a un reconocimiento sin decodificador autorregresivo: la secuencia de texto se obtiene directamente de los picos CTC, lo que simplifica el despliegue en entornos con recursos limitados.

La cuantizacion aplicada afecta unicamente a los pesos de las operaciones MatMul, convertidos a 4 u 8 bits con MatMulNBits y bloque de 32. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base uso RLHF, DPO u otras tecnicas de alineacion. Tampoco se especifica la arquitectura concreta del codificador (tipo transformer, conformer u otra), por lo que estos datos deben considerarse no disponibles.

## Capacidades

- Reconocimiento automatico del habla en tailandes a partir de audio PCM a 16 kHz.
- Decodificacion CTC directa por frame, sin generacion autorregresiva.
- Ejecucion en navegador mediante onnxruntime-web con WebGPU o WASM.
- Dos niveles de cuantizacion (4 y 8 bits) para ajustar el equilibrio entre tamano y precision.
- Entrada de audio de longitud variable mediante el par `audio` / `audio_lens`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de capacidades de vision, audio generativo ni modo thinking.
- Multilingue: no; unicamente tailandes.

## Casos de uso

- Transcripcion de voz en el navegador: el modelo puede procesar audio capturado por el microfono del usuario y devolver texto sin enviar datos a un servidor, gracias a la ejecucion local con onnxruntime-web.
- Subtitulado de reuniones o clases en tailandes: la decodificacion CTC por frame permite generar transcripciones continuas de audio grabado, con la ventaja de que el procesamiento permanece en el dispositivo.
- Aplicaciones de accesibilidad: conversion de voz a texto en tiempo real para personas con dificultades auditivas, usando el fichero de 4 bits para reducir el tiempo de carga en redes lentas.
- Dictado por voz en herramientas web: integracion en editores o formularios que necesiten entrada por voz en tailandes sin depender de una API externa.
- Procesamiento por lotes en cliente: transcripcion de archivos de audio locales dentro de una aplicacion web, seleccionando la variante de 8 bits cuando se priorice la precision sobre el tamano.
- Prototipado e investigacion: comparacion del impacto de la cuantizacion a 4 y 8 bits sobre la calidad de transcripcion en un mismo codificador CTC, sin necesidad de infraestructura de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa aproximadamente 0,5 GB, por lo que la variante de 4 bits deberia ser sustancialmente menor que la de 8 bits.
- GPU recomendadas: no se especifican; el diseno apunta a ejecucion en navegador con WebGPU, lo que abarca GPU integradas y dedicadas de consumo.
- Cabe en GPU de consumo: si, al estar orientado a WebGPU/WASM en el navegador; no se detallan modelos concretos.
- Opciones de despliegue: onnxruntime-web (WebGPU y WASM), integrado en ProfWhisper.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| visai-openspeech-ctc-web | no disponible | audio variable a 16 kHz | sin benchmarks publicados | CC BY-SA 4.0 | Hugging Face (ONNX) |
| VISAI-AI/visai-openspeech-offline-flash-preview | no disponible | no disponible | no disponible | CC BY-SA 4.0 (segun modelo derivado) | Hugging Face |
| Whisper (variantes multilingues) | no disponible en esta ficha | audio de 30 s por ventana | ampliamente evaluado | MIT | multiple |

La comparacion con Whisper se incluye solo como referencia de categoria; no se dispone de datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa rigurosa.

## Limitaciones y advertencias

- El modelo solo reconoce tailandes; no ofrece capacidades multilingues.
- Al ser una cuantizacion a 4 y 8 bits, es previsible cierta perdida de precision respecto al modelo base, aunque no se cuantifica en la informacion disponible.
- No se han publicado benchmarks, por lo que no es posible estimar la tasa de error (WER) ni compararla con alternativas.
- Riesgo de alucinacion y errores de transcripcion inherente a los sistemas CTC, especialmente en audio con ruido o acentos no representados en el entrenamiento.
- La licencia CC BY-SA 4.0 exige atribucion y que las obras derivadas se compartan bajo la misma licencia; conviene revisar las implicaciones antes de un uso comercial.
- El modelo base es una version "preview", lo que sugiere posible inestabilidad o cambios futuros en la version original.
- No se detallan sesgos conocidos ni la composicion del dataset de entrenamiento.
- Depende de onnxruntime-web y de la disponibilidad de WebGPU en el navegador del usuario; en equipos sin soporte se recurre a WASM, con mayor coste de CPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reclusive908/visai-openspeech-ctc-web
- Modelo base: https://huggingface.co/VISAI-AI/visai-openspeech-offline-flash-preview
- Proyecto ProfWhisper: https://github.com/iceman951/profwhisper
