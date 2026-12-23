# Xerv-AI/Torus-0.4

## Resumen

Torus 0.4 es un modelo de investigación multimodal de 495,9 millones de parámetros desarrollado por Xerv-AI, distribuido en un único fichero `model.safetensors` de aproximadamente 1,03 GB en BF16. Integra cuatro modalidades (texto, imagen, documento y audio) en una arquitectura propia denominada "circular transformer", construida sobre Torus 0.2 (360,4M, 10 bloques circulares con 2 iteraciones y contexto de 1024 tokens) y ampliada con un codificador visual `google/siglip-base-patch16-384` (pooling 2×2 que produce 144 tokens visuales) y el códec de audio `hubertsiuzdak/snac_24khz` (3 codebooks RVQ, 12.288 tokens discretos de audio), todo dentro de un vocabulario único de 62.608 tokens.

El modelo está pensado como una "preview" de borde (edge preview) para investigación: no sintetiza píxeles nuevos, sino que anota cajas delimitadoras sobre la imagen de entrada mediante set-of-marks, compila salidas de documentos a PDF/DOCX/CSV y genera audio de 24 kHz. Su relevancia radica en que demuestra un enfoque unificado de bajo coste computacional (entrenamiento conjunto en 25.000 pasos, ~2,3 h en MI300X) con enrutado por modos y salida temprana condicionada por confianza, aunque sus métricas de texto y audio son todavía muy limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Circular transformer (Torus 0.2: 10 bloques circulares × 2 iteraciones) + encoder SigLIP-base-patch16-384 + códec SNAC-24kHz |
| Parametros totales | 495.905.378 |
| Parametros activos | No es MoE (no disponible) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; el repo ocupa 1,0 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fichero único `model.safetensors`) |

## Arquitectura y entrenamiento

Torus 0.4 parte del backbone de Torus 0.2, un transformer con bloques "circulares" (10 bloques aplicados en 2 iteraciones) de 360,4M de parámetros y 1024 tokens de contexto. Sobre ese backbone se añaden un proyector visual que consume `siglip-base-patch16-384` con pooling 2×2 (144 tokens visuales por imagen de 384×384) y un códec SNAC de 24 kHz con 3 codebooks RVQ que discretiza el audio en 12.288 tokens. Todo se unifica en un vocabulario de 62.608 tokens con etiquetas especiales de modo (`<|mode_text|>`, `<|mode_annotate|>`, `<|mode_audio|>`, `<|mode_dual|>`, `<|mode_doc|>`).

El entrenamiento se realizó en GPU AMD MI300X con 138.521 ejemplos en caché: 35.000 de detección COCO, 33.521 de `the_cauldron` (DocVQA, OCRVQA, TextVQA), 25.000 clips LibriSpeech de 24 kHz vía SNAC (ASR/TTS/Dual) y 45.000 de Alpaca para SFT de texto. La etapa 1 de alineamiento (3.000 pasos) entrenó `vision_proj`, `tok_emb`, `norm_f` y `loop_gates` (loss 4,54 → EMA 4,40). La etapa 2 de ajuste conjunto cuatrimodal (25.000 pasos, ~2,3 h) aplicó backprop completo sobre Torus 0.2, `vision_proj`, `tok_emb` y las 4 capas superiores de SigLIP (EMA 4,20 → 3,15). No se menciona RLHF ni DPO. La innovación destacable es la salida temprana condicionada por confianza (`early_exit_conf=0.35`), que activa en un 25,78% de los pasos y reduce el consumo energético un 10,5%.

## Capacidades

