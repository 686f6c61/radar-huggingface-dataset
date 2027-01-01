# wluna2j/qwen3-tts-12hz-0.6b-customvoice-onnx

## Resumen
`wluna2j/qwen3-tts-12hz-0.6b-customvoice-onnx` es una exportación a ONNX en cuantización int8 del modelo de síntesis de voz Qwen3-TTS-12Hz-0.6B-CustomVoice, desarrollado originalmente por el equipo Qwen de Alibaba. El modelo resuelve la conversión de texto a voz (text-to-speech) con selección de hablante y de idioma, y su relevancia radica en que permite ejecutar la inferencia en CPU con ONNX Runtime, NumPy y `tokenizers`, sin depender de PyTorch.

El paquete ocupa 1,8 GB e incluye los grafos ONNX cuantizados int8 del modelo principal (talker, 28 capas), del predictor de código (cp_backbone, 5 capas), de las 15 cabezas de salida del predictor y del decodificador de códec en fp32 que genera audio a 24 kHz. El modelo soporta diez idiomas y nueve voces integradas, y se distribuye bajo licencia Apache 2.0.

Es una copia sin modificaciones de la exportación publicada por `iNdioNicarao` en la revisión `a88e93c326a641dc6b73870db065ebdfd8ee970c`, fijada aquí para garantizar la disponibilidad de una revisión concreta. El repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje autorregresivo sobre tramas de códec (talker de 28 capas) con predictor de códec (5 capas) y 15 cabezas de salida; decodificador de códec a 24 kHz |
| Parametros totales | 0,6B (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el grafos usa caché KV de 28 capas con dimensión de cabeza 128 y 8 cabezas) |
| Tipos de cuantizacion | int8 (grafos Qwen3-TTS) y fp32 (decodificador); tablas de embeddings en bfloat16 (texto) y float32 (códec) |
| Idiomas soportados | en, zh, ja, ko, de, fr, ru, pt, es, it |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`talker_q8.onnx`, `cp_backbone_q8.onnx`, `cp_heads/head_*_q8.onnx`, `decoder_12hz_fp32.onnx`), tablas `.npy`/`.npz`, `tokenizer.json`, `config.json`, `generation_config.json` |

## Arquitectura y entrenamiento
El modelo sigue un esquema de síntesis neuronal de voz en dos etapas. El componente `talker` es un transformer de 28 capas con caché KV (`past_key_{0..27}` / `past_value_{0..27}`, 8 cabezas, dimensión 128) que opera sobre tramas de códec generadas a 12 Hz y produce logits sobre un vocabulario de 3072 entradas (16 grupos de códec de 2048 entradas cada uno, con el id 2150 como fin de códec). El predictor de código (`cp_backbone`, 5 capas) procesa el embedding de la última capa oculta del talker junto con el embedding del grupo 0, y sus 15 cabezas generan los grupos 1 a 15. Finalmente, `decoder_12hz_fp32.onnx` convierte las 16 tramas de código en una forma de onda a 24 kHz (1920 muestras por trama).

La generación se realiza de forma iterativa trama a trama: se construye el prompt con el texto envuelto en las etiquetas de chat de Qwen (`<|im_start|>assistant\n{text}<|im_end|>\n<|im_start|>assistant\n`), se proyecta con `text_projection.npz` de 2048 a 1024 dimensiones, y se añaden como tokens de códec el idioma (`codec_language_id`) y el hablante (`spk_id`). La suma de los 16 embeddings de grupo más el embedding de relleno de texto es la entrada del talker en cada paso. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la model card; estos datos corresponden al modelo base Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice.

## Capacidades
- Síntesis de voz (text-to-speech) a 24 kHz con 16 grupos de códec y tramas a 12 Hz.
- Selección de hablante mediante `spk_id` entre nueve voces integradas: `vivian`, `serena`, `ryan`, `aiden`, `eric`, `dylan`, `uncle_fu`, `ono_anna` y `sohee`.
- Selección de idioma mediante `codec_language_id` entre diez idiomas: chino, inglés, alemán, italiano, portugués, español, japonés, coreano, francés y ruso.
- Inferencia en CPU con ONNX Runtime, NumPy y `tokenizers`, sin PyTorch.
- Generación por tramas con parada automática en el id de fin de códec (2150) y supresión de los ids de la última mitad del vocabulario.
- Decodificación por bloques de 300 tramas con 25 tramas de contexto izquierdo para salidas largas.
- Los grafos de las cabezas del predictor de código se pueden ejecutar de forma independiente (15 grafos `head_{0..14}_q8.onnx`).

