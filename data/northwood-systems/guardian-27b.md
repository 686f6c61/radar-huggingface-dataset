# northwood-systems/guardian-27b

## Resumen

Guardian 27B es un adaptador LoRA de post-entrenamiento publicado por Northwood Systems sobre el modelo base Qwen/Qwen3.8-27B (combinado con el adaptador harness-hub/Qwen3.8-27B-super-adapter). Su especialidad es la remediacion de vulnerabilidades reales: diagnosticar fallos de seguridad dentro de contenedores aislados, escribir parches quirurgicos multi-archivo y verificar que los PoC de explotacion quedan bloqueados sin romper las suites de tests upstream. Se distribuye como adaptador PEFT (r=32, lora_alpha=64) que debe fusionarse en dos pasos antes de servir con vLLM.

El modelo se post-entreno en una unica GPU H200 con Halo 1.3.0 mediante dos rondas de Hybrid GRPO + RFT on-policy con Docker real y weight-space souping (alpha=0.90). El resultado reportado es un 42.9% de Pass@1 en 49 CVEs reales emparejados frente al 16.3% del Qwen3.8-27B crudo (+26.5 pp, McNemar p=0.00235), con mejoras independientes en LiveCVEBench, PatchEval y SEC-bench.

Es relevante ahora porque demuestra que un adaptador pequeno sobre un modelo abierto puede especializarse en ciberseguridad defensiva con verificacion determinista, manteniendo contexto de 131.072 tokens y despliegue air-gapped en una sola GPU bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen/Qwen3.8-27B) |
| Parametros totales | 27B (modelo base); adaptador LoRA r=32, lora_alpha=64 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | FP8 (modo de despliegue reportado); no se detallan otras |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT, adapter_model.safetensors) |

## Arquitectura y entrenamiento

Guardian 27B es un adaptador LoRA de rango 32 y lora_alpha 64 entrenado sobre la fusion exacta FP32→BF16 de Qwen/Qwen3.8-27B y harness-hub/Qwen3.8-27B-super-adapter. El post-entrenamiento se realizo en dos rondas de Hybrid GRPO + RFT on-policy con ejecucion real en contenedores Docker, seguido de weight-space souping con alpha=0.90 seleccionado entre 6 valores de alpha (full_vocab_kl=0.0147 respecto al base_super). El anclaje KL se aplica mediante PEFT disable_adapter() para evitar el colapso de profundidad de razonamiento.

El dataset de entrenamiento es northwood-systems/guardian-cve-rl-v2, con tareas de remediacion de CVE reales y verificadores de exploit. La evaluacion se realiza sobre CVEs upstream reales de LiveCVEBench, PatchEval y SEC-bench con 0% de solapamiento con entrenamiento y sin tareas sinteticas. El adaptador se distribuye con SHA-256 ffa8ea69a3ef32215bd689f9aadc13d0d16aabb71f0eeebde5eec05fa0879389 y requiere fusion en dos pasos (merge_lora_fp32.py) antes de servir con vLLM.

## Capacidades

- Generacion de texto y razonamiento tecnico orientado a seguridad.
- Diagnostico de vulnerabilidades en codigo fuente dentro de contenedores aislados.
- Generacion de parches multi-archivo quirurgicos sobre repositorios reales.
- Verificacion de remediacion: comprobar que PoC de exploit quedan bloqueados y que las suites de tests upstream siguen en verde.
- Soporte de tool calling en formato XML nativo de opencode@1.18.35 (6/6 de validez reportada).
- Razonamiento multi-paso con estructura think preservada (6/6 reportado).
- Capacidad de agente en harness de evaluacion (harbor==0.27.0, max_turns=36 en el suite de CVEs).
- Transferencia out-of-distribution a tareas de sistemas y seguridad de terceros (Terminal-Bench 2.1 Security).
- Multilingue: solo ingles declarado.

## Casos de uso

- Remediacion automatizada de CVEs en pipelines de seguridad: el modelo puede recibir un repositorio vulnerable en un contenedor, diagnosticar el fallo, generar un parche multi-archivo y verificar con PoC y tests que la correccion es valida, integrándose en flujos de triaje de vulnerabilidades.
- Revision de codigo de seguridad en CI/CD: con 131.072 tokens de contexto puede analizar diffs y archivos completos de repositorios grandes, detectando patrones de vulnerabilidad y proponiendo parches antes del merge.
- Agente de respuesta a incidentes en VPC air-gapped: al ejecutarse en una sola GPU H200/Blackwell/Hopper en FP8 sin exfiltracion de codigo, es adecuado para entornos regulados donde no se puede enviar codigo a APIs externas.
- Generacion de parches para dependencias de terceros: el modelo esta entrenado específicamente en CVEs upstream reales, por lo que puede aplicarse a la remediacion de bibliotecas open source con verificacion determinista.
- Evaluacion de seguridad de sistemas: transferencia a Terminal-Bench 2.1 Security (40.9% vs 36.4% del base) lo hace util para tareas de hardening, recuperacion de credenciales y configuracion segura de servicios.
- Formacion y benchmark interno de equipos de AppSec: el adaptador y el dataset guardian-cve-rl-v2 permiten reproducir evaluaciones de remediacion con verificadores de exploit, sirviendo como referencia para medir mejoras de modelos propios.
- Auditoria de codigo en lenguajes multiples: mejora reportada en 7 de 8 lenguajes de programacion sin regresiones, util para equipos con stacks heterogeneos (Go, Python, C, etc.).

