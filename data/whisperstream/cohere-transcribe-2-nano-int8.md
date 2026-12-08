# whisperstream/cohere-transcribe-2-nano-int8

## Resumen

Whisperstream/cohere-transcribe-2-nano-int8 es una exportacion a ONNX Runtime del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0-nano, publicada por el usuario whisperstream para su aplicacion de dictado Whisperstream. El modelo original lo desarrolla Cohere Labs y esta disenado para transcripcion de audio multilingue en 14 idiomas. Esta version concreta no es un modelo nuevo, sino un artefacto de despliegue: los pesos se han convertido a formato ONNX y se han cuantizado dinamicamente a INT8 para ejecutarse en CPU con ONNX Runtime 1.23 o superior.

La relevancia de esta ficha radica en que demuestra un patron de despliegue orientado a eficiencia: un encoder de unos 498 MB, un decoder de unos 143 MB y un preprocesador de apenas 1,2 MB, lo que suma un repositorio de 0,6 GB. Frente a las alternativas basadas en GPU, este empaquetado permite transcripcion local en equipos sin acelerador dedicado, con una huella de memoria muy contenida.

La arquitectura subyacente es de tipo encoder-decoder con atencion cruzada, orientada a ASR, con soporte explicito de cache KV en el decoder y tokens especiales para control de contexto, puntuacion y idioma. La licencia Apache 2.0 del modelo base se mantiene en esta exportacion. No se dispone de informacion publica sobre el numero exacto de parametros del modelo original ni sobre sus datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer para ASR (exportacion ONNX con atencion cruzada apilada y cache KV en el decoder) |
| Parametros totales | no disponible (el repositorio ocupa 0,6 GB en INT8; el recuento del modelo base no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el encoder procesa features log-mel de 128 bandas; la longitud maxima de audio no se especifica) |
| Tipos de cuantizacion | INT8 dinamica en pesos MatMul con escalas por tensor (per-tensor); el preprocesador y el resto de operaciones permanecen en su precision original |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, preprocessor.onnx) mas tokens.txt y build-receipt.json |

## Arquitectura y entrenamiento

La exportacion reproduce un esquema clasico de ASR en tres grafos. El preprocesador convierte una forma de onda mono a 16 kHz de forma (1, L) en features log-mel de forma (1, T, 128) junto con su longitud. El encoder transforma esas features en las matrices cross_k y cross_v de atencion cruzada apilada, ademas de una mascara aditiva cross_bias. El decoder ejecuta un paso de decodificacion con cache KV de autoatencion explicito y devuelve los logits de la ultima posicion junto con la cache actualizada. El vocabulario se distribuye en tokens.txt con piezas byte-fallback del tipo <0xNN>.

El prompt del decoder sigue una secuencia fija de tokens de control: un espacio inicial, el token de inicio de contexto, el de inicio de transcripcion, el de puntuacion, seguido de la variante clean o verbatim, el token de idioma (por ejemplo, el correspondiente a ingles) y decodificacion greedy hasta el token de fin de texto. Esta construccion permite controlar explicitamente el estilo de transcripcion y el idioma de salida.

No se dispone de informacion publica en la documentacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones de decodificacion especulativa. La unica innovacion documentada es la propia cadena de exportacion y cuantizacion, registrada en build-receipt.json con la revision de origen, las versiones de herramientas y los ajustes de cuantizacion.

## Capacidades

- Reconocimiento automatico del habla en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Transcripcion con control de estilo mediante los modos clean y verbatim.
- Control explicito de idioma de salida a traves de tokens de idioma dedicados.
- Soporte de puntuacion mediante el token de control correspondiente en el prompt del decoder.
- Manejo de caracteres fuera del vocabulario principal gracias a las piezas byte-fallback.
- Ejecucion en CPU con ONNX Runtime 1.23 o superior, sin necesidad de GPU.
- Decodificacion incremental con cache KV, adecuada para streaming o dictado por fragmentos.
- No se documentan capacidades de vision, audio mas alla de ASR, tool calling ni razonamiento multi-paso.

## Casos de uso

