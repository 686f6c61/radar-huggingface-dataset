# Patriot-OSS/Patriot-Qwen4-35B-A3B-GGUF

## Resumen

Patriot-Qwen4-35B-A3B-GGUF es una cuantización GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por Patriot-OSS y orientada a ejecución local en GPU de gama doméstica con 6-8 GB de VRAM. El modelo combina una arquitectura híbrida MoE (35B parámetros totales, 3B activos por token) con una tabla de n-gramas por capa denominada Engram de 20.5B elementos, lo que explica que los metadatos del Hub reporten 56.376.690.560 parámetros totales. El repositorio ocupa 27.9 GB y se distribuye en dos shards GGUF más un proyector multimodal y un borrador de decodificación especulativa.

La propuesta técnica de esta build es mantener intactos los 120 tensores de expertos enrutados (heredados de la cuantización GSQ-RCO IQ3_XXS de ISTA-DASLab) y comprimir únicamente la ruta densa residente en GPU, con un ahorro declarado de 275.32 MiB de VRAM estática. Según el autor, esto permite ejecutar el modelo con 64K-128K de contexto sin spill de VRAM en una RTX 4060 de 8 GB usando llama.cpp sin modificar (b13468), con decodificación especulativa opcional DFlash2.

El pipeline declarado es image-text-to-text, la licencia es Apache-2.0 y la biblioteca es gguf. El modelo está pensado para cargas de trabajo de programación, agentes y visión en entornos locales con memoria de sistema limitada pero suficiente (32 GB de RAM recomendados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida MoE + Engram: 40 capas (30 Gated DeltaNet + 10 de atención completa dispersa), 256 expertos enrutados con 8 activos por token, tabla per-layer n-gram (Engram) |
| Parametros totales | 56.376.690.560 elementos (35B MoE + 20.5B de tabla Engram) |
| Parametros activos | 3B por token |
| Longitud de contexto | 64K-128K (declarado por el autor) |
| Tipos de cuantizacion | IQ3_XXS (expertos enrutados), Q6_K (expertos compartidos y hyper-connections), Q8_0 (proyecciones densas, router gates, embeddings), IQ4_NL (tabla Engram), BF16 (proyector de visión) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (2 shards principales + mmproj BF16 + draft DFlash2) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas Gated DeltaNet (atención lineal recurrente) con capas de atención completa dispersa, más una capa MoE de 256 expertos enrutados de los que se activan 8 por token. Adicionalmente incorpora una tabla de n-gramas por capa (Engram) de 20.5B elementos que actúa como memoria de lookup y que en esta build se mantiene en RAM del sistema (10.73 GiB) sin coste de VRAM.

La cuantización de Patriot-OSS parte de la build GSQ-RCO IQ3_XXS de ISTA-DASLab y aplica una compresión selectiva de la ruta densa: los expertos compartidos y hyper-connections pasan de Q8_0 a Q6_K (280 tensores), las proyecciones 2D residentes en GPU pasan de BF16 a Q8_0 (74 tensores) y los router gates de F32 a Q8_0 (40 tensores). El autor reporta fidelidad coseno ≥ 0.9997 para Q6_K y ≥ 0.99996 para Q8_0, y declara que los 120 tensores de expertos enrutados se mantienen bit-exactos respecto al upstream. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en el modelo base.

La build incluye un borrador de decodificación especulativa DFlash2 (246.3 MB, mezcla Q4_K/Q6_K) que el modelo objetivo verifica token a token para mantener la salida sin pérdida.

## Capacidades

- Generación de texto conversacional en pipeline image-text-to-text.
- Programación y generación de código (etiqueta coding en la model card).
- Razonamiento agéntico y multi-paso (etiqueta agentic).
- Capacidades de visión mediante el proyector `qwen3vl_merger` en BF16 (0.84 GiB), ejecutable en CPU con `--no-mmproj-offload`.
- Soporte de decodificación especulativa con DFlash2 para acelerar la generación de código.
- Ejecución en llama.cpp sin fork (versión ≥ b13468).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- No se detalla soporte explícito de tool calling ni function calling en la información disponible.

## Casos de uso

- Programación asistida en estación local: el modelo puede generar y completar código en un IDE con GPU de 8 GB, aprovechando la decodificación especulativa DFlash2 (hasta 58.2 tok/s en código según el autor) y los 64K-128K de contexto para incluir varios ficheros en el prompt.
- Agentes autónomos en local: la etiqueta agentic y la ventana de contexto extendida permiten cadenas de razonamiento multi-paso sobre repositorios o tareas de automatización sin depender de API externa.
- Análisis de imágenes con texto: el proyector multimodal permite describir capturas, diagramas o documentos escaneados; al poder ejecutarse en CPU con `--no-mmproj-offload`, no consume VRAM adicional.
- Asistente de código en pipelines de CI: integrable vía llama.cpp o servidor compatible con endpoints para revisar diffs, generar tests o resumir cambios en un runner con GPU modesta.
- Prototipado de investigación en MoE: la combinación de expertos enrutados con tabla Engram y cuantización selectiva permite estudiar el comportamiento de modelos MoE híbridos en hardware de consumo.
- Despliegue en portátiles con 6-8 GB de VRAM: el diseño "Lean" con ruta densa reducida en 275.32 MiB permite ejecutar un modelo de 35B activos (3B) en GPUs de gama media sin spill WDDM en Windows.
- Chat multimodal de bajo coste: conversaciones con imágenes y contexto largo en entornos sin conexión, manteniendo la tabla Engram en RAM del sistema.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Decodificación standalone (RTX 4060 8 GB) | 49.8 tok/s |
| Decodificación con DFlash2 en código | 58.2 tok/s |
| Prefill | 924-962 tok/s |
| Suite de fiabilidad (b13468) | 15/18 PASS |
| Huella GPU del modelo | 1,550.08 MiB |
| Ahorro de VRAM ruta densa | 275.32 MiB |
| Contexto sin spill | 64K-128K |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1.55 GB para la ruta densa del modelo principal, más ~0.23 GB si se usa el borrador DFlash2; los expertos enrutados (11.28 GiB) y la tabla Engram (10.73 GiB) se mapean en RAM del sistema.
- RAM del sistema: 32 GB recomendados, 24 GB mínimo con NVMe rápido (mmap).
- GPU verificada: RTX 4060 8 GB (Intel Core i5-13400F, 32 GB DDR4-3200, Windows 11, driver 621.40).
- Cabe en GPU de consumo de 6-8 GB (etiquetas small-vram, 8gb-vram, 6gb-vram).
- Despliegue: llama.cpp ≥ b13468 sin modificar; el proyector multimodal puede ejecutarse en CPU con `--no-mmproj-offload`.
- Latencia y throughput: 49.8 tok/s standalone y 58.2 tok/s en código con DFlash2; prefill 924-962 tok/s (cifras del autor).
- No se especifican requisitos para GPUs de datacenter (A100, H100) en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Patriot-Qwen4-35B-A3B-GGUF (esta build) | 56.4B totales / 3B activos | 64K-128K | Apache-2.0 | Cuantización GGUF optimizada para 6-8 GB VRAM, con DFlash2 y proyector multimodal |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE / 3B activos + Engram | no disponible | Apache-2.0 | Modelo original sin cuantizar; requiere pesos completos en BF16/FP16 |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B MoE + Engram | no disponible | Apache-2.0 | Cuantización GSQ-RCO IQ3_XXS de referencia; ruta densa sin comprimir |

## Limitaciones y advertencias

- Los expertos enrutados y la tabla Engram residen en RAM del sistema; con menos de 24 GB de RAM el rendimiento puede degradarse por paginación.
- La cuantización IQ3_XXS de los expertos enrutados introduce pérdida de precisión respecto al modelo base en BF16; el autor no publica métricas de calidad end-to-end más allá de la suite de fiabilidad 15/18.
- Los benchmarks de tok/s y la suite de fiabilidad son declaraciones del autor en un entorno concreto (RTX 4060 8 GB, Windows 11); no se han verificado de forma independiente.
- No se especifican los idiomas soportados ni el comportamiento multilingüe.
- Riesgo de alucinación inherente a modelos de este tamaño; no se documentan mitigaciones específicas.
- La licencia Apache-2.0 permite uso comercial, pero la atribución de componentes upstream (Qwen, ISTA-DASLab, Unsloth AI, RadixArk) debe respetarse según el fichero NOTICE.
- El soporte de tool calling y function calling no está documentado explícitamente.
- El pipeline declarado es image-text-to-text; no se detalla el comportamiento en tareas puramente de texto sin el proyector.

## Enlaces

- Hugging Face: https://huggingface.co/Patriot-OSS/Patriot-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización upstream GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- llama.cpp b13468: https://github.com/ggml-org/llama.cpp/releases/tag/b13468
- Paper referenciado (tag arxiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper referenciado (tag arxiv:2605.00649): https://arxiv.org/abs/2605.00649
