# pier0u/Muse-Glimmer-1.5-30B-oQ4h

## Resumen
Muse-Glimmer-1.5-30B-oQ4h es una cuantización de precisión mixta de tipo trellis (esquema oQh v2, nivel oQ4h) del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario pier0u en Hugging Face como cuantización comunitaria no oficial. El pack reduce el checkpoint BF16 original (59,58 GB en 12 shards) a 19,14 GiB repartidos en 5 shards, con 416 módulos trellis y una tasa efectiva medida de 4,67 bits por peso en las capas lineales del modelo de lenguaje.

El modelo de base es un VLM conversacional con torre de visión de 50 capas y backbone de atención densa con compuertas (52 capas, 8 proyecciones cuantizadas por capa). Esta cuantización mantiene en BF16 sin cuantizar la torre de visión, el adaptador, la proyección y las capas norm, y aplica esquemas afines de 5 y 6 bits a embeddings y cabeza de salida respectivamente.

Su relevancia es limitada pero concreta: permite ejecutar un VLM de ~30B en Apple Silicon con memoria unificada de 96 GiB o menos, con unos 20,1 GiB residentes estimados, a cambio de atarse al runtime oMLX y a builds que registren el tipo de modelo `muse_glimmer` para trellis v2.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención con compuerta (gated attention) y torre de visión ViT de 50 capas; modelo base VLM image-text-to-text |
| Parámetros totales | 30B (según el nombre del modelo; recuento de parámetros sin verificar) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Trellis oQh v2 nivel oQ4h (4,67 bpw efectivos en 416 lineales del LM); lm_head en afín de 6 bits (6,50 bpw); embed_tokens en afín de 5 bits (5,50 bpw); torre de visión, adaptador, proyección y norms en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada del repo fuente) |
| Formato de pesos | MLX safetensors (5 shards, 2.688 tensores), cuantización oQh v2 |

## Arquitectura y entrenamiento
El checkpoint fuente es un VLM conversacional con backbone de atención densa con compuertas: 52 capas y 8 proyecciones lineales cuantizadas por capa (q_proj, k_proj, v_proj, o_proj, gate_proj de atención, gate_proj, up_proj y down_proj del MLP). La torre de visión tiene 50 capas y se acompaña de un adaptador y una proyección hacia el espacio del modelo de lenguaje. Las proyecciones cuantizadas se agrupan por rol de productor en el esquema oQh: q, k, v y la compuerta de atención leen la entrada pre-atención (rol "in" con un vector de signo compartido), o_proj y down_proj son "own", y gate y up del MLP leen el residual post-atención (rol "post").

La cuantización se construyó con el cuantizador oQh trellis de oMLX mediante `quantize_oq_streaming(hadamard=True, oq_level=4, stream_calibration=True)` sobre el BF16 original (commit `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`), con calibración imatrix del conjunto `oqe_code_multilingual` (128 muestras × 512 tokens, tamaño de grupo 64), rotaciones Hadamard y escalas por grupo. La distribución de códigos trellis entre los 416 lineales es t5 en 286, t4 en 104 y t6 en 26, según la escalera TRELLIS_LADDER. La compilación se realizó en un Apple M2 Max de 96 GiB con macOS, en 19,63 horas, usando la rama `feat/muse-glimmer-oqh` (commit local `76fb5487`, propuesto como `4941309f` en el PR #6999 de oMLX).

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) ni sobre innovaciones de entrenamiento. Sí se indica que no hay tensores MTP y que la ruta especulativa de Meta es un drafter separado denominado `-assistant` DFlash-2.

## Capacidades
- Generación de texto conversacional multi-turno (pipeline image-text-to-text).
- Comprensión de imágenes y texto combinados: respuestas sobre imágenes, OCR y preguntas visuales (smoke tests con OCR exacto y prueba de forma/color con el flag de recast desactivado).
- Razonamiento y matemáticas: no hay datos específicos publicados; las capacidades exactas del modelo base no están documentadas en la información disponible.
- Generación de código: no hay datos específicos publicados; la calibración usó un conjunto code/multilingual, pero no se documentan resultados.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo de pensamiento (etiquetas think): no disponible.
- Visión: sí, torre ViT de 50 capas en BF16; requiere builds de oMLX con el fix #7097 para evitar desbordamiento en fp16 si se activa el recast de activaciones.

