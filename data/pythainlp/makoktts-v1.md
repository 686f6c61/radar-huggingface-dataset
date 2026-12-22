# pythainlp/MaKokTTS-v1

## Resumen

MaKokTTS-v1 (มะกอก TTS) es un modelo de síntesis de voz (text-to-speech) en tailandés desarrollado por pythainlp, obtenido mediante ajuste fino del modelo base Qwen/Qwen3-TTS-12Hz-0.6B-Base. Su propuesta diferencial es el control de emociones en línea dentro de una misma frase, mediante etiquetas como `[neutral]`, `[sad]` o `[whisper]`, combinado con clonación de voz zero-shot a partir de una muestra de referencia de 3 a 10 segundos.

El modelo se distribuye en dos formatos: pesos PyTorch en safetensors (1,8 GB) y grafos ONNX Runtime verificados que no requieren PyTorch en inferencia. Según la model card, la inferencia ONNX en GPU alcanza un factor de tiempo real (RTF) de 0,43, unas 2,3 veces más rápido que tiempo real en una RTX 4090, con un CER en tailandés de 0,000 en las muestras publicadas.

Es relevante porque cubre una necesidad poco atendida en el ecosistema abierto: TTS en tailandés con control emocional granular y clonación de voz, bajo licencia Apache 2.0, y con un camino de despliegue en producción basado en ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (talker causal de un paso con sub-talker), ajuste fino del modelo base Qwen/Qwen3-TTS-12Hz-0.6B-Base |
| Parametros totales | 914.643.008 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos bf16/FP32 en safetensors y grafos ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | tailandes (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, 1,8 GB) y ONNX (carpeta onnx/) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-TTS-12Hz-0.6B-Base, una arquitectura de TTS de Qwen con un talker causal y un sub-talker, con un speaker_encoder congelado durante el ajuste fino. El ajuste se realizó con SFT en bf16 con DDP sobre 2× RTX 4090, con tamaño de lote efectivo de 32, tasa de aprendizaje de 5e-5 y decaimiento coseno. Se aplicaron alineamiento causal exacto de un paso para el talker y entropía cruzada sin desplazamiento para el sub-talker, y el checkpoint se seleccionó en la época 3 optimizando CER en tailandés y similitud de hablante en clonación zero-shot.

Los datos de entrenamiento consisten en 39.545 enunciados emocionales de estudio en tailandés a 24 kHz, generados a partir de 12.314 prompts balanceados que cubren las 9 emociones y los 72 pares ordenados de cambio emocional a mitad de frase. Los prompts se condicionaron con actores de estudio `mic_con` del dataset airesearch/thai-ser mediante k2-fsa/OmniVoice, y se filtraron con puertas de similitud de hablante ECAPA-TDNN y de CER con biodatlab/whisper-small-th-combined. No se menciona uso de RLHF ni DPO en la información disponible.

## Capacidades

- Síntesis de voz en tailandés con 9 etiquetas de emoción en línea: `[neutral]`, `[happy]`, `[sad]`, `[angry]`, `[fear]`, `[surprise]`, `[calm]`, `[whisper]` y `[loud]`.
- Cambio de emoción a mitad de frase, con tantos cambios como se necesiten dentro de un mismo enunciado.
- Clonación de voz zero-shot a partir de una muestra WAV de referencia de 3 a 10 segundos de un hablante no visto.
- Dos modos de clonación: modo x-vector (solo audio de referencia) y modo ICL completo (audio más texto de referencia) para mayor fidelidad de timbre.
- Inferencia en PyTorch mediante la librería qwen-tts, con la opción obligatoria `non_streaming_mode=True` para respetar el formato del ajuste fino.
- Inferencia en ONNX Runtime sin dependencia de PyTorch, con ejecución en GPU (CUDAExecutionProvider) o CPU.
- CLI incluida (`infer.py` para PyTorch, `infer_onnx.py` para ONNX).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada distinto de la referencia de voz.

## Casos de uso

- Audiolibros y narración en tailandés: el modelo permite alternar emociones a mitad de frase con etiquetas como `[neutral]` y `[sad]`, lo que encaja con diálogos y narraciones con cambios de tono sin regenerar el audio por segmentos.
- Doblaje y locución publicitaria: con clonación zero-shot de 3 a 10 segundos se puede reproducir la voz de un locutor concreto y aplicar `[happy]`, `[loud]` o `[whisper]` según el guion.
- Asistentes de voz y atención al cliente en tailandés: el formato ONNX con RTF de 0,43 en RTX 4090 permite servir respuestas sintetizadas más rápido que tiempo real, adecuado para conversaciones interactivas.
- Accesibilidad y lectura de contenidos: conversión de texto a voz para personas con discapacidad visual o para consumo de artículos en tailandés, con control de `[calm]` o `[whisper]` para contextos de lectura relajada.
- Prototipado de videojuegos y personajes: las 9 emociones y los 72 pares de transición permiten generar líneas de diálogo con cambios emocionales dentro de una misma intervención, sin necesidad de grabar a un actor.
- Despliegue en entornos sin PyTorch: los grafos ONNX permiten integrar el TTS en servicios con onnxruntime (CPU o GPU) sin instalar el stack de PyTorch, útil en contenedores ligeros o en el borde.
- Evaluación e investigación en TTS emocional en tailandés: el modelo y su receta de datos (39.545 enunciados, filtros ECAPA y CER) sirven como línea base reproducible para experimentos de control emocional y clonación de voz.

