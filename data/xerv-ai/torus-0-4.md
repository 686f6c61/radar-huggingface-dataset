# Xerv-AI/Torus-0.4

## Resumen

Torus 0.4 es un modelo de investigación multimodal de 495,9 millones de parámetros desarrollado por Xerv-AI. Se presenta como un modelo "cuadrimodal" (texto, visión, audio y documentos) construido sobre Torus 0.2 (360,4M de parámetros, 10 bloques circulares de 2 capas y contexto de 1024 tokens), al que se añaden un codificador visual SigLIP (`google/siglip-base-patch16-384`) y un códec de audio SNAC (`hubertsiuzdak/snac_24khz`) dentro de un único vocabulario de 62.608 tokens.

El modelo resuelve la integración de varias modalidades en una arquitectura compacta: enrutamiento por modo (texto, anotación visual, audio, dual, documento), detección visual con salida en formato set-of-marks, OCR/QA de documentos de una sola página y generación de voz a 24 kHz. Su relevancia radica en ser un experimento abierto (licencia Apache 2.0) sobre transformers circulares con salida temprana adaptativa, orientado a despliegue en el borde ("edge") y a investigación reproducible.

Los pesos se distribuyen en un único `model.safetensors` de aproximadamente 1,03 GB en BF16. El modelo está entrenado únicamente en inglés y su ventana de contexto es de 1024 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer circular (10 bloques circulares de 2 capas) + proyector visual SigLIP + códec de audio SNAC |
| Parámetros totales | 495.905.378 (~495,9M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | No disponible (pesos publicados en BF16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo único `model.safetensors`, ~1,03 GB en BF16) |

## Arquitectura y entrenamiento

Torus 0.4 parte de Torus 0.2, un transformer circular de 10 bloques de 2 capas con 360,4M de parámetros y 1024 tokens de contexto. Sobre esa base se integran dos codificadores: SigLIP base patch16-384, con pooling 2×2 que produce 144 tokens visuales por imagen de 384×384, y el códec SNAC de 24 kHz con 3 codebooks RVQ que generan 12.288 tokens de audio discretos. Todo se unifica en un vocabulario de 62.608 tokens con tokens especiales de enrutamiento de modo (`<|mode_text|>`, `<|mode_annotate|>`, `<|mode_audio|>`, `<|mode_dual|>`, `<|mode_doc|>`). El modelo incorpora salida temprana (*early exit*) con umbral de confianza configurable (`early_exit_conf=0.35`).

El entrenamiento se realizó en una GPU MI300X con 138.521 ejemplos en caché: 35.000 de detección COCO (formato `[box: ...]`), 33.521 de `the_cauldron` (DocVQA, OCRVQA, TextVQA), 25.000 clips de LibriSpeech a 24 kHz codificados con SNAC (ASR, TTS y dual) y 45.000 de Alpaca para SFT de texto. Se dividió en dos fases: una etapa 1 de alineación de 3.000 pasos que entrenó `vision_proj`, `tok_emb`, `norm_f` y `loop_gates` (loss de 4,54 a EMA 4,40), y una etapa 2 de ajuste conjunto cuadrimodal de 25.000 pasos (~2,3 horas) con retropropagación completa sobre Torus 0.2, `vision_proj`, `tok_emb` y las 4 capas superiores de SigLIP (EMA de 4,20 a 3,15).

## Capacidades

- Generación de texto en inglés con enrutamiento de modo y salida temprana adaptativa.
- Detección visual y set-of-marks: acepta imágenes de 384×384 y devuelve cajas `[box: x1, y1, x2, y2 | label]` con coordenadas normalizadas 0..1000, dibujadas sobre la imagen mediante `annotate_image()` (no sintetiza píxeles nuevos).
- Document I/O (`<|mode_doc|>`): OCR, QA sobre gráficos y documentos de una sola página dentro de 1024 tokens, con exportación a `.pdf`, `.docx` y `.csv` mediante `compile_doc()`.
- Audio acústico con SNAC a 24 kHz: síntesis de voz (`mode_audio`) y generación simultánea de texto y audio (`mode_dual`).
- Reconocimiento de voz (ASR) en modo audio, con calidad limitada (ver benchmarks).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.
- Capacidades multilingües: limitadas al inglés.

## Casos de uso

- Detección de objetos ligera en el borde: el modelo procesa imágenes de 384×384 y devuelve cajas normalizadas con etiquetas, adecuado para prototipos de anotación automática o preetiquetado en dispositivos con poca memoria (pesos BF16 de ~1 GB).
- Anotación asistida de datasets: `annotate_image()` dibuja las cajas sobre la imagen de entrada, lo que permite generar vistas de revisión para validación humana en pipelines de etiquetado.
- OCR y QA de documentos de una página: con `<|mode_doc|>` y 1024 tokens de contexto, puede extraer respuestas sobre gráficos y texto y compilar la salida a `.pdf`, `.docx` o `.csv` para informes estructurados.
- Síntesis de voz en inglés: `mode_audio` genera formas de onda reales a 24 kHz (195-228 tokens SNAC por clip), útil para prototipos de TTS en local sin dependencias de servicios en la nube.
- Generación conjunta de texto y audio: `mode_dual` produce simultáneamente transcripción y voz, aplicable a asistentes de lectura o narración sincronizada.
- Investigación en arquitecturas circulares y salida temprana: el modelo expone `loop_gates` y el umbral `early_exit_conf`, lo que permite estudiar el compromiso entre velocidad y calidad (hasta un 25,78 % de salida temprana con un 10,5 % menos de energía por millón de tokens).
- Experimentos académicos de multimodalidad unificada: al combinar texto, visión y audio en un único vocabulario y checkpoint, sirve como banco de pruebas reproducible para comparar estrategias de alineación.

## Benchmarks y rendimiento

Resultados de texto y razonamiento (`lm-eval==0.4.13`):

| Modelo | Parámetros | ARC-Easy (acc_norm) | HellaSwag (acc_norm) | PIQA (acc_norm) | LAMBADA Acc | WikiText PPL |
|---|---:|---:|---:|---:|---:|---:|
| Torus 0.1 (Base) | 128,6M | 43,06 % | 28,68 % | 59,58 % | 17,87 % | 71,52 |
| GPT-2 Small | 124,4M | 39,90 % | 31,23 % | 62,73 % | 30,80 % | 37,79 |
| Torus 0.2 (Base) | 360,4M | 52,74 % | 39,37 % | 66,76 % | 30,45 % | 35,18 |
| Torus 0.3 (SFT) | 500,4M | 38,22 % | 29,36 % | 58,11 % | 33,94 % | 47,74 |
| Torus 0.4 (Quad-Modal) | 495,9M | 44,44 % | 36,09 % | 59,96 % | 15,51 % | 161,88 |
| Pythia-410M @ step4000 | 405,3M | 38,76 % | 29,19 % | 60,77 % | 28,55 % | 39,92 |
| GPT-2 Medium | 354,8M | 43,35 % | 39,32 % | 66,16 % | 41,45 % | 27,07 |
| OPT-350M | 331,2M | 40,28 % | 36,83 % | 64,04 % | 46,75 % | 25,48 |

El propio autor señala que la etapa 2, entrenada solo con pares multimodal prompt→respuesta enmascarados y tokens de audio discretos, mejoró ARC-Easy y HellaSwag respecto a Torus 0.3 pero degradó WikiText y LAMBADA.

Benchmarks multimodales (splits no vistos):

| Tarea | Métrica | Resultado |
|---|---|---|
| Detección visual SoM (COCO val, 60 imágenes) | Tasa de parseo de cajas / IoU medio mejor / Recall@0.5 | 100,0 % / 0,2591 / 15,48 % |
| Document / Chart QA (`the_cauldron/chartqa`, 60 páginas) | Exactitud relajada | 15,0 % |
| Audio TTS y Dual (LibriSpeech test-clean, 30 clips) | Tokens SNAC / RMS | 195-228 / 0,0505-0,0540 (Dual), 0,0114 (TTS) |
| ASR (LibriSpeech test-clean, 30 clips) | WER medio | 1,5639 |

Telemetría de sistemas (MI300X, `batch_size=1`):

| Modo | Velocidad | Potencia media | Energía / 1M tokens | Tasa de salida temprana |
|---|---:|---:|---:|---:|
| Torus 0.4 (20 capas completas) | 112,5 tok/s | 266,7 W | 2.370,2 kJ | 0,0 % |
| Torus 0.4 (salida temprana ≥ 0,35) | 122,5 tok/s | 259,9 W | 2.122,3 kJ (-10,5 %) | 25,78 % |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 ocupan ~1,03 GB; con activaciones y el códec de audio, el consumo es muy reducido y cabe holgadamente en cualquier GPU de consumo con más de 4 GB de VRAM.
- GPU recomendadas: el entrenamiento se hizo en AMD MI300X; para inferencia basta con una RTX 3060 o superior, aunque también puede ejecutarse en CPU en float32.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o similares.
- Opciones de despliegue: el autor proporciona código PyTorch propio (`models.torus_04.Torus04LM` con `safetensors.torch.load_model` y `tiktoken`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 112,5 tok/s en modo completo y 122,5 tok/s con salida temprana (batch 1, MI300X); no hay datos para GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Modalidades | Rendimiento destacado |
|---|---:|---:|---|---|---|
| Torus 0.4 | 495,9M | 1024 | Apache 2.0 | Texto, visión, audio, documentos | ARC-Easy 44,44 %, HellaSwag 36,09 %, WikiText PPL 161,88 |
| GPT-2 Medium | 354,8M | 1024 | MIT | Texto | ARC-Easy 43,35 %, HellaSwag 39,32 %, WikiText PPL 27,07 |
| OPT-350M | 331,2M | 2048 | Apache 2.0 | Texto | ARC-Easy 40,28 %, HellaSwag 36,83 %, WikiText PPL 25,48 |
| Pythia-410M | 405,3M | 2048 | Apache 2.0 | Texto | ARC-Easy 38,76 %, HellaSwag 29,19 %, WikiText PPL 39,92 |

Frente a los modelos de texto comparables, Torus 0.4 ofrece multimodalidad (visión, audio, documentos) en un tamaño similar, pero con un rendimiento de lenguaje claramente inferior en LAMBADA y WikiText. No se dispone de comparativas con otros modelos multimodales de tamaño equivalente en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al estar entrenado solo en inglés y con datasets como Alpaca, hereda los sesgos de esas fuentes.
- Riesgo de alucinación: elevado en generación de lenguaje libre (WikiText PPL 161,88 y LAMBADA 15,51 %), y en ASR el modelo produce inglés fluido en lugar de transcripción literal (WER 1,5639).
- Limitaciones de contexto e idioma: contexto de solo 1024 tokens, insuficiente para documentos largos o conversaciones extensas; únicamente inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo es de investigación y no se han publicado evaluaciones de seguridad ni de robustez en producción.
- Caveats para producción: la detección visual tiene un Recall@0.5 de solo 15,48 % y el Document QA un 15,0 % de exactitud relajada; el modelo no sintetiza imágenes nuevas (solo anota sobre la entrada); no hay soporte documentado de tool calling ni de agentes; el código de inferencia es propio del autor y no está integrado en frameworks estándar de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Xerv-AI/Torus-0.4
- Codificador visual SigLIP: `google/siglip-base-patch16-384` (no se proporciona URL directa en la información disponible)
- Códec de audio SNAC: `hubertsiuzdak/snac_24khz` (no se proporciona URL directa en la información disponible)
- Datasets citados: `detection-datasets/coco`, `HuggingFaceM4/the_cauldron`, `openslr/librispeech_asr`, `yahma/alpaca-cleaned` (no se proporcionan URLs directas en la información disponible)
- Paper, blog, repositorio y demo: no disponible
