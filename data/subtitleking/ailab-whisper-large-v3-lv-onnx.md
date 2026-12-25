# subtitleking/ailab-whisper-large-v3-lv-onnx

## Resumen

Repositorio de conversión a ONNX del modelo de reconocimiento automático del habla (ASR) en letón `whisper-large-v3-lv-late-cv19`, ajustado por AiLab.lv (IMCS, Universidad de Letonia) a partir de Whisper large-v3. El autor del repositorio, `subtitleking`, no reentrena el modelo: únicamente transforma los pesos al formato ONNX para habilitar inferencia en el navegador mediante Transformers.js y WebGPU.

El objetivo es ejecutar ASR en cliente, de modo que el audio no abandona el dispositivo. Es la base técnica del generador de subtítulos Wolfcaps, que procesa vídeo localmente en el navegador. El repositorio incluye un encoder en fp16 y un decoder fusionado cuantizado a 4 bits con past key values, lo que reduce el tamaño total a 2,1 GB y hace viable la carga en entornos web con memoria limitada.

Es relevante ahora porque demuestra el flujo de exportación con Optimum ONNX para modelos Whisper de gran tamaño y cuantización MatMul de 4 bits, útil para desarrolladores que necesitan ASR multilingüe en el navegador o en el edge sin depender de servicios en la nube. El modelo soporta únicamente letón (`lv`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper large-v3 (transformer encoder-decoder) exportado a ONNX |
| Parámetros totales | no disponible (checkpoint base: Whisper large-v3, ~1550 M según la arquitectura estándar, no confirmado en la ficha) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s típica de Whisper, no confirmado en la información) |
| Tipos de cuantización | Encoder fp16 con I/O fp32; decoder fusionado 4-bit MatMul (bloque 32, simétrico) |
| Idiomas soportados | Letón (`lv`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder_model_fp16.onnx`, `decoder_model_merged_q4.onnx`) |
| Librería | transformers.js |
| Tamaño del repositorio | 2,1 GB |
| Modelo base | AiLab-IMCS-UL/whisper-large-v3-lv-late-cv19 |

## Arquitectura y entrenamiento

Se trata de una exportación ONNX de un ajuste fino de Whisper large-v3, la arquitectura encoder-decoder transformer de OpenAI diseñada para ASR. El checkpoint original fue entrenado por AiLab.lv (IMCS, Universidad de Letonia) sobre Common Voice 19.0 y el corpus de emisiones LATE-Media, ambos en letón. Los detalles exactos de datos de entrenamiento (número de tokens, composición, uso de RLHF/DPO o técnicas de ajuste) no están disponibles en la información proporcionada.

La conversión se realizó con Optimum ONNX export (`automatic-speech-recognition-with-past`), manteniendo el encoder en fp16 con I/O fp32 y cuantizando el decoder fusionado a 4 bits con cuantización MatMul (bloque de 32, simétrica) preservando los past key values para generación autorregresiva. El proceso es reproducible mediante `tools/convert-whisper/` en el repositorio SubtitleKing. No hay innovaciones de arquitectura propias más allá de la cuantización y exportación.

## Capacidades

- Reconocimiento automático del habla en letón (`lv`).
- Decodificación autorregresiva con past key values (generación incremental de tokens).
- Inferencia en navegador mediante Transformers.js con backend WebGPU.
- Procesamiento local: el audio no sale del dispositivo.
- Generación de subtítulos y transcripciones.
- No hay evidencia en la información disponible de soporte de tool calling, agentes, visión, audio más allá de ASR, ni capacidades multilingües adicionales (el modelo está etiquetado solo con `lv`).

## Casos de uso

- Generación de subtítulos en navegador: es el caso real del repositorio, empleado en Wolfcaps (https://wolfcaps.com/latvian-speech-to-text), donde el vídeo se procesa localmente con WebGPU y el audio no se envía a servidores.
- Transcripción de contenido audiovisual en letón para periodismo y medios: el ajuste utiliza el corpus LATE-Media, por lo que es adecuado para grabaciones de broadcast y material informativo en letón.
- Subtitulado automático de vídeo para personas con discapacidad auditiva en sitios web sin backend: la exportación ONNX + Transformers.js permite integrar ASR en una página estática.
- Aplicaciones de privacidad: transcripción de reuniones o notas de voz en letón donde el dato sensible no puede salir del dispositivo, aprovechando la ejecución 100 % local.
- Prototipado rápido de features de ASR en entornos edge o clientes ligeros: el modelo se carga en el navegador con WebGPU sin infraestructura GPU dedicada.
- Integración en pipelines de subtítulos offline: el formato ONNX con decoder cuantizado a 4 bits reduce el consumo de memoria y facilita el despliegue en dispositivos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con cifras concretas; el repositorio ocupa 2,1 GB y combina encoder fp16 y decoder 4-bit, por lo que la huella en memoria es del orden de unos pocos GB (estimación orientativa, no confirmada).
- GPU recomendadas: no disponible en la información; el uso previsto es WebGPU en navegador, lo que requiere un navegador con soporte WebGPU (Chrome/Edge recientes).
- Cabe en GPU consumer: previsiblemente sí en GPUs con WebGPU (integrada o dedicada) siempre que dispongan de memoria suficiente para cargar ~2 GB de pesos; no hay datos confirmados.
- Opciones de despliegue: Transformers.js en navegador con WebGPU; los ficheros ONNX pueden usarse también con runners ONNX Runtime en servidor (no confirmado en la ficha).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idiomas | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| subtitleking/ailab-whisper-large-v3-lv-onnx | `lv` | no disponible | ONNX (encoder fp16, decoder 4-bit) | Apache 2.0 | Hugging Face, Transformers.js/WebGPU |
| AiLab-IMCS-UL/whisper-large-v3-lv-late-cv19 | `lv` | no disponible | PyTorch/Transformers (checkpoint original) | Apache 2.0 | Hugging Face |
| Whisper large-v3 (OpenAI) | Multilingüe | no disponible | PyTorch, ONNX, otras | MIT/Apache según distribución (no confirmado) | Hugging Face, OpenAI |

La comparativa se limita a los modelos referenciados en la información proporcionada; no se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en letón (`lv`); no se garantiza el rendimiento en otros idiomas.
- Al ser un ajuste fino sobre Whisper large-v3, hereda los sesgos y riesgos de alucinación del modelo base; no hay evaluaciones publicadas en esta ficha.
- La cuantización a 4 bits del decoder puede introducir pérdida de precisión frente al checkpoint en punto flotante original.
- La licencia Apache 2.0 del repositorio se apoya en la del checkpoint base; conviene verificar las condiciones del modelo original AiLab-IMCS-UL/whisper-large-v3-lv-late-cv19 antes de uso comercial.
- La ejecución en navegador depende de WebGPU; en dispositivos sin soporte o con poca memoria puede no ser viable.
- El repositorio solo cambia el formato de ficheros; cualquier mérito y responsabilidad sobre el modelo recae en AiLab.lv (IMCS, Universidad de Letonia).

## Enlaces

- Hugging Face: https://huggingface.co/subtitleking/ailab-whisper-large-v3-lv-onnx
- Checkpoint base: https://huggingface.co/AiLab-IMCS-UL/whisper-large-v3-lv-late-cv19
- Transformers.js: https://github.com/huggingface/transformers.js
- AiLab.lv (IMCS, Universidad de Letonia): https://ailab.lv
- Wolfcaps: https://wolfcaps.com
- Demo de ASR en letón: https://wolfcaps.com/latvian-speech-to-text
