# Xerv-AI/Torus-0.4

## Resumen

Torus 0.4 es un modelo de investigación multimodal de 495,9 millones de parámetros desarrollado por Xerv-AI. Se construye sobre el backbone de texto Torus 0.2 (360,4M de parámetros, 10×2 bloques circulares y 1024 tokens de contexto) y le añade tres modalidades adicionales: visión mediante `google/siglip-base-patch16-384`, audio mediante `hubertsiuzdak/snac_24khz` y salida de documentos compilados a PDF, DOCX y CSV. Todo se integra en un único vocabulario de 62.608 tokens.

El modelo destaca por su enfoque de "quad-modal edge preview": combina enrutado por modo (texto, anotación visual, audio, dual y documento), detección visual con formato set-of-marks sobre imágenes de 384×384, generación de voz a 24 kHz y salida de documentos estructurados. Incorpora además una salida temprana condicionada por confianza (`early_exit_conf=0.35`) que reduce el consumo energético en un 10,5% a costa de una pequeña pérdida de precisión.

Es relevante como referencia de investigación sobre arquitecturas circulares eficientes y modelos multimodales pequeños entrenados en una única GPU AMD MI300X, con licencia Apache 2.0 y pesos en safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer circular (10×2 bloques) + SigLIP para visión + SNAC para audio |
| Parámetros totales | 495.905.378 (~495,9M) |
| Parámetros activos | No es MoE (no aplica) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | No disponible (pesos publicados en BF16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo único de ~1,03 GB en BF16) |

## Arquitectura y entrenamiento

Torus 0.4 combina tres componentes en un único modelo: el backbone de texto Torus 0.2 con 10×2 bloques circulares y 1024 tokens de contexto, un codificador visual SigLIP (`google/siglip-base-patch16-384`) con pooling 2×2 que produce 144 tokens visuales, y un codec de audio SNAC a 24 kHz con 3 libros de cuantización RVQ que generan 12.288 tokens discretos de audio. Todo comparte un vocabulario unificado de 62.608 tokens. El modelo soporta enrutado explícito por modo mediante tokens especiales de modo (texto, anotación, audio, dual y documento) y salida temprana condicionada por confianza (`early_exit_conf=0.35`).

El entrenamiento se realizó en una AMD MI300X sobre 138.521 ejemplos cacheados: 35.000 de detección COCO, 33.521 de `the_cauldron` (DocVQA, OCRVQA, TextVQA), 25.000 clips de LibriSpeech a 24 kHz codificados con SNAC (ASR, TTS y dual) y 45.000 de Alpaca para SFT de texto. Se dividió en dos fases: una etapa de alineación de 3.000 pasos que ajustó `vision_proj`, `tok_emb`, `norm_f` y `loop_gates` (loss de 4,54 a 4,40 EMA), y una etapa de ajuste conjunto quad-modal de 25.000 pasos (~2,3 horas) con backprop completo sobre Torus 0.2, `vision_proj`, `tok_emb` y las 4 capas superiores de SigLIP (EMA de 4,20 a 3,15). No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto en inglés con enrutado por modo mediante tokens especiales de modo.
- Detección visual en formato set-of-marks: acepta imágenes de 384×384 y devuelve cajas `[box: x1, y1, x2, y2 | label]` con coordenadas normalizadas 0-1000, dibujadas sobre la imagen original mediante `annotate_image()`.
- Salida de documentos en modo documento: OCR, QA sobre gráficos y documentos de una página dentro de 1024 tokens, con compilación a `.pdf`, `.docx` y `.csv` mediante `compile_doc()`.
- Audio en modo acústico: generación de voz real a 24 kHz con SNAC y modo dual texto+audio simultáneo.
- Salida temprana condicionada por confianza (Pass-1) que reduce coste energético.
- Sin soporte documentado de tool calling, function calling ni razonamiento multi-paso con agentes en la información disponible.

## Casos de uso

