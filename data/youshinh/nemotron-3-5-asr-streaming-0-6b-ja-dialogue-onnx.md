# youshinh/nemotron-3.5-asr-streaming-0.6b-ja-dialogue-onnx

## Resumen

Este repositorio contiene una exportación a ONNX con cuantización INT8 del modelo de reconocimiento automático del habla (ASR) `dena-ai/nemotron-3.5-asr-streaming-0.6b-ja-dialogue`, preparada específicamente para su uso con la librería sherpa-onnx. El modelo original lo desarrolla dena-ai y está especializado en diálogo hablado en japonés, con una arquitectura de streaming que permite transcripción incremental con un tamaño de bloque (chunk) de 560 ms. El autor de esta exportación es youshinh.

El modelo resuelve el problema de la transcripción de voz en tiempo real para japonés conversacional, un dominio donde los ASR genéricos suelen degradarse por la informalidad, los solapamientos y las particularidades del habla espontánea. Con aproximadamente 0,6 mil millones de parámetros, se sitúa en la gama ligera, lo que facilita el despliegue en entornos con recursos limitados.

La relevancia de esta ficha radica en que ofrece un artefacto listo para producción (formato ONNX INT8, integrable en sherpa-onnx) que evita al desarrollador tener que exportar y cuantizar el modelo original. El repositorio ocupa 0,5 GB y se distribuye bajo la licencia OpenMDW 1.1, la misma que el modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR streaming basada en NeMo (encoder, decoder y joiner), exportada a ONNX |
| Parametros totales | aproximadamente 0,6 mil millones (0.6b, segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (procesa audio en bloques de 560 ms) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | japones (ja) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx) y tokens.txt |

## Arquitectura y entrenamiento

El modelo original sigue el esquema típico de ASR streaming de NVIDIA NeMo: un encoder que procesa el audio por bloques, un decoder que modela la secuencia de tokens y un joiner que combina ambas representaciones para la decodificación. Esta exportación mantiene esa estructura en tres ficheros ONNX independientes, cuantizados a INT8, con un tamaño de bloque de 560 ms configurado mediante el script `export_onnx.py --chunk-size-ms 560` del repositorio k2-fsa/sherpa-onnx.

No se dispone de información sobre el número de horas de audio de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste fino con RLHF o DPO. El modelo base está etiquetado como especializado en diálogo hablado (`spoken-dialogue`), lo que sugiere un entrenamiento orientado a conversación espontánea, pero los detalles concretos no están disponibles en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla en japonés con salida incremental (streaming).
- Procesamiento por bloques de 560 ms, adecuado para transcripción en tiempo real.
- Especialización en diálogo hablado, con presumible mejor manejo de habla informal y conversacional que un ASR genérico.
- Ejecución mediante sherpa-onnx, lo que permite integración en aplicaciones nativas y embebidas.
- Cuantización INT8 para reducir requisitos de memoria y cómputo.
- No se documentan capacidades de traducción, diarización, puntuación automática ni detección de idioma.
- No se documenta soporte de tool calling ni de agentes; es un modelo puramente ASR.

## Casos de uso

- Transcripción de reuniones en japonés en tiempo real: el modo streaming con bloques de 560 ms permite mostrar subtítulos conforme se habla, integrándose en herramientas de videoconferencia.
- Subtitulado de vídeo y retransmisiones: al ser un modelo ligero (0,6b) y cuantizado a INT8, puede ejecutarse en servidores modestos o incluso en dispositivos locales para generar subtítulos en directo.
- Asistentes de voz para atención al cliente: la especialización en diálogo hablado lo hace adecuado para transcribir interacciones telefónicas o de mostrador en japonés antes de pasarlas a un sistema de análisis.
- Actas automáticas de conversaciones: combinado con un modelo de lenguaje, puede alimentar pipelines de resumen de reuniones o llamadas en japonés.
- Accesibilidad para personas con discapacidad auditiva: transcripción en vivo de conversaciones presenciales o remotas en japonés mediante una aplicación de escritorio o móvil con sherpa-onnx.
- Investigación en lingüística conversacional: permite generar transcripciones etiquetadas por tiempo de corpus de habla espontánea japonesa para análisis posteriores.
- Integración en dispositivos embebidos: el formato ONNX INT8 y el reducido tamaño del repositorio (0,5 GB) facilitan su despliegue en hardware con recursos limitados, como sistemas de kiosco o grabadoras inteligentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 0,6b en INT8, la huella de memoria es reducida; una estimación conservadora sitúa el uso en torno a 1-2 GB, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente, e incluso la inferencia en CPU es viable con sherpa-onnx.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de GPU consumer actuales, aunque no hay datos oficiales de consumo.
- Opciones de despliegue: sherpa-onnx (librería principal), con los ficheros ONNX y tokens.txt incluidos en el ZIP. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para este artefacto.
- Latencia y throughput estimados: no disponibles. El tamaño de bloque de 560 ms condiciona la latencia mínima de salida parcial.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa con alternativas concretas de la misma categoría (ASR streaming en japonés). Los datos de benchmarks, requisitos y rendimiento de modelos comparables no están incluidos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta japonés; no se documentan otros idiomas.
- Es un modelo especializado en diálogo hablado; su rendimiento en otros dominios (lectura de textos, discursos formales, audio con ruido) no está documentado.
- La cuantización INT8 puede introducir una ligera pérdida de precisión respecto al modelo original en punto flotante; no se cuantifica esa degradación.
- La licencia OpenMDW 1.1 debe revisarse antes de uso comercial; no se detallan aquí sus términos concretos.
- No se documentan sesgos específicos, pero al ser un modelo entrenado en japonés conversacional puede reflejar sesgos presentes en los datos de entrenamiento.
- Riesgo de alucinación en la transcripción: como todo ASR, puede generar texto plausible en segmentos de audio ambiguos o ruidosos.
- La latencia mínima de salida está ligada al bloque de 560 ms; para aplicaciones que requieran menor latencia habría que valorar otras configuraciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado recientemente; no hay evidencia de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/youshinh/nemotron-3.5-asr-streaming-0.6b-ja-dialogue-onnx
- Modelo base: https://huggingface.co/dena-ai/nemotron-3.5-asr-streaming-0.6b-ja-dialogue
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Repositorio sherpa-onnx (scripts de exportación): https://github.com/k2-fsa/sherpa-onnx
