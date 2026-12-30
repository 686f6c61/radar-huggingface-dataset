# zooai/zen7

## Resumen

Zen 7 (`35B-A3B`) es un modelo de lenguaje de tipo Mixture-of-Experts con arquitectura híbrida que combina atención lineal y atención dispersa, desarrollado conjuntamente por Zoo Labs Foundation y Hanzo AI, Inc. bajo la marca Zen LM. El repositorio `zooai/zen7` actúa como centro de descubrimiento oficial de Zoo Labs Foundation, mientras que los pesos canónicos se publican bajo la organización `zenlm`.

El modelo emplea un backbone de 40 capas con proporción 3:1 entre Gated DeltaNet (30 capas de atención lineal con estado recurrente constante) y Query-Sparse Attention (10 capas), sobre una autopista de Hyper-Connection de 4 flujos. Incluye 256 expertos enrutados con top-8 más un experto denso compartido, PLE en capa 2 y una ventana de contexto nativa de 1.048.576 tokens.

Su relevancia radica en combinar un contexto de un millón de tokens con 35.000 millones de parámetros totales y solo 3.000 millones activos, orientándose a codificación agéntica con soporte nativo de MCP (HIP-0300) y ejecución multiplataforma mediante `hanzo-engine`. El estado del repositorio es de pre-lanzamiento, pendiente de certificación independiente completa `hanzo-gate` 12/12.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida MoE: 40 capas, 3:1 Gated DeltaNet (30 capas de atención lineal) + Query-Sparse Attention (10 capas), 4-stream Hyper-Connection highway |
| Parámetros totales | 35B (35.000 millones, designación `35B-A3B`) |
| Parámetros activos | 3B (3.000 millones) |
| Longitud de contexto | 1.048.576 tokens (contexto nativo) |
| Tipos de cuantización | BF16, NVFP4, MLX 4-bit, MLX 8-bit, MLX 2-bit (AFQ 4-Level Asymmetric OLS-MSE), GGUF ternario `PTQ1_0` (1.75 bpw), `PQ2_0`, `PLE-Q4_0` |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (BF16), MLX, GGUF, NVFP4 |

## Arquitectura y entrenamiento

El backbone de 40 capas reparte el cómputo entre 30 capas de Gated DeltaNet, atención lineal con estado recurrente de tamaño constante, y 10 capas de Query-Sparse Attention, lo que reduce el coste de atención para secuencias largas hasta el contexto nativo de 1.048.576 tokens. La capa MoE cuenta con 256 expertos enrutados (top-8 activos) y un experto denso compartido, con PLE (Per-Layer Embeddings) aplicado en la capa 2 (`ple_layer_ids=[2]`). Se incluye un sidecar de recurrencia de triple pasada (`extras/zen7_loop_weights.safetensors`).

La identidad de Zen 7, el conocimiento del ecosistema Zoo/Hanzo/Lux, la neutralidad geopolítica y una alineación de rechazo calibrada se incorporan directamente en los pesos, sin adaptadores externos. El despliegue de entrenamiento incluyó QAT (quantization-aware training) con maestro BF16 para recuperar fidelidad en formatos compactos. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto en inglés, chino y multilingüe.
- Codificación agéntica con soporte nativo de etiquetas `<tool_call>` y herramientas MCP de Hanzo (HIP-0300).
- Ejecución agéntica en harness mínimo y razonamiento multi-paso.
- Contexto extenso de 1.048.576 tokens para tareas de retrieval y análisis de documentos largos.
- Variantes especializadas: Zen 7 Coder (codificación agéntica) y Zen 7 Cyber (ciberseguridad y AppSec autorizado).
- Identidad sin system prompt y alineación de rechazo calibrada integrada en los pesos.
- Ejecución multiplataforma: Apple Silicon Metal, NVIDIA CUDA, AMD ROCm, Vulkan y CPU vía `hanzo-engine`.
- Formatos ultra-compactos: ternario `PTQ1_0` (1.75 bpw) y MLX 2-bit AFQ para hardware con memoria limitada.

## Casos de uso

- **Codificación agéntica en pipelines CI/CD:** el soporte nativo de etiquetas `<tool_call>` y MCP permite invocar herramientas de compilación, tests y revisión de forma estructurada dentro de un harness mínimo.
- **Repositorio completo en contexto:** la ventana de 1.048.576 tokens posibilita cargar bases de código enteras para refactorización, generación de tests o auditoría sin trocear en chunks.
- **Asistentes con MCP en producción:** integración directa con herramientas MCP de Hanzo para agentes que consultan sistemas externos de forma multi-paso.
- **Análisis documental de gran volumen:** procesamiento de contratos, informes o expedientes extensos que requieren recuperación sobre hasta un millón de tokens.
- **Despliegue local en Apple Silicon:** las variantes MLX 4-bit y 2-bit se ejecutan en equipos Mac vía `mlx-lm` o `hanzo-engine`.
- **Servicio en clúster NVIDIA:** las versiones NVFP4 y BF16 se sirven con `hanzo-engine` para cargas concurrentes con activación de 3B parámetros por token.
- **Ciberseguridad y AppSec:** la variante Zen 7 Cyber está orientada a análisis de seguridad y revisión de aplicaciones autorizadas.
- **Despliegue en hardware con memoria restringida:** el GGUF ternario `PTQ1_0` a 1,75 bits por peso permite inferencia en CPU y GPUs de gama doméstica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El modelo se encuentra en estado de pre-lanzamiento, pendiente de certificación independiente `hanzo-gate` 12/12; los `eval_receipts/*.json` y `SHA256SUMS` se publicarán por repositorio al certificarse.