## Casos de uso
- **Lectura de textos en español en aplicaciones de accesibilidad**: el modelo acepta texto en español y permite seleccionar `spk_id` y `codec_language_id` para generar audio a 24 kHz en CPU, adecuado para lectores de pantalla desplegados en servidores sin GPU.
- **Generación de audiolibros y narración editorial**: al decodificar por bloques de 300 tramas con 25 de contexto, permite sintetizar pasajes largos con continuidad acústica, y las nueve voces integradas cubren distintos registros narrativos.
- **Atención al cliente con respuestas pregrabadas dinámicas**: la selección de idioma y hablante por token de códec permite adaptar la voz al idioma del usuario (español, inglés, francés, etc.) sin cambiar de modelo.
- **Locución de contenidos multilingües**: cubre diez idiomas con el mismo paquete de 1,8 GB, útil para empresas que necesitan versiones en varios idiomas de un mismo guion.
- **Integración en backend sin GPU**: al no requerir PyTorch ni GPU, se puede incrustar el grafo `talker_q8.onnx` en servicios con ONNX Runtime y NumPy en entornos CPU, como microservicios o entornos edge.
- **Prototipado de interfaces de voz**: los grafos separados (`talker`, `cp_backbone`, cabezas y decodificador) permiten inspeccionar y sustituir etapas por separado, lo que facilita el desarrollo de pipelines propios de generación de voz.
- **Generación de avisos y mensajes en aplicaciones internas**: la inferencia por tramas con parada en el id 2150 permite acotar la duración de la salida y evitar respuestas excesivamente largas en servicios de mensajería.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- **VRAM estimada para inferencia**: no disponible de forma explícita; el paquete completo ocupa 1,8 GB y está diseñado para ejecutarse en CPU con ONNX Runtime, sin necesidad de GPU.
- **GPU recomendadas**: no hay recomendaciones de GPU en la información disponible; el modelo está orientado a inferencia en CPU.
- **Cabe en consumer GPU**: sí, por tamaño (1,8 GB de pesos entre grafos ONNX, tablas `.npy`/`.npz` y decodificador fp32), aunque el diseño declarado es de ejecución en CPU.
- **Opciones de despliegue**: ONNX Runtime (con NumPy y `tokenizers`); no se listan integraciones con vLLM, llamacpp, Ollama o TGI.
- **Latencia y throughput estimados**: no disponibles.
- **Notas de memoria**: el talker mantiene una caché KV de 8 cabezas × 128 dimensiones × 28 capas; el decodificador procesa bloques de 300 tramas con 25 tramas de contexto izquierdo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `wluna2j/qwen3-tts-12hz-0.6b-customvoice-onnx` | 0,6B | no disponible | ONNX int8 + decodificador fp32; ONNX Runtime en CPU | 10 (en, zh, ja, ko, de, fr, ru, pt, es, it) | Apache 2.0 | Hugging Face, 0 descargas (fecha de creación 2027-01-01) |
| `Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice` (modelo base) | 0,6B | no disponible | safetensors (según la model card del derivado) | 10 | Apache 2.0 | Hugging Face, revisión `85e237c12c027371202489a0ec509ded67b5e4b5` |
| `iNdioNicarao/Qwen3-TTS-12Hz-0.6B-CustomVoice-ONNX` (exportación original) | 0,6B | no disponible | ONNX | 10 | Apache 2.0 | Hugging Face, revisión `a88e93c326a641dc6b73870db065ebdfd8ee970c` |

## Limitaciones y advertencias
- **Trazabilidad**: el repositorio es una copia sin modificaciones de la exportación de `iNdioNicarao` en una revisión fija; no incluye cambios propios del autor.
- **Cuantización int8**: los grafos del talker, predictor y cabezas están en int8, lo que puede degradar la calidad acústica frente al modelo base en safetensors; no se documentan evaluaciones comparativas.
- **Compatibilidad de datos**: las tablas de embeddings se almacenan en formatos específicos (bfloat16 serializado como `uint16` en `text_embed_bf16.npy`, float32 en `talker_codec_embed.npy` y `cp_codec_embeds.npy`) y requieren un manejo cuidadoso al cargarlas.
- **Voces limitadas**: solo hay nueve voces integradas (`vivian`, `serena`, `ryan`, `aiden`, `eric`, `dylan`, `uncle_fu`, `ono_anna`, `sohee`); no se documenta clonación de voz arbitraria.
- **Contexto no especificado**: la model card no indica la longitud máxima de texto o de tramas soportada, solo la estrategia de decodificación por bloques de 300 tramas con 25 de contexto izquierdo.
- **Idiomas**: los diez idiomas están listados, pero no hay métricas de calidad por idioma; conviene validar el español en producción.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial con atribución y aviso de licencia (`LICENSE`, `NOTICE`).
- **Riesgo de alucinación**: en TTS no hay alucinación textual, pero puede haber artefactos acústicos, pronunciaciones incorrectas o cortes; no hay evaluación publicada en esta ficha.
- **Procedencia de los tensores**: parte de los tensores del decodificador son derivados del proceso de exportación, no copias literales de los pesos oficiales, según la model card.

## Enlaces
- Hugging Face: https://huggingface.co/wluna2j/qwen3-tts-12hz-0.6b-customvoice-onnx
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Exportación original: https://huggingface.co/iNdioNicarao/Qwen3-TTS-12Hz-0.6B-CustomVoice-ONNX
- Repositorio del autor: https://huggingface.co/wluna2j
- ONNX Runtime: https://onnxruntime.ai/
