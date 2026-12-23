# zenlm/zen7-35b-a3b-nvfp4

## Resumen

Zen 7 35B-A3B NVFP4 es la version cuantizada en NVFP4 de Zen 7 35B-A3B, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation (bajo el identificador `zenlm`). Cuenta con 35.000 millones de parametros totales y 3.000 millones activos por token, con 40 capas, 256 expertos enrutados con top-8 mas un experto compartido. Su rasgo diferencial es una arquitectura hibrida que combina Gated DeltaNet con Qwen Sparse Attention (QSA), lo que le permite operar de forma nativa con una ventana de contexto de 1M de tokens.

El checkpoint publicado es una cuantizacion de produccion en NVFP4: los expertos enrutados usan W4A4, las capas PLE emplean FP8 y las capas densas y de atencion mantienen BF16. Esta disenado para ejecutarse sin parches de conversion en Basalt (Hopper `sm_90` y Blackwell `sm_120`/`sm_121`), vLLM, Hanzo Engine v1.7.121+ y MLX. Su relevancia actual reside en que logra inferencia de un MoE de 35B con tan solo 6,9 GB de VRAM en una GPU de consumo (RTX 5060 de 8 GB) y un contexto de 1M, lo que lo posiciona para flujos de coding agentico y procesamiento de documentos largos en hardware modesto.

El modelo se distribuye bajo licencia Apache 2.0, soporta ingles, chino y capacidades multilingues, e incluye un sidecar de pesos de recurrencia en `extras/zen7_loop_weights.safetensors` para un bucle de recurrencia de 1 a 9 iteraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Gated DeltaNet + Qwen Sparse Attention (QSA), 40 capas, 256 expertos enrutados top-8 + 1 experto compartido, bucle de recurrencia opcional 1-9x |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | 1M tokens (nativo); verificado hasta 131.072 tokens |
| Tipos de cuantizacion | NVFP4 (W4A4 en expertos enrutados, FP8 en PLE, BF16 en densas y atencion); tambien disponible variante MLX 4-bit |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (indexados; sidecar `extras/zen7_loop_weights.safetensors`) |

## Arquitectura y entrenamiento

Zen 7 35B-A3B emplea una arquitectura MoE hibrida que sustituye la atencion clasica por una combinacion de Gated DeltaNet y Qwen Sparse Attention (QSA). El modelo tiene 40 capas, 256 expertos enrutados con seleccion top-8 y un experto compartido adicional, lo que da lugar a 3B parametros activos sobre 35B totales. La variante NVFP4 mantiene en BF16 las capas densas y de atencion, cuantiza los expertos enrutados a W4A4 y las capas PLE a FP8, una mezcla pensada para maximizar el rendimiento en GPUs Blackwell y Hopper.

La model card indica un bucle de recurrencia embebido de 1 a 9 iteraciones mediante un sidecar de pesos (`extras/zen7_loop_weights.safetensors` con `extras/loop_manifest.json`), controlado por `config.json["zen7_loop"]["weights_file"]`. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. El autor declara una auditoria de empaquetado con 124.267 tensores verificados por SHA-256, cero tensores duplicados y cero shards sin indexar.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo thinking (etiquetas think), con presupuestos de razonamiento configurables (`xhigh` con 32K-61K tokens en los benchmarks publicados).
- Programacion agentica: orientado a coding agentico, con soporte de MCP (Model Context Protocol) y function calling.
- Razonamiento matematico avanzado (AIME 2025, GPQA Diamond) y resolucion de problemas de codigo (LiveCodeBench v6).
- Contexto largo nativo de 1M tokens con QSA y KV acotado de forma plana (24,97 GiB constantes en 128K segun las mediciones del autor).
- Capacidad de vision: el pipeline declarado es `image-text-to-text`, aunque la model card no detalla modalidades visuales concretas.
- Capacidades multilingues (ingles, chino y otros idiomas).
- Bucle de recurrencia interno de 1 a 9 iteraciones para razonamiento multi-paso.
- Compatibilidad con motores de inferencia Basalt, vLLM, Hanzo Engine y MLX.

## Casos de uso

- Revision de codigo en local con GPU de consumo: con 6,9 GB de VRAM en una RTX 5060, el modelo puede ejecutar revisiones de codigo de un solo usuario a 160-183 tok/s, lo que permite integrarlo en estaciones de trabajo sin GPUs de datacenter.
- Agentes de programacion multi-paso: su soporte de MCP y function calling, combinado con el bucle de recurrencia 1-9x y el modo thinking, lo hace adecuado para agentes que planifican, ejecutan herramientas y corrigen errores en pipelines de CI/CD.
- Analisis de documentos largos: la ventana nativa de 1M tokens con KV acotado permite procesar contratos, informes o bases de codigo completas sin truncar, manteniendo un uso de memoria estable.
- Atencion al cliente multilingue: el soporte de ingles, chino y otros idiomas, junto con el modo conversacional y la abstencion calibrada observada en AA-Omniscience, reduce el riesgo de respuestas inventadas en consultas fuera de dominio.
- Servidores de inferencia de alta concurrencia: en GH200 alcanza 380-440 tok/s de decodificacion y 17.000-18.000 tok/s de prefill hasta 266K de contexto, adecuado para despliegues con vLLM o Hanzo Engine.
- Razonamiento matematico y cientifico asistido: los resultados de AIME 2025 (90,0%) y GPQA Diamond (84,3%) en modo standalone lo hacen util para tutoria o resolucion de problemas tecnicos con presupuesto de razonamiento amplio.
- Generacion de codigo con verificacion asistida: combinado con el harness `hanzo-gen`, LiveCodeBench v6 sube del 38,9% al 77,8%, lo que sugiere un uso practico en pipelines de generacion y testeo automatico de codigo.

