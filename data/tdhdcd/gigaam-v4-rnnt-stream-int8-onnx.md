# Tdhdcd/gigaam-v4-rnnt-stream-int8-onnx

## Resumen

GigaAM v4 RNN-T stream int8 ONNX es una exportación a formato ONNX del modelo de reconocimiento automático de voz GigaAM v4 de SberDevices (salute-developers), concretamente la variante `v4_rnnt_dynamic` con cabeza `e2e`. El paquete lo publica el usuario Tdhdcd en Hugging Face y contiene los grafos ONNX necesarios para inferencia en streaming de audio en ruso, con pesos cuantizados a int8 en el paso del codificador. No es un modelo nuevo entrenado desde cero, sino una redistribución de los pesos originales de GigaAM bajo la misma licencia MIT.

El modelo resuelve la transcripción de voz en ruso a texto en tiempo real (streaming), con puntuación y mayúsculas generadas por la propia cabeza `e2e`. La entrada es audio mono a 16 kHz. El paquete está diseñado para despliegue ligero: un único archivo tar ustar de unos 250 MB que contiene cinco ficheros (frontend, step, decoder, joint y vocabulario de piezas SentencePiece), lo que facilita su integración en entornos con ONNX Runtime sin dependencias de frameworks de deep learning pesados.

La relevancia actual radica en que ofrece una ruta de despliegue portable y cuantizada de un ASR ruso de calidad, con soporte de streaming nativo y un grafo de paso que acepta cualquier tamaño de fragmento mediante el parámetro `context_frames`. Es una opción práctica para aplicaciones de dictado, subtitulado o asistentes de voz en ruso en infraestructura CPU o GPU con ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (transducer) con cabeza `e2e`, exportada a grafos ONNX; codificador por pasos con contexto dinámico |
| Parametros totales | no disponible (el paso del codificador int8 ocupa 240,1 MB; decoder 4,6 MB; joint 2,7 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (contexto dinámico por `context_frames`; sin cifra de ventana publicada) |
| Tipos de cuantizacion | int8 dinámica solo en MatMul del paso del codificador (QInt8, per_channel=False); resto de grafos sin cuantizar |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT |
| Formato de pesos | ONNX (frontend.onnx, step.onnx, decoder.onnx, joint.onnx) más pieces.txt (vocabulario SentencePiece de 1.024 piezas), empaquetados en tar ustar sin compresión |

## Arquitectura y entrenamiento

La arquitectura es un transducer RNN-T: un codificador que procesa el audio por pasos, un predictor (decoder) que modela la secuencia de etiquetas y un joint que combina ambas representaciones para emitir tokens. La exportación usa el código de los autores de GigaAM mediante `GigaAMStreaming(model, 160).to_onnx(<carpeta>, dynamic_context=True)`, de modo que un único grafo de paso admite cualquier tamaño de fragmento de audio, controlado por la entrada `context_frames`. El frontend se encarga de la preparación del audio (16 kHz, mono) y el vocabulario se distribuye como lista de 1.024 piezas SentencePiece en `pieces.txt`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos detalles corresponden a la model card original de GigaAM, no incluida en la información proporcionada. La innovación destacable de este paquete es la cuantización dinámica int8 aplicada exclusivamente a las operaciones MatMul del paso del codificador con ONNX Runtime (`quantize_dynamic`, `weight_type=QuantType.QInt8`, `op_types_to_quantize=["MatMul"]`, `per_channel=False`), dejando decoder y joint en precisión original. El empaquetado determinista (ustar, propietario 0, mtime 0, modo 0644) y los hashes SHA-256 publicados facilitan la verificación de integridad en producción.

## Capacidades

- Reconocimiento automático de voz en ruso con salida de texto que incluye puntuación y mayúsculas generadas por la cabeza `e2e`.
- Procesamiento en streaming: los signos y el texto se emiten a medida que avanza el cómputo, sin esperar al final del audio.
- Entrada de audio mono a 16 kHz mediante el grafo `frontend.onnx`.
- Contexto dinámico: el grafo de paso acepta cualquier tamaño de fragmento según `context_frames`, lo que permite ajustar latencia y throughput.
- Despliegue portable vía ONNX Runtime, sin necesidad de PyTorch en inferencia.
- No se documentan capacidades de tool calling, agentes, visión, audio más allá del ASR ni modo de razonamiento.

## Casos de uso

- Subtitulado en directo de reuniones o eventos en ruso: el modo streaming emite texto con puntuación conforme llega el audio, adecuado para paneles de transcripción en vivo con latencia controlada por `context_frames`.
- Dictado por voz en aplicaciones de escritorio o web: el paquete ONNX de 250 MB puede integrarse en un backend ligero con ONNX Runtime y servir transcripciones con mayúsculas y puntuación sin postprocesado adicional.
- Asistentes de voz y chatbots telefónicos en ruso: la inferencia en streaming permite alimentar el reconocimiento de intenciones mientras el usuario habla, reduciendo la latencia percibida.
- Transcripción de archivos de audio por lotes: el mismo grafo de paso con fragmentos grandes maximiza el throughput en servidores CPU, útil para volcar grabaciones a texto.
- Indexación y búsqueda de contenido audiovisual en ruso: transcripciones con puntuación facilitan la segmentación por frases y la generación de índices de búsqueda.
- Cumplimiento y análisis de llamadas: transcripción de grabaciones de atención al cliente para auditoría, con despliegue en infraestructura propia gracias a la licencia MIT y al formato ONNX.
- Prototipado en dispositivos con recursos limitados: la cuantización int8 del codificador reduce el peso del grafo principal a unos 240 MB, viable en equipos sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el paso del codificador int8 ocupa 240,1 MB, decoder 4,6 MB y joint 2,7 MB; el conjunto cabe holgadamente en menos de 1 GB de memoria para los pesos, más el espacio de activaciones según el tamaño de fragmento.
- GPU recomendadas: no se especifican; cualquier GPU compatible con ONNX Runtime (CUDA o TensorRT) puede ejecutar los grafos. No hay datos de rendimiento por modelo de GPU.
- GPU de consumo: por tamaño de pesos, cabe en cualquier GPU de consumo moderna (por ejemplo, RTX 3060 en adelante); también es viable en CPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU) es la vía natural; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR.
- Latencia y throughput: no disponibles. El diseño de contexto dinámico permite intercambiar latencia por throughput ajustando `context_frames`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|---|
| GigaAM v4 RNN-T stream int8 ONNX (este) | RNN-T ASR streaming | no disponible | dinámico (`context_frames`) | ru | MIT | ONNX int8 |
| GigaAM v4 original (salute-developers) | RNN-T ASR | no disponible en la información | no disponible | ru | MIT | PyTorch |
| Whisper (OpenAI) | Transformer encoder-decoder ASR | 39M–1,55B según variante | 30 s por ventana | multilingüe | MIT | PyTorch, ONNX, GGUF |
| Vosk | ASR offline/streaming | no disponible | streaming | varios, incluido ruso | Apache 2.0 | Kaldi/ONNX |

