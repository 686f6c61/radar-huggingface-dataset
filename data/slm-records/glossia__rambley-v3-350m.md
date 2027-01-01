# SLM-Records/glossia__Rambley-V3-350M

## Resumen

Rambley-V3-350M es un modelo de lenguaje de ~350 millones de parámetros desarrollado por SLM-Records (proyecto Glossia), entrenado desde cero sobre una mezcla de aproximadamente 36.000 millones de tokens de datos web filtrados, matemáticas y datos orientados a la elicitación de aprendizaje en contexto. Su objetivo es competir con modelos de tamaño similar (GPT-2 Medium, OPT-350M, Pythia 410M) con una fracción del cómputo de entrenamiento, y acercarse a modelos modernos como SmolLM2-360M o LFM2.5-350M-Base pese a usar uno o dos órdenes de magnitud menos de tokens.

El modelo incorpora varias innovaciones arquitectónicas poco habituales en esta escala: Virtual Head Attention (16 cabezas de consulta «falsas» y 8 físicas), atención con compuerta por cabeza, attention sinks aprendidos, patrón SWA:SWA:GQA con ventana deslizante de 128 tokens, embeddings posicionales HoPE, Hyperconnections de identidad y preentrenamiento a nivel de parche durante el 60 % del presupuesto de tokens.

Es relevante ahora por dos motivos: demuestra que técnicas de arquitectura recientes pueden elevar el rendimiento de modelos sub-500M entrenados con muy pocos tokens, y se distribuye con licencia CC BY-SA 4.0 y pesos en safetensors con código personalizado (`rambley_v2`), lo que lo hace utilizable para experimentación en entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador con SwiGLU, Virtual Head Attention, atención con compuerta por cabeza, attention sinks, patrón SWA:SWA:GQA, HoPE e Hyperconnections de identidad; código personalizado `rambley_v2` |
| Parametros totales | 343.077.360 (~350M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2048 tokens nativos; ventana deslizante de 128 tokens en las capas SWA |
| Tipos de cuantizacion | No disponible en la información proporcionada (entrenado nativamente en BF16) |
| Idiomas soportados | No disponibles en la información proporcionada |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decodificador denso con MLPs SwiGLU, entrenado de forma nativa en BF16 (el autor indica que el sobrecoste de FP8 ralentizaba demasiado el entrenamiento). Destacan la Virtual Head Attention con 16 cabezas de consulta simuladas sobre 8 físicas (Ding et al., 2026), la atención con compuerta por cabeza (Qiu et al., 2025), attention sinks aprendidos en cada cabeza de atención, un patrón de atención SWA:SWA:GQA con la última capa forzada a GQA, ventana deslizante de 128 tokens, embeddings posicionales HoPE tanto en capas SWA como GQA, e Hyperconnections de identidad. La longitud de contexto nativa es de 2048 tokens.

El preentrenamiento consumió aproximadamente 36.000 millones de tokens procedentes de HuggingFaceTB/dclm-edu, common-pile/libretexts_filtered, common-pile/youtube_filtered, OpenBMB/UltraData-Math, gvlassis/ClimbMix, IFM/TxT360-v2 y glossia/picl-text. El 60 % del presupuesto de tokens se entrenó a nivel de parche (Shao et al., 2025; Peng et al., 2026). En cuanto a optimizadores, la model card menciona Muon con LR 0,02 para matrices y Hyperball; el detalle de esta sección está truncado en la información disponible. El autor afirma que no se incluyó datos sintéticos generados por LLM, salvo posible contaminación de las fuentes. No se documenta en la información disponible si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva y modelado de lenguaje causal sobre ventanas de hasta 2048 tokens.
- Razonamiento básico y sentido común evaluado en tareas de opción múltiple (ARC, HellaSwag, PIQA).
- Aritmética y matemáticas básicas: aparece evaluación en Arithmark 3.0 (39,70 %) y entrenamiento con datos de OpenBMB/UltraData-Math.
- Elicitación de aprendizaje en contexto mediante el corpus glossia/picl-text, orientado a que el modelo aproveche ejemplos en el prompt.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Tool calling, function calling, agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multimodales (visión, audio): no disponibles; el modelo es exclusivamente de texto.
- Modo de razonamiento extendido o etiquetas think: no documentado en la información disponible.

## Casos de uso

- Autocompletado y generación de texto en local: con ~350M de parámetros y 2048 tokens de contexto, el modelo puede ejecutarse en portátiles y dispositivos de borde para tareas de redacción asistida sin salida a la red.
- Clasificación y filtrado de documentos por dificultad: su entrenamiento con dclm-edu y datos filtrados lo hace adecuado para puntuar o etiquetar fragmentos educativos y web en pipelines de curación de datasets.
- Generación de preguntas y respuestas de opción múltiple para bancos de evaluación: el modelo está entrenado con datos de matemáticas y libros de texto y ha sido evaluado en ARC y HellaSwag, por lo que puede usarse como generador de borradores de ítems en entornos educativos.
- Investigación sobre arquitecturas eficientes: al combinar Virtual Head Attention, attention sinks, SWA y HoPE en 350M, sirve como banco de pruebas reproducible para estudiar el impacto de cada componente con presupuestos de entrenamiento pequeños.
- Aprendizaje en contexto de pocos ejemplos: el corpus picl-text se diseñó para elicitar esta capacidad, así que encaja en experimentos de few-shot prompting sobre tareas de clasificación o extracción sencillas.
- Prototipado de asistentes de texto de bajo coste: permite validar prompts, plantillas y flujos conversacionales cortos antes de escalar a modelos mayores, gracias a su tamaño reducido y a la licencia abierta.
- Destilación y modelos alumnos: puede actuar como estudiante o como referencia ligera en experimentos de destilación y comparación de recetas de preentrenamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación zero-shot, filtro `none`, métrica `acc_norm` salvo indicación):

