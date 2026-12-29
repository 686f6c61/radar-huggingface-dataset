# tensorfiend/tunevlm-gemma4-12b

## Resumen

TuneVLM (Gemma 4 12B) es un modelo multimodal vision-lenguaje de 12B parámetros publicado por el usuario tensorfiend, derivado por post-entrenamiento de `google/gemma-4-12B-it`. Su tarea es especializada: componer, revisar y ejecutar código JavaScript de música live-coding para Strudel a partir de briefs de texto, diálogos multi-turno de edición, fotografías u obras de arte y vídeos silenciosos con cortes de escena. El punto diferencial es que opera sin documentación de Strudel en el contexto de inferencia, algo que los modelos generalistas evaluados en su propio benchmark necesitan en forma de unos 15k tokens de referencia.

El modelo no genera audio de forma directa: produce código Strudel ejecutable que un motor WebAudio (Superdough) renderiza. Se entrenó con un currículum de tres etapas verificadas por ejecución sobre el dataset `tensorfiend/code2music-omni` (11.466 ejemplos), con SFT textual y multimodal seguido de GRPO con recompensas de audio real (compilación AST, similitud LAION-CLAP, alineación visual-audio con EmbeddingGemma-2, estética Meta Audiobox y sincronía de cortes de vídeo).

