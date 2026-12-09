# ohmeet-com/visai-openspeech-streaming-flash-onnx-int8

## Resumen

VISAI OpenSpeech Streaming Flash (ONNX, int8) es una version cuantizada del modelo de reconocimiento automatico del habla (ASR) desarrollado por VISAI AI, publicada por el integrador ohmeet-com para su uso en OhMeet, una aplicacion de notas de reuniones para macOS. El modelo base es un sistema ASR en streaming que procesa audio por fragmentos y emite transcripciones de forma incremental, lo que lo hace adecuado para dictado en vivo y captura de reuniones en lugar de transcripcion por lotes.

Esta copia concreta no introduce reentrenamiento: parte de los grafos ONNX en fp32 de VISAI y aplica cuantizacion dinamica int8 a los pesos de las capas MatMul del encoder, manteniendo las convoluciones en fp32. El resultado es un repositorio de 0,3 GB que incluye el encoder cuantizado, el frontend de preprocesado de audio y el tokenizer, y que se ejecuta sobre ONNX Runtime.

La relevancia practica esta en que ofrece un pipeline ASR multilingue (tailandes, ingles y chino) en un formato ONNX portable y ligero, con licencia CC BY-SA 4.0, pensado para integrarse en aplicaciones de escritorio sin depender de frameworks de deep learning pesados. La informacion publica sobre arquitectura interna, tamano de parametros y datos de entrenamiento es limitada, por lo que varios campos de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR en streaming; encoder con convoluciones y capas MatMul, frontend acustico separado; decodificacion CTC greedy) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en fragmentos de 1.120 ms con realimentacion de tensores de estado) |
| Tipos de cuantizacion | int8 dinamica (pesos MatMul por canal de salida); convoluciones en fp32 |
| Idiomas soportados | tailandes (th), ingles (en), chino (zh) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (encoder_chunk_c14.int8.onnx, frontend.fp32.onnx, tokenizer.model) |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR en streaming cuya arquitectura interna no se detalla en la informacion disponible. Por los artefactos publicados se deduce una estructura de tres componentes: un frontend acustico en fp32 que transforma el audio de entrada, un encoder por fragmentos (`encoder_chunk_c14`) que mantiene tensores de estado entre bloques para permitir el procesamiento continuo, y un tokenizer que produce etiquetas mediante decodificacion CTC greedy. El flujo de OhMeet alimenta fragmentos de 1.120 ms y realimenta los estados del encoder en cada paso.

No se han publicado en la informacion disponible datos sobre el numero de parametros, el volumen o la composicion del corpus de entrenamiento, ni sobre si se aplicaron tecnicas de ajuste como RLHF o DPO (poco habituales en ASR). La unica transformacion documentada respecto al modelo original es la cuantizacion dinamica int8 de los pesos MatMul mediante `quantize_dynamic` de ONNX Runtime 1.32.0, sin reentrenamiento ni modificacion de pesos mas alla de la conversion numerica.

## Capacidades

- Reconocimiento automatico del habla en streaming: transcripcion incremental por fragmentos de 1.120 ms con realimentacion de estado.
- Soporte multilingue para tailandes, ingles y chino.
- Decodificacion CTC greedy, adecuada para baja latencia en entornos en vivo.
- Ejecucion sobre ONNX Runtime 1.28.2 en macOS dentro de la aplicacion OhMeet.
- Preprocesado de audio incluido como grafo ONNX independiente (frontend en fp32).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio generation ni modo de razonamiento extendido.

## Casos de uso

- Notas de reuniones en macOS: es el caso de uso original; el modelo transcribe audio en fragmentos de 1.120 ms mientras la reunion se desarrolla, permitiendo generar actas casi en tiempo real.
- Dictado por voz en aplicaciones de escritorio: la decodificacion CTC greedy y el bajo peso del paquete (0,3 GB) permiten integrar dictado local sin conexion en editores de texto o herramientas de productividad.
- Subtitulado en vivo de contenido en tailandes, ingles o chino: el procesamiento por fragmentos con estado persistente encaja con la generacion de subtitulos incrementales en retransmisiones o videoconferencias.
- Transcripcion de llamadas de atencion al cliente: permite registrar conversaciones multilingues y derivar texto estructurado para analisis posterior, ejecutandose en infraestructura propia por su formato ONNX portable.
- Investigacion en ASR de bajos recursos: al estar en ONNX e incluir el frontend y el tokenizer por separado, sirve como banco de pruebas para comparar cuantizacion int8 frente a fp32 en calidad de transcripcion.
- Integracion en pipelines de accesibilidad: transcripcion local de audio para personas con dificultades auditivas en aplicaciones de escritorio, sin enviar audio a servicios en la nube.
- Prototipado rapido en entornos sin GPU: al ejecutarse sobre ONNX Runtime, puede desplegarse en CPU para pruebas de concepto de ASR en streaming.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER, latencia ni comparaciones con otros sistemas ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio completo ocupa 0,3 GB, por lo que el modelo cuantizado es muy ligero y probablemente quepa en memoria de CPU o en GPU de gama baja, pero no se documentan cifras.
- GPU recomendadas: no disponible. El formato ONNX Runtime permite ejecucion en CPU y en GPU compatibles con los execution providers de ONNX Runtime.
- Cabe en GPU de consumo: muy probablemente si, dado el tamano del repositorio, aunque no hay confirmacion oficial.
- Opciones de despliegue: ONNX Runtime (version documentada: 1.28.2 en la aplicacion OhMeet; cuantizacion realizada con 1.32.0). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponible. El diseno por fragmentos de 1.120 ms sugiere una latencia de al menos ese orden, pero no se publican mediciones.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos ASR en streaming ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Cobertura linguistica limitada a tailandes, ingles y chino; no se garantiza un comportamiento correcto en otros idiomas.
- La cuantizacion int8 puede degradar la precision de transcripcion respecto al modelo fp32 original; no se publican mediciones de esa perdida.
- Riesgo de alucinacion o transcripcion erronea inherente a los sistemas CTC, especialmente con audio ruidoso o acentos no representados en el entrenamiento.
- No se documentan sesgos conocidos ni la composicion del corpus de entrenamiento, lo que impide evaluar sesgos por dialecto, genero o dominio.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede condicionar la integracion en productos propietarios.
- El modelo se distribuye como copia de terceros (ohmeet-com) del modelo de VISAI AI; la responsabilidad sobre entrenamiento y evaluacion corresponde al autor original.
- No hay informacion sobre el rendimiento en produccion ni sobre el mantenimiento de esta copia concreta (0 descargas y 0 likes en el momento de la consulta).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ohmeet-com/visai-openspeech-streaming-flash-onnx-int8
- Modelo base: https://huggingface.co/VISAI-AI/visai-openspeech-streaming-flash-preview
- Organizacion VISAI AI: https://huggingface.co/VISAI-AI
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
