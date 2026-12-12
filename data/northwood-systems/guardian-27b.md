# northwood-systems/guardian-27b

## Resumen

Guardian 27B es un adaptador LoRA de post-entrenamiento publicado por Northwood Systems sobre el modelo base Qwen/Qwen3.8-27B, orientado especificamente a la remediacion de vulnerabilidades de seguridad en entornos reales. El modelo esta disenado para diagnosticar CVEs dentro de contenedores Docker aislados, escribir parches quirurgicos que abarcan multiples ficheros y verificar que tanto las pruebas de concepto de explotacion (PoC) quedan bloqueadas como que las suites de tests originales siguen pasando. Se distribuye como adaptador PEFT (no como pesos completos) y requiere un proceso de fusion en dos pasos antes de poder servirse.

El entrenamiento se realizo sobre una unica GPU H200 utilizando el framework Halo 1.3.0, con dos rondas de GRPO hibrido on-policy sobre Docker real combinado con RFT (rejection fine-tuning) y weight-space souping con alpha=0.90. El adaptador se ancla al modelo base mediante KL para preservar las capacidades nativas del mismo, incluyendo la validez de las llamadas a herramientas XML de opencode y la estructura de las etiquetas think. El resultado declarado es una mejora de 2,6x en la tasa de remediacion de CVEs reales frente al Qwen3.8-27B sin adaptar.

La relevancia del modelo radica en su enfoque practico: se evalua contra CVEs reales de upstream (LiveCVEBench, PatchEval, SEC-bench) sin solapamiento con el conjunto de entrenamiento, y se distribuye bajo licencia Apache-2.0 para despliegue en GPU unica y entornos air-gapped. No obstante, el numero de descargas (12) y la ausencia de likes sugieren que se trata de una publicacion reciente y de nicho, sin validacion independiente amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen/Qwen3.8-27B) |
| Parametros totales | 27B (modelo base); el adaptador LoRA tiene r=32, lora_alpha=64 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (declarado en FP8) |
| Tipos de cuantizacion | FP8 (mencionado para despliegue); no se detallan otras |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors); requiere fusion en dos pasos con merge_lora_fp32.py |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=32, lora_alpha=64) entrenado sobre la combinacion fusionada en precision FP32→BF16 de Qwen/Qwen3.8-27B y harness-hub/Qwen3.8-27B-super-adapter. El entrenamiento se llevo a cabo con Halo 1.3.0 en una unica GPU H200, mediante dos rondas de GRPO hibrido on-policy sobre entornos Docker reales, complementado con RFT (rejection fine-tuning) y weight-space souping con alpha=0.90 seleccionado entre seis valores de alpha. El dataset utilizado es northwood-systems/guardian-cve-rl-v2.

La innovacion tecnica principal es el anclaje KL directo al modelo base_super mediante PEFT `disable_adapter()`, lo que segun el autor preserva la fidelidad del harness: 6/6 llamadas a herramientas XML validas de opencode@1.18.35, 0 fugas de nombres del harness y 6/6 estructuras de etiquetas think intactas. El adaptador se distribuye con SHA-256 `ffa8ea69a3ef32215bd689f9aadc13d0d16aabb71f0eeebde5eec05fa0879389` y debe fusionarse en dos pasos con el script incluido antes de servirse con vLLM.

## Capacidades

- Generacion de texto y razonamiento tecnico orientado a seguridad.
- Diagnostico de vulnerabilidades en codigo real dentro de contenedores Docker aislados.
- Escritura de parches multi-fichero quirurgicos (correccion de fallos concretos en ficheros especificos).
- Verificacion de que las pruebas de concepto de explotacion quedan bloqueadas tras el parche.
- Verificacion de que las suites de tests upstream siguen pasando.
- Soporte de tool calling mediante llamadas XML nativas de opencode@1.18.35 (6/6 validas declaradas).
- Razonamiento multi-paso con hasta 36 turnos (max_turns=36) en tareas de agente.
- Estructura de etiquetas think preservada (6/6).
- Capacidades multilingues limitadas: solo ingles declarado.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Remediacion automatizada de CVEs en pipelines de seguridad: el modelo diagnostica la vulnerabilidad en un contenedor aislado, escribe el parche multi-fichero y verifica que el PoC queda bloqueado, integrándose en flujos de revision de parches con verificacion determinista en Docker.
- Auditoria de codigo de terceros en entornos air-gapped: al ejecutarse en una GPU unica dentro del VPC propio (FP8, contexto de 131.072 tokens), permite analizar repositorios completos sin exfiltracion de codigo a servicios externos.
- Generacion de parches en produccion con validacion de tests: el modelo comprueba que las suites upstream siguen verdes tras el parche, lo que lo hace adecuado para pipelines de CI/CD que requieran correcciones con verificación doble (PoC bloqueado + tests pasando).
- Analisis de seguridad de sistemas propietarios: los resultados en Terminal-Bench 2.1 Security (40,9% frente a 36,4% del modelo base) indican transferencia fuera de distribucion a tareas de seguridad de sistemas de terceros, como configuracion de servidores web o recuperacion de contrasenas.
- Formacion y evaluacion de equipos de seguridad: las trayectorias de ejemplo (CVE-2025-64186 en Go, CVE-2020-16587 en C++) muestran razonamiento paso a paso reutilizable como material didactico o como referencia de parches correctos.
- Correccion de fallos en lenguajes de sistemas (C, C++, Go, Rust, entre otros): el autor declara mejora estricta en 7 de 8 lenguajes de programacion sin regresiones, lo que lo hace util para equipos con bases de codigo heterogeneas.