- Generación de texto en inglés con enrutado por modo y salida temprana adaptativa.
- Detección visual mediante set-of-marks: recibe imágenes de 384×384 y emite cajas `[box: x1, y1, x2, y2 | label]` con coordenadas normalizadas 0..1000, dibujadas sobre la imagen con `annotate_image()` (no genera píxeles nuevos).
- Procesamiento de documentos de una página: OCR, preguntas sobre gráficos y QA documental dentro de 1024 tokens, con exportación a `.pdf`, `.docx` o `.csv` mediante `compile_doc()`.
- Audio acústico con SNAC a 24 kHz: generación de voz (modo audio) y salida simultánea de texto y audio (modo dual).
- Reconocimiento de voz (ASR) en modo audio, con calidad limitada (WER medio de 1,5639).
- No se menciona soporte de tool calling ni de function calling.
- No se menciona razonamiento multi-paso ni capacidades de agente.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Anotación automática de conjuntos de datos de detección: el modelo puede preetiquetar imágenes con cajas `[box: ...]` normalizadas y etiquetas, sirviendo como paso previo a revisión humana en pipelines de etiquetado de COCO o dominios similares; su tasa de parseo del 100% garantiza salida estructurada, aunque el Recall@0,5 del 15,48% exige validación.
- Prototipado de asistentes documentales de una página: con `compile_doc()` puede extraer contenido de gráficos y documentos y exportarlo a PDF, DOCX o CSV, útil para demos de QA documental en entornos de investigación con documentos cortos (≤1024 tokens).
- Investigación en arquitecturas circulares y salida temprana: el modelo expone `loop_gates` y `early_exit_conf`, lo que permite estudiar el compromiso entre latencia, consumo energético y calidad en GPUs de borde.
- Generación de voz sintética para pruebas de pipeline: el modo audio produce waveforms reales de 24 kHz (195–228 tokens SNAC, RMS 0,0114–0,0540), suficiente para validar integraciones de TTS antes de sustituir por un modelo de producción.
- Experimentos de modelos multimodales unificados: al compartir vocabulario entre texto, visión y audio, es una base para estudiar enrutado por modos (`<|mode_text|>`, `<|mode_dual|>`, etc.) en un único checkpoint de ~1 GB.
- Evaluación comparativa de bajo presupuesto: con 495,9M de parámetros y 1 GB en BF16, cabe en GPUs de consumo y permite reproducir experimentos de alineamiento multimodal sin infraestructura de gran escala.
- Demostraciones de ASR/TTS dual: el modo dual genera texto y audio simultáneamente, útil para prototipos de interfaces conversacionales, aunque el WER de 1,5639 lo descarta para transcripción fiable.

## Benchmarks y rendimiento

Resultados de texto y razonamiento (`lm-eval==0.4.13`):

| Modelo | Params | ARC-Easy (acc_norm) | HellaSwag (acc_norm) | PIQA (acc_norm) | LAMBADA Acc | WikiText PPL |
|---|---:|---:|---:|---:|---:|---:|
| Torus 0.1 (Base) | 128,6M | 43,06% | 28,68% | 59,58% | 17,87% | 71,52 |
| GPT-2 Small | 124,4M | 39,90% | 31,23% | 62,73% | 30,80% | 37,79 |
| Torus 0.2 (Base) | 360,4M | 52,74% | 39,37% | 66,76% | 30,45% | 35,18 |
| Torus 0.3 (SFT) | 500,4M | 38,22% | 29,36% | 58,11% | 33,94% | 47,74 |
| Torus 0.4 (Quad-Modal) | 495,9M | 44,44% | 36,09% | 59,96% | 15,51% | 161,88 |
| Pythia-410M @ step4000 | 405,3M | 38,76% | 29,19% | 60,77% | 28,55% | 39,92 |
| GPT-2 Medium | 354,8M | 43,35% | 39,32% | 66,16% | 41,45% | 27,07 |
| OPT-350M | 331,2M | 40,28% | 36,83% | 64,04% | 46,75% | 25,48 |

El propio autor señala que la etapa 2, entrenada solo con pares multimodales enmascarados prompt→respuesta y tokens de audio discretos sin continuación de documento, mejoró ARC-Easy y HellaSwag respecto a Torus 0.3 pero degradó WikiText y LAMBADA.

Benchmarks multimodales (splits no vistos):

| Tarea | Conjunto | Resultado |
|---|---|---|
| Detección visual SoM | COCO val, 60 imágenes | 100,0% tasa de parseo de cajas; IoU medio mejor 0,2591; Recall@0,5 15,48% |
| Documento / Chart QA | the_cauldron/chartqa, 60 páginas | 15,0% exactitud relajada; exportación a PDF/DOCX/CSV verificada |
| TTS y modo dual | LibriSpeech test-clean, 30 clips | Waveforms reales de 24 kHz no silenciosas (195–228 tokens SNAC; RMS 0,0505–0,0540 dual, 0,0114 TTS) |
| ASR | LibriSpeech test-clean, 30 clips | WER medio 1,5639 |

Telemetría de sistemas y salida temprana (MI300X, `batch_size = 1`):