| Tarea | Versión | n-shot | Métrica | Valor | Stderr |
|---|---|---|---|---|---|
| arc_challenge | 1 | 0 | acc | 0,2765 | ±0,0131 |
| arc_challenge | 1 | 0 | acc_norm | 0,3183 | ±0,0136 |
| arc_easy | 1 | 0 | acc | 0,6473 | ±0,0098 |
| arc_easy | 1 | 0 | acc_norm | 0,5875 | ±0,0101 |
| hellaswag | 1 | 0 | acc | 0,3844 | ±0,0049 |
| hellaswag | 1 | 0 | acc_norm | 0,4924 | ±0,0050 |
| piqa | 1 | 0 | acc | 0,7095 | ±0,0106 |
| piqa | 1 | 0 | acc_norm | 0,7155 | ±0,0105 |

Comparación con modelos clásicos de ~350M (datos de la model card):

| Métrica | Rambley-V3-350M | Rambley-V2.1-350M | GPT-2 Medium | OPT-350M | Pythia 410M | GPT-3 Medium (cerrado) |
|---|---|---|---|---|---|---|
| HellaSwag | 49,24 | 37,49 | 39,38 | 36,82 | 40,63 | 43,6 |
| ARC-E | 58,75 | 49,71 | 43,60 | 40,19 | 45,92 | 46,5 |
| ARC-C | 31,83 | 28,50 | 25,00 | 23,72 | 24,49 | 29,5 |
| PIQA | 71,55 | 65,89 | 66,38 | 64,36 | 67,30 | 70,2 |
| Arithmark 3.0 | 39,70 % | 36,10 % | 33,80 % | 38,30 % | 36,90 % | N/A |
| Tokens de entrenamiento | ~36B | ~16B | Desconocido (~20B) | 180B | ~300B | ~300B |

Comparación con modelos modernos de ~350M (datos de la model card):

