# reclusive908/pruksa-v3-web

## Resumen

pruksa-v3-web es una exportación a ONNX del modelo geniustree/pruksa, un sistema de reconocimiento automático del habla (ASR) basado en la arquitectura NeMo FastConformer con decodificador de tipo transducer. Lo publica el usuario reclusive908 y su propósito es específico: permitir la inferencia offline del modelo directamente en el navegador mediante onnxruntime-web, dentro del proyecto ProfWhisper. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de pesos y grafo orientada al despliegue web.

El modelo trabaja exclusivamente con tailandés (th) y está pensado para transcripción de voz a texto en cliente, sin depender de servidores ni de conexión a internet una vez cargados los ficheros. Para ello separa la red en tres componentes ONNX (encoder, decoder y joiner) y cuantiza los pesos de las multiplicaciones matriciales a 4 y 8 bits, lo que reduce el tamaño del repositorio hasta unos 1,2 GB y facilita su descarga en entornos web.

Su relevancia actual radica en el interés creciente por ejecutar modelos de voz en el propio dispositivo por motivos de privacidad, latencia y coste. Esta ficha describe la exportación tal como está publicada; los detalles de entrenamiento del modelo original corresponden a geniustree/pruksa y no se recogen en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo FastConformer transducer (encoder Conformer + prediction network LSTM + joiner) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio a 16 kHz por ventanas; sin límite documentado) |
| Tipos de cuantizacion | MatMulNBits a 4 bits y 8 bits, bloque de 32 |
| Idiomas soportados | tailandés (th) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (encoder_q4.onnx, encoder_q8.onnx, decoder.onnx, joiner.onnx) + vocab.json |

## Arquitectura y entrenamiento

La exportación reproduce un transducer clásico de NeMo: un encoder FastConformer que consume características mel a 16 kHz y produce representaciones por frame, una red de predicción (decoder) basada en LSTM que mantiene los estados `h` y `c` entre pasos, y un joiner que combina ambas salidas para generar logits sobre el vocabulario. En esta versión web, el front-end mel, el encoder y la proyección del joint encoder se agrupan en un único grafo ONNX (`encoder_q4.onnx` o `encoder_q8.onnx`), mientras que el paso del decoder y el joiner se exportan por separado para poder orquestar la decodificación greedy desde JavaScript. El vocabulario es SentencePiece y se distribuye como `vocab.json`; el id V corresponde al token blank, y en modelos TDT se añaden logits de duración.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste por RLHF o DPO, ya que la model card de esta exportación remite al modelo original. La innovación técnica destacable es la cuantización MatMulNBits a 4 y 8 bits con bloque de 32 aplicada a los pesos de las multiplicaciones matriciales del encoder, junto con la separación en tres grafos que permite ejecutar la decodificación paso a paso en el navegador con onnxruntime-web.

## Capacidades

- Reconocimiento automático del habla en tailandés a partir de audio PCM a 16 kHz.
- Transcripción offline en el navegador mediante onnxruntime-web, sin backend.
- Decodificación greedy implementada en JavaScript sobre los grafos ONNX exportados.
- Dos niveles de cuantización (4 y 8 bits) para ajustar tamaño y calidad.
- Manejo de estados recurrentes LSTM (`h`, `c`) entre pasos de decodificación.
- Soporte de logits de duración en modelos TDT (según la model card).
- No se documentan capacidades de traducción, diarización, puntuación, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripción de voz en el navegador con privacidad: el audio no sale del dispositivo, ya que la inferencia se ejecuta en cliente con onnxruntime-web; adecuado para aplicaciones que manejan datos sensibles.
- Aplicaciones web de dictado en tailandés: integración en editores o formularios que convierten voz a texto sin depender de una API externa.
- Subtitulado local de reuniones o clases: procesamiento por ventanas de audio a 16 kHz con el encoder cuantizado a 8 bits para priorizar calidad.
- Herramientas de accesibilidad: transcripción en tiempo real de conversaciones para usuarios con dificultades auditivas, aprovechando la ejecución local.
- Despliegue en entornos con conectividad limitada: al no requerir servidor, el modelo funciona en escenarios offline una vez cargados los ficheros ONNX.
- Prototipado e investigación en ASR tailandés: los grafos separados (encoder, decoder, joiner) permiten experimentar con la decodificación y comparar las variantes q4 y q8.
- Uso en aplicaciones de escritorio empaquetadas con WebView: reutilización del mismo pipeline ONNX sin infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el despliegue objetivo es en navegador, donde el consumo depende del runtime y del backend (WASM o WebGPU) que seleccione onnxruntime-web.
- Tamaño del repositorio: 1,2 GB, lo que condiciona el tiempo de descarga inicial en cliente.
- GPU recomendadas: no aplica en el escenario objetivo; en servidor podría ejecutarse con onnxruntime sobre CPU o GPU, pero no hay datos de rendimiento publicados.
- Compatibilidad con GPU de consumo: no documentada.
- Opciones de despliegue: onnxruntime-web (objetivo principal), onnxruntime en Python u otros lenguajes; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Contexto |
|---|---|---|---|---|---|
| reclusive908/pruksa-v3-web | FastConformer transducer (ONNX, q4/q8) | th | ONNX | CC BY-SA 4.0 | no disponible |
| geniustree/pruksa | FastConformer transducer (NeMo) | th | NeMo | no disponible en la información | no disponible |
| Whisper (variantes multilingües) | Transformer encoder-decoder | multilingüe, incluye th | safetensors, GGUF, ONNX | MIT | 30 s por ventana |

La comparación con Whisper es orientativa: este último cubre tailandés entre muchos idiomas y cuenta con ecosistema amplio, mientras que pruksa-v3-web está especializado en tailandés y optimizado para navegador. No se dispone de datos de precisión comparada.

## Limitaciones y advertencias

- Solo reconoce tailandés; no se documenta soporte de otros idiomas ni code-switching.
- La cuantización a 4 bits puede degradar la precisión respecto a los pesos originales; conviene validar la variante q8 en producción.
- Al ser una exportación, cualquier sesgo o limitación del modelo original geniustree/pruksa se hereda sin cambios.
- Riesgo de alucinación y errores en audio con ruido, acentos o solapamiento de hablantes; no hay métricas publicadas que lo cuantifiquen.
- La licencia CC BY-SA 4.0 exige atribución y compartir bajo la misma licencia las obras derivadas, lo que puede condicionar el uso comercial.
- El tamaño del repositorio (1,2 GB) puede ser elevado para la carga inicial en navegador.
- No se documentan requisitos mínimos de memoria ni rendimiento en dispositivos móviles.
- La fecha de creación indicada (2026) resulta anómala y conviene verificarla en la página del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reclusive908/pruksa-v3-web
- Modelo base: https://huggingface.co/geniustree/pruksa
- Proyecto ProfWhisper: https://github.com/iceman951/profwhisper
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
