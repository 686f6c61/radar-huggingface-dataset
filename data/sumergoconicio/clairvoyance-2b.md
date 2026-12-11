# sumergoconicio/Clairvoyance-2b

## Resumen

Clairvoyance-2b es un modelo multimodal de entrada any-to-any (texto, imagen, vídeo y audio de 16 kHz) y salida de texto, desarrollado por el usuario sumergoconicio a partir de dos checkpoints de LiquidAI. Concretamente, parte del backbone de lenguaje y visión de `LiquidAI/LFM3-VL-2B` y le injerta el codificador de audio Conformer de `LiquidAI/LFM3-Omni-2B`, omitiendo el decodificador de voz de este último. El resultado es un checkpoint compacto de 2.033.460.032 parámetros (2,04B) que unifica razonamiento con etiquetas think, comprensión de imagen y vídeo, y transcripción de voz en un único proveedor de inferencia.

La propuesta técnica es deliberadamente conservadora: el 100% de los pesos de lenguaje y visión permanecen congelados y bit-idénticos al modelo base, y solo se entrenan los 6 tensores del proyector de audio (5.772.800 parámetros, un 0,28% del total) sobre voz curada de `facebook/voxpopuli`. Esto garantiza que el comportamiento de texto, razonamiento y visión sea exactamente el de LFM3-VL-2B, mientras que la nueva capacidad de audio se alinea mediante un proyector ligero. Es relevante ahora porque demuestra que se puede añadir una modalidad completa a un modelo de 2B con un coste de entrenamiento mínimo y sin degradar las capacidades originales.