- Anotación visual automática de datasets: el modelo detecta objetos y dibuja cajas con etiquetas sobre imágenes de 384×384 en formato set-of-marks, útil para preetiquetar datasets de detección antes de una revisión humana, aprovechando su tasa del 100% de parseo de cajas.
- Extracción de información de documentos de una página: en modo documento puede hacer OCR, responder preguntas sobre gráficos y exportar el resultado directamente a PDF, DOCX o CSV, lo que simplifica la digitalización de facturas o informes breves.
- Generación de voz sintética en inglés a 24 kHz: el modo audio produce formas de onda reales con SNAC, adecuado para prototipos de TTS o para generar narraciones breves en pipelines de datos.
- Sistemas duales texto+audio: el modo dual permite generar simultáneamente una transcripción y su audio asociado, útil para construir datasets alineados o demostraciones interactivas.
- Investigación sobre arquitecturas circulares eficientes: el backbone de bloques circulares con salida temprana sirve como banco de pruebas para estudiar compromisos entre latencia, consumo energético y precisión en GPUs AMD.
- Prototipado multimodal en una sola GPU de consumo o workstation: con ~1 GB en BF16 y 495,9M de parámetros, cabe en GPUs de gama media para experimentación académica.

## Benchmarks y rendimiento

Resultados de texto y razonamiento con `lm-eval==0.4.13`:

| Modelo | Params | ARC-Easy (acc_norm) | HellaSwag (acc_norm) | PIQA (acc_norm) | LAMBADA Acc | WikiText PPL |
|---|---:|---:|---:|---:|---:|---:|
| Torus 0.1 (Base) | 128.6M | 43,06% | 28,68% | 59,58% | 17,87% | 71,52 |
| GPT-2 Small | 124.4M | 39,90% | 31,23% | 62,73% | 30,80% | 37,79 |
| Torus 0.2 (Base) | 360.4M | 52,74% | 39,37% | 66,76% | 30,45% | 35,18 |
| Torus 0.3 (SFT) | 500.4M | 38,22% | 29,36% | 58,11% | 33,94% | 47,74 |
| **Torus 0.4 (Quad-Modal)** | **495.9M** | **44,44%** | **36,09%** | **59,96%** | 15,51% | 161,88 |
| Pythia-410M @ step4000 | 405.3M | 38,76% | 29,19% | 60,77% | 28,55% | 39,92 |
| GPT-2 Medium | 354.8M | 43,35% | 39,32% | 66,16% | 41,45% | 27,07 |
| OPT-350M | 331.2M | 40,28% | 36,83% | 64,04% | 46,75% | 25,48 |

Resultados multimodales (splits no vistos):

| Tarea | Métrica | Valor |
|---|---|---|
| Detección SoM (COCO val, 60 imágenes) | Tasa de parseo de cajas | 100,0% |
| Detección SoM (COCO val, 60 imágenes) | Mejor IoU medio | 0,2591 |
| Detección SoM (COCO val, 60 imágenes) | Recall@0.5 | 15,48% |
| Document / Chart QA (`the_cauldron/chartqa`, 60 páginas) | Exact-answer relajada | 15,0% |
| ASR (LibriSpeech test-clean, 30 clips) | WER medio | 1,5639 |
| TTS / Dual (LibriSpeech test-clean, 30 clips) | Tokens SNAC generados | 195-228 |
| TTS / Dual (LibriSpeech test-clean, 30 clips) | RMS Dual / TTS | 0,0505-0,0540 / 0,0114 |

Telemetría de sistemas (MI300X, `amd-smi`, batch_size=1):

| Modo | Velocidad | Potencia media | Energía / 1M tokens | Tasa de salida temprana |
|---|---:|---:|---:|---:|
| Torus 0.4 (Full 20L) | 112,5 tok/s | 266,7 W | 2.370,2 kJ | 0,0% |
| Torus 0.4 (Early-Exit ≥ 0,35) | 122,5 tok/s | 259,9 W | 2.122,3 kJ (-10,5%) | 25,78% |