| Métrica | Rambley-V3-350M | SmolLM-360M | SmolLM2-360M | Qwen3-0.6B-Base | LFM2.5-230M-Base | LFM2.5-350M-Base |
|---|---|---|---|---|---|---|
| HellaSwag | 49,24 | 53,44 | 56,33 | 53,68 | 39,29 | 45,16 |
| ARC-E | 58,75 | 63,64 | 68,27 | 58,08 | 59,72 | 68,86 |
| ARC-C | 31,83 | 36,26 | 38,23 | 38,74 | 34,98 | 41,13 |
| PIQA | 71,55 | 71,38 | 71,60 | 69,80 | 63,38 | 67,63 |
| Tokens de entrenamiento | ~36B | 600B | 4T | 36T | 28T | 28T |

Comparación con modelos modernos de ~150M (datos de la model card):

| Métrica | Rambley-V3-350M | Boris-2 | KLM-1.6 | GPT-X3-150M |
|---|---|---|---|---|
| HellaSwag | 49,24 | 50,26 | 45,28 | 46,16 |
| ARC-E | 58,75 | 59,81 | 61,07 | 59,64 |
| ARC-C | 31,83 | 32,00 | 33,53 | 31,31 |
| PIQA | 71,55 | 72,91 | 70,18 | 71,33 |
| Arithmark 3.0 | 39,70 % | 45,10 % | 55,90 % | 50,90 % |
| Parámetros | ~350M | 144M | 99M | 149,4M |
| Tokens de entrenamiento | ~36B | ~200B | ~308B | ~187,5B |

La model card advierte de que, en modelos con entrenamiento a nivel de parche o con superposición de tokens, la cifra de «tokens de entrenamiento» corresponde a tokens de datos y no necesariamente a tokens efectivos.

## Requisitos de hardware

- VRAM estimada: los pesos en BF16 ocupan unos 0,69 GB (343M parámetros × 2 bytes), coherente con el tamaño del repositorio de 0,7 GB. En cuantización de 8 bits serían ~0,35 GB y en 4 bits ~0,18 GB, más la sobrecarga de caché KV y de activaciones, no cuantificada en la información disponible.
- GPU recomendadas: por tamaño cabría en cualquier GPU moderna de consumo; para cargas de entrenamiento o ajuste fino se recomiendan A100, H100 o L40S, aunque no se especifican requisitos oficiales en la información disponible.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4070 y en GPUs de 8 GB o menos; incluso podría ejecutarse en iGPU de gama alta. La cuantización disponible no está documentada.
- Despliegue: al requerir código personalizado (`rambley_v2`) y estados `custom_code`, es necesario usar `trust_remote_code=True`; el soporte en vLLM, llama.cpp, Ollama o TGI no está confirmado en la información disponible. El repo no publica pesos en GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento (HellaSwag / ARC-E / PIQA, acc_norm) | Disponibilidad |
|---|---|---|---|---|---|
| Rambley-V3-350M | ~350M (343.077.360) | 2048 | CC BY-SA 4.0 | 49,24 / 58,75 / 71,55 | Hugging Face, código personalizado, 0 descargas, 0 likes |
| SmolLM2-360M | 360M | 2048 | Apache 2.0 (según información pública) | 56,33 / 68,27 / 71,60 | Ampliamente integrado en herramientas |
| Qwen3-0.6B-Base | 0,6B | 32K o mayor (según información pública) | Apache 2.0 (según información pública) | 53,68 / 58,08 / 69,80 | Disponible en HF y runtimes estándar |
| OPT-350M | 350M | 2048 | Model card OPT (uso comercial permitido con condiciones) | 36,82 / 40,19 / 64,36 | Ampliamente soportado |
| Pythia 410M | 410M | 2048 | Apache 2.0 | 40,63 / 45,92 / 67,30 | Ampliamente soportado |

