# Sh1man/gigaam-v4-onnx

## Resumen

GigaAM v4 es un modelo de reconocimiento automático del habla (ASR) desarrollado por Salute Developers (Sber), basado en una arquitectura Conformer con decodificación RNN-T. Esta ficha concreta corresponde a la exportación a ONNX realizada por el usuario Sh1man, optimizada para TensorRT y compatible con la librería onnx-asr. El modelo transcribe audio en ruso e inglés y se distribuye bajo licencia MIT.

La exportación parte del trabajo previo de istupakov (gigaam-v4-onnx) e introduce una modificación técnica concreta: elimina 19 nodos redundantes `Where(IsNaN(x), 0, x)` que el exportador Dynamo de PyTorch genera tras la operación Softmax en el mecanismo de atención. Dado que la máscara de atención del encoder ya desenmascara las filas completamente enmascaradas mediante `mask.all(-1, keepdim=True)`, esos nodos son innecesarios. El resultado es numéricamente idéntico en FP32 (diferencia absoluta máxima de 0.0 en lotes con padding) y permite recuperar la fusión de atención en TensorRT, reduciendo el uso de VRAM de las activaciones del encoder en aproximadamente 8 veces.

El modelo incluye dos cabezas (raw y E2E) que comparten un único encoder, lo que permite obtener tanto transcripciones con puntuación y normalización como salidas crudas. El repositorio ocupa 1.0 GB y está pensado para despliegue en producción mediante ONNX Runtime o TensorRT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer con decodificador RNN-T (transducer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, ventana de audio no especificada) |
| Tipos de cuantizacion | exportacion ONNX en FP32; cuantizaciones adicionales no disponibles |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (optimizado para TensorRT) |

## Arquitectura y entrenamiento

El modelo base GigaAM v4 emplea una arquitectura Conformer (convolución + atención) como encoder, acoplada a un decodificador RNN-T (Recurrent Neural Network Transducer). La variante `v4_rnnt` incluye dos cabezas de salida que comparten el mismo encoder: una cabeza "raw" que produce transcripción directa y una cabeza "E2E" que incorpora normalización y puntuación. Esta exportación ONNX reproduce fielmente el grafo del modelo original salvo por la eliminación de los nodos `Where(IsNaN(x), 0, x)` posteriores a Softmax, que el exportador Dynamo de PyTorch inserta de forma redundante.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino supervisado en la información proporcionada. La innovación técnica destacable de esta exportación es la restauración de la fusión de atención en TensorRT, lo que reduce drásticamente el consumo de VRAM en las activaciones del encoder (aproximadamente 8 veces menos) sin alterar la salida numérica en FP32.

## Capacidades

- Reconocimiento automático del habla (ASR) en ruso e inglés.
- Dos modos de salida: transcripción cruda (cabeza raw) y transcripción con normalización y puntuación (cabeza E2E).
- Procesamiento de audio por lotes con padding, manteniendo equivalencia numérica con el modelo original en FP32.
- Compatibilidad con la librería onnx-asr para integración en pipelines de Python.
- Optimización para TensorRT, lo que permite aceleración por hardware NVIDIA.
- No se ha documentado soporte de tool calling, agentes, visión, audio adicional ni modo thinking en la información disponible.

## Casos de uso

