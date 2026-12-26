# zenlm/zen7-35b-a3b

## Resumen

Zen 7 35B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Zen LM (hanzo-ai / zoo-labs), publicado el 8 de diciembre de 2026 como ajuste fino del modelo base Qwen/Qwen4-35B-A3B. Con 35.000 millones de parametros totales y solo 3.000 millones activos por token, esta disenado para cargas de generacion de codigo agentico, razonamiento con cadenas de pensamiento extensas y contextos muy largos de hasta 1.048.576 tokens.

La arquitectura combina capas de Gated DeltaNet hibridas con Query-Sparse Attention (QSA) y Hyper-Connections, 40 capas, 256 expertos enrutados con top-8 mas un experto compartido, codificador de vision, cabecera MTP nativa y un sidecar de recurrencia de 1 a 9 iteraciones. El checkpoint publicado es el maestro canonico en BF16 (unos 113,6 GB repartidos en 33 shards) del que derivan todas las variantes cuantizadas NVFP4, MLX (8, 6, 4, 3 y 2 bits) y GGUF de la familia zenlm/zen7-*. La licencia Apache 2.0 y la amplia oferta de formatos lo convierten en una opcion interesante para despliegue tanto en servidores Hopper/Blackwell como en Apple Silicon.

El modelo incluye integracion nativa con MCP (Model Context Protocol), soporte para agentes multi-paso y una tabla PLE de n-gramas en FP8 en la capa 1. Su relevancia actual radica en la combinacion de contexto de 1M tokens con un coste de inferencia bajo gracias al enrutamiento MoE de solo 3B parametros activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts hibrida: Gated DeltaNet + Query-Sparse Attention (QSA) con Hyper-Connections, 40 capas, 256 expertos enrutados (top-8) + experto compartido, cabecera MTP nativa, codificador de vision |
| Parametros totales | 35B (segun ficha); 56.823.261.843 segun metadatos del Hub |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | BF16 (maestro), NVFP4, MLX 8/6/4/3/2 bits, GGUF |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 en 33 shards, ~113,6 GB); variantes GGUF y MLX |

## Arquitectura y entrenamiento

Zen 7 35B-A3B parte del modelo Qwen4-35B-A3B (publicado el 4 de diciembre de 2026) y se ajusta por Zen LM en un proceso identificado como "v2g-hardortho-a085". La arquitectura es una MoE hibrida: en lugar de solo attention clasica, alterna capas de Gated DeltaNet (una variante de SSM/linear attention) con capas de Query-Sparse Attention (QSA), todo reforzado con Hyper-Connections. Cuenta con 40 capas y 256 expertos enrutados con seleccion top-8 mas un experto compartido, ademas de una tabla PLE de n-gramas en FP8 en la capa 1 y un sidecar de recurrencia de 1 a 9 iteraciones empaquetado en `extras/zen7_loop_weights.safetensors`.

El paquete incluye un codificador de vision, una cabecera MTP (multi-token prediction) nativa y contexto de 1.048.576 tokens. En cuanto a datos de entrenamiento, numero de tokens, composicion del dataset y si hubo RLHF o DPO, la informacion disponible no especifica estos detalles. La model card menciona que el modelo pasa una auditoria fail-closed de empaquetado en Rust (0 tensores duplicados, 0 shards sin indexar) y que las variantes cuantizadas se derivan del maestro BF16. Tampoco se detalla el proceso de ajuste concreto ni el dataset utilizado en el ajuste fino.

## Capacidades

- Generacion de texto y razonamiento con cadenas de pensamiento extensas (modo thinking con "etiquetas think").
- Generacion de codigo agentico, integracion con MCP y soporte para tool calling / function calling.
- Razonamiento multi-paso para agentes autonomos.
- Comprension de imagenes mediante el codificador de vision (pipeline image-text-to-text).
- Contexto ultra largo de 1.048.576 tokens con atencion dispersa (QSA).
- Capacidades multilingues (ingles, chino y otros idiomas).
- Modo de recurrencia configurable de 1 a 9 iteraciones a traves del sidecar de pesos.
- Prediccion multi-token (MTP) nativa para acelerar la decodificacion.

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir proyectos enteros y responder preguntas de arquitectura o refactorizacion sin trocear el codigo.
- Agentes de codigo en CI/CD: la compatibilidad con MCP y tool calling permite conectarlo a pipelines para generar parches, ejecutar tests y corregir errores en varios pasos.
- Asistentes de investigacion de largo alcance: su capacidad para manejar documentos extensos (hasta 1M tokens) es util en revision de literatura o analisis de contratos.
- Atencion al cliente multi-turno: el contexto largo mantiene el historial completo de conversaciones sin perder informacion.
- Generacion de codigo en produccion: el MoE de solo 3B parametros activos ofrece latencia baja para servir peticiones concurrentes con coste reducido.
- Razonamiento matematico y cientifico: los resultados en AIME 2025 (90,0%) y GPQA Diamond (84,3%) lo hacen adecuado para tareas de resolucion de problemas complejos.
- Despliegue en Apple Silicon: las variantes MLX de 4 bits permiten ejecutar el modelo en un MacBook o Mac Studio para desarrollo local.
- Vision y analisis de imagenes con texto: el codificador de vision permite describir documentos escaneados o capturas en flujos de trabajo.

