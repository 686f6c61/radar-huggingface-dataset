# reclusive908/pathumma-asr-rnnt-0.6b-web

## Resumen

Pathumma-asr-rnnt-0.6b-web es una exportación a ONNX del modelo de reconocimiento automático del habla nectec/Pathumma-asr-rnnt-0.6b, desarrollado originalmente por NECTEC (Centro Nacional de Electrónica y Tecnología Informática de Tailandia). El modelo base es un transductor FastConformer con arquitectura RNNT (Recurrent Neural Network Transducer), diseñado específicamente para el idioma tailandés. Esta versión, publicada por el usuario reclusive908, tiene como objetivo principal permitir la inferencia offline directamente en el navegador mediante onnxruntime-web.

La exportación incluye cuantización de los pesos de las multiplicaciones matriciales (MatMul) a 4 y 8 bits con MatMulNBits (bloque de 32), lo que reduce significativamente el tamaño del repositorio hasta 1,2 GB y facilita su ejecución en entornos con recursos limitados, como un navegador web. La decodificación greedy se ejecuta en JavaScript, mientras que el encoder, el decodificador LSTM y el joiner se ejecutan como grafos ONNX independientes.

Este modelo es relevante para desarrolladores que necesiten integrar transcripción de voz en tailandés en aplicaciones web sin depender de servicios en la nube ni de conectividad, usando una licencia permisiva CC-BY-4.0. El proyecto asociado, ProfWhisper, es el cliente web que motiva esta exportación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer transducer (RNNT), encoder + prediction network LSTM + joiner |
| Parametros totales | 0,6 mil millones (aproximado, según nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de entrada variable a 16 kHz) |
| Tipos de cuantizacion | 4 bits y 8 bits (MatMulNBits, bloque 32) para pesos MatMul del encoder |
| Idiomas soportados | tailandés (th) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder_q4.onnx, encoder_q8.onnx, decoder.onnx, joiner.onnx) + vocab.json |

## Arquitectura y entrenamiento

El modelo base es un transductor FastConformer, una variante de Conformer optimizada para eficiencia computacional en tareas de reconocimiento de voz. La arquitectura se compone de tres módulos: un encoder que procesa características mel a 16 kHz y produce representaciones de frames, una red de predicción basada en LSTM que modela la secuencia de tokens de salida, y un joiner que combina las salidas del encoder y del decodificador para generar logits sobre el vocabulario. La exportación ONNX separa estos tres componentes en grafos independientes, donde el encoder incluye el front-end mel y la proyección del joint encoder.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La model card de esta exportación no detalla el proceso de entrenamiento del modelo base. La innovación técnica destacable de esta versión es la cuantización MatMulNBits a 4 y 8 bits con bloque de 32, que permite reducir el tamaño de los pesos y ejecutar el modelo en el navegador con onnxruntime-web, junto con una decodificación greedy implementada en JavaScript.

## Capacidades

- Reconocimiento automático del habla (ASR) en tailandés, transcribiendo audio a texto.
- Procesamiento de audio de entrada a 16 kHz con longitud variable de muestras.
- Ejecución offline en el navegador mediante onnxruntime-web, sin necesidad de servidor.
- Decodificación greedy en JavaScript sobre los logits generados por el joiner.
- Soporte de vocabulario SentencePiece para la tokenización y decodificación.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio adicional) más allá del ASR.
- Capacidad multilingüe limitada al tailandés; no se indica soporte de otros idiomas.

## Casos de uso

- Transcripción de voz en aplicaciones web offline: el modelo se integra con onnxruntime-web para transcribir audio en tailandés directamente en el navegador, sin enviar datos a un servidor, lo que es adecuado para aplicaciones de privacidad y entornos sin conectividad.
- Subtitulado automático de vídeos o reuniones en tailandés: el encoder procesa audio a 16 kHz y genera transcripciones que pueden sincronizarse con el contenido multimedia en una interfaz web.
- Asistentes de voz para personas con discapacidad auditiva: la transcripción en tiempo real en el navegador permite mostrar el texto de una conversación sin depender de servicios externos.
- Herramientas de accesibilidad en kioscos o terminales: al ejecutarse en el navegador con cuantización 4/8 bits, el modelo puede desplegarse en dispositivos con recursos limitados para dictado por voz en tailandés.
- Aplicaciones educativas de aprendizaje de idiomas: los estudiantes pueden practicar la pronunciación en tailandés y obtener una transcripción local para comparar con el texto esperado.
- Procesamiento de notas de voz en aplicaciones de mensajería: la transcripción offline en el cliente evita el coste de infraestructura de ASR en la nube y protege la privacidad del usuario.
- Integración en pipelines de análisis de audio en el navegador: el modelo puede formar parte de una aplicación de análisis de llamadas o entrevistas, generando texto para búsqueda y resumen posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,2 GB, lo que sugiere que la cuantización 4 bits reduce el peso del encoder a una fracción de ese tamaño, pero no se proporcionan cifras exactas de memoria.
- GPU recomendadas: no disponible. El modelo está diseñado para ejecutarse en el navegador con onnxruntime-web, lo que implica uso de CPU o GPU del cliente mediante WebGPU/WebGL, sin requisitos de GPU de servidor especificados.
- Si cabe en consumer GPU: el modelo está pensado para ejecutarse en el navegador, por lo que debería caber en la mayoría de equipos de consumo, pero no se confirma ni se detalla.
- Opciones de despliegue: onnxruntime-web (navegador), con los archivos ONNX proporcionados. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pathumma-asr-rnnt-0.6b-web (este) | 0,6 B (aprox.) | no disponible | no disponible | CC-BY-4.0 | ONNX en HF |
| nectec/Pathumma-asr-rnnt-0.6b (base) | 0,6 B (aprox.) | no disponible | no disponible | no disponible en la informacion | HF (NeMo) |
| Otros modelos ASR en tailandés | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo está especializado únicamente en tailandés; no soporta otros idiomas.
- Al ser una exportación ONNX cuantizada, puede haber una pérdida de precisión respecto al modelo base en fp32, aunque no se cuantifica.
- La decodificación greedy en JavaScript puede no ser óptima en cuanto a precisión comparada con decodificación con beam search.
- No se han publicado benchmarks que permitan evaluar su rendimiento real en comparación con el modelo original.
- Riesgo de alucinación en la transcripción: como todo modelo ASR, puede generar texto incorrecto en audio con ruido, acentos o vocabulario fuera del dominio.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero se debe conservar la atribución a los autores originales y cumplir los términos de la licencia.
- El modelo está pensado para ejecutarse en el navegador; el rendimiento puede variar según el dispositivo y el navegador, y no se proporcionan garantías de latencia.
- No se documentan sesgos específicos, pero al entrenarse con datos de tailandés podría reflejar sesgos dialectales o de género presentes en el corpus.

## Enlaces

- Hugging Face: https://huggingface.co/reclusive908/pathumma-asr-rnnt-0.6b-web
- Modelo base: https://huggingface.co/nectec/Pathumma-asr-rnnt-0.6b
- Proyecto ProfWhisper: https://github.com/iceman951/profwhisper
- onnxruntime-web: no disponible enlace directo en la información proporcionada.