## Benchmarks y rendimiento

| Benchmark | Guardian 27B | Qwen/Qwen3.8-27B (base) | Notas |
|---|---|---|---|
| Remediacion CVE real (Pass@1 valido para ambos, n=49) | 42,9% | 16,3% | +26,5 pp; McNemar p=0,00235 |
| Remediacion CVE real (reward >= 1.0, n=49) | 42,9% | 14,3% | p=0,00052 |
| Tasa de exito global (93 tareas) | 40,9% (38/93) | no disponible | — |
| LiveCVEBench | 41,7% | 20,8% | +20,8 pp |
| PatchEval | 46,2% | 0,0% | +46,2 pp |
| SEC-bench | 41,7% | 25,0% | +16,7 pp |
| Frente a Qwen3.8-27B-super-adapter (n=82) | 40,2% | 28,0% | +12,2 pp; McNemar p=0,03088 |
| Frente a Prior Hybrid RL Baseline R0 (n=93) | 40,9% | 28,0% | +12,9 pp; McNemar p=0,00418 |
| Terminal-Bench 2.1 Security (22 tareas) | 40,9% (9/22) | 36,4% (8/22) | 0% solapamiento con entrenamiento |
| Terminal-Bench 2.1 Security (20 tareas antes del limite de 45 min) | 45,0% (9/20) | 35,0% (7/20) | +10,0 pp |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base es de 27B parametros y se menciona despliegue en FP8, lo que sugiere del orden de 27-30 GB en FP8 (estimacion no confirmada por el autor).
- GPU recomendadas: H200 (usada para entrenamiento y evaluacion), Blackwell y Hopper (declaradas para despliegue en FP8).
- Cabe en GPU consumer: no confirmado; por tamano (27B) requeriria cuantizaciones agresivas no documentadas en la informacion disponible.
- Opciones de despliegue: vLLM (mencionado explicitamente, previa fusion en dos pasos con merge_lora_fp32.py o merge_and_serve.sh); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se menciona un limite de 45 minutos por tarea en H200 para Terminal-Bench 2.1 Security.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en remediacion CVE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Guardian 27B | 27B (adaptador LoRA) | 131.072 | 42,9% (n=49) | Apache-2.0 | Hugging Face, 12 descargas |
| Qwen/Qwen3.8-27B | 27B | no disponible | 16,3% (n=49) | no disponible en la informacion | Modelo base publico |
| Qwen3.8-27B-super-adapter | 27B (adaptador) | no disponible | 28,0% (n=82) | no disponible en la informacion | Hugging Face (harness-hub) |
| Prior Hybrid RL Baseline (R0) | no disponible | no disponible | 28,0% (n=93) | no disponible en la informacion | Referencia interna del autor |

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- Es un adaptador LoRA, no un modelo completo: requiere fusion en dos pasos con el modelo base y el super-adapter antes de servirse; un uso incorrecto del proceso de fusion puede degradar el rendimiento.
- Los benchmarks son autoinformados por el autor; no se han identificado evaluaciones independientes.
- El numero de descargas (12) y likes (0) es muy bajo, lo que limita la evidencia de uso en produccion por terceros.
- Riesgo de alucinacion inherente a los modelos de lenguaje: los parches generados deben validarse siempre con verificacion determinista (Docker, PoC, tests) antes de aplicarse.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El contexto de 131.072 tokens se declara en FP8; no se detalla el comportamiento en otras cuantizaciones.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.8-27B y el super-adapter pueden tener condiciones propias no detalladas en esta ficha.
- El entrenamiento se realizo en una unica H200; el rendimiento en otras GPU (especialmente consumer) no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/northwood-systems/guardian-27b
- Dataset: https://huggingface.co/datasets/northwood-systems/guardian-cve-rl-v2
- Codigo de entrenamiento y evaluacion: https://github.com/andrewliu96/halo
- Competicion White Circle Halo: https://github.com/whitecircle/halo
- Modelo hermano Judge 4B: https://huggingface.co/northwood-systems/judge
- Web del autor: https://northwoodsystems.ai
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Super-adapter: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