| Modo | Velocidad | Potencia media | Energía / 1M tokens | Tasa de salida temprana |
|---|---:|---:|---:|---:|
| Torus 0.4 (20 capas completas) | 112,5 tok/s | 266,7 W | 2.370,2 kJ | 0,0% |
| Torus 0.4 (salida temprana ≥ 0,35) | 122,5 tok/s | 259,9 W | 2.122,3 kJ (-10,5%) | 25,78% |

## Requisitos de hardware

- VRAM estimada para inferencia: ~1 GB en BF16 para los pesos (el repo ocupa 1,0 GB); el códec de audio se ejecuta en `float32` según el ejemplo de carga, lo que añade algo de memoria. No se publica una cifra oficial de VRAM pico.
- GPU recomendadas: el entrenamiento y la telemetría se hicieron en AMD MI300X; el código soporta CUDA (`torch.cuda.is_available()`) y CPU como alternativa.
- Cabe en GPU de consumo: con ~1 GB en BF16 es compatible con tarjetas de 8 GB o inferiores (RTX 3060, RTX 4060, etc.), y en CPU en `float32`.
- Opciones de despliegue: el ejemplo oficial usa `safetensors.torch.load_model` con el módulo `models.torus_04` y `tiktoken` (encoding `gpt2`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 112,5 tok/s en modo completo y 122,5 tok/s con salida temprana en MI300X a `batch_size = 1`; consumo de 266,7 W y 259,9 W respectivamente.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Rendimiento texto (referencia) | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Torus 0.4 | 495,9M | 1024 | ARC-Easy 44,44%; HellaSwag 36,09%; WikiText PPL 161,88 | Apache-2.0 | Hugging Face (Xerv-AI/Torus-0.4) |
| Torus 0.2 (Base) | 360,4M | 1024 | ARC-Easy 52,74%; HellaSwag 39,37%; WikiText PPL 35,18 | No disponible | Hugging Face (mismo autor) |
| GPT-2 Medium | 354,8M | 1024 | ARC-Easy 43,35%; HellaSwag 39,32%; WikiText PPL 27,07 | No disponible en la información | Ampliamente disponible |
| OPT-350M | 331,2M | 2048 | ARC-Easy 40,28%; HellaSwag 36,83%; WikiText PPL 25,48 | No disponible en la información | Ampliamente disponible |

La comparativa se limita a métricas de texto porque no se han publicado resultados multimodales de los modelos alternativos en la información disponible. Torus 0.4 es el único de la tabla con capacidades de visión, documento y audio integradas, pero su perplejidad en WikiText (161,88) es muy superior a la de GPT-2 Medium (27,07) y OPT-350M (25,48).

## Limitaciones y advertencias

- Calidad de texto degradada: WikiText PPL de 161,88 y LAMBADA Acc de 15,51%, peores que Torus 0.2 y Torus 0.3, según reconoce el propio autor.
- ASR poco fiable: WER medio de 1,5639 en LibriSpeech test-clean; el modelo produce inglés fluido en lugar de transcripción literal.
- Detección visual de baja precisión: Recall@0,5 del 15,48% e IoU medio de 0,2591 en COCO val con solo 60 imágenes evaluadas.
- QA documental limitado: 15,0% de exactitud relajada en chartqa no visto, con 60 páginas evaluadas.
- Contexto muy corto: 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo inglés: no hay soporte multilingüe declarado.
- No sintetiza imágenes: `annotate_image()` solo dibuja cajas sobre la imagen de entrada.
- Sin tool calling, function calling ni capacidades de agente documentadas.
- Modelo de investigación ("Edge Preview") con 68 descargas y 0 likes en el Hub; no hay evidencia de uso en producción.
- Licencia Apache-2.0: permite uso comercial, pero el modelo se distribuye como preview de investigación y sin garantías de calidad.
- Riesgo de alucinación no cuantificado en la información disponible; las métricas de QA documental y ASR sugieren baja fidelidad factual.
- El código de inferencia requiere el módulo `models.torus_04` y dependencias específicas (`tiktoken`, `soundfile`, `safetensors`, `PIL`), no incluidas en un formato estándar de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Xerv-AI/Torus-0.4
- Encoder visual: https://huggingface.co/google/siglip-base-patch16-384
- Códec de audio: https://huggingface.co/hubertsiuzdak/snac_24khz
- Datasets citados: https://huggingface.co/datasets/detection-datasets/coco, https://huggingface.co/datasets/HuggingFaceM4/the_cauldron, https://huggingface.co/datasets/openslr/librispeech_asr, https://huggingface.co/datasets/yahma/alpaca-cleaned
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