La comparación con Whisper y Vosk es orientativa por categoría (ASR); no se dispone de datos de rendimiento comparativo en la información proporcionada. Frente a GigaAM original, este paquete aporta el formato ONNX y la cuantización int8, con los mismos pesos y licencia.

## Limitaciones y advertencias

- Solo soporta ruso; no es multilingüe.
- No hay datos publicados de benchmarks, por lo que el impacto de la cuantización int8 en la precisión (WER) no está cuantificado.
- La cuantización se aplica únicamente a MatMul del codificador; el resto de grafos mantiene precisión original, lo que limita el ahorro de memoria a esa parte.
- El paquete se distribuye como tar ustar sin comprimir; requiere extracción y verificación de hashes SHA-256 antes de su uso en producción.
- Riesgo de alucinación y errores en audio con ruido, acentos marcados o solapamiento de hablantes, habitual en modelos ASR; no se documentan métricas al respecto.
- No se documentan sesgos específicos ni evaluación de robustez; se desconoce la composición del dataset original de GigaAM.
- La licencia MIT permite uso comercial, pero el paquete es una redistribución no oficial de los pesos de GigaAM; conviene contrastar con la model card original de salute-developers.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria conocida.

## Enlaces

- Hugging Face: https://huggingface.co/Tdhdcd/gigaam-v4-rnnt-stream-int8-onnx
- Repositorio original de GigaAM: https://github.com/salute-developers/GigaAM
