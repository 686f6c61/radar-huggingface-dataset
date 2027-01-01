# NikolaTuring/Agnes-3.1-Pro-MI50-GGUF

## Resumen

Agnes-3.1-Pro-MI50-GGUF es una cuantización GGUF híbrida de precisión mixta del modelo Agnes-3.1-Pro (Agnes-AI/Agnes-3.1-Pro), creada por el usuario NikolaTuring. El modelo base es un vision-language de gran escala de unos 198.000 millones de parámetros totales: un backbone de lenguaje MoE de 56 capas y 146,5B parámetros con ~8,3B activos por token, una tabla n-gram PLE de 51B y un ViT de 0,45B con 27 capas (proyector de visión Qwen3-VL). La cuantización se ha calibrado con imatrix y desplaza la tabla PLE a RAM del sistema, permitiendo ejecutar un contexto completo de 265k tokens en 3 GPU de 32 GB HBM2 (96 GiB de VRAM) y 125 GiB de DDR4.

Lo relevante de esta variante es su estrategia de precisión por clase de tensor: mantiene en BF16 los indexadores sparse QSA, en F32 normas y routers, en Q8_0 el tronco sensible (embeddings, atención y expertos compartidos) y aplica IQ4_NL e IQ4_XS calibrados a las proyecciones MoE. Con un backbone de 77,66 GiB (4,5534 BPW), el resultado es una pérdida de perplejidad en WikiText-2 de solo +0,419 % frente a la referencia Q8_0.

Está pensado para despliegues sobre AMD MI50 (RDNA1/Vega) con Vulkan o ROCm, aunque funciona en cualquier configuración compatible con llama.cpp que tenga suficiente VRAM y RAM. La licencia es Qwen Community License 1.0, con restricciones para uso comercial según sus términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (atención linear gated delta en 42 capas + atención global QSA en 14) + tabla PLE n-gram + ViT Qwen3-VL de 27 capas |
| Parametros totales | ~198B (146,5B backbone + 51B PLE + 0,45B ViT); en el Hub, 51.200.245.760 |
| Parametros activos | ~8,3B por token |
| Longitud de contexto | 265k (configuración verificada con `-c 266240`) |
| Tipos de cuantizacion | Backbone híbrido multi-precisión: BF16 (indexadores QSA), F16 (PLE Conv1D), F32 (normas, routers, parámetros SSM), Q8_0 (tronco sensible), IQ4_NL (down-projections MoE y capas globales), IQ4_XS (gate/up experts interiores); tabla PLE en Q8_0 o Q4_0; proyector de visión F16 |
| Idiomas soportados | en, de, zh |
| Licencia | qwen-community-license-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF dividido en 2 shards para el backbone, más PLE y mmproj separados |

## Arquitectura y entrenamiento

El backbone de lenguaje es un transformer MoE de 56 capas con ~8,3B parámetros activos por token. Combina atención linear gated delta con estado recurrente O(1) en 42 capas y atención global QSA (query-sparse attention) en 14 capas, con `num_key_value_heads=2` y `head_dim=256`. Incluye además una tabla PLE n-gram de 51B parámetros que actúa como expansión de embeddings por token, almacenada en RAM del sistema y consultada con un gather O(1) (flecha `per_layer_token_embd.weight=CPU`). Esta disposición reduce drásticamente el KV cache: solo 14 capas mantienen clave-valor completa más los índices pooled de QSA.

La cuantización aplica calibración imatrix sobre 100 × 512 = 51.200 tokens (Python, Rust, TypeScript, C++20/Vulkan GLSL, Bash/Systemd/SQL, diffs agénticos y tool calling, OpenSCAD/Three.js/CAD, física/electrónica y prosa técnica bilingüe EN/DE), con cobertura de activación superior al 99 % entre expertos enrutados. Según el autor no se documentan detalles del entrenamiento original del modelo base (tokens, composición del dataset, RLHF/DPO). El parche de llama.cpp (`patches/llama-cpp-agnes-3.1-pro.patch`) añade las clases `AgnesProForConditionalGeneration`/`AgnesProForCausalLM`, alias `AgnesMoe*`, mapea `agnes_delta_attention` a `linear_attention` y `agnes_global_attention` a `full_attention`, desactiva MTP si los pesos están recortados y elimina del imatrix las cuatro entradas corruptas `blk.1.ple_conv1d.weight.*` que provocan un fallo de forma en `llama-quantize`.

## Capacidades

- Generación de texto multilingüe en inglés, alemán y chino.
- Comprensión de imagen a texto (pipeline `image-text-to-text`) mediante proyector ViT Qwen3-VL de 27 capas en F16.
- Razonamiento con etiquetas think (modo de razonamiento visible en la generación).
- Razonamiento matemático y de código (Python, Rust, TypeScript, C++20, GLSL, Bash, SQL, además de OpenSCAD y Three.js según la calibración).
- Tool calling y function calling, orientado a flujos agénticos con diffs y multi-step reasoning.
- Contexto largo de 265k tokens para recuperación sparse y tareas agénticas prolongadas.
- Atención híbrida con estado recurrente O(1) que reduce el coste de memoria frente a KV completo en todos los niveles.

## Casos de uso

