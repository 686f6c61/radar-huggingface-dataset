# pythainlp/MaKokTTS-v1

## Resumen

MaKokTTS v1 (มะกอก TTS) es un modelo de síntesis de voz (text-to-speech) para tailandés desarrollado por PyThaiNLP, obtenido mediante fine-tuning de Qwen/Qwen3-TTS-12Hz-0.6B-Base (Apache 2.0). Su rasgo diferencial es el control de emociones en línea dentro de una misma frase mediante nueve etiquetas (`[neutral]`, `[happy]`, `[sad]`, `[angry]`, `[fear]`, `[surprise]`, `[calm]`, `[whisper]`, `[loud]`) combinado con clonación de voz zero-shot real a partir de una referencia WAV de 3 a 10 segundos.

El modelo conserva el `speaker_encoder` original de Qwen3-TTS y se distribuye en dos formatos: pesos PyTorch en safetensors (1,8 GB) y grafos ONNX Runtime verificados que no requieren PyTorch en inferencia, con una velocidad declarada de 2,3 veces el tiempo real en GPU (RTF 0,43 en una RTX 4090). El repositorio tiene 6,6 GB y 914,64 millones de parámetros en los metadatos del Hub.

Es relevante para desarrolladores que necesitan TTS en tailandés con prosodia emocional flexible y despliegue ligero: el modo ONNX permite ejecutar inferencia en CPU o GPU sin el stack de PyTorch, y la licencia Apache 2.0 facilita el uso comercial. El modelo se publicó el 22 de diciembre de 2026 y cuenta con 83 descargas en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; derivada de Qwen3-TTS (Qwen/Qwen3-TTS-12Hz-0.6B-Base), con codec de 12 Hz y `speaker_encoder` congelado |
| Parámetros totales | 914.643.008 (según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (se ofrece safetensors en bf16 y grafos ONNX; el benchmark cita ONNX FP32 en CPU) |
| Idiomas soportados | Tailandés (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1,8 GB) y ONNX (`onnx/`, ONNX Runtime) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-TTS-12Hz-0.6B-Base y aplica un fine-tuning supervisado (SFT) en DDP con 2× RTX 4090 en bf16, `eff_bs=32`, `lr=5e-5` con decaimiento coseno. El `speaker_encoder` se mantiene congelado, lo que preserva la capacidad de clonación zero-shot transferida del modelo base. El entrenamiento usa alineación causal exacta de un paso para el talker y entropía cruzada exacta sin desplazamiento para el sub-talker; el checkpoint final se seleccionó en la época 3 para optimizar simultáneamente el CER en tailandés y la similitud de hablante zero-shot con voces no vistas.

Los datos de entrenamiento son 39.545 enunciados emocionales de estudio en tailandés a 24 kHz, generados a partir de 12.314 prompts equilibrados que cubren las 9 emociones y los 72 pares ordenados de cambio de emoción a mitad de frase. Se sintetizaron condicionados a actores de estudio `mic_con` de `airesearch/thai-ser` mediante `k2-fsa/OmniVoice` y se filtraron con umbrales de similitud de hablante (ECAPA-TDNN) y de CER (biodatlab/whisper-small-th-combined). El dataset se publica como pythainlp/MaKokTTS-v1-dataset.

## Capacidades

- Síntesis de voz en tailandés con 9 emociones seleccionables mediante etiquetas en línea: `[neutral]`, `[happy]`, `[sad]`, `[angry]`, `[fear]`, `[surprise]`, `[calm]`, `[whisper]`, `[loud]`.
- Cambio de emoción a mitad de frase, con múltiples conmutaciones por enunciado (72 pares ordenados cubiertos en entrenamiento).
- Clonación de voz zero-shot a partir de un WAV de referencia de 3 a 10 segundos, en dos modos: x-vector (solo audio) y ICL completo (audio + texto de referencia para mejor timbre).
- Generación en modo no streaming obligatorio (`non_streaming_mode=True`) en la ruta PyTorch para respetar el formato del prompt ajustado.
- Inferencia con PyTorch (`qwen-tts`) o con ONNX Runtime (GPU vía `CUDAExecutionProvider` o CPU), esta última sin dependencia de PyTorch.
- CLI incluida (`infer.py` e `infer_onnx.py`) para pruebas rápidas.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada, razonamiento multilingüe ni matemáticas: es un modelo exclusivamente de texto a voz.

## Casos de uso

- Audiolibros y narración en tailandés con matices emocionales: el modelo permite marcar transiciones como `[neutral]... [sad]...` dentro de un mismo párrafo, algo útil para ficción y contenidos dramáticos sin re-grabar con varios actores.
- Atención al cliente y agentes de voz en tailandés: la clonación zero-shot con 3-10 segundos de referencia permite desplegar una voz corporativa coherente y el modo ONNX reduce el stack de inferencia en servidores sin GPU.
- Locución publicitaria y anuncios: las etiquetas `[happy]`, `[loud]` y `[whisper]` habilitan cambios de énfasis en una misma pieza de audio sin edición posterior.
- Accesibilidad y lectura de contenidos: conversión de noticias o artículos tailandeses a audio con prosodia natural; la ventana de contexto no está documentada, por lo que conviene segmentar textos largos por frases.
- Doblaje y prototipado de voces para vídeo: generación rápida de pistas de voz con un timbre de referencia concreto, integrable en pipelines de postproducción.
- Investigación en TTS emocional y evaluación de clonación: el modelo, su dataset y los samples comparativos (CER 0,000 en los cuatro showcases) sirven como línea base reproducible para experimentos de emoción en línea y similitud de hablante.
- Sistemas embebidos o edge con CPU: el grafo ONNX funciona sin PyTorch, aunque el rendimiento en CPU es de 0,16× tiempo real (RTF 6,10), adecuado para generación por lotes más que para tiempo real.

## Benchmarks y rendimiento

| Runtime | Duración de audio | Tiempo de síntesis | RTF | CER tailandés |
|---|---:|---:|---:|---:|
| ONNX Runtime GPU (`CUDAExecutionProvider`) | 3,36 s | 1,43 s | 0,43 (2,3× tiempo real) | 0,000 |
| PyTorch bf16 (RTX 4090) | 3,20 s | ~1,60 s | ~0,50 (2,0× tiempo real) | 0,000 |
| ONNX Runtime CPU (FP32) | 3,36 s | 20,48 s | 6,10 (0,16× tiempo real) | 0,000 |

Muestras publicadas con voz no vista (zero-shot):

| Muestra | Prompt | CER tailandés (Whisper) | Similitud de hablante ECAPA |
|---|---|---:|---:|
| showcase_neutral_to_sad.wav | `[neutral]ผมมีข่าวร้าย [sad]คุณยายจากเราไปแล้ว` | 0,000 | 0,443 |
| showcase_happy_to_whisper.wav | `[happy]ยินดีด้วยนะ [whisper]แต่อย่าเพิ่งบอกใครล่ะ` | 0,000 | 0,489 |
| showcase_calm_to_angry.wav | `[calm]ใจเย็นก่อนนะครับ [angry]ทำไมไม่ฟังเหตุผลกันบ้างเลย` | 0,000 | 0,389 |
| showcase_neutral_to_fear.wav | `[neutral]ได้ยินเสียงอะไรไหม [fear]เหมือนมีคนเดินอยู่ข้างหลังเรา` | 0,000 | 0,463 |

No se han publicado resultados de benchmarks comparativos adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; al ser un modelo TTS, las métricas relevantes son CER y similitud de hablante.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 914,64 millones de parámetros, en bf16 los pesos ocupan aproximadamente 1,8 GB; el resto depende de la caché del codec y del `speaker_encoder`.
- GPU recomendadas: RTX 4090 (usada en los benchmarks: RTF 0,43 en ONNX, ~0,50 en PyTorch bf16). No se documentan pruebas en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: sí, al menos en RTX 4090; por el tamaño de pesos es razonable esperar compatibilidad con GPU de consumo de 8 GB o más, aunque el autor no lo confirma.
- CPU: funciona con ONNX Runtime FP32 (RTF 6,10, 0,16× tiempo real), apto para lotes y no para tiempo real.
- Opciones de despliegue: `qwen-tts` (PyTorch, `device_map="cuda:0"`, `dtype=torch.bfloat16`, `attn_implementation="sdpa"`) y ONNX Runtime (`onnxruntime-gpu` o `onnxruntime`), mediante los scripts `infer.py` e `infer_onnx.py`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1,43 s para 3,36 s de audio en ONNX GPU (2,3× tiempo real); ~1,60 s para 3,20 s de audio en PyTorch bf16; 20,48 s para 3,36 s de audio en ONNX CPU.
- Requisitos de software: `soundfile`, `torch`, `qwen-tts` (ruta PyTorch); `numpy`, `librosa`, `soundfile`, `transformers` y `onnxruntime(-gpu)` (ruta ONNX).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MaKokTTS v1 | 914.643.008 | No disponible | th | Apache 2.0 | Hugging Face (safetensors + ONNX) |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base (modelo base) | ~0,6B (según nombre) | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Otros modelos TTS en tailandés | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos frente a otros modelos TTS en tailandés en la información proporcionada. El único punto de comparación documentado es el modelo base Qwen3-TTS-12Hz-0.6B-Base, del que MaKokTTS hereda la arquitectura, el `speaker_encoder` y la licencia, añadiendo el ajuste para emociones en línea y la distribución en ONNX.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en tailandés; no se documenta soporte multilingüe.
- La clonación zero-shot de voces no vistas presenta similitud de hablante ECAPA entre 0,389 y 0,489 en los showcases, valores moderados que implican parecido tímbrico parcial, no una réplica fiel.
- La ventana de contexto no está documentada; textos largos deberían segmentarse para evitar degradación o errores de prosodia.
- En la ruta PyTorch es obligatorio usar `non_streaming_mode=True`; ignorarlo produce desajustes con el formato del prompt ajustado.
- Existe riesgo de alucinación en el sentido de pronunciación incorrecta o artefactos de audio en entradas fuera de dominio (texto no tailandés, cifras, nombres propios); no se han publicado tasas de error fuera de los showcases.
- La síntesis en CPU es mucho más lenta que el tiempo real (RTF 6,10), lo que limita su uso interactivo sin GPU.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; conviene conservar el aviso de licencia y el reconocimiento a Qwen y PyThaiNLP.
- El modelo se entrenó con datos sintéticos generados mediante OmniVoice y filtrados con Whisper y ECAPA; los sesgos de esos sistemas pueden propagarse a la voz generada.
- La clonación de voz plantea riesgos de suplantación; es responsabilidad del usuario obtener consentimiento de la voz de referencia y cumplir la normativa aplicable.
- El proyecto se publicó muy recientemente (22 de diciembre de 2026), con 83 descargas y 0 likes; la documentación de cuantizaciones y requisitos de VRAM es incompleta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pythainlp/MaKokTTS-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/pythainlp/MaKokTTS-v1-dataset
- Dataset de referencia de hablantes: https://huggingface.co/datasets/airesearch/thai-ser
- Herramienta de síntesis usada para generar datos: https://huggingface.co/k2-fsa/OmniVoice
- Muestras de audio (relativas al repositorio): `samples/showcase_neutral_to_sad.wav`, `samples/showcase_happy_to_whisper.wav`, `samples/showcase_calm_to_angry.wav`, `samples/showcase_neutral_to_fear.wav`
- Licencia (relativa al repositorio): `LICENSE`