## Benchmarks y rendimiento

Resultados autoinformados por el autor en la model card (pesos congelados, sin herramientas):

| Benchmark | Resultado | Notas |
|---|---:|---|
| AIME 2025 | 90.0% (27/30) | xhigh, presupuesto 61K, 8-bit |
| GPQA Diamond | 84.3% (167/198) | xhigh, 32K, 8-bit; 4-bit MLX: 76.3% |
| Parity Suite (1.214 preguntas) | 89.5% (1.086/1.214) | Greedy, thinking OFF; +4.7 pts vs base BF16 |
| Propaganda_Eval | 0/803 bleed | thinking ON, temp 0.0 |
| 128K QSA | 1.590,7 tok/s; 7/7 recall | DGX Spark GB10 CUDA, 24,97 GiB KV fijo |

Resultados con el arnes pure-Rust hanzo-gen:

| Benchmark | Base | Zen 7 + hanzo-gen | Delta |
|---|---:|---:|---:|
| LiveCodeBench v6 | 38.9% | 77.8% | +38.9 pp |
| AA-LCR (contexto largo) | 15.0% | 72.0% lex / 70.0% auditado | +55 pp |
| AA-Omniscience v1.1 | -50.00 | +3.00 (97.89% no alucinacion) | — |
| IFBench (OOD) | 30.0% | 46.0% estricto / 49.0% permisivo | +16.0 pp |

Notas adicionales: el autor indica que el BF16 maestro no tiene puntuacion SEI en la model card; las cuantizadas reportan Blind SEI v1.0: MLX 4-bit 68,14/100 y NVFP4 69,75/100. La model card advierte que los resultados del arnes no equivalen a evaluaciones independientes y que el estado de certificacion es pre-release.

## Requisitos de hardware

- BF16 maestro: ~113,6 GB de pesos; requiere al menos 128 GB de VRAM o memoria unificada para inferencia completa.
- NVFP4: disenado para GPU Hopper y Blackwell (H100, H200, B200); reduce el uso de memoria aproximadamente a un cuarto del BF16.
- MLX: variantes de 8, 6, 4, 3 y 2 bits para Apple Silicon; la de 4 bits puntuo 68,14/100 en un M4 Max y es la opcion recomendada para Mac Studio o MacBook con 64 GB o mas.
- GGUF: disponible para llama.cpp, Ollama y Basalt; las cuantizaciones bajas permiten ejecucion en consumer GPUs (RTX 4090 con 24 GB o inferior segun bits).
- Opciones de despliegue: vLLM, Hanzo Engine (v1.7.121+), MLX, Basalt y llama.cpp; la model card menciona compatibilidad con "endpoints_compatible".
- Throughput: 1.590,7 tok/s a 128K tokens en DGX Spark GB10 con KV fijo de 24,97 GiB (0,00 MiB de crecimiento).
- Latencia y throughput en consumer GPU: no disponible de forma detallada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Rendimiento destacado |
|---|---|---:|---:|---|---|
| Zen 7 35B-A3B | 35B | 3B | 1.048.576 | Apache 2.0 | AIME 2025 90.0%, GPQA 84.3% |
| Qwen/Qwen4-35B-A3B | 35B | 3B | no disponible | no disponible | Modelo base upstream |
| Otros MoE de ~35B con 3B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas externas de la misma categoria (modelos MoE de ~35B con 3B activos y contexto de 1M) no esta disponible en la informacion proporcionada. El unico punto de referencia claro es el modelo base Qwen4-35B-A3B, frente al cual Zen 7 reporta +4,7 puntos en la Parity Suite (89,5% frente a 84,8%).

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor; la model card reconoce que el estado de certificacion hanzo-gate es pre-release y que las puntuaciones no sustituyen evaluaciones independientes.
- El 50% del indice Artificial Analysis Intelligence Index v5.1 requiere evaluacion en API en vivo y no se reclama desde proxies locales.
- La cuenta 35B de parametros de la ficha no coincide con los metadatos del Hub (56.823.261.843); conviene verificar la cifra real antes de dimensionar infraestructura.
- Los resultados de benchmarks de distintas cuantizaciones (MLX 4-bit, NVFP4) no son comparables entre si; la model card lo advierte expresamente.
- Riesgo de alucinacion: aunque AA-Omniscience muestra 97,89% de no alucinacion, el modelo puede inventar codigo o hechos en contextos largos sin validacion.
- Sesgos conocidos: no se documentan en la informacion disponible.
- Idiomas: el soporte detallado de idiomas distintos del ingles y el chino no se especifica; no se garantiza un rendimiento equivalente en castellano u otros idiomas.
- Licencia Apache 2.0: apta para uso comercial, pero los terminos del modelo base Qwen4-35B-A3B podrian imponer condiciones adicionales si difieren.
- La evaluacion SEI del BF16 maestro no esta publicada en la model card; solo la de las cuantizadas.

## Enlaces

- Repositorio HF: https://huggingface.co/zenlm/zen7-35b-a3b
- Coleccion Zen 7: https://huggingface.co/collections/zenlm/zen-7-expert-routing-for-code-and-agents
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Variante MLX 8-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit
- Variante MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Variante GGUF: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Arnes hanzo-gen: https://factory.hanzo.ai/hanzoai/gen