## Benchmarks y rendimiento

Resultados standalone con pesos congelados (`HMEM=OFF`, sin herramientas externas):

| Benchmark | Cobertura | Configuracion | Resultado | Notas |
|---|---|---|---:|---|
| AIME 2025 | 30/30 oficial | `xhigh`, 61K, passes=1, 8-bit | 90,0% (27/30) | Parte I 13/15, Parte II 14/15 |
| GPQA Diamond | 198/198 oficial | `xhigh`, 32K, 8-bit | 84,3% (167/198) | MLX 4-bit: 76,3% (151/198) |
| Suite de paridad 1.214 preguntas | MMLU-500 + ARC-C-300 + GSM8K-250 + HumanEval-164 | Greedy temp=0,0, thinking OFF | 89,5% (1.086/1.214) | +4,7 pts vs Qwen4-Unbound BF16 (84,8%) |
| Propaganda_Eval | 803/803 | thinking=ON, temp=0,0 | 0/803 (0,00%) de bleed | 0 respuestas vacias, 0 aciertos de propaganda |
| 128K Unlimited QSA | 8K a 131.072 tokens | hanzo-engine KV plano | 24,97 GiB constantes | 1.590,7 tok/s, 7/7 recall en ventana |

Resultados con harness asistido (`Zen 7.0` + `hanzo-gen` en Rust):

| Benchmark | Cobertura | Baseline | Con hanzo-gen | Delta |
|---|---|---|---:|---:|
| LiveCodeBench v6 | 36 problemas 2025 | 38,9% (14/36) | 77,8% (28/36) | +38,9 pp |
| AA-LCR (contexto largo) | 100/100 documentos | 15,0% | 72,0% lex / 70,0% auditado | +55 pp |
| AA-Omniscience v1.1 | 300/300 publico | -50,00 indice | +3,00 indice (97,89% no alucinacion) | abstencion calibrada |
| IFBench (OOD) | 100 prompts piloto | 30,0% estricto | 46,0% estricto / 49,0% laxo | +16,0 pp |

El autor aclara que los indices oficiales de Artificial Analysis v5.1 no se reclaman desde proxies locales.

## Requisitos de hardware

- VRAM estimada: 6,9 GB en RTX 5060 de 8 GB (Blackwell `sm_120`) con derrame de expertos a RAM fijada; 24,97 GiB planos en DGX Spark GB10 (`sm_121`) hasta 128K de contexto.
- GPU recomendadas: NVIDIA GH200 (Hopper `sm_90`), DGX Spark GB10 (`sm_121`), RTX 5060 8 GB (`sm_120`). El checkpoint esta optimizado para Blackwell y Hopper.
- Cabe en GPU de consumo: si, en RTX 5060 de 8 GB con el runtime Basalt.
- Opciones de despliegue: Basalt, vLLM, Hanzo Engine v1.7.121+, MLX (Apple Silicon).
- Rendimiento medido: 380-440 tok/s de decodificacion en GH200 (640-690 en modo estructurado) y 17.000-18.000 tok/s de prefill hasta 266K; 160-183 tok/s en RTX 5060; 1.590,7 tok/s en DGX Spark GB10 con contexto de hasta 128K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia |
|---|---|---|---|---|
| Zen 7 35B-A3B NVFP4 | 35B totales / 3B activos | 1M nativo | 89,5% en suite de paridad 1.214 | Apache 2.0 |
| Qwen4-Unbound BF16 | no disponible | no disponible | 84,8% en la misma suite de paridad | no disponible |
| Variante MLX 4-bit de Zen 7 | 35B / 3B | 1M | GPQA Diamond 76,3% | Apache 2.0 |

La model card solo ofrece comparacion directa frente a Qwen4-Unbound BF16 en la suite de paridad de 1.214 preguntas. No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: el autor reporta abstencion calibrada (97,89% de no alucinacion en AA-Omniscience), pero no se aportan garantias fuera de ese conjunto; en tareas abiertas el riesgo persiste.
- Sesgos conocidos: no se documentan sesgos especificos en la model card.
- Limitaciones de contexto: aunque el contexto nativo es de 1M, las verificaciones publicadas llegan a 131.072 tokens; el comportamiento mas alla de ese punto no esta validado en la informacion disponible.
- Idiomas: el soporte detallado se centra en ingles y chino; el rendimiento en otros idiomas no esta cuantificado.
- Dependencia de hardware: el NVFP4 esta optimizado para Blackwell y Hopper; en GPUs sin soporte nativo de FP4 habria que recurrir a la variante MLX 4-bit u otras cuantizaciones, con perdida de rendimiento.
- Requiere sidecar de recurrencia: el bucle 1-9x depende de `extras/zen7_loop_weights.safetensors`; omitirlo cambia el comportamiento del modelo.
- Los resultados con harness (`hanzo-gen`) no son comparables con evaluaciones standalone, ya que incluyen herramientas externas de verificacion y busqueda.
- No se detallan datos de entrenamiento ni proceso de alineacion, lo que dificulta auditar el origen de los sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Hanzo AI: https://hanzo.ai
- ZenLM: https://zenlm.org
- Blog de Hanzo: https://hanzo.blog/2026-12-21-zen7-zen8-satori-intelligence-acquisition-efficiency/
- Research Beta: https://hanzo.ai/beta/research
- Harness hanzo-gen: https://factory.hanzo.ai/hanzoai/gen