- Transcripción de reuniones y videoconferencias en ruso: el modelo puede procesar audio por lotes con padding y generar transcripciones con puntuación mediante la cabeza E2E, adecuado para actas automáticas y subtitulado.
- Subtitulado automático de contenido audiovisual: la exportación ONNX con soporte TensorRT permite baja latencia en servidores con GPU NVIDIA, facilitando la generación de subtítulos en ruso e inglés para plataformas de vídeo.
- Atención al cliente basada en voz: integración en sistemas de IVR o asistentes telefónicos que necesitan transcribir llamadas en ruso en tiempo real, aprovechando la eficiencia de VRAM del encoder optimizado.
- Análisis de grabaciones de centros de llamadas: procesamiento por lotes de grandes volúmenes de audio para extraer texto y aplicar análisis de sentimiento o cumplimiento normativo, con la ventaja de que el modelo cabe en GPUs de consumo.
- Investigación en ASR multilingüe: uso como modelo base para experimentos de ajuste fino o evaluación comparativa en ruso e inglés, dado que la licencia MIT permite modificación y redistribución.
- Despliegue en dispositivos edge con GPU NVIDIA: la reducción de VRAM en las activaciones del encoder (aproximadamente 8 veces) permite ejecutar el modelo en GPUs de gama media como RTX 3060 o superiores para transcripción local.
- Generación de transcripciones para accesibilidad: conversión de audio a texto en aplicaciones de accesibilidad para personas con discapacidad auditiva, con la posibilidad de elegir entre salida cruda o normalizada según el contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1.0 GB, por lo que la inferencia en FP32 requiere al menos esa cantidad más overhead de activaciones. La optimización TensorRT reduce las activaciones del encoder aproximadamente 8 veces.
- GPU recomendadas: NVIDIA con soporte TensorRT (A100, H100, RTX 4090, RTX 3090, RTX 3060 o superiores). Para ONNX Runtime sin TensorRT, cualquier GPU con suficiente VRAM.
- Cabe en GPU de consumo: sí, previsiblemente en modelos con 6-8 GB de VRAM o más, dado el tamaño del repositorio y la reducción de activaciones.
- Opciones de despliegue: ONNX Runtime, TensorRT, onnx-asr (librería de Python). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a modelos ASR.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| GigaAM v4 ONNX (Sh1man) | no disponible | no disponible | ru, en | MIT | ONNX | Hugging Face |
| GigaAM v4 original (ai-sage) | no disponible | no disponible | ru, en | no disponible en la informacion | PyTorch | Hugging Face |
| Whisper large-v3 (OpenAI) | 1550 M | 30 s de audio | multilingue (99 idiomas) | MIT | PyTorch, ONNX, GGUF | Hugging Face, OpenAI |
| Vosk models | variable | no disponible | multilingue | Apache 2.0 | Kaldi | Sitio oficial de Vosk |

La comparación con Whisper large-v3 es la más directa en cuanto a categoria ASR multilingue, aunque Whisper cubre muchos más idiomas y tiene un tamaño de parámetros conocido. GigaAM v4 está especializado en ruso e inglés y su exportación ONNX optimizada para TensorRT ofrece ventajas de eficiencia en VRAM. No se dispone de datos de rendimiento comparativo (WER) en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta ruso e inglés; no se ha documentado cobertura de otros idiomas.
- No se dispone de información sobre sesgos demográficos, acentos o variedades dialectales del habla.
- Riesgo de alucinación en transcripciones: como todo modelo ASR, puede generar texto incorrecto en audio con ruido, solapamiento de voces o domain shift.
- La licencia MIT permite uso comercial, pero se recomienda verificar la licencia del modelo base original (ai-sage/GigaAM-v4) y del exportador previo (istupakov/gigaam-v4-onnx) por si hubiera restricciones adicionales no reflejadas en la información disponible.
- La optimización TensorRT está orientada a GPUs NVIDIA; en otros hardware se usaría ONNX Runtime estándar, con posible pérdida de rendimiento.
- El modelo está pensado para ASR, no para tareas de generación de texto, razonamiento o agentes; no dispone de tool calling ni capacidades multimodales más allá del audio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una exportación reciente y poco validada por la comunidad; se recomienda probar exhaustivamente antes de usarla en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Sh1man/gigaam-v4-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Repositorio GitHub de GigaAM: https://github.com/salute-developers/GigaAM
- Exportación ONNX de referencia: https://huggingface.co/istupakov/gigaam-v4-onnx
- Librería onnx-asr: https://github.com/sh1man/onnx-asr