## Benchmarks y rendimiento

| Benchmark | Guardian 27B | Qwen/Qwen3.8-27B | Diferencia |
|---|---|---|---|
| CVEs reales emparejados (n=49, Pass@1) | 42.9% | 16.3% | +26.5 pp (p=0.00235) |
| CVEs reales emparejados (reward >= 1.0) | 42.9% | 14.3% | +28.6 pp (p=0.00052) |
| Suite completa 93 tareas (valid pass rate) | 40.9% (38/93) | no disponible | no disponible |
| LiveCVEBench | 41.7% | 20.8% | +20.8 pp |
| PatchEval | 46.2% | 0.0% | +46.2 pp |
| SEC-bench | 41.7% | 25.0% | +16.7 pp |
| Terminal-Bench 2.1 Security (22 tareas) | 40.9% (9/22) | 36.4% (8/22) | +4.5 pp |
| Terminal-Bench 2.1 Security (20 tareas <45 min) | 45.0% (9/20) | 35.0% (7/20) | +10.0 pp |

Comparativas adicionales reportadas por el autor: +12.2 pp sobre Qwen3.8-27B-super-adapter (40.2% vs 28.0%, n=82, p=0.03088) y +12.9 pp sobre el baseline Hybrid RL R0 (40.9% vs 28.0%, n=93, p=0.00418).

## Requisitos de hardware

- VRAM estimada: el modelo se sirve en FP8 sobre una unica GPU; el repo ocupa 37.8 GB (adaptador + pesos asociados). Para el modelo base en FP8 se estima aproximadamente 27-30 GB de VRAM, aunque el autor no publica cifra exacta.
- GPU recomendadas: H200 (entrenamiento y evaluacion reportados), Blackwell y Hopper para despliegue en FP8 segun el autor.
- Cabe en consumer GPU: no disponible; 27B en FP8 excede la VRAM de GPUs consumer habituales (RTX 4090 con 24 GB).
- Opciones de despliegue: vLLM tras fusion en dos pasos con merge_lora_fp32.py o merge_and_serve.sh. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. En evaluacion se aplico un limite de 45 minutos por tarea en H200 para Terminal-Bench.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Guardian 27B | 27B (base) + LoRA | 131.072 | Remediacion de vulnerabilidades | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B | 27B | no disponible | Modelo generalista | no disponible en la informacion | Hugging Face |
| harness-hub/Qwen3.8-27B-super-adapter | adaptador sobre Qwen3.8-27B | no disponible | Post-entrenamiento generalista | no disponible en la informacion | Hugging Face |
| northwood-systems/judge (Judge 4B) | 4B | no disponible | Modelo hermano de evaluacion | no disponible en la informacion | Hugging Face |

No se dispone de comparativas con otros modelos especializados en ciberseguridad de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en remediacion de vulnerabilidades y sistemas de seguridad; su rendimiento en tareas generales fuera de ese dominio no esta documentado.
- Idioma: solo ingles declarado; el rendimiento en castellano u otros idiomas no esta evaluado.
- Requiere fusion en dos pasos (base Qwen3.8-27B + super-adapter + adaptador Guardian) antes de servir; no es un modelo autonomo listo para cargar directamente.
- Riesgo de alucinacion en generacion de parches: aunque la evaluacion usa verificadores deterministas de exploit y tests, en produccion sin verificacion automatica los parches pueden ser incorrectos o incompletos.
- El despliegue en FP8 requiere GPUs Hopper o Blackwell; no hay soporte documentado para cuantizaciones de menor precision (GGUF, 4-bit) ni para GPUs consumer.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales documentadas, pero el autor no detalla obligaciones de atribucion especificas mas alla de la licencia estandar.
- Los resultados de benchmarks provienen del autor y de evaluaciones con harness especifico (harbor==0.27.0, opencode@1.18.35); pueden no reproducirse en otros entornos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/northwood-systems/guardian-27b
- Informe tecnico: https://huggingface.co/northwood-systems/guardian-27b/blob/main/Guardian_27B_Technical_Report.pdf
- Writeup interactivo: https://guardian-benchmark-atlas.lovable.app
- Web de Northwood Systems: https://northwoodsystems.ai
- Dataset Guardian-CVE-RL v2: https://huggingface.co/datasets/northwood-systems/guardian-cve-rl-v2
- Codigo de entrenamiento y evaluacion: https://github.com/andrewliu96/halo/tree/guardian-27b
- Resultados de evaluacion: https://huggingface.co/northwood-systems/guardian-27b/tree/main/eval_results
- Modelo hermano Judge 4B: https://huggingface.co/northwood-systems/judge
- Licencia: https://huggingface.co/northwood-systems/guardian-27b/blob/main/LICENSE
- Competicion White Circle Halo: https://github.com/whitecircle/halo
- Script de fusion: https://huggingface.co/northwood-systems/guardian-27b/blob/main/merge_lora_fp32.py
- Script de fusion y despliegue: https://huggingface.co/northwood-systems/guardian-27b/blob/main/merge_and_serve.sh
