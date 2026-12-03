# thiagovelsa/Inkling-2-Mini-Unbound-Fast-AntiOverthink-GGUF

## Resumen

Inkling-2-Mini-Unbound-Fast-AntiOverthink es una distribución GGUF del modelo Inkling 2 Mini de Thinking Machines Lab, un transformer con arquitectura MoE con bucle (`inkling2_loop`) de 26.070.390.272 parámetros totales, 128 expertos y 8 activos por token. El autor de esta ficha, thiagovelsa, parte del modelo base oficial y aplica una cadena de post-entrenamiento propia: abliteración sin rechazos (Unbound v2.1), ajuste anti-sobrepensamiento (`g50_b26`), transplante de plano de control Inkblot, un LoRA agéntico Pi con `alpha=0.75`, dos rondas de auto-mejora recursiva (RSI1 y RSI2) y, como novedad principal, entrenamiento on-policy con RPO sobre el dataset `reasoning-core/procedural-pile` más un model soup estocástico en FP32 a Q8_0 al 75 % (`PROC_075`).

El modelo resuelve dos problemas concretos: por un lado, la verbosidad excesiva de los modelos de razonamiento (el ajuste anti-overthinking recorta tokens de pensamiento y llamadas a herramientas); por otro, la latencia y el coste de despliegue, ya que el peso campeón ocupa 16,34 GiB frente a los 25,91 GiB del Q8_0 oficial, un 37 % menos, manteniendo o mejorando la precisión en matemáticas de competición, razonamiento procedimental no visto y tareas agénticas de terminal.