## Benchmarks y rendimiento

La model card publica métricas de las muestras de demostración y de velocidad de inferencia. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

Muestras de salida con voz zero-shot no vista:

| Muestra | Prompt | CER tailandés (Whisper) | Similitud de hablante ECAPA |
|---|---|---:|---:|
| showcase_neutral_to_sad.wav | `[neutral]ผมมีข่าวร้าย [sad]คุณยายจากเราไปแล้ว` | 0,000 | 0,443 |
| showcase_happy_to_whisper.wav | `[happy]ยินดีด้วยนะ [whisper]แต่อย่าเพิ่งบอกใครล่ะ` | 0,000 | 0,489 |
| showcase_calm_to_angry.wav | `[calm]ใจเย็นก่อนนะครับ [angry]ทำไมไม่ฟังเหตุผลกันบ้างเลย` | 0,000 | 0,389 |
| showcase_neutral_to_fear.wav | `[neutral]ได้ยินเสียงอะไรไหม [fear]เหมือนมีคนเดินอยู่ข้างหลังเรา` | 0,000 | 0,463 |

Rendimiento de inferencia (RTX 4090 y CPU):

| Runtime | Duración de audio | Tiempo de síntesis | RTF | CER tailandés |
|---|---:|---:|---:|---:|
| ONNX Runtime GPU (CUDAExecutionProvider) | 3,36 s | 1,43 s | 0,43 (2,3× tiempo real) | 0,000 |
| PyTorch bf16 (RTX 4090) | 3,20 s | ~1,60 s | ~0,50 (2,0× tiempo real) | 0,000 |
| ONNX Runtime CPU (FP32) | 3,36 s | 20,48 s | 6,10 (0,16× tiempo real) | 0,000 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 914.643.008 parámetros en bf16, el peso ocupa aproximadamente 1,8 GB, por lo que la VRAM necesaria sería del orden de unos pocos GB, aunque la model card no publica cifras de consumo.
- GPU recomendadas: RTX 4090 para el rendimiento publicado (RTF 0,43 en ONNX GPU y ~0,50 en PyTorch bf16). No se documentan mediciones en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: sí, según los datos publicados se ha ejecutado en RTX 4090; no se especifican otras tarjetas de consumo.
- Opciones de despliegue: ONNX Runtime (GPU con CUDAExecutionProvider o CPU), librería qwen-tts con PyTorch (device_map="cuda:0", dtype bfloat16, attn_implementation="sdpa"), y los scripts CLI infer.py e infer_onnx.py incluidos. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en RTX 4090, 1,43 s para 3,36 s de audio con ONNX GPU (RTF 0,43) y ~1,60 s para 3,20 s de audio con PyTorch bf16 (RTF ~0,50). En CPU FP32 con ONNX, 20,48 s para 3,36 s de audio (RTF 6,10).

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la información proporcionada. La única referencia es el modelo base del que deriva:

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| MaKokTTS-v1 | 914.643.008 | no disponible | tailandés | Apache 2.0 | safetensors, ONNX | Ajuste fino con 9 emociones en línea y clonación zero-shot; RTF 0,43 en ONNX GPU (RTX 4090) |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base | no disponible | no disponible | no disponible | Apache 2.0 | no disponible | Modelo base; MaKokTTS-v1 lo ajusta para tailandés y control emocional |

No se han identificado en la información disponible otros modelos comparables de TTS en tailandés con control emocional.

## Limitaciones y advertencias

- Idioma único: el modelo está orientado exclusivamente al tailandés; no se documenta soporte para otros idiomas.
- Sesgos: no se documentan sesgos específicos, pero el entrenamiento se basa en 39.545 enunciados de estudio generados con actores de un dataset concreto (airesearch/thai-ser), lo que puede limitar la diversidad de voces y estilos respecto a habla espontánea.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero existe riesgo de artefactos de síntesis o pronunciación incorrecta fuera de la distribución de entrenamiento; la model card solo reporta CER 0,000 en las cuatro muestras de demostración.
- Similitud de hablante moderada: los valores ECAPA de las muestras oscilan entre 0,389 y 0,489, lo que indica una clonación aproximada, no una réplica exacta del timbre.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datasets empleados (airesearch/thai-ser) si se redistribuye o se usa en productos comerciales.
- Caveat de producción: en PyTorch es obligatorio pasar `non_streaming_mode=True` para respetar el formato del ajuste fino; ignorarlo puede degradar la calidad.
- Rendimiento en CPU: el RTF de 6,10 en ONNX CPU FP32 hace inviable el uso en tiempo real sin GPU.
- No se documentan longitudes máximas de texto de entrada, ni comportamiento con entradas muy largas o con caracteres no tailandeses.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación indicada es 2026-12-22; no hay evidencia de validación externa más allá de las muestras del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pythainlp/MaKokTTS-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Dataset de referencia: https://huggingface.co/datasets/airesearch/thai-ser
- Herramienta de generación de datos: https://huggingface.co/k2-fsa/OmniVoice
- Muestras de audio: samples/showcase_neutral_to_sad.wav, samples/showcase_happy_to_whisper.wav, samples/showcase_calm_to_angry.wav, samples/showcase_neutral_to_fear.wav (rutas relativas dentro del repositorio)
- Licencia: LICENSE (Apache 2.0, dentro del repositorio)
