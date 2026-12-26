# thanhtan2136/viegem-asr-onnx

## Resumen
VieGem-ASR ONNX es una exportación a formato ONNX (FP32, opset 18) del checkpoint vietnamita de reconocimiento automático de habla `5CD-AI/VieGem-ASR`, publicado por el usuario `thanhtan2136`. El modelo resuelve la transcripción de audio en vietnamita (`vi`) mediante un esquema híbrido formado por un codificador tipo Conformer causal, un lector transformer y una cabeza CTC, todo empaquetado dentro de un único grafo ONNX que acepta WAV mono a 16 kHz y devuelve logits CTC por trama.

El interés práctico radica en que integra el preprocesado LogMel, el codificador, el lector y la cabeza CTC en un solo grafo, lo que simplifica el despliegue en entornos sin PyTorch y permite inferencia en CPU mediante ONNX Runtime. La arquitectura emplea atención causal por fragmentos de 480 ms con 8 fragmentos de contexto izquierdo y sin look-ahead, lo que facilita una ruta de streaming aunque esta exportación concreta corresponde únicamente al modo offline.

Se trata de un modelo de autor individual, sin descargas ni valoraciones registradas en el momento de la consulta, con licencia MIT y vocabulario CTC de 21.031 unidades derivado del tokenizador de Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador Conformer causal (torre gemma4_audio) + lector transformer + cabeza CTC |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Atencion causal por fragmentos de 480 ms, 8 fragmentos de contexto izquierdo, sin look-ahead |
| Tipos de cuantizacion | Solo FP32 en la exportacion publicada (FP16 no soportado por desbordamiento de la mascara de atencion con -1e9) |
| Idiomas soportados | Vietnamita (`vi`) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 18, FP32) y `vocab.json` con 21.031 entradas |

## Arquitectura y entrenamiento
El codificador es una torre de audio `gemma4_audio` con 12 capas Conformer, dimensión oculta 1024 y atención causal por fragmentos de 480 ms con 8 fragmentos de contexto izquierdo y sin look-ahead. El lector está formado por 6 capas transformer con pre-norm y dimensión 768, a las que se añade una única convolución depthwise causal con kernel 15. La cabeza es una CTC sobre 21.031 unidades, donde 0 es blank, 1 es unk y 2+i corresponde a la pieza i del tokenizador de Gemma.

El grafo ONNX incluye LogMel, codificador, lector y cabeza CTC, y produce dos salidas: `logits (B, T, V)` en float32 y `logit_lens (B,)` en int64 con el número de tramas válidas por elemento. La decodificación es voraz: argmax por trama, colapso de repeticiones, eliminación de blank y mapeo de unidades a texto mediante `vocab.json`. No se han publicado datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO. La model card declara que la exportación es numéricamente paritaria con el checkpoint PyTorch original.

## Capacidades
- Reconocimiento automático de voz en vietnamita sobre audio mono a 16 kHz.
- Salida de logits CTC por trama, apta para decodificación voraz o para integrarse con decodificadores externos.
- Diseño causal con contexto izquierdo acotado en fragmentos de 480 ms, base para una ruta de streaming (no incluida en esta exportación).
- Inclusión de LogMel dentro del grafo, lo que elimina dependencias de preprocesado externo.
- Inferencia mediante ONNX Runtime en CPU o GPU sin necesidad de PyTorch.
- No dispone de tool calling, capacidades de agente, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso
- Transcripción de llamadas de atención al cliente en vietnamita: el modelo procesa audio mono a 16 kHz y devuelve texto mediante decodificación voraz, suficiente para generar actas y registros posteriores.
- Subtitulado y transcripción de vídeo en vietnamita: al integrar LogMel en el grafo, el pipeline se reduce a extraer audio a 16 kHz y ejecutar una inferencia ONNX Runtime por segmento.
- Despliegue en servidores sin PyTorch: la exportación ONNX permite usar `CPUExecutionProvider` en contenedores ligeros con dependencias mínimas.
- Prototipado y evaluación de decodificadores CTC: la salida de logits por trama permite acoplar decodificadores beam search o modelos de lenguaje externos sin modificar la red.
- Investigación en ASR streaming: la arquitectura causal por fragmentos de 480 ms con 8 fragmentos de contexto facilita el estudio de métodos de decodificación incremental, aunque habría que generar una exportación específica para streaming.
- Alineación y segmentación temporal de audio: las tramas con `logit_lens` válido permiten localizar palabras o fragmentos en el audio a partir de las transiciones de la salida CTC.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pruebas de paridad numérica frente al checkpoint PyTorch: los logits de un elemento coinciden con tolerancia de 4e-5, el elemento 0 de un lote coincide exactamente con la inferencia individual en ONNX, el padding no se filtra a la salida y una ventana de 10/15 fragmentos reproduce exactamente el argmax del fragmento más reciente.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible el número de parámetros, por lo que no se puede estimar con precisión. El único formato publicado es FP32, lo que implica mayor footprint de memoria que una versión FP16 o cuantizada.
- GPU recomendadas: no disponible. Al estar en ONNX y sin datos de tamaño, cualquier GPU con soporte de ONNX Runtime podría ejecutarlo, pero no hay cifras para recomendar modelos concretos.
- GPU de consumo: no se dispone de datos que confirmen si cabe en tarjetas como RTX 4090 o similares. La ejecución en CPU es viable según el ejemplo de la model card.
- Opciones de despliegue: ONNX Runtime es la vía oficial. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo ASR.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VieGem-ASR ONNX (este) | Conformer + lector transformer + CTC | Fragmentos de 480 ms con 8 de contexto izquierdo | MIT | Hugging Face (`thanhtan2136/viegem-asr-onnx`) |
| VieGem-ASR original (`5CD-AI/VieGem-ASR`) | Conformer + lector transformer + CTC | Igual, según el checkpoint base | no disponible en la informacion proporcionada | Hugging Face |
| `google/embeddinggemma-2` (base_model listado) | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita al checkpoint original del que deriva esta exportación. No se dispone de datos sobre su licencia, tamaño ni benchmarks en la información proporcionada, por lo que no es posible establecer un ranking de rendimiento.

## Limitaciones y advertencias
- Solo FP32: la máscara de atención usa -1e9, lo que desborda en FP16, por lo que no se puede convertir directamente a media precisión.
- La exportación corresponde únicamente al modo offline; la ruta de streaming requiere una exportación separada.
- Cobertura lingüística restringida al vietnamita; no se documenta soporte para otros idiomas.
- Riesgo de alucinación y errores de transcripción inherente a un modelo CTC voraz sin modelo de lenguaje de corrección; conviene aplicar normalización y verificación en producción.
- Sin benchmarks públicos de calidad (WER/CER) en la información disponible, por lo que no se recomienda asumir un nivel de precisión concreto en producción.
- Licencia MIT, que permite uso comercial y modificación con atribución y sin garantía.
- Modelo de autor individual con 0 descargas y 0 likes en el momento de la consulta; se recomienda validar la reproducibilidad del grafo antes de integrarlo en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/thanhtan2136/viegem-asr-onnx
- Checkpoint base: https://huggingface.co/5CD-AI/VieGem-ASR
- Modelo base adicional listado: https://huggingface.co/google/embeddinggemma-2
