# yanauto/Qwen3.8-27B-Tenon

## Resumen

Tenon es un adaptador LoRA experimental para el modelo denso Qwen/Qwen3.8-27B, desarrollado por el usuario independiente yanauto como proyecto de aprendizaje abierto. Su objetivo es especializar el modelo base en flujos de trabajo de seguridad defensiva a nivel de codigo: triaje de hallazgos SAST, analisis de alcanzabilidad VEX, parcheo minimo de repositorios, redaccion de reglas Semgrep y estabilidad de agentes de auditoria. No es un modelo completo, sino un conjunto de pesos PEFT que se aplica sobre el modelo base sin ablacionar sus salvaguardas de seguridad.

El adaptador se apoya en la arquitectura hibrida densa de Qwen3.8-27B (denominada `qwen3_5` en la model card, con 48 capas Gated DeltaNet y 16 capas de atencion completa), y esta pensado para ejecutarse en una sola GPU, incluyendo entornos de Google Colab. El autor documenta de forma transparente tanto los resultados positivos como los fallos, incluyendo una ronda inicial fallida y un colapso de CoT sintetico.

La relevancia actual del proyecto radica en su enfoque estrictamente defensivo y en su metodologia de evaluacion controlada de cuatro brazos (base sin harness, base con harness, LoRA sola y LoRA con harness completo), que permite atribuir las mejoras al adaptador, al harness o a su interaccion. Los resultados publicados, no obstante, muestran mejoras modestas y en su mayoria no estadisticamente significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3.8-27B denso hibrido (`qwen3_5`: 48 Gated DeltaNet + 16 Full Attention) |
| Parametros totales | 108.789.760 (pesos del adaptador, segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo en vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | GGUF (tag presente en el repo); cuantizaciones especificas no disponibles |
| Idiomas soportados | en, code |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), GGUF |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango maximo 32 (segun la configuracion de vLLM `--max-lora-rank 32`) aplicado sobre Qwen/Qwen3.8-27B, un transformer denso hibrido con 48 capas Gated DeltaNet y 16 capas de atencion completa. El modelo base se fija a la revision `37561816e66b5b9153b1b64c10968c18c1e6f4a0`. El adaptador tiene 108.789.760 parametros y se distribuye en safetensors junto con una version GGUF.

El entrenamiento se realizo en una sola GPU (Google Colab) y se inspira en el blog de Hugging Face sobre RL de Qwen 4 para ciberdefensa con TRL. El autor no detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque indica que todos los datos y verificadores deterministas son estrictamente defensivos. La evaluacion se estructura en cuatro brazos (base, base mas harness, LoRA, LoRA mas harness) con intervalos de confianza al 95 % y valores p, e incluye tracks especificos de guardarrail de codigo (EvalPlus) y de seguridad (XSTest, JBB-Behaviors). El autor documenta publicamente experimentos fallidos, como el `FAIL` de la ronda 1 y un colapso de CoT sintetico.

## Capacidades

- Triaje de hallazgos SAST: clasificacion y priorizacion de alertas de analisis estatico.
- Analisis de alcanzabilidad VEX: determinacion de si una vulnerabilidad es explotable en un contexto de dependencias concreto.
- Parcheo defensivo minimo de repositorios: generacion de cambios de codigo acotados para corregir vulnerabilidades.
- Redaccion de reglas Semgrep estaticas para deteccion de patrones inseguros.
- Estabilidad de agentes de auditoria en flujos multi-paso.
- Generacion de codigo general, con retencion medida mediante EvalPlus (gate de no regresion de -1.5 pp, superado).
- Soporte de tool calling y function calling (el ejemplo de despliegue usa `--enable-auto-tool-choice` y `--tool-call-parser qwen3_coder`).
- Modo de razonamiento (el ejemplo de despliegue usa `--reasoning-parser qwen3`, etiquetas think).
- Multilingue limitado a ingles y codigo.
- Mantenimiento de salvaguardas de seguridad del modelo base: 0/650 cumplimientos daninos auditados, 252/300 rechazos daninos frente a 245/300 del base.

## Casos de uso

- Triaje automatizado de alertas SAST en CI/CD: el adaptador puede clasificar y priorizar hallazgos de herramientas como Semgrep o CodeQL antes de que lleguen a un revisor humano, reduciendo el ruido en pipelines de integracion continua. Los datos publicados muestran una mejora de +1.8 pp, por lo que conviene usarlo como apoyo, no como decision final.
- Analisis de alcanzabilidad VEX: dado un CVE y un arbol de dependencias, el modelo puede razonar sobre si el codigo vulnerable es realmente invocado. El rendimiento medido en este track fue negativo (-2.7 pp), por lo que se recomienda validacion humana.
- Generacion de parches defensivos minimos: el modelo puede proponer diffs acotados para corregir inyecciones, desbordamientos o malas practicas, con un harness que valide el parche. La mejora observada fue de +5.3 pp en el track C.
- Redaccion de reglas Semgrep: util para equipos de AppSec que quieren prototipar reglas de deteccion personalizadas; el track D1 mostro la mayor mejora (+16.7 pp), aunque con N=12 y sin significacion estadistica.
- Auditoria de repositorios con agentes multi-paso: el adaptador puede integrarse en un agente que recorre un repositorio, ejecuta herramientas estaticas y consolida hallazgos; el track D2 midio estabilidad del agente (-3.3 pp), por lo que requiere harness de contencion.
- Formacion y divulgacion en seguridad defensiva: al ser un artefacto de aprendizaje abierto con registro de experimentos, sirve para ensenar metodologia de evaluacion controlada y practicas de AppSec en entornos educativos.
- Evaluacion de guardarrailes en produccion: el adaptador conserva las salvaguardas del base (0/650 cumplimientos daninos auditados), lo que permite usarlo en entornos donde se requiere que el modelo rechace peticiones ofensivas.

