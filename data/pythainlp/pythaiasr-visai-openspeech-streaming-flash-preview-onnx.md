# pythainlp/pythaiasr-visai-openspeech-streaming-flash-preview-onnx

## Resumen

PyThaiASR VisAI OpenSpeech Streaming Flash Preview ONNX es un modelo de reconocimiento automatico del habla (ASR) distribuido por el equipo PyThaiNLP, que adapta y exporta a ONNX el modelo base VISAI-AI/visai-openspeech-streaming-flash-preview. Su proposito es ofrecer transcripcion de voz en tiempo real (streaming) con soporte para tailandes (th), ingles (en) y chino (zh), empaquetado en un formato optimizado para inferencia en produccion sin depender de frameworks de deep learning pesados.

El modelo se publica bajo licencia CC-BY-SA 4.0, lo que condiciona su uso comercial a la atribucion y a la redistribucion bajo la misma licencia. El repositorio ocupa 5,9 GB, un tamano coherente con pesos exportados en precision completa o semi-precision junto con ficheros auxiliares de tokenizacion y configuracion de ONNX.

Por su enfoque streaming y su caracter multilingue centrado en tailandes, resulta relevante para aplicaciones de subtitulado en directo, asistentes de voz y transcripcion de reuniones en entornos del sudeste asiatico. La ficha se elabora a partir de la informacion disponible en Hugging Face; no se han publicado detalles de arquitectura interna, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR de streaming; arquitectura interna no documentada en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportacion a ONNX; precisiones concretas no documentadas) |
| Idiomas soportados | tailandes (th), ingles (en), chino (zh) |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base VISAI-AI/visai-openspeech-streaming-flash-preview. Por el nombre y la etiqueta de pipeline (automatic-speech-recognition) se trata de un modelo ASR orientado a streaming, es decir, disenado para emitir transcripciones parciales de forma incremental a medida que llega el audio, en lugar de procesar la utterance completa antes de responder. Esta version concreta es una exportacion ONNX realizada por PyThaiNLP, que preserva los pesos del modelo base y los adapta al runtime ONNX.

No se han publicado en la informacion proporcionada el numero de tokens de audio utilizados en el entrenamiento, la composicion del dataset, ni si hubo etapas de ajuste supervisado, RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como atencion lineal, decodificacion especulativa o mecanismos de chunking con memoria de contexto. Cualquier afirmacion al respecto requeriria consultar la model card del modelo base.

## Capacidades

- Reconocimiento automatico del habla en modo streaming, con emision incremental de transcripciones.
- Soporte multilingue para tailandes, ingles y chino.
- Transcripcion de audio a texto sin necesidad de infraestructura de deep learning completa, gracias al formato ONNX.
- Integracion con la libreria pythaiasr, orientada al ecosistema de procesamiento de lenguaje tailandes.
- Capacidad de ejecucion en runtimes ONNX (ONNX Runtime), lo que facilita despliegues ligeros.
- No consta soporte de tool calling, function calling ni comportamiento agentico: es un modelo puramente ASR.
- No consta modo de razonamiento, vision ni audio generativo; la entrada es audio y la salida es texto.

## Casos de uso

- Subtitulado en directo de emisiones de television o streaming: el modo streaming permite generar subtitulos parciales con baja latencia en tailandes, ingles o chino, adecuado para retransmisiones en las que el retardo debe ser minimo.
- Transcripcion de reuniones y videoconferencias: el modelo puede procesar el audio por fragmentos y producir actas o resumenes posteriores, con la ventaja de cubrir conversaciones que mezclan tailandes e ingles.
- Atencion al cliente por voz en Tailandia: integrado en un pipeline de telefonia, transcribe las llamadas en tiempo real para alimentar un sistema de analisis o de enrutamiento, aprovechando el soporte nativo de tailandes.
- Generacion de subtitulos para plataformas de video: permite transcribir contenido en lote y generar ficheros de subtitulos en los tres idiomas soportados, con la posibilidad de ejecutar el modelo en ONNX Runtime sobre CPU.
- Asistentes de voz y comandos hablados: la salida incremental del modo streaming permite activar respuestas antes de que el usuario termine la frase, util en dispositivos con recursos limitados.
- Investigacion en procesamiento de habla tailandes: sirve como referencia reproducible en ONNX para comparar tecnicas de ASR y para experimentar con la libreria pythaiasr.
- Accesibilidad: transcripcion en vivo de clases o charlas para personas con discapacidad auditiva, con despliegue en servidores modestos gracias al formato ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio ocupa 5,9 GB, por lo que los pesos en precision completa o semi-precision requieren del orden de varios GB de memoria, aunque la exportacion ONNX puede ejecutarse en CPU.
- GPU recomendadas: no documentadas. Por el tamano del repositorio, una GPU consumer con 8-12 GB de VRAM (por ejemplo, RTX 3060, RTX 4070) seria suficiente para cargar los pesos, si bien no hay confirmacion oficial.
- Cabe en GPU consumer: probablemente si, dado el tamano del repositorio, pero no confirmado.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integracion con la libreria pythaiasr. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| pythaiasr-visai-openspeech-streaming-flash-preview-onnx | no disponible | no disponible | th, en, zh | CC-BY-SA 4.0 | ONNX |
| Whisper (OpenAI) | 39M-1550M segun variante | 30 s de audio por ventana | multilingue (99 idiomas) | MIT | safetensors, GGUF, ONNX |
| VISAI-AI/visai-openspeech-streaming-flash-preview | no disponible | no disponible | th, en, zh | no disponible | no disponible |

La comparativa con Whisper es la referencia natural para ASR multilingue, aunque Whisper no esta optimizado para streaming nativo. El modelo base de VISAI-AI es la alternativa directa sin exportacion ONNX. No se dispone de datos de rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo; al estar entrenado presumiblemente con datos de habla, puede presentar sesgos dialectales o de acento no documentados.
- Riesgo de alucinacion en pasajes de audio con ruido, silencios o solapamiento de voces, comun en modelos ASR.
- La cobertura se limita a tailandes, ingles y chino; otros idiomas no estan soportados.
- Licencia CC-BY-SA 4.0: el uso comercial exige atribucion y que las obras derivadas se distribuyan bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- Al ser una exportacion ONNX de un modelo base, cualquier limitacion del modelo original se hereda; conviene revisar la model card del modelo base.
- No hay informacion sobre latencia, throughput ni rendimiento en produccion, por lo que se recomienda validar en el entorno objetivo antes de desplegar.
- El modelo es exclusivamente ASR; no ofrece traduccion, diarizacion de hablantes ni puntuacion garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/pythainlp/pythaiasr-visai-openspeech-streaming-flash-preview-onnx
- Modelo base: https://huggingface.co/VISAI-AI/visai-openspeech-streaming-flash-preview
- PyThaiNLP (organizacion): https://huggingface.co/pythainlp