## Requisitos de hardware

- **BF16 maestro:** ~113,7 GB de pesos (según la model card), requiere múltiples GPUs o nodos con memoria agregada.
- **NVFP4 / MLX 4-bit:** reducción aproximada a un cuarto del tamaño BF16 (~28 GB), apto para una GPU de 40-48 GB o un Mac con memoria unificada de 32-48 GB.
- **MLX 2-bit AFQ y GGUF ternario `PTQ1_0` (1.75 bpw):** orientados a equipos con memoria unificada o VRAM limitada (Apple Silicon o GPUs de gama doméstica).
- **Activación:** solo 3B parámetros activos por token, lo que reduce el cómputo y el ancho de banda frente a un modelo denso de 35B.
- **GPU recomendadas:** NVIDIA A100/H100 para BF16 y NVFP4 a escala; Apple Silicon (M-series) para MLX; AMD ROCm y Vulkan soportados por `hanzo-engine`.
- **Despliegue:** `hanzo-engine serve -m <repo> --port 36900`; MLX vía `mlx-lm`; GGUF vía runtimes compatibles con GGUF.
- **Latencia y throughput:** no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros (total/activo) | Contexto | Licencia | Disponibilidad | Rendimiento comparable |
|---|---|---|---|---|---|
| Zen 7 (`35B-A3B`) | 35B / 3B (MoE) | 1.048.576 | Apache-2.0 | HF (`zenlm/zen7-*`, hub `zooai/zen7`) | No disponible (pre-lanzamiento) |
| Modelos MoE ~30-35B de código abierto | 30-35B / ~3B | Variable | Variable | Hugging Face | No disponible en la información |

No se dispone de datos comparativos de rendimiento ni de modelos de referencia concretos en la información proporcionada.

## Limitaciones y advertencias

- **Estado pre-lanzamiento:** el modelo está en staging y pendiente de certificación independiente `hanzo-gate` 12/12; no debe considerarse apto para producción hasta publicarse los `eval_receipts` y `SHA256SUMS`.
- **Idiomas:** la documentación declara inglés y chino como idiomas principales; el soporte efectivo en otros idiomas no está verificado.
- **Riesgo de alucinación:** propio de modelos generativos; no hay benchmarks publicados que lo cuantifiquen.
- **Sesgos:** la model card declara neutralidad geopolítica y alineación de rechazo calibrada, pero no se han publicado evaluaciones de sesgo.
- **Licencia Apache-2.0:** permite uso comercial y modificación con atribución; no se indican restricciones adicionales.
- **Cuantizaciones agresivas:** las variantes 2-bit y ternarias (1.75 bpw) implican pérdida de precisión frente al BF16; su fidelidad depende de la certificación QAT aún pendiente.
- **Hub de descubrimiento:** `zooai/zen7` es un punto de entrada; los pesos canónicos residen en `zenlm/*`, por lo que hay que verificar el repositorio correcto en despliegues.

## Enlaces

- Modelo (hub de descubrimiento): https://huggingface.co/zooai/zen7
- Zen 7 Base BF16: https://huggingface.co/zenlm/zen7-35b-a3b
- Zen 7 NVFP4: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Zen 7 MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Zen 7 GGUF: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Zen 7 Coder NVFP4: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4
- Zen 7 Cyber NVFP4: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4
- Zen 7 MLX 2-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-2bit
- Zen 7 Mini GGUF: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- Zen 7 Mini MLX 2-bit: https://huggingface.co/zenlm/zen7-mini-35b-a3b-mlx-2bit
- Catalog de Zoo Labs: https://huggingface.co/zooai/nano-1 · https://huggingface.co/zooai/coder-1 · https://huggingface.co/zooai/coder-1-gguf · https://huggingface.co/zooai/eco-1
- Motor de ejecución (`hanzo-engine`): https://github.com/hanzoai/engine
- Zoo Labs Foundation: https://zoo.ngo
- Hanzo AI: https://hanzo.ai
- Zen LM: https://zenlm.io
- Zoo Improvement Proposals: https://zips.zoo.ngo
- Instalación Hanzo: https://hanzo.sh