Rambley-V3-350M supera a los modelos clásicos de su rango con menos tokens de entrenamiento, pero queda por detrás de SmolLM2-360M, LFM2.5-350M-Base y Qwen3-0.6B-Base en todas las métricas publicadas salvo PIQA, donde empata dentro del error estándar. La licencia CC BY-SA 4.0 es más restrictiva que las licencias permisivas habituales en SmolLM2 o Pythia.

## Limitaciones y advertencias

- Tamaño: con ~350M de parámetros y 2048 tokens de contexto, la capacidad de razonamiento y de mantener coherencia en textos largos es muy limitada; los benchmarks propios (ARC-C 31,83 %, HellaSwag 49,24 %) sitúan su nivel por debajo de modelos modernos del mismo tamaño.
- Ventana deslizante de 128 tokens en las capas SWA: aunque la longitud nativa sea 2048 tokens, la atención local de 128 tokens puede degradar la recuperación de información a larga distancia dentro del contexto.
- Alucinación: no hay datos de evaluación de veracidad; en un modelo de este tamaño el riesgo de generar afirmaciones incorrectas es alto, especialmente en matemáticas y datos factuales.
- Sesgos: los datos proceden de mezclas web filtradas (dclm-edu, libretexts, youtube_filtered) y de clustering-mixtures como ClimbMix; no se documenta análisis de sesgos ni de seguridad.
- Idiomas: no se especifica cobertura lingüística; el corpus es predominantemente en inglés, por lo que el rendimiento en castellano no está garantizado.
- Licencia CC BY-SA 4.0: el uso comercial está permitido, pero obliga a compartir bajo la misma licencia las obras derivadas y requiere atribución, lo que puede condicionar su incorporación a productos propietarios.
- Código personalizado: requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar `modeling_*.py` antes de usarlo en producción.
- Estado del repositorio: 0 descargas y 0 likes en la fecha de creación (31 de diciembre de 2026), por lo que carece de validación externa y de comunidad que reporte problemas.
- Mezcla de datos: el autor no descarta contaminación de datos sintéticos procedente de las fuentes originales, lo que podría afectar a evaluaciones comparativas.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/glossia__Rambley-V3-350M
- Discord del proyecto: https://discord.gg/6acXmq3yx2
- Virtual Head Attention (Ding et al., 2026): https://arxiv.org/abs/2610.17959v1
- Headwise gated attention (Qiu et al., 2025): https://arxiv.org/abs/2505.06708v1
- Attention sinks (OpenAI, 2026): https://arxiv.org/abs/2508.10925
- Attention sinks (LLM-Core Xiaomi, 2026): https://arxiv.org/abs/2601.02780
- Ventana deslizante 128 (Qiao et al., 2026): https://arxiv.org/abs/2606.15378
- HoPE positional embeddings (Chen et al., 2024): http://arxiv.org/abs/2410.21216v2
- Identity Hyperconnections (涮月亮的谪仙人, 2026): https://zhuanlan.zhihu.com/p/2010852389670908320
- Patch-level pretraining (Shao et al., 2025): https://arxiv.org/abs/2407.12665v3
- Patch-level pretraining (Peng et al., 2026): https://arxiv.org/abs/2605.06546
- Referencias adicionales citadas en los tags sin enlace directo en la model card: arXiv 2606.16899, arXiv 2610.40362
- Dataset HuggingFaceTB/dclm-edu: https://huggingface.co/datasets/HuggingFaceTB/dclm-edu
- Dataset common-pile/libretexts_filtered: https://huggingface.co/datasets/common-pile/libretexts_filtered
- Dataset common-pile/youtube_filtered: https://huggingface.co/datasets/common-pile/youtube_filtered
- Dataset OpenBMB/UltraData-Math: https://huggingface.co/datasets/OpenBMB/UltraData-Math
- Dataset gvlassis/ClimbMix: https://huggingface.co/datasets/gvlassis/ClimbMix
- Dataset IFM/TxT360-v2: https://huggingface.co/datasets/IFM/TxT360-v2
- Dataset glossia/picl-text: https://huggingface.co/datasets/glossia/picl-text
