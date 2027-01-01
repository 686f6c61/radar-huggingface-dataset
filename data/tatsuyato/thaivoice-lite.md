# Tatsuyato/ThaiVoice-Lite

## Resumen

ThaiVoice-Lite es un motor de síntesis de voz (text-to-speech) bilingüe tailandés-inglés desarrollado por Tatsuyato, distribuido en formato ONNX Runtime y diseñado para ejecutarse sin PyTorch ni dependencias de aprendizaje profundo pesadas. El objetivo es ofrecer TTS de baja latencia con clonación de voz zero-shot, emoción automática y streaming en CPU de móviles, escritorios y aceleradores GPU/NPU.

La versión 5.0 del modelo incluye una variante opcional `ultra` basada en un Diffusion Transformer en contexto con vocoder BigVGAN-v2 a 22 kHz, que el autor reporta con una similitud de voz clonada del 97-101 % normalizada frente a hablantes humanos según tres verificadores independientes (WavLM-SV, CAM++ y GE2E). La suite principal, de 110,74 MB, mantiene variantes ligeras (`base`, `lite`, `hq`, `expressive`) con cuantización int8, y el repositorio completo ocupa 2,0 GB.

Su relevancia actual radica en la combinación de clonación de voz de alta fidelidad, soporte de los cinco tonos léxicos del tailandés, cambio de código tailandés-inglés y despliegue puramente ONNX, lo que facilita la integración en aplicaciones móviles y entornos de producción sin infraestructura de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Paradee 24 kHz (TH) + Kokoro (EN) para variantes base/lite/hq/expressive; Diffusion Transformer en contexto + BigVGAN-v2 22 kHz en variante `ultra` |
| Parametros totales | No disponible (los ficheros ONNX se distribuyen por componentes; el modelo `ultra_whisper_enc_int8.onnx` ocupa 92,2 MB, `ultra_cfm_step_fp16.onnx` 190,9 MB y `ultra_vocoder_fp16.onnx` 228,0 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS; no se especifica ventana de tokens) |
| Tipos de cuantizacion | int8 (variantes base/lite), FP16 (vocoder compartido y componentes `ultra`), weight-only FP16 en `ultra_cfm_step_fp16.onnx` |
| Idiomas soportados | Tailandés (th) e inglés (en), con soporte de code-switching |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx`) + perfiles acústicos `.npz` y `.npy` |

## Arquitectura y entrenamiento

La suite principal (`base`, `lite`, `hq`, `expressive`) emplea una arquitectura modular compuesta por un codificador G2P tailandés (`FastThaiG2P`), un motor de flujo compartido (`flow_lite_int8.onnx`, 18,03 MB) y un vocoder compartido (`vocoder_studio_fp16.onnx`, 29,03 MB). Las variantes `lite` y `expressive` comparten una única instancia del vocoder en RAM, mientras que `lite` y `hq` comparten el mismo flujo, con paridad bit-exacta reportada de 0,00000000. La variante `ultra` añade un Diffusion Transformer en contexto que integra un codificador Whisper int8 (92,2 MB), un codificador de hablante CAM++ FP16 (14,8 MB), un regulador FP16 (7,6 MB), un paso CFM FP16 (190,9 MB) y un vocoder BigVGAN-v2 a 22 kHz (228,0 MB).

El sistema emplea extracción de características puramente en NumPy/SciPy, sin `transformers`, `torchaudio` ni `librosa`, y no requiere transcripción de referencia para la clonación. Incluye técnicas de VAD automático multiventana para perfiles de hablante, alineamiento de tracto vocal con preservación de tono (`align_pitch=True` mediante `praat-parselmouth` opcional) y coincidencia de timbre LTAS con suavizado EMA. No se han publicado datos sobre el volumen o composición del dataset de entrenamiento, ni sobre el uso de RLHF o DPO.

## Capacidades

- Síntesis de voz bilingüe tailandés e inglés con cambio de código fluido (code-switching).
- Clonación de voz zero-shot con perfiles acústicos persistidos en `.npz` (~3 KB) y retrocompatibilidad con `.npy`.
- Preservación de los cinco tonos léxicos del tailandés (reportado 100 % en pruebas con `มา ม่า ม้า หมา เสือ เสื่อ เสื้อ`).
- Detección y aplicación automática de emoción con suavizado temporal y control de intensidad monótono (0,0 a 1,0).
- Streaming de baja latencia con planificador unificado `synthesize()` / `synthesize_stream()`.
- Soporte de voces predefinidas (`thai_male`, `thai_female`, `porjai_1–4`).
- Ejecución con ONNX Runtime en CPU con enhebrado automático (`num_threads="auto"`) y aceleración opcional en CUDA, CoreML, DirectML y NNAPI (`device="auto"`).
- Normalización de nivel RMS a -20,5 dBFS con 0,00 % de clipping reportado.
- No se menciona soporte de tool calling, agentes ni visión.

## Casos de uso

- Asistentes de voz embebidos en móviles: la suite de 110,74 MB con cuantización int8 y backend NNAPI permite ejecutar TTS en dispositivos Android sin GPU dedicada, con latencia adecuada para respuestas conversacionales.
- Atención al cliente en tailandés: la preservación de los cinco tonos léxicos y el control de emoción automática permiten generar respuestas naturales en centros de contacto, con perfiles de voz consistentes por agente.
- Audiolibros y narración de contenidos: el streaming con suavizado de emoción y nivel RMS constante (-20,5 dBFS sin clipping) facilita la producción de narraciones largas sin saltos de volumen ni cambios abruptos de tono.
- Clonación de voz para accesibilidad: la variante `ultra` con perfiles `.npz` de ~3 KB permite replicar la voz de un usuario con una referencia de 11 segundos, útil en aplicaciones de comunicación aumentativa.
- Doblaje y localización de vídeo con code-switching: el soporte bilingüe TH-EN con empalme RMS-matched permite narrar contenido técnico que mezcla términos en inglés dentro de frases en tailandés.
- Integración en pipelines de contenido educativo: la generación de voz para cursos en línea con voces predefinidas (`porjai_1–4`, `thai_male`, `thai_female`) y control de velocidad permite producir material didáctico de forma automatizada.
- Prototipado de interfaces de voz en GPU/NPU: el modo `device="auto"` con CUDA, CoreML o DirectML acelera el vocoder FP16 (que concentra ~85 % del cómputo) para entornos de desarrollo y pruebas de baja latencia.

## Benchmarks y rendimiento

Los datos disponibles provienen de métricas internas de similitud de voz reportadas por el autor, no de benchmarks estándar de TTS:

| Prueba | Verificador | Resultado reportado |
|---|---|---|
| Clonación de voz en tailandés (referencia Gendo de 11 s, `steps=10`) | WavLM-SV | 97,5 % |
| Clonación de voz en tailandés (referencia Gendo de 11 s, `steps=10`) | CAM++ | 106,3 % |
| Clonación de voz en tailandés (referencia Gendo de 11 s, `steps=10`) | GE2E | 101,7 % |
| Promedio normalizado frente a humano | Tres verificadores | 101,8 % |
| Tonos léxicos tailandeses (`มา ม่า ม้า หมา เสือ เสื่อ เสื้อ`) | WavLM / GE2E | 98,2 % / 96,8 % |
| Code-switching tailandés-inglés | CAM++ / GE2E | 100,6 % / 98,7 % |
| Clonación de voz frente a PyTorch OpenVoiceV2 (v4.3) | GE2E | 0,804–0,815 frente a 0,790 |
| Error LTAS tras coincidencia de timbre | LTAS | 7,05 dB → 2,2 dB |

No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: no se especifica una cifra de VRAM; el tamaño del repositorio es de 2,0 GB y la suite principal ocupa 110,74 MB, con la variante `ultra` añadiendo 533,76 MB opcionales.
- GPU recomendadas: no se indica una GPU concreta; el modelo está orientado a CPU móvil, escritorio y aceleradores GPU/NPU mediante CUDA, CoreML, DirectML y NNAPI.
- Compatibilidad con GPU de consumo: la variante `lite` (110,74 MB) se ejecuta en CPU sin GPU dedicada; no se detalla el rendimiento en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: ONNX Runtime (backend principal), con ejecución pura en Python mediante NumPy/SciPy. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS ONNX.
- Latencia y throughput: no se proporcionan cifras concretas de latencia ni de throughput; el autor destaca streaming de baja latencia y aceleración de ~85 % del cómputo en el vocoder FP16, pero sin valores numéricos.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThaiVoice-Lite | Suite principal 110,74 MB (int8/FP16); `ultra` añade 533,76 MB | No disponible | Tailandés, inglés | Apache 2.0 | Hugging Face, GitHub, Space de demo |
| OpenVoiceV2 (referencia citada por el autor) | No disponible | No disponible | Multilingüe (no detallado) | No disponible en la información | PyTorch; el autor compara con él en GE2E (0,790 frente a 0,804–0,815) |
| Kokoro (componente base EN citado por el autor) | No disponible | No disponible | Inglés | No disponible en la información | No detallado en la información |

No se dispone de datos de parametraje, contexto ni licencia de los modelos de referencia más allá de lo citado en la model card.

## Limitaciones y advertencias

- Los datos de rendimiento proceden de evaluaciones del propio autor; no se han publicado benchmarks independientes de MMLU, WER ni MOS.
- La clonación de voz plantea riesgos de suplantación de identidad y de uso indebido en personas reales; aunque la licencia es Apache 2.0, la responsabilidad de consentimiento del hablante recae en el integrador.
- La extracción de perfiles de hablante a partir de audio ruidoso depende del VAD automático multiventana; el autor reporta mejoras de +0,20 en similitud GE2E en audio con más del 50 % de silencio, pero el rendimiento en condiciones muy degradadas no está documentado.
- La alineación de tono (`align_pitch=True`) requiere `praat-parselmouth`; sin él, el sistema hace un fallback sin alineación de pitch, lo que puede reducir la similitud en voces graves o de barítono.
- Los datos de entrenamiento, composición del dataset y sesgos del modelo no están documentados.
- No se especifica el soporte de idiomas distinto del tailandés y el inglés; el campo `language` de la model card solo declara `th`, pese al soporte bilingüe descrito.
- La variante `ultra` es un directorio opcional de 533,76 MB que solo se carga con `variant="ultra"`; su coste de memoria y latencia no se detalla.
- La cobertura de los benchmarks de similitud se limita a un puñado de referencias; no hay evaluación de inteligibilidad (WER) ni de naturalidad perceptual (MOS) publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tatsuyato/ThaiVoice-Lite
- Repositorio GitHub: https://github.com/Tatsuyato/ThaiVoice-Lite
- Demo interactiva (Space): https://huggingface.co/spaces/Tatsuyato/ThaiVoice-Lite-Demo
- Estudio web autoalojado: https://github.com/Tatsuyato/thaivoice-studio