El modelo se distribuye en múltiples formatos (Safetensors BF16, GGUF F16/Q8_0, ONNX Q8F16 y MLX BF16/8-bit) y está pensado para despliegue en el borde (edge), con variantes de cuantización que caben en GPUs de consumo. La licencia es `lfm1.0` (other), heredada de la familia Liquid Foundation Models.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone LFM3-VL-2B + torre de visión + Conformer de audio) |
| Parámetros totales | 2.033.460.032 (2,04B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16, FP32 (proyector), F16, Q8_0 (GGUF), Q8F16 y Q8 (ONNX), 8-bit affine group_size=64 (MLX) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (other) |
| Formato de pesos | Safetensors (BF16), GGUF (F16/Q8_0), ONNX (Q8F16/Q8), MLX (BF16/8-bit) |

Desglose de componentes según la model card:

| Componente | Origen | Parámetros | Estado de entrenamiento |
|---|---|---|---|
| Backbone de lenguaje (`model.language_model`) | LFM3-VL-2B (`2c4698d3`) | 1.728,80M | 100% congelado (bit-idéntico) |
| Torre de visión + proyector (`vision_tower`, `multi_modal_projector`) | LFM3-VL-2B (`2c4698d3`) | 189,10M | 100% congelado (bit-idéntico) |
| Conformer de audio de entrada (`model.audio_encoder`) | LFM3-Omni-2B (`c01718a5`) | 115,34M | 100% congelado (pila TTS omitida) |
| Proyector MLP de audio (`model.audio_projector` / `mm.a.mlp`) | Alineado sobre `facebook/voxpopuli` (`42f01879`) | 5,77M (6 tensores) | Entrenado (2 épocas, maestro FP32) |

## Arquitectura y entrenamiento

La arquitectura combina tres bloques congelados y uno entrenado. El backbone de lenguaje y la torre de visión provienen de LFM3-VL-2B y se mantienen bit-idénticos; el codificador de audio es un Conformer de 17 capas tomado de LFM3-Omni-2B, del que se ha eliminado el decodificador de salida de voz (TTS). Solo se entrena el proyector MLP que traduce las representaciones del Conformer al espacio del backbone de lenguaje, con 5.772.800 parámetros (6 tensores) y usando FP32 como maestro durante 2 épocas.

El entrenamiento del proyector se realizó sobre voz curada de `facebook/voxpopuli`, en pares de transcripción puros (audio a texto). A pesar de que el entrenamiento no incluyó pares de pregunta hablada y respuesta razonada, el backbone congelado es capaz de razonar sobre preguntas habladas dentro de bloques con etiquetas think, según reporta el autor. La innovación destacable es el enfoque de "splice" congelado: añadir una modalidad sin tocar los pesos originales, lo que preserva exactamente el comportamiento de texto, razonamiento y visión (diferencia de logits de 0.0) y permite que el modelo siga siendo un proveedor único de inferencia con adaptadores LoRA desmontables de cero deriva.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento paso a paso (etiquetas think).
- Comprensión de imágenes (image-text-to-text) con comportamiento bit-idéntico al modelo base.
- Comprensión de vídeo (video-text-to-text), heredada del backbone LFM3-VL-2B.
- Reconocimiento automático de voz (ASR) sobre audio de 16 kHz, con transcripción de habla a texto.
- Entrada omnicanal: acepta texto, imagen, vídeo y voz en un único checkpoint de 2B.
- Razonamiento sobre preguntas habladas dentro de bloques con etiquetas think, pese a no haber sido entrenado explícitamente para ello.
- Capacidades multilingües en 16 idiomas (en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente en la información proporcionada.
- Adaptadores LoRA desmontables versionados (typed-decisions v1/v2, english-transcription) para GGUF, ONNX y MLX.

## Casos de uso

- Transcripción de reuniones y notas de voz: el Conformer de audio a 16 kHz y el proyector alineado permiten transcribir habla a texto con un WER de 12,61% en VoxPopuli `en/test` (Q8_0), adecuado para actas y resúmenes posteriores con el mismo modelo.
- Asistentes de voz en el borde: al caber en formatos de 2,28 GiB (MLX 8-bit) y Q8_0 GGUF, se puede desplegar en dispositivos con recursos limitados para dictado, comandos por voz y conversación manos libres.
- Análisis multimodal de documentos y capturas: la torre de visión congelada de LFM3-VL-2B permite extraer información de imágenes y vídeo con el mismo comportamiento que el modelo base, integrándose en pipelines de digitalización.
- Razonamiento sobre audio para atención al cliente: el modelo puede recibir una consulta hablada y razonar sobre ella en etiquetas think antes de responder, útil en IVR y soporte telefónico automatizado.
- Subtitulado y transcripción con acentos: con 15,62% WER en hablantes no nativos de inglés (`en_accented/test`), es adecuado para subtitulado de contenido con diversidad de acentos, aunque con mayor margen de error que el modelo Omni nativo.
- Investigación en adaptadores multimodales: sirve como banco de pruebas para estudiar cómo un proyector ligero (0,28% de los parámetros) añade una modalidad sin degradar el backbone, gracias a sus LoRAs versionados en GGUF, ONNX y MLX.
- Prototipado de inferencia unificada: un solo checkpoint cargado cubre chat general, razonamiento, ASR y decisiones multimodales, lo que simplifica el despliegue en entornos con presupuesto de memoria ajustado.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (WER en porcentaje, menor es mejor; NLL y accuracy en la última fila):

| Cohorte / benchmark | Splice sin alinear (Step 0) | Clairvoyance-2b (v1) | Referencia (LFM3-Omni-2B Q8_0, sin think) |
|---|---|---|---|
| Texto y razonamiento con etiquetas think | Preservado | Bit-exacto (0.0 diff de logits) | LFM3-VL-2B |
| Comprensión de imagen y vídeo | Preservado | Bit-exacto (0.0 diff de logits) | LFM3-VL-2B |
| VoxPopuli `en_accented/test` (100 hablantes L2 no vistos, Q8_0) | 119,55% WER | 15,62% WER | 15,34% WER |
| VoxPopuli `en/test` (100 clips, Q8_0) | 153,13% WER | 12,61% WER | 6,82% WER |
| Transcripción de entidades OOD (100 clips, Q8_0) | 55,12% WER | 21,97% WER | 7,22% WER |
| Suite combinada de 300 clips de voz (llama.cpp Q8_0) | 111,47% WER | 16,52% WER (285/300 victorias) | 10,26% WER |
| NLL en `test` retenido (2.141 clips, 58.896 tokens) | 1,8105 (66,58% acc) | 0,4921 (88,37% acc) | — |

No se han publicado resultados de benchmarks de texto, razonamiento o visión más allá de la verificación de equivalencia bit-exacta con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo en BF16 ocupa aproximadamente 4,07 GB (2,04B × 2 bytes); la variante MLX 8-bit ocupa 2,28 GiB y la MLX BF16 3,79 GiB.
- GPU recomendadas: al ser un modelo de 2B, cabe holgadamente en GPUs de consumo; para mayor throughput se puede usar A100, H100 o RTX 4090, aunque no son necesarias.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 y similares, así como en Apple Silicon vía MLX.
- Opciones de despliegue: Transformers (Safetensors BF16), llama.cpp (GGUF F16/Q8_0 con `mmproj`), ONNX Runtime (Q8F16/Q8), MLX y mlx-vlm (BF16/8-bit). No se menciona soporte de vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades de entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clairvoyance-2b | 2,04B | No disponible | Texto, imagen, vídeo, audio | lfm1.0 (other) | Hugging Face, GGUF/ONNX/MLX |
| LiquidAI/LFM3-VL-2B | ~1,92B (lenguaje + visión) | No disponible | Texto, imagen, vídeo | lfm1.0 (other) | Hugging Face |
| LiquidAI/LFM3-Omni-2B | ~2B (con pila TTS) | No disponible | Texto, imagen, vídeo, audio (entrada y salida de voz) | lfm1.0 (other) | Hugging Face |

Clairvoyance-2b se diferencia de LFM3-VL-2B por añadir entrada de audio con comportamiento de texto y visión bit-idéntico, y de LFM3-Omni-2B por prescindir de la salida de voz (TTS) a cambio de un checkpoint más ligero y con menor WER en hablantes acentuados (15,62% frente a 15,34%, prácticamente equivalente). No se dispone de datos de benchmarks de texto para comparar rendimiento más allá de la equivalencia bit-exacta con el base.

## Limitaciones y advertencias

- El WER en VoxPopuli `en/test` (12,61%) y en transcripción de entidades OOD (21,97%) es notablemente peor que el de LFM3-Omni-2B (6,82% y 7,22%), por lo que no es la mejor opción para ASR de alta precisión en dominios especializados.
- El proyector de audio se entrenó solo con pares de transcripción; el razonamiento sobre preguntas habladas funciona de forma emergente y no está garantizado en todos los casos.
- Riesgo de alucinación inherente al backbone de lenguaje, no mitigado por el entrenamiento del proyector.
- Sesgos conocidos: no disponibles en la información proporcionada; al heredar los pesos congelados de LFM3-VL-2B, arrastra los sesgos de ese modelo.
- La licencia `lfm1.0` (other) puede imponer restricciones al uso comercial; es necesario revisar el archivo `LICENSE` antes de desplegar en producción.
- La longitud de contexto no se especifica en la información disponible, lo que impide planificar despliegues con ventanas largas.
- El modelo no genera audio (sin TTS); la salida es únicamente texto.
- El repositorio ocupa 20,0 GB por incluir múltiples formatos; las descargas estándar de Transformers solo leen los Safetensors de la raíz y omiten las carpetas gguf, onnx y mlx.

## Enlaces

- Hugging Face: https://huggingface.co/sumergoconicio/Clairvoyance-2b
- Modelo base de lenguaje y visión: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Modelo de origen del codificador de audio: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Dataset de alineación de audio: https://huggingface.co/datasets/facebook/voxpopuli
- Benchmarks del repositorio: https://huggingface.co/sumergoconicio/Clairvoyance-2b/blob/main/BENCHMARKS.md
- Fuentes de datos: https://huggingface.co/sumergoconicio/Clairvoyance-2b/blob/main/datasources.json
- Licencia: https://huggingface.co/sumergoconicio/Clairvoyance-2b/blob/main/LICENSE
- Paper referenciado (arXiv): https://arxiv.org/abs/2612.00514