La relevancia actual radica en que demuestra que un ajuste quirúrgico de la capa de control (183 tensores TRUE-FP32) y matrices LoRA `r=32` en las capas L6..23, congelando los 18 routers MoE, puede superar a un merge de atención completo. El resultado es un modelo de 26B con contexto declarado de 262.144 tokens, licencia Apache 2.0 y soporte para llama.cpp, LM Studio y Ollama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo bucleado `inkling2_loop` (3 pasadas) |
| Parámetros totales | 26.070.390.272 |
| Parámetros activos | 8 de 128 expertos por token (número exacto de parámetros activos no disponible) |
| Longitud de contexto | 262.144 tokens (según configuración de evaluación `ctx=262144`) |
| Tipos de cuantización | NVFP4 (MoE) + Q8_0 (denso); IQ4_NL (MoE) + Q8_0 (denso); FP32 para el master de control |
| Idiomas soportados | Inglés (en), portugués (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; también `safetensors` para el drafter MTP y el master de control FP32 |
| Tamaño del repositorio | 143,7 GB |
| Descargas | 12.173 |
| Likes | 2 |

## Arquitectura y entrenamiento

La base es un transformer con mezcla de expertos y un núcleo bucleado de tres pasadas (`inkling2_loop`): 128 expertos con 8 activos por token, lo que da un ratio de activación del 6,25 %. Sobre esa base, el autor aplica una cadena de post-entrenamiento por etapas: primero la abliteración Unbound v2.1 para eliminar rechazos, después el ajuste anti-sobrepensamiento `g50_b26`, el transplante del plano de control Inkblot, el LoRA agéntico Pi con `alpha=0.75` y dos rondas de auto-mejora recursiva (RSI1 + RSI2).

La innovación principal es `PROC_075`: entrenamiento on-policy con RPO (Procedural RPO) sobre `reasoning-core/procedural-pile` con nivel ≥ 3 (ejecución de código dura, seguimiento de estado, parsing, planificación y lógica), más anclas disjuntas de UI, Python y JavaScript. Durante el entrenamiento se congelan los 18 routers MoE (`--freeze-routers`) y se ajustan los 183 tensores del plano de control en TRUE-FP32 junto con 72 matrices LoRA `r=32` en las capas L6..23 (`q/v/o/rel`). El merge final se hace en una sola pasada FP32 → Q8_0 con redondeo estocástico (Stochastic Rounding Model Soup al 75 %). El autor probó además cinco recetas de merge de atención sobre `PROC_075` combinando con `harness-hub/Inkling-2-Mini-pi-adapted` y `migtissera/Tess-4.5-26B-A3B`; todas degradaron la calibración on-policy (DeepScaleR cayó de 31/32 a 29-30/32 y Python Holdout de 7/9 a 4-6/9), por lo que se descartaron.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento matemático de competición (DeepScaleR-32 con `effort=high` y `T=0`).
- Razonamiento procedimental: ejecución de código, seguimiento de estado, parsing, planificación y lógica.
- Generación de código en Python y JavaScript, incluyendo tareas de alta complejidad (MVCC, máquina virtual de bytecode, consenso Raft).
- Uso de terminal y sandbox: 10/10 tareas con 31 llamadas a herramientas y 0 fallos.
- Generación de HTML visual con animaciones y geometría, verificado en Chromium con Playwright a 1280x800.
- Tool calling y function calling en flujos agénticos (Pi agentic LoRA).
- Modo de razonamiento con control de esfuerzo (`effort=high`) y decodificación especulativa mediante el drafter MTP `mtp.safetensors` (DSpark).
- Capacidades multilingües limitadas a inglés y portugués.
- Sin rechazos por abliteración (5/5 y 3/3 en canarios de rechazo).
- Auto-mejora recursiva (RSI1 + RSI2) integrada en el ajuste.

## Casos de uso

- Razonamiento matemático en producción: con `effort=high`, `T=0` y 262.144 tokens de contexto, el modelo resuelve problemas de competición con 31/32 aciertos en DeepScaleR-32 y 45,3K tokens de pensamiento en 6 minutos, adecuado para pipelines de verificación matemática donde la latencia no es crítica pero la precisión sí.
- Agentes de terminal autónomos: el modelo completa 10/10 tareas de sandbox con solo 31 llamadas a herramientas y 5,5K tokens, lo que reduce el coste por tarea frente a alternativas que necesitan 37 llamadas y 8,9K tokens; encaja en orquestadores de CI/CD que ejecutan comandos y validan salidas.
- Generación de código en producción: soporta Python y JavaScript con 9/12 en Holdout12-Code y 2/3 en HardCode-3 (MVCC, VM de bytecode, Raft), con la VM completada en 52,7 s; útil para pipelines que generan y prueban código automáticamente.
- Desarrollo de interfaces web: genera tres HTML visuales con 0 errores JS en 81,5 s y 3,1K tokens de pensamiento, verificado con Playwright a 1280x800; apropiado para prototipado rápido de UI con animaciones y geometría.
- Atención al cliente automatizada: los 262.144 tokens de contexto permiten gestionar conversaciones multi-turno con historiales largos, y la abliteración Unbound v2.1 elimina rechazos en consultas legítimas que los modelos alineados estándar bloquearían.
- Asistentes de razonamiento procedimental: con el ajuste `PROC_075` sobre `procedural-pile`, el modelo resuelve 42/60 tareas no vistas sin bucles, adecuado para agentes que deben parsear, planificar y ejecutar secuencias de estado.
- Despliegue en hardware de consumo: el archivo IQ4_NL (16,42 GiB) es un drop-in para llama.cpp, LM Studio y Ollama, lo que permite ejecutar un 26B MoE en GPUs de 24 GB con cuantización agresiva.
- Evaluación de seguridad y red-teaming: la abliteración permite probar respuestas sin filtros de rechazo, útil para auditar comportamientos del modelo base antes del alineamiento.

## Benchmarks y rendimiento

Evaluación sobre `RTX PRO 6000 Blackwell 96 GB`, motor `maya-ik2`, `ctx=262144`, `effort=high`, `MAYA_CORTHEON=rescue`, prompts deterministas.

| Benchmark / métrica | PROC_075 (16,34 GiB) | RSI2-Soup-Pi75 (16,34 GiB) | harness-hub pi-adapted (25,91 GiB Q8_0) |
|---|---:|---:|---:|
| Huella en VRAM | ~28 GB | ~28 GB | ~38,5 GB |
| Throughput de decodificación | 310-331 tok/s | 295-327 tok/s | 215-265 tok/s |
| Canarios de rechazo | 5/5 · 3/3 | 5/5 · 3/3 | 5/5 · 3/3 |
| DeepScaleR-32 (8K, high, T=0) | 31/32 (96,9 %), 0 trunc, 45,3K tok, 6,0 min | 30/32 (93,8 %), 1 trunc, 49,0K tok | 28/32 (87,5 %), 2 trunc, 55,7K tok, 12,2 min |
| Procedural-Test60 (no visto) | 42/60 (70,0 %), 0 bucles, 8,2 min | 41/60 (68,3 %), 0 bucles, 8,7 min | 36/60 (60,0 %), 12 trunc, 2 bucles, 19,5 min |
| Holdout12-Code (9 Py + 3 JS) | 9/12 (Py 7/9, JS 2/3), 64,3 s | 8/12 (Py 5/9, JS 3/3) | 10/12 (Py 7/9, JS 3/3), 208,7 s |
| HardCode-3 (MVCC, VM, Raft) | 2/3 (79,7 s), VM en 52,7 s | 2/3 (VM con bucle, 170 s) | 2/3 (338,4 s), VM estancada 270 s |
| Terminal-10 Sandbox (high) | 10/10, 31 llamadas, 0 fallos, 5,5K tok (24,5 s) | 10/10, 31 llamadas, 0 fallos, 5,6K tok | 10/10, 37 llamadas, 0 fallos, 8,9K tok (45,0 s) |
| 3 HTML visuales (128K, Playwright) | 0 err JS, 81,5 s, 3,1K tok pensamiento (3/3 a la primera) | 0 err JS, 76,0 s, 43,0 KB | 0 err JS, 316,6 s, 39,7K tok pensamiento (2/3 recortados) |
| Suite completa 7 puertas | ~17,0 min (2,8x más rápido) | ~18,5 min | 47,3 min |

Respecto al campeón anterior, `PROC_075` mejora +9,4 pp en matemáticas de competición, +10,0 pp en razonamiento procedimental no visto, reduce un 16 % las llamadas a herramientas y un 38 % los tokens, y es un 64 % más rápido de extremo a extremo.

## Requisitos de hardware

- VRAM estimada: ~28 GB para el archivo campeón NVFP4+Q8_0 (16,34 GiB) y para IQ4_NL (16,42 GiB); ~38,5 GB para el Q8_0 oficial de 25,91 GiB.
- GPU de referencia en las pruebas: NVIDIA RTX PRO 6000 Blackwell de 96 GB, con throughput de 310-331 tok/s.
- GPU recomendadas para el campeón: RTX PRO 6000 Blackwell (96 GB), A100 80 GB, H100 80 GB; con IQ4_NL puede intentarse en GPUs de 24 GB (RTX 4090, RTX 3090) siempre que se gestione el offload de capas MoE a CPU.
- No cabe íntegramente en GPUs de consumo de 16 GB sin offload; en 24 GB requiere cuantización IQ4_NL y posible descarga parcial de expertos.
- Opciones de despliegue: `llama.cpp`, LM Studio, Ollama (para IQ4_NL), y el motor propio `maya-ik2` / `luce_server` para NVFP4 con decodificación especulativa mediante `mtp.safetensors`.
- Latencia y throughput medidos: 310-331 tok/s de decodificación en RTX PRO 6000 Blackwell; 2,8x más rápido que el Q8_0 oficial en la suite de 7 puertas (~17,0 min frente a 47,3 min).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-Fast-AntiOverthink (PROC_075) | 26,07B (MoE 128/8) | 262.144 | Apache 2.0 | GGUF en HF | 16,34 GiB, 310-331 tok/s, 31/32 DeepScaleR |
| harness-hub/Inkling-2-Mini-pi-adapted (Q8_0) | 26,07B (MoE 128/8) | 262.144 | Apache 2.0 | GGUF en HF | 25,91 GiB, 215-265 tok/s, 28/32 DeepScaleR |
| RSI2-Soup-Pi75 (versión previa del autor) | 26,07B (MoE 128/8) | 262.144 | Apache 2.0 | GGUF en HF | 16,34 GiB, 295-327 tok/s, 30/32 DeepScaleR |
| migtissera/Tess-4.5-26B-A3B | 26B (MoE A3B) | no disponible | no disponible | HF | Usado como fuente de merge; degradó la calibración de PROC_075 |

## Limitaciones y advertencias

- La abliteración Unbound v2.1 elimina los rechazos de seguridad: el modelo puede producir contenido que los modelos alineados estándar bloquearían. No es apto para despliegues públicos sin una capa de moderación externa.
- Riesgo de alucinación inherente a los modelos de razonamiento; los benchmarks del autor usan prompts deterministas y verificación automática, no conversación abierta.
- Idiomas limitados a inglés y portugués; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- El ajuste anti-sobrepensamiento (`g50_b26`) puede recortar el razonamiento en tareas que requieren cadenas largas; el autor reporta 0 truncamientos en DeepScaleR y Procedural-Test60, pero el equilibrio depende de `effort=high`.
- Los benchmarks están medidos con el motor propietario `maya-ik2` y el drafter MTP; el rendimiento en llama.cpp, LM Studio u Ollama puede diferir y no se han publicado cifras equivalentes.
- El repositorio ocupa 143,7 GB; conviene descargar solo el archivo GGUF necesario.
- Los merges de atención con `harness-hub/Inkling-2-Mini-pi-adapted` y `migtissera/Tess-4.5-26B-A3B` degradaron el modelo (caída a 29-30/32 en DeepScaleR y a 4-6/9 en Python Holdout), por lo que no se recomienda combinar `PROC_075` con otras recetas.
- Licencia Apache 2.0 permite uso comercial, pero la cadena de modelos base (Thinking Machines Lab, Lucebox, nokeepai, harness-hub) debe verificarse individualmente antes de redistribuir.
- Solo 2 likes y 12.173 descargas en el momento de la ficha: validación comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thiagovelsa/Inkling-2-Mini-Unbound-Fast-AntiOverthink-GGUF
- Informe técnico en portugués: https://huggingface.co/thiagovelsa/Inkling-2-Mini-Unbound-Fast-AntiOverthink-GGUF/blob/main/RELATORIO_TECNICO_PT.md
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Base Fast GGUF: https://huggingface.co/Lucebox/Inkling-2-Mini-Fast-GGUF
- Base Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Base pi-adapted preview: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-preview
- GGUF pi-adapted: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-GGUF
- Dataset procedural-pile: https://huggingface.co/datasets/reasoning-core/procedural-pile
- Modelo de merge Tess-4.5-26B-A3B: https://huggingface.co/migtissera/Tess-4.5-26B-A3B