Es relevante ahora por su enfoque de RLVR (reinforcement learning with verifiable rewards) aplicado a dominios creativos con salida ejecutable, y porque publica resultados de cuantización agresiva (W4A16 GPTQ) combinada con SuffixDecoding que multiplican por 8,5 el rendimiento de decodificación en una única GPU L40S. La licencia Gemma impone condiciones específicas para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (clase `Gemma4UnifiedForConditionalGeneration`), post-entrenada con LoRA y GRPO |
| Parámetros totales | 12B (según el nombre del modelo y el modelo base; el recuento en la model card aparece como no verificado) |
| Parámetros activos | no disponible (no es un modelo MoE según la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (pesos completos publicados), W4A16 GPTQ INT4 de calibración Strudel (7,24 GB para las 328 capas lineales de lenguaje), FP8 KV cache |
| Idiomas soportados | inglés (`en`) |
| Licencia | Gemma |
| Formato de pesos | safetensors (repositorio de 48,9 GB; pesos BF16 fusionados en `merged_model/` y adaptador LoRA GRPO en `final_adapter/` con r=32, alpha=64) |

## Arquitectura y entrenamiento

TuneVLM parte de `google/gemma-4-12B-it` y se post-entrena en tres etapas sobre Code2Music-Omni. La etapa 1 (6.262 ejemplos) es SFT de texto y edición multi-turno, con razonamiento conciso de compositor mediante etiquetas think, sintaxis Strudel verificada (`setcpm`, `arrange()`, soundfonts General MIDI, bancos de sintetizador y batería WebAudio) y edición quirúrgica de código con enmascarado de pérdida en el turno final. La etapa 2 (3.505 ejemplos) es SFT multimodal con mezcla aleatoria por micro-lotes: grounding de composición en fotografías y en vídeos silenciosos nativos a 1 FPS con marcas temporales de corte, lo que elevó el grounding visual no guiado de 0/36 a 36/36 (100%).

La etapa 3 son 1.499 prompts RL disjuntos con GRPO DAPO on-policy (4 prompts) que optimiza recompensas de audio renderizado real: compilación AST en Node puro y salud de WebAudio en Superdough, similitud texto-audio LAION-CLAP, alineación visual-audio con EmbeddingGemma-2, estética Meta Audiobox (CE/PQ) y sincronía de aparición de cortes de vídeo. Las innovaciones destacables son la verificación por ejecución del código generado, el uso de recompensas de audio perceptuales en RL y la combinación de cuantización W4A16 GPTQ con SuffixDecoding de Arctic para la puesta en producción en vLLM.

## Capacidades

- Generación de código JavaScript Strudel ejecutable para música live-coding a partir de descripciones textuales.
- Edición multi-turno de composiciones ya existentes con instrucciones difusas o quirúrgicas.
- Generación de música a partir de imágenes: fotografías y obras de arte (image-to-music).
- Generación de música a partir de vídeos silenciosos con cortes de escena y sincronización de la música al corte (video-to-music).
- Razonamiento de compositor en modo thinking mediante etiquetas think.
- Capacidad de operar sin documentación de Strudel en contexto, reduciendo el coste de prompt.
- Inferencia multimodal conversacional (pipeline `image-text-to-text`).
- Servido optimizado con vLLM (incluye tags de compatibilidad con vLLM y `endpoints_compatible`).
- No consta soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Generación de música para contenido corto en redes sociales: el modelo convierte un brief de texto en código Strudel ejecutable que un frontend basado en WebAudio reproduce, sin depender de un modelo de generación de audio por difusión.
- Sonorización de vídeos de montaje: a partir de un vídeo silencioso con sus marcas de corte, TuneVLM compone una pieza cuya estructura rítmica se alinea con los cortes de escena (mediana de 43,9 ms en el benchmark propio).
- Sonorización de imágenes y artwork: dado un logo, una portada o una ilustración, genera una pieza temática utilizable en exposiciones, vídeos musicales o catálogos interactivos.
- Herramientas de composición asistida en el navegador: el diálogo multi-turno permite editar parámetros concretos (tempo, instrumentación, progresión) de un patrón ya generado sin reescribir la pieza completa.
- Educación musical y talleres de live-coding: el modelo explica y produce patrones Strudel comentados, útil como tutor que traduce descripciones musicales en código didáctico.
- Servicios de música adaptativa para interfaces interactivas: el modelo puede generar y modificar piezas al vuelo en un bucle de edición de cuatro turnos, donde el servidor medido (W4A16 + SuffixDecoding) alcanza 400,3 tok/s y 9,3 s de extremo a extremo.
- Evaluación de cadenas de RLVR sobre código ejecutable: el modelo y su arnés sirven como referencia para diseñar pipelines de entrenamiento con recompensas verificables aplicadas a dominios creativos.

## Benchmarks y rendimiento

### Benchmark multimodal congelado (200 muestras estratificadas, estricto 1-shot)

Los modelos comerciales reciben 15k tokens de documentación de Strudel en contexto; TuneVLM (12B) se evalúa con 0 tokens de documentación. Selección de métricas clave:

| Modelo | Compile (%↑) | Healthy Render (%↑) | Text R (%) | Edit C / R (%) | Image R (%) | Video C / R (%) | CLAP (All / Txt↑) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Gemini 4 Helium (Low, +15k docs) | 94,5 | 88,0 | 84,0 | 100,0 / 83,3 | 88,3 | 95,0 / 93,3 | 0,405 / 0,417 |
| GPT-6.2-Sol (Low, +15k docs) | 88,5 | 86,0 | 90,0 | 86,7 / 83,3 | 93,3 | 78,3 / 76,7 | 0,403 / 0,386 |
| Muse Glimmer 1.5 (+15k docs) | 80,5 | 75,5 | 74,0 | 90,0 / 73,3 | 81,7 | 73,3 / 71,7 | 0,388 / 0,410 |
| Kimi K3.2 Flash (Low, +15k docs) | 58,0 | 53,5 | 50,0 | 86,7 / 73,3 | 50,0 | 51,7 / 50,0 | 0,389 / 0,389 |
| Gemma 4 12B-IT (Base, 0 docs) | 11,0 | 9,5 | 2,0 | 66,7 / 56,7 | 1,7 | 0,0 / 0,0 | 0,383 / 0,199 |
| TuneVLM Stage 3 GRPO (0 docs) | 88,5 | 83,5 | 86,0 | 96,7 / 76,7 | 85,0 | 85,0 / 83,3 | 0,386 / 0,404 |

| Modelo | Vis-Aud (All / Vid↑) | Audiobox (CE / PQ↑) | Cut Sync Med (ms↓) |
|---|---:|---:|---:|
| Gemini 4 Helium (Low, +15k docs) | 0,676 / 0,694 | 6,86 / 7,73 | 39,2 |
| GPT-6.2-Sol (Low, +15k docs) | 0,674 / 0,695 | 6,91 / 7,83 | 31,2 |
| Muse Glimmer 1.5 (+15k docs) | 0,682 / 0,703 | 6,41 / 7,55 | 22,7 |
| Kimi K3.2 Flash (Low, +15k docs) | 0,675 / 0,691 | 6,57 / 7,66 | 45,2 |
| Gemma 4 12B-IT (Base, 0 docs) | 0,718 / — | 6,14 / 7,41 | — |
| TuneVLM Stage 3 GRPO (0 docs) | 0,684 / 0,705 | 6,66 / 7,73 | 43,9 (100% pass) |

### External MusicPrefs Benchmark (120 prompts, prefijo de 10 s, estricto 1-shot)

| Sistema | Rendered N | CLAP ↑ | FAD ↓ | MAD ↓ |
|---|---:|---:|---:|---:|
| MusicGen-Medium (waveform) | 103 | 0,302 | 3,22 | 0,70 |
| MusicGen-Small (waveform) | 103 | 0,284 | 3,20 | 0,66 |
| TuneVLM Stage 1 SFT | 89 | 0,285 | 4,86 | 2,09 |
| TuneVLM Stage 2 SFT | 87 | 0,275 | 5,49 | 1,49 |
| TuneVLM Stage 3 GRPO | 91 | 0,291 | 4,96 | 1,99 |

### Optimización de servido (vLLM + W4A16 GPTQ + SuffixDecoding)

Sobre una única L40S (48 GB) con las 328 capas lineales de lenguaje cuantizadas a Marlin INT4 (7,24 GB) y visión, audio, embeddings y cabeza de salida en BF16, con KV cache FP8:

| Métrica | BF16 | W4A16 + SuffixDecoding |
|---|---:|---:|
| Decodificación por flujo (mediana) | 29,2 tok/s | 247,6 tok/s (8,5x) |
| Decodificación en ediciones de 4 turnos | no disponible | 400,3 tok/s |
| Latencia extremo a extremo (mediana) | no disponible | 9,3 s |
| TTFT en caliente | no disponible | 38 ms |
| Paridad verificada (200 muestras) | — | 85,5% compile, 81,5% render, 80,0% healthy, 0,395/0,406 CLAP, 0,681/0,700 Vis-Aud, 6,53/7,65 CE/PQ, 39,3 ms cut sync (100% pass) |

## Requisitos de hardware

- VRAM: la model card indica pesos BF16 completos en un repositorio de 48,9 GB, lo que implica más de 48 GB solo para pesos; con KV cache y overheads no cabe en una GPU de 48 GB sin cuantizar. Con W4A16 GPTQ INT4 el bloque de lenguaje baja a 7,24 GB, más visión, audio, embeddings y cabeza de salida en BF16 y KV cache FP8, lo que sí cabe holgadamente en 48 GB.
- GPU recomendadas: L40S (48 GB) validada explícitamente para el servido cuantizado; A100 80 GB o H100 80 GB para la inferencia BF16; en consumidor, una RTX 4090 (24 GB) solo permite el camino cuantizado con margen ajustado dado que el resto del modelo permanece en BF16.
- Cuantización en consumer: la ruta W4A16 es la única con probabilidad de encajar en 24 GB; no se han publicado mediciones en tarjetas de gama consumidor.
- Despliegue: vLLM >= 0.35.0 con `transformers >= 5.25.1`, cargando el subdirectorio `merged_model` con `trust_remote_code=True`; soporte de Hugging Face Transformers; el adaptador LoRA `final_adapter/` se puede aplicar por separado. No se menciona compatibilidad con llama.cpp, Ollama ni TGI.
- Rendimiento: 29,2 tok/s en BF16 frente a 247,6 tok/s en decodificación mediana con la configuración cuantizada más SuffixDecoding (400,3 tok/s en ediciones de 4 turnos) y TTFT en caliente de 38 ms en L40S.

## Comparativa con modelos similares

| Aspecto | TuneVLM (Gemma 4 12B) | Gemma 4 12B-IT (base) | MusicGen-Medium / Small | Modelos frontera evaluados (Gemini 4 Helium, GPT-6.2-Sol, Muse Glimmer 1.5, Kimi K3.2 Flash) |
|---|---|---|---|---|
| Parámetros | 12B | 12B | no disponible en la información | no disponibles en la información |
| Contexto | no disponible | no disponible | no disponible | no disponible |
| Compilación Strudel (0 docs vs +15k docs) | 88,5% | 11,0% | no aplica (modelo de audio) | 58,0%-94,5% con 15k docs |
| Render saludable | 83,5% | 9,5% | no aplica | 53,5%-88,0% |
| Image R | 85,0% | 1,7% | no aplica | 50,0%-93,3% |
| CLAP texto-audio | 0,404 | 0,199 | 0,302 / 0,284 | 0,386-0,417 |
| FAD (MusicPrefs) | 4,96 | no evaluado | 3,22 / 3,20 | no aplica |
| Licencia | Gemma | Gemma | licencia del repositorio de MusicGen (no detallada aquí) | propietaria |
| Disponibilidad | Pesos abiertos en HF | Pesos abiertos en HF | Pesos abiertos | solo API |

## Limitaciones y advertencias

- Uso exclusivamente en inglés: el idioma declarado es `en` y no se han publicado datos de rendimiento en castellano.
- La salida es código Strudel, no audio: una parte sustancial del valor depende de disponer de un entorno de ejecución compatible con Superdough/WebAudio; los porcentajes de "render saludable" son del 83,5% en el benchmark propio, no del 100%.
- La calidad perceptual medida con FAD (4,96) y MAD (1,99) queda por detrás de MusicGen (3,22/0,70 y 3,20/0,66) en el benchmark externo, aunque TuneVLM genera código editable y no una onda de audio fija.
- Riesgo de alucinación en sintaxis o APIs de Strudel y en el grounding visual: el grounding en vídeo depende de marcas de corte detectadas previamente y de fotogramas muestreados a 1 FPS.
- Licencia Gemma: exige cumplir sus términos, con restricciones específicas de uso y de redistribución; revisar antes de uso comercial o de derivados.
- El recuento de parámetros del repositorio aparece como no verificado en la información de Hugging Face; la estimación de VRAM debe basarse en la cuantización documentada y en el tamaño del repositorio, no en el nombre del modelo.
- El modelo tiene un alcance deliberadamente estrecho (música Strudel) y sustituye el comportamiento generalista del modelo base, por lo que no es adecuado como asistente general.
- Los pesos completos BF16 ocupan un repositorio de 48,9 GB, lo que complica el despliegue en hardware no cuantizado.
- No consta soporte de tool calling, agentes ni contexto largo más allá de lo que permita el modelo base, cuyo límite no está documentado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tensorfiend/tunevlm-gemma4-12b
- Dataset de entrenamiento: https://huggingface.co/datasets/tensorfiend/code2music-omni
- Space de QA interactivo del dataset: https://huggingface.co/spaces/tensorfiend/code2music-omni-qa-studio
- Código, verificador y arnés de evaluación: https://github.com/shanmukh05/TuneVLM
- Strudel (plataforma de live-coding de referencia): https://strudel.cc
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