- **Asistente de código en IDE o en CI/CD**: con tool calling y 265k de contexto, puede revisar repositorios completos, aplicar diffs agénticos y ejecutar tareas multi-paso; los 8,3B parámetros activos mantienen latencia tolerable en GPU de 32 GB.
- **Análisis de documentos e imágenes técnicas**: el proyector ViT permite describir diagramas, capturas de CAD o esquemas de electrónica combinados con texto largo; útil en ingeniería donde los planos y las especificaciones conviven.
- **Agente de atención técnica multi-turno**: 265k tokens permiten mantener sesiones extensas con historial y documentación de soporte inyectada; el modelo razona antes de responder si se quieren trazas verificables.
- **Migración y revisión de código bilingüe EN/DE**: la calibración y el soporte de idiomas cubren documentación técnica inglesa y alemana, adecuado para entornos europeos con base de código mixta.
- **Generación y explicación de shaders GLSL/Vulkan y scripts de sistema**: la calibración imatrix incluyó explícitamente GLSL, Bash y systemd, lo que reduce la deriva en esos dominios.
- **Búsqueda semántica sobre corpus largos**: el índice sparse QSA permite recuperar fragmentos relevantes en ventanas de hasta 265k tokens, útil para RAG agresivo.
- **Despliegue en hardware económico (MI50)**: con Vulkan/ROCm y la tabla PLE en RAM, el modelo es viable en tres MI50 de 32 GB, abaratando la inferencia frente a H100/A100.

## Benchmarks y rendimiento

Evaluación WikiText-2 (32 × 512 = 16.384 tokens, PLE-Q8_0 en RAM) y speeds de sanity en 4 × NVIDIA A40:

| Build | Backbone | BPW | WikiText-2 PPL | ΔPPL vs Q8_0 | Mean KLD | Median KLD | Same Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 reference | 145,18 GiB | 8,5134 | 2,5009 ± 0,0540 | — | — | — | — |
| Agnes-3.1-Pro-MI50-96G-IQ4_XS | 77,66 GiB | 4,5534 | 2,5114 | +0,419 % | 0,063567 | 0,006391 | 92,659 ± 0,289 % |

Sanity generation (4 × NVIDIA A40, prompt de código de un solo turno con etiquetas think):

| Métrica | Valor |
|---|---|
| Prompt eval | 248,1 tok/s |
| Generación | 43,9 tok/s |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM para contexto 265k en 3 × 32 GB HBM2 (96 GiB)**:
  - Backbone de lenguaje: 77,66 GiB.
  - Proyector de visión F16: 0,84 GiB.
  - Contexto 265k con KV F16: 9,02 GiB; con KV Q8_0: 4,85 GiB.
  - Buffers Vulkan: ~3,00 GiB.
  - Total: ~90,52 GiB (KV F16) o ~86,35 GiB (KV Q8_0).
- **RAM del sistema**: 125 GiB DDR4 para la tabla PLE Q8_0 (50,664 GiB); la variante Q4_0 ocupa 26,822 GiB y sirve para máquinas de 64 GB.
- **GPU objetivo**: 3 × AMD MI50 de 32 GB (Vulkan o ROCm). Funciona también en configuraciones más grandes (A40/A100/H100) siempre que se cumplan VRAM y RAM. No cabe en GPU de consumo (RTX 4090 de 24 GB) porque el backbone solo ya ocupa 77,66 GiB, salvo que se recortaran capas, cosa no documentada.
- **Despliegue**: llama.cpp (commit `1579b02545274244eb159d204218d8dfab37baf0` con parche del autor), `llama-server` con shard `-00001-of-00002.gguf`, `--ple`, `--mmproj` y `-ot "per_layer_token_embd.weight=CPU"`. No hay soporte documentado para vLLM, TGI o Ollama.
- **Rendimiento**: 248,1 tok/s de prompt eval y 43,9 tok/s de generación en 4 × A40 (un solo turno). No se han publicado cifras en MI50.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agnes-3.1-Pro-MI50-GGUF (esta variante) | ~198B totales, ~8,3B activos | 265k | PPL WikiText-2 2,5114; 43,9 tok/s gen en 4×A40 | qwen-community-license-1.0 | GGUF en HF con shards y PLE separados |
| Agnes-AI/Agnes-3.1-Pro (base) | ~198B totales, ~8,3B activos | 265k | no disponible para pesos sin cuantizar | qwen-community-license-1.0 | Pesos originales en HF |
| Qwen3-VL (referencia de ViT) | no disponible | no disponible | no disponible en la información | qwen-community-license-1.0 | no disponible en la información |

## Limitaciones y advertencias

- El modelo solo cubre en, de y zh; no hay garantía de calidad en castellano ni en otras lenguas.
- Riesgo de alucinación inherente a un modelo de razonamiento de gran escala; las trazas de etiquetas think deben verificarse antes de confiar en conclusiones de código o de imagen.
- La licencia Qwen Community License 1.0 tiene condiciones específicas para uso comercial; hay que revisar el fichero LICENSE antes de productivizar.
- Requiere aplicar un parche específico a llama.cpp (commit concreto) y un imatrix saneado; usando código upstream sin el parche el modelo no cargará correctamente.
- El contexto de 265k depende de ejecutar la tabla PLE en RAM; sin la flecha `per_layer_token_embd.weight=CPU` no cabe en 96 GiB de VRAM.
- La calibración imatrix está centrada en inglés y alemán; el rendimiento en chino no se ha medido.
- No cabe en GPU de consumo de 24 GB por VRAM del backbone (77,66 GiB), lo que limita su uso a estaciones con varias GPU o GPUs de datacenter antiguas.
- Las cifras de velocidad publicadas (248,1/43,9 tok/s) son de 4 × A40; en MI50 el rendimiento puede ser muy inferior y no se ha publicado ninguna medida.

## Enlaces

- Hugging Face: https://huggingface.co/NikolaTuring/Agnes-3.1-Pro-MI50-GGUF
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Pro
- Repositorio GitHub con parches y scripts: https://github.com/NikolaTuring/Agnes-3.1-Pro-MI50-GGUF