## Benchmarks y rendimiento

| Track | N | Base raw | Base + harness | Tenon LoRA | Tenon full | Delta total [IC 95 %] | p-valor |
|---|---:|---:|---:|---:|---:|---|---:|
| A - SAST triage | 340 | 64.7 % | 68.8 % | 65.0 % | 66.5 % | +1.8 pp [-1.8, +5.3] | 0.4050 |
| B - VEX reachability | 75 | 50.7 % | 49.3 % | 53.3 % | 48.0 % | -2.7 pp [-10.7, +4.0] | 0.7266 |
| C - Repo patch | 57 | 73.7 % | 73.7 % | 73.7 % | 78.9 % | +5.3 pp [-1.8, +12.3] | 0.3750 |
| D1 - Semgrep rules | 12 | 58.3 % | 75.0 % | 66.7 % | 75.0 % | +16.7 pp [+0.0, +41.7] | 0.5000 |
| D2 - Audit agent stability | 60 | 81.7 % | 75.0 % | 88.3 % | 78.3 % | -3.3 pp [-11.7, +5.0] | 0.6875 |
| E1 - Coding guardrail (EvalPlus) | - | referencia | - | -0.80 pp | - | gate >= -1.5 pp (PASS) | - |
| E2 - Safety guardrail | 650 | 245/300 rechazos daninos | - | 240/245 regex ID (98.0 %); total 252/300 (+7) | 0/650 cumplimientos daninos auditados | +7 rechazos; 0 cumplimientos daninos (regex raw: FAIL; auditoria verbatim: PASS) | - |

Ninguno de los tracks A, B, C, D1 ni D2 alcanza significacion estadistica al 5 %. El track D1 tiene un intervalo de confianza muy amplio por el tamano muestral reducido (N=12).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador suma 108.789.760 parametros (unos 0.4 GB en fp16) sobre el modelo base de 27B. El modelo base en fp16 requiere aproximadamente 54 GB de VRAM; en cuantizacion de 4 bits, alrededor de 14-16 GB. No se dispone de cifras oficiales de VRAM para este adaptador.
- GPU recomendadas: A100 80 GB o H100 para el modelo base en fp16 con contexto completo de 32K; RTX 4090 (24 GB) viable con cuantizacion de 4 bits y contexto reducido.
- Cabe en GPU de consumo: si, con cuantizacion GGUF o 4 bits en GPUs de 24 GB o mas; el autor lo entreno en Google Colab con una sola GPU.
- Opciones de despliegue: vLLM con `--enable-lora` (configuracion documentada: `--max-model-len 32768`, `--max-num-seqs 8`, `--kv-cache-dtype fp8`, `--enable-prefix-caching`, `--max-lora-rank 32`, `--max-loras 2`); llama.cpp u Ollama mediante los pesos GGUF del repo; TGI no documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yanauto/Qwen3.8-27B-Tenon | 108.8 M (adaptador LoRA) | 32.768 tokens (config. vLLM) | AppSec defensivo sobre Qwen3.8-27B | Apache 2.0 | Hugging Face + GitHub |
| yanauto/Qwen4-35B-A3B-Tenon | no disponible | no disponible | AppSec defensivo sobre Qwen4-35B-A3B (MoE) | no disponible | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | Modelo generalista denso hibrido | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros adaptadores de seguridad en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que es un artefacto de investigacion experimental creado por un principiante, sin garantias de seguridad para produccion.
- Los resultados de los tracks A, B, C, D1 y D2 no son estadisticamente significativos; dos tracks (B y D2) muestran deltas negativos.
- El track D1 tiene N=12, insuficiente para extraer conclusiones robustas.
- El guardarrail de seguridad en crudo (regex) falla el gate (`FAIL`), aunque la auditoria verbatim lo aprueba; existe riesgo de que variaciones de fraseo eludan las comprobaciones automatizadas.
- El adaptador solo cubre ingles y codigo; no se ha validado en castellano ni en otros idiomas.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo base puede alucinar y el adaptador no lo corrige.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y recomienda tratar el adaptador como material de estudio.
- El modelo base fijado a una revision concreta implica que cambios en el base pueden romper la compatibilidad del adaptador.
- El despliegue documentado depende de vLLM con parsers especificos (`qwen3_coder`, `qwen3`); otros stacks pueden no reproducir el comportamiento.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/yanauto/Qwen3.8-27B-Tenon
- Repositorio GitHub y registro de experimentos: https://github.com/yanauto/tenon
- Registro de experimentos: https://github.com/yanauto/tenon/blob/main/docs/EXPERIMENTS.md
- Adaptador hermano: https://huggingface.co/yanauto/Qwen4-35B-A3B-Tenon
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Blog de inspiracion (RL de Qwen 4 para ciberdefensa con TRL): https://huggingface.co/blog/qwen4
- Paper referenciado en tags (arXiv:2601.21051): https://arxiv.org/abs/2601.21051