## Casos de uso
- Atención al cliente con imágenes: el modelo puede recibir capturas, fotos de producto o documentos escaneados y responder en conversación, aprovechando el pipeline image-text-to-text; adecuado en Mac con memoria unificada donde no hay GPU CUDA.
- OCR y extracción de datos de documentos: la torre de visión en BF16 sin cuantizar conserva precisión en OCR (verificado en smoke tests); útil para digitalizar facturas o formularios en local.
- Asistentes de accesibilidad en escritorio macOS: descripción de imágenes y respuesta a preguntas visuales integradas en aplicaciones nativas mediante MLX, con ~20 GiB residentes.
- Prototipado e investigación de cuantización trellis: el pack sirve como referencia reproducible de oQ4h con 4,67 bpw medidos, útil para comparar con oQ4h-fp16 y oQ2.5h de la misma familia.
- Evaluación de VLM en entornos sin CUDA: permite probar un modelo de ~30B en Apple Silicon con 96 GiB o menos, sin necesidad de recompilar desde BF16.
- Clasificación y anotación de imágenes por lotes en local: al no requerir servicios en la nube, encaja en flujos con requisitos de privacidad; la velocidad depende del runtime oMLX y del hardware Apple.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: ~20,1 GiB residentes según la estimación del servidor oMLX; 19,14 GiB en disco en 5 shards.
- GPU recomendadas: Apple Silicon con Metal; el pack se compiló y verificó en un Apple M2 Max de 96 GiB. Los kernels trellis oQh son exclusivos de Metal.
- Compatibilidad con GPU consumer: no funciona en GPU NVIDIA/AMD; solo Apple Silicon mediante oMLX.
- Opciones de despliegue: únicamente oMLX con un build que registre `muse_glimmer` para oQh trellis v2 (PR #6999, fusionado en main el 2026-12-29; ninguna release etiquetada, incluida v0.8.10.dev1, lo incluye todavía). No soportado ni verificado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el tiempo de carga verificado fue de ~12 s en oMLX 0.8.9 con #6999 aplicado, y la construcción del pack tardó 19,63 h.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Runtime |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-oQ4h (este) | 30B | No disponible | Trellis oQ4h, 4,67 bpw LM, 19,14 GiB | Apache-2.0 | Solo oMLX en Apple Silicon |
| Muse-Glimmer-1.5-30B-oQ4h-fp16 (misma familia) | 30B | No disponible | Mismo nivel oQ4h, pesos float16 y torre de visión float32 | Apache-2.0 | Solo oMLX en Apple Silicon |
| Muse-Glimmer-1.5-30B-oQ2.5h (misma familia) | 30B | No disponible | Nivel oQ2.5h, orientado a velocidad | Apache-2.0 | Solo oMLX en Apple Silicon |
| Muse-Glimmer-1.5-30B (base BF16) | 30B | No disponible | BF16, 59,58 GB en 12 shards | Apache-2.0 | MLX / otros según soporte |

No se dispone de modelos comparables de otros fabricantes con datos verificables en la información proporcionada.

## Limitaciones y advertencias
- Cargabilidad restringida: las releases estándar de oMLX hasta v0.8.10 inclusive rechazan el pack con `ValueError: oQh format version 2 does not support model type 'muse_glimmer'`; hace falta un build de main posterior al 2026-12-29 con el PR #6999 (el head post-merge no se probó por separado).
- Exclusividad de plataforma: los kernels trellis oQh son Metal-only; no hay soporte verificado en CUDA, ROCm ni CPU.
- Visión con recast de activaciones: en builds hasta 0.8.9, el recast bf16→fp16 por modelo (desactivado por defecto) desbordaba la capa 50 del ViT (máximo fp16 65504) y producía caracteres U+FFFD en las respuestas de imagen; el fix #7097 llega en v0.8.10.dev1, pero la visión con el flag activado no se ha reverificado específicamente en este pack. Recomendación del autor: mantener el flag desactivado salvo verificación.
- Naturaleza comunitaria: no es una release oficial de Meta; el recuento de parámetros de 30B no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Idiomas, contexto y sesgos: no disponibles en la documentación; no hay evaluación de sesgos ni de alucinación publicada.
- Licencia Apache-2.0: permite uso comercial, pero el propio pack hereda la licencia del repositorio fuente verificado; conviene revisar los términos del modelo base antes de producción.
- Calibración de cuantización: realizada con un conjunto code/multilingual de 128 muestras × 512 tokens y grupo 64; el comportamiento en dominios fuera de esa distribución no está medido.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente al BF16 original ni frente a otros modelos.

## Enlaces
- Pack en Hugging Face: https://huggingface.co/pier0u/Muse-Glimmer-1.5-30B-oQ4h
- Variante oQ4h-ft16: https://huggingface.co/pier0u/Muse-Glimmer-1.5-30B-oQ4h-fp16
- Variante oQ2.5h: https://huggingface.co/pier0u/Muse-Glimmer-1.5-30B-oQ2.5h
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- PR de soporte oQh para muse_glimmer: https://github.com/jundot/omlx/pull/6999
- Issue de desbordamiento del ViT: https://github.com/jundot/omlx/issues/6967
- PR del fix de recast de visión: https://github.com/jundot/omlx/pull/7097