- Dictado de escritorio: la aplicacion Whisperstream puede transcribir voz a texto en local sobre CPU, sin enviar audio a servicios externos, gracias al empaquetado ONNX de bajo peso.
- Subtitulado offline de reuniones: el modelo permite generar transcripciones de conversaciones grabadas en cualquiera de los 14 idiomas soportados, con la ventaja de que el control de idioma es explicito en el prompt.
- Transcripcion de notas de voz en movil o portatil: con un repositorio de 0,6 GB y cuantizacion INT8, es viable en equipos con recursos limitados y sin acelerador grafico.
- Procesamiento por lotes en servidores sin GPU: un pipeline basado en ONNX Runtime puede procesar grandes volumenes de audio en infraestructura CPU estandar, reduciendo costes de hardware.
- Archivado y busqueda de contenido audiovisual: la transcripcion multilingue permite indexar grabaciones y hacerlas consultables por texto en bibliotecas de medios.
- Accesibilidad: generacion de transcripciones en tiempo real o diferido para personas con discapacidad auditiva, con la ventaja de que el procesamiento local preserva la privacidad del audio.
- Integracion en aplicaciones de terceros: al ser un artefacto ONNX con grafos bien definidos (preprocesador, encoder, decoder), puede embeberse en aplicaciones nativas o web mediante ONNX Runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER, latencia ni throughput, ni comparaciones con otros sistemas de ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica si se ejecuta en CPU; en GPU, el modelo en INT8 ocupa aproximadamente 0,6 GB de pesos, mas las activaciones y la cache KV, por lo que cabria en practicamente cualquier GPU con 2 GB o mas.
- GPU recomendadas: no se especifican; el diseno esta orientado a CPU con ONNX Runtime 1.23 o superior. Cualquier GPU moderna (RTX 4090, A100, H100) podria ejecutarlo si se configura el proveedor de ejecucion correspondiente, pero no es el objetivo del empaquetado.
- Cabe en GPU de consumo: si, con margen amplio, dado el tamano reducido del repositorio (0,6 GB).
- Opciones de despliegue: ONNX Runtime (CPU o con proveedores de ejecucion alternativos), integracion directa en la aplicacion Whisperstream; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a este tipo de artefacto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| whisperstream/cohere-transcribe-2-nano-int8 | no disponible (0,6 GB en INT8) | no disponible | 14 | Apache 2.0 | ONNX INT8 |
| CohereLabs/cohere-transcribe-2.0-nano (base) | no disponible | no disponible | 14 | Apache 2.0 | no disponible en la informacion |
| Whisper (familia de OpenAI) | 39 M a 1,55 G (segun variante) | 30 s de audio por ventana | ~99 idiomas en variantes grandes | MIT | safetensors, GGUF, ONNX en la comunidad |
| Alternativas ASR ONNX de la comunidad | variable | variable | variable | variable | ONNX |

La comparacion con Whisper es orientativa: la familia de OpenAI cubre mas idiomas y cuenta con ecosistema de despliegue maduro, mientras que esta exportacion se centra en 14 idiomas y en una huella INT8 muy reducida. No se dispone de datos de rendimiento para comparar WER entre ambos.

## Limitaciones y advertencias

- El modelo base no documenta en la informacion disponible sus datos de entrenamiento ni sesgos conocidos; es previsible que herede sesgos acusticos y linguisticos de su corpus original.
- Riesgo de alucinacion en pasajes de audio con ruido, silencios prolongados o habla solapada, comun en sistemas ASR.
- Cobertura limitada a 14 idiomas; no se garantiza calidad en idiomas fuera de esa lista ni en variedades dialectales.
- La cuantizacion INT8 dinamica puede introducir una perdida de precision respecto al modelo original; no se han publicado mediciones de esa degradacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de validacion por terceros.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los archivos LICENSE y NOTICE del repositorio y las condiciones del modelo base.
- El prompt del decoder requiere una secuencia de tokens de control especifica; un uso incorrecto de esa secuencia puede degradar la transcripcion.
- No se documentan garantias de latencia ni de comportamiento en produccion a gran escala.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/whisperstream/cohere-transcribe-2-nano-int8
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Revision de origen citada en la model card: 5c711e69110b7a9759876fe2e1ad4d831ab7bdc8
- ONNX Runtime: https://onnxruntime.ai/
