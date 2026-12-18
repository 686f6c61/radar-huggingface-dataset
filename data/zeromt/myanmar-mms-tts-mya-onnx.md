# ZeroMT/myanmar-mms-tts-mya-onnx

## Resumen

ZeroMT/myanmar-mms-tts-mya-onnx es una exportación a ONNX del modelo de síntesis de voz facebook/mms-tts-mya, un VITS de 36,3 millones de parámetros con salida mono a 16 kHz y un único hablante. Lo publica la organización ZeroMT como voz base sobre la que se construyen los ajustes finos multihablante de la misma organización.

El modelo resuelve la conversión de texto birmano (myanmar) a audio sin necesidad de PyTorch en producción: la inferencia se ejecuta con onnxruntime directamente sobre CPU. Su relevancia radica en que elimina la dependencia del stack de PyTorch y del modelo original de Meta, reduciendo el peso del artefacto a 114 MB (opset 14) y facilitando el despliegue en entornos con recursos limitados.

La exportación se realizó con un trazador TorchScript heredado y una reescritura de la spline RQ compatible con ONNX, con una paridad verificada frente al modelo PyTorch de aproximadamente 3e-5. El ruido de muestreo se genera dentro del grafo mediante RandomNormalLike, por lo que no requiere una entrada de ruido externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech end-to-end) |
| Parametros totales | 36,3 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de texto variable `[1, T]`) |
| Tipos de cuantizacion | no disponible (grafo ONNX en float32, opset 14) |
| Idiomas soportados | birmano (my) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, 114 MB) + tokenizer y config en JSON |

## Arquitectura y entrenamiento

El modelo es un VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), una arquitectura generativa end-to-end que combina un codificador de texto, un prior variacional, un decodificador y un vocoder integrado. La salida es una forma de onda mono a 16 kHz para un único hablante. La entrada son `input_ids` y `attention_mask` de tipo int64 con forma `[1, T]`, y la salida es `waveform` float32 con forma `[1, audio_len]`.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni si se aplicaron técnicas de RLHF o DPO; estos datos corresponden al modelo original facebook/mms-tts-mya y no se detallan en la model card. La innovación técnica de esta ficha es la exportación a ONNX: se empleó un trazador TorchScript heredado junto con una reescritura de la spline RQ para hacerla compatible con ONNX, y se verificó una paridad numérica de aproximadamente 3e-5 frente al modelo PyTorch. El ruido de muestreo se dibuja dentro del grafo con RandomNormalLike.

## Capacidades

- Síntesis de voz (text-to-speech) para texto en birmano.
- Salida de audio mono a 16 kHz en formato float32.
- Inferencia sin PyTorch: solo requiere onnxruntime, transformers (para el tokenizer) y soundfile.
- Voz de un único hablante, pensada como base para ajustes finos multihablante.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento (thinking mode), visión ni audio de entrada.
- Capacidad multilingüe limitada al birmano (my).

## Casos de uso

- Lectura de texto en birmano en aplicaciones móviles o web: el modelo convierte cadenas de texto birmano en audio a 16 kHz con una huella de 114 MB, adecuado para apps con presupuesto de almacenamiento reducido.
- Generación de audiolibros y contenido accesible en birmano: permite sintetizar párrafos largos divididos en fragmentos de texto, útil para personas con discapacidad visual o para contenido educativo.
- Asistentes de voz para atención al cliente en birmano: integrado en un pipeline de onnxruntime sobre CPU, puede servir respuestas habladas en entornos sin GPU.
- Sistemas de navegación o avisos por voz en birmano: la inferencia en CPU con onnxruntime facilita el despliegue en dispositivos embebidos o edge.
- Base para ajustes finos multihablante: la model card indica que los ajustes finos de 4 hablantes de la organización se construyen sobre esta voz base, por lo que sirve como punto de partida para voces personalizadas.
- Pruebas y prototipado de pipelines TTS sin dependencias de PyTorch: el script `infer_onnx.py` y el grafo ONNX permiten validar la síntesis en entornos con restricciones de dependencias.
- Generación de muestras de audio para evaluación de calidad: el repositorio incluye `sample.wav` y permite comparar la paridad con el modelo PyTorch original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el grafo ONNX de 114 MB puede ejecutarse en CPU con onnxruntime (CPUExecutionProvider).
- GPU recomendadas: no disponible; no se especifican requisitos de GPU.
- Cabe en GPU consumer: no disponible; al ser un modelo de 36,3 M de parámetros y 114 MB en ONNX, es previsible que quepa en cualquier GPU consumer, aunque no se aportan datos oficiales.
- Opciones de despliegue: onnxruntime (CPUExecutionProvider), con tokenizer de transformers y soundfile para escritura de audio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZeroMT/myanmar-mms-tts-mya-onnx | 36,3 M | no disponible | no disponible | Apache 2.0 | ONNX en Hugging Face |
| facebook/mms-tts-mya | 36,3 M | no disponible | no disponible | no disponible en la informacion | Modelo original en PyTorch |
| Ajustes finos multihablante de ZeroMT | no disponible | no disponible | no disponible | no disponible en la informacion | no disponible |

La comparativa se limita al modelo original facebook/mms-tts-mya, del que esta ficha es una exportación ONNX con paridad numérica de ~3e-5, y a los ajustes finos multihablante de la misma organización que se construyen sobre esta voz base. No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica en el mismo sentido que en modelos de lenguaje, pero no se documenta la fidelidad de la síntesis ni errores de pronunciación.
- Limitaciones de contexto o idioma: el modelo solo soporta birmano (my); la longitud de contexto de entrada no está documentada.
- Restricciones de licencia para uso comercial: licencia Apache 2.0, que permite uso comercial con atribución y sin restricciones adicionales significativas.
- Caveats para producción: la exportación usa un trazador TorchScript heredado y una reescritura de la spline RQ; la paridad verificada es de ~3e-5 frente al modelo PyTorch. El ruido de muestreo se genera dentro del grafo, por lo que la salida no es determinista entre ejecuciones. No se documentan requisitos de GPU ni latencias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/ZeroMT/myanmar-mms-tts-mya-onnx
- Modelo original: facebook/mms-tts-mya (referenciado en la model card, sin URL directa en la información disponible)
- Script de inferencia: `infer_onnx.py` incluido en el repositorio
- Script de exportación: `export_mms_onnx.py` (mencionado en la model card, sin URL directa)
