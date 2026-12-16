# ShamelesAbyss/LFM2.5-350M-QMF

## Resumen

LFM2.5-350M-QMF es un paquete de cuantizacion en formato nativo Quantum Morph Format (QMF v1) derivado del modelo LiquidAI/LFM2.5-350M de Liquid AI, publicado por el usuario ShamelesAbyss bajo el proyecto Quantum Morph Laboratory (PROJECT CHIMERA). No es un modelo nuevo ni un fine-tuning: es una transformacion de pesos del checkpoint original a un formato propietario gestionado por la libreria `quantum-morph-laboratory` (v0.9.0), con runtime en Rust puro y soporte WGPU.

El modelo base es un transformer hibrido de 354,5 millones de parametros totales con matriz de embeddings y `lm_head` compartida de 67,1 millones de parametros (18,9 % del total, forma `[65536, 1024]`). El paquete QMF incluye tres artefactos cuantizados (INT3 con Hadamard a 3,256 bpp, QMR-300 a 3,000 bpp y QMR-275 a 2,750 bpp) que reducen el tamano completo de 709 MB (BF16) a entre 121 y 144 MB.

Su relevancia es principalmente metodologica y negativa: la propia model card documenta que en un modelo de 0,35B los presupuestos por debajo de 4 bits destruyen la capacidad de razonamiento medida en el benchmark interno `titan-suite-v1` (de 6/12 aciertos en BF16 a 1/12 con INT3 y 0/12 con QMR-300/275), pese a mantener generacion de frases fluida y baja distorsion de perplejidad. Es una evidencia util sobre el limite de capacidad de modelos pequenos bajo compresion agresiva, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (modelo base LiquidAI/LFM2.5-350M); formato de pesos QMF v1 propietario |
| Parametros totales | 354,5 M (67,1 M en `embed_tokens`/`lm_head` compartidos, 18,9 %) |
| Parametros activos | No disponible (no consta que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT3 Hadamard GPTQ (3,256 bpp), QMR-300 (3,000 bpp), QMR-275 (2,750 bpp); referencia BF16 (16,004 bpp) |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (`lfm1.0`), con umbral de facturacion anual de 10 M USD para uso comercial |
| Formato de pesos | QMF v1 (Quantum Morph Format), no GGUF ni safetensors cargable por Transformers |
| Tamano del repositorio | 0,4 GB |
| Libreria de carga | `quantum-morph-laboratory` v0.9.0 (runtime Rust puro, WGPU) |
| Modelo base | LiquidAI/LFM2.5-350M (commit `9921cd4d82c0e3986887aa4b376f9446729ef8a3`) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo subyacente es LiquidAI/LFM2.5-350M, un transformer hibrido de Liquid AI con 354,5 M de parametros y matriz de embeddings y `lm_head` atada de forma `[65536, 1024]`. El paquete QMF no aporta informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO en el modelo base; esos datos no estan disponibles en la informacion proporcionada.

La contribucion tecnica del paquete es el pipeline de cuantizacion de Quantum Morph Laboratory: cuantizacion INT3 con transformada de Hadamard y GPTQ con calibracion BOS (`int3_hadamard.qmf`), y dos variantes propietarias denominadas QMR-300 y QMR-275, descritas como "Liquid hybrid protected", que operan a 3,000 y 2,750 bits por parametro respectivamente. Todas las mediciones se realizaron en el runtime Rust puro de QML con backend WGPU Hybrid sobre una NVIDIA GeForce RTX 4070 Laptop GPU, con `kv_cache_mode=int8`, 93 de 93 operaciones lineales/embedding residentes en GPU y 0 operaciones lineales con fallback a CPU.

## Capacidades

- Generacion de texto y conversacion en el modelo base LFM2.5-350M; el paquete QMF solo cambia la representacion de pesos.
- Generacion de frases fluida incluso en las variantes sub-3-bit, segun la model card.
- Razonamiento de benchmark muy degradado: `titan-suite-v1` cae de 6/12 (BF16) a 1/12 (INT3) y 0/12 (QMR-300 y QMR-275).
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada para este paquete.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Carga nativa exclusivamente mediante el runtime `quantum-morph-laboratory`; no es cargable con Transformers, llama.cpp ni Ollama.

## Casos de uso

- Investigacion sobre limites de cuantizacion: el paquete sirve para reproducir el hallazgo de que un modelo de 0,35B pierde capacidad de razonamiento por debajo de 4 bits, comparando BF16 frente a INT3 Hadamard y QMR-300/275 con las metricas de perplejidad, acuerdo top-1 y coseno final ya publicadas.
- Evaluacion de runtimes Rust/WGPU: permite medir el rendimiento de QML v0.9.0 en GPU consumer (RTX 4070 Laptop) con cache KV en int8 y verificar que las 93 operaciones lineales quedan residentes en GPU sin fallback a CPU.
- Despliegue en entornos con restricciones extremas de memoria: la variante QMR-275 ocupa 121,8 MB en disco y 115,9 MiB de VRAM en pesos, adecuada para pruebas de concepto en dispositivos con menos de 256 MB disponibles, aceptando la perdida de razonamiento.
- Generacion de texto de baja exigencia cognitiva: completado de frases o respuestas conversacionales simples donde la fluidez importa mas que la exactitud factual, dado que la perplejidad se mantiene en 1,226x en QMR-275.
- Banco de pruebas de verificacion de integridad: el repositorio incluye `SHA256SUMS.txt` como manifiesto canonico y `RECOVERY_GENESIS.md` con identidad de fuente y limitaciones de recuperacion, util para validar pipelines de distribucion de artefactos cuantizados.
- Estudio comparativo de arquitecturas hibridas: permite contrastar el comportamiento de un hibrido de 0,35B frente a modelos mayores citados en la model card (LFM3-1.7B, LFM2.5-8B-A1B, LFM2.5-24B-A2B) bajo el mismo presupuesto de bits.

## Benchmarks y rendimiento

Datos medidos por el autor en QML pure-Rust runtime (WGPU Hybrid, RTX 4070 Laptop, `kv_cache_mode=int8`):

| Artefacto | Metodo | Tamano completo | bpp efectivo | VRAM de pesos | `titan-suite-v1` | Ratio de perplejidad | Acuerdo top-1 | Coseno final |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Referencia BF16 | Sin comprimir | 709.123.075 B | 16,004 | 676,00 MiB | 6/12 (50,0 %) | 1,000x (1850,99) | 100,0 % | 1,000 |
| `int3_hadamard.qmf` | INT3 baseline (cal. BOS) | 144.286.004 B | 3,256 | 137,31 MiB | 1/12 (8,3 %) | 2,060x | 40,5 % | 0,767 |
| `qmr-300.qmf` | QMR-300 propietario | 132.914.351 B | 3,000 | 126,47 MiB | 0/12 (0,0 %) | 3,197x | 36,4 % | 0,715 |
| `qmr-275.qmf` | QMR-275 propietario | 121.847.897 B | 2,750 | 115,92 MiB | 0/12 (0,0 %) | 1,226x | 29,5 % | 0,712 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM de pesos: 676,00 MiB en BF16; 137,31 MiB en INT3 Hadamard; 126,47 MiB en QMR-300; 115,92 MiB en QMR-275. A esto hay que sumar la cache KV en int8 y los buffers del runtime WGPU.
- GPU utilizada en las mediciones: NVIDIA GeForce RTX 4070 Laptop GPU, con las 93 operaciones lineales/embedding residentes en GPU.
- Cabe en cualquier GPU consumer con mas de 1 GB de VRAM libre en las variantes cuantizadas; la referencia BF16 requiere aproximadamente 0,7 GB solo en pesos.
- Despliegue: exclusivamente mediante el runtime nativo `quantum-morph-laboratory` v0.9.0 (Rust puro, WGPU), distribuido a traves de la seccion GitHub Releases del proyecto. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-350M-QMF (este) | 354,5 M | No disponible | QMF v1 (solo QML) | LFM Open License v1.0 | Hugging Face, 68 descargas |
| LiquidAI/LFM2.5-350M (base) | 354,5 M | No disponible | Safetensors/Transformers | LFM Open License v1.0 | Hugging Face (modelo oficial) |
| LFM3-1.7B | 1,7 B (segun model card) | No disponible | No disponible | No disponible | Citado como alternativa para compresion <= 3,0 bpp |
| LFM2.5-8B-A1B | 8 B (A1B, segun model card) | No disponible | No disponible | No disponible | Citado como alternativa para compresion <= 3,0 bpp |
| LFM2.5-24B-A2B | 24 B (A2B, segun model card) | No disponible | No disponible | No disponible | Citado como alternativa para compresion <= 3,0 bpp |

## Limitaciones y advertencias

- Perdida severa de capacidad: el propio autor documenta que el modelo pierde el razonamiento de benchmark por debajo de 4 bits (6/12 en BF16 frente a 1/12 en INT3 y 0/12 en QMR-300/275). No es apto para tareas que requieran razonamiento fiable.
- No es un checkpoint cargable por Transformers ni GGUF: requiere el runtime propietario `quantum-morph-laboratory` v0.9.0, lo que limita la portabilidad y la integracion en stacks estandar.
- Licencia LFM Open License v1.0 con umbral de facturacion anual de 10 M USD: el uso comercial esta sujeto a condiciones; revisar `LICENSE` y `ATTRIBUTION.md` antes de cualquier despliegue comercial.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue.
- Riesgo de alucinacion no cuantificado en la informacion proporcionada; la degradacion de acuerdo top-1 (29,5 % en QMR-275) sugiere divergencia sustancial respecto al modelo original.
- Las mediciones son de un unico entorno (RTX 4070 Laptop, QML v0.9.0); no hay datos de reproducibilidad en otras GPU ni de throughput.
- La model card incluye una nota de recuperacion (`RECOVERY_GENESIS.md`) que aclara que esta revision de metadatos no reclama nuevos resultados de calidad, rendimiento o compatibilidad; las cifras historicas se conservan sin revalidar.
- El repositorio tiene 0 likes y 68 descargas, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ShamelesAbyss/LFM2.5-350M-QMF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Licencia LFM Open License v1.0: https://huggingface.co/ShamelesAbyss/LFM2.5-350M-QMF/blob/main/LICENSE
- Atribucion: https://huggingface.co/ShamelesAbyss/LFM2.5-350M-QMF/blob/main/ATTRIBUTION.md
- Guia de recuperacion: https://huggingface.co/ShamelesAbyss/LFM2.5-350M-QMF/blob/main/RECOVERY_GENESIS.md
- Manifiesto de checksums: https://huggingface.co/ShamelesAbyss/LFM2.5-350M-QMF/blob/main/SHA256SUMS.txt
- Runtime QML (GitHub Releases del proyecto): no disponible en la informacion proporcionada