## Requisitos de hardware

- VRAM estimada para inferencia: ~1 GB en BF16 (pesos de 1,03 GB); en cuantizaciones de menor precisión no se han publicado datos, pero cabría esperar valores inferiores a 1 GB.
- GPU recomendadas: entrenado y evaluado en AMD MI300X; por tamaño, cualquier GPU con 2 GB de VRAM o más debería poder ejecutarlo en BF16.
- Cabe en GPU de consumo: sí, en cualquier GPU de gama media o superior con al menos 2 GB de VRAM.
- Opciones de despliegue: el repositorio incluye `inference.py` y `requirements.txt` para ejecución directa con Python; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 112,5 tok/s en modo completo y 122,5 tok/s con salida temprana (batch_size=1 sobre MI300X).

## Comparativa con modelos similares

| Modelo | Params | Contexto | ARC-Easy | HellaSwag | PIQA | LAMBADA | WikiText PPL | Licencia |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Torus 0.4 | 495,9M | 1024 | 44,44% | 36,09% | 59,96% | 15,51% | 161,88 | Apache 2.0 |
| Torus 0.2 (Base) | 360,4M | 1024 | 52,74% | 39,37% | 66,76% | 30,45% | 35,18 | Apache 2.0 (según repositorio) |
| GPT-2 Medium | 354,8M | 1024 | 43,35% | 39,32% | 66,16% | 41,45% | 27,07 | MIT (según OpenAI) |
| OPT-350M | 331,2M | 2048 | 40,28% | 36,83% | 64,04% | 46,75% | 25,48 | OPT-175B (según Meta) |
| Pythia-410M @ step4000 | 405,3M | 2048 | 38,76% | 29,19% | 60,77% | 28,55% | 39,92 | Apache 2.0 (según EleutherAI) |

Torus 0.4 es el único de la comparativa con capacidades multimodales (visión, audio y documentos), a costa de un rendimiento de texto claramente inferior en perplejidad y LAMBADA frente a GPT-2 Medium, OPT-350M y su propio predecesor Torus 0.2. En ARC-Easy supera a GPT-2 Medium, OPT-350M y Pythia-410M.

## Limitaciones y advertencias

- El rendimiento de texto en WikiText (PPL 161,88) y LAMBADA (15,51%) es muy inferior al de modelos del mismo tamaño, según reconoce la propia model card, porque la etapa 2 se entrenó solo con pares multimodales enmascarados y tokens de audio discretos sin continuación de documento en bruto.
- El WER medio de ASR es de 1,5639, lo que indica que el modelo genera inglés fluido en lugar de transcripción literal; no es fiable para ASR de producción.
- La precisión de detección visual es baja: Recall@0.5 del 15,48% y mejor IoU medio de 0,2591 en COCO val.
- La precisión de Document/Chart QA es del 15,0% en exact-answer relajada sobre 60 páginas no vistas.
- Contexto limitado a 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo soporta inglés.
- No sintetiza píxeles de imagen nuevos: la anotación visual dibuja cajas sobre la imagen de entrada.
- Es un modelo de investigación con 0 descargas y 0 likes en el momento de la ficha; no se ha validado en producción.
- Riesgo de alucinación en tareas de QA y OCR no cuantificado en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el estado de investigación y las métricas pobres desaconsejan su uso en producción sin validación adicional.
- No se documenta soporte de tool calling ni de agentes, lo que limita su integración en pipelines automatizados.

## Enlaces

- Hugging Face: https://huggingface.co/Xerv-AI/Torus-0.4
- Repositorio de código: no disponible (el README indica clonar el propio repo de Hugging Face)
- Paper: no disponible
- Demo: no disponible
- Datasets de entrenamiento: `detection-datasets/coco`, `HuggingFaceM4/the_cauldron`, `openslr/librispeech_asr`, `yahma/alpaca-cleaned`
