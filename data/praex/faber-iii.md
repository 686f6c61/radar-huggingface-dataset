# praex/Faber-III

## Resumen

Faber III es un adaptador LoRA de 291 MiB publicado por Praex bajo licencia MIT, construido sobre el checkpoint base DeepSeek-V4.1-Flash-1017. Está orientado a tareas de agente de terminal y generación de código, y se distribuye como adaptador PEFT que se ejecuta sin fusionar sobre los pesos originales en formato MXFP4, preservando así el rendimiento nativo en FP4 y la decodificación especulativa DSpark-5 del modelo base.

El modelo se posiciona como la variante "Pro" de la familia Praex para agentes de línea de comandos, con resultados autoinformados en Terminal-Bench 2.1 (75,28%), DeepSWE v1.1 (67,26% estricto) y LiveCodeBench release_v6 (75,66% pass@1). Su relevancia actual radica en que demuestra que un adaptador de bajo rango de apenas 0,3 GB puede especializar un modelo base grande para flujos de tool-use y terminal sin necesidad de reentrenamiento completo.

La información disponible no detalla el número de parámetros del modelo base ni su arquitectura interna más allá de las referencias al checkpoint DeepSeek-V4.1-Flash-1017 y al uso de MXFP4. El adaptador está etiquetado únicamente para inglés y se distribuye a través de Hugging Face con la librería transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre DeepSeek-V4.1-Flash-1017; el modelo base usa cuantización MXFP4 |
| Parametros totales | No disponible (el adaptador LoRA ocupa 291 MiB; los parámetros del base no se especifican) |
| Parametros activos | No disponible |
| Longitud de contexto | 131.072 tokens (131K, según la configuración de despliegue y los benchmarks) |
| Tipos de cuantizacion | MXFP4 en el modelo base; el adaptador se aplica sin fusionar |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base en MXFP4 |

## Arquitectura y entrenamiento

Faber III es un adaptador LoRA de rango máximo 64 (según los flags de vLLM: `--max-lora-rank 64`) entrenado sobre DeepSeek-V4.1-Flash-1017, un checkpoint cuantizado en MXFP4. No se especifica en la información disponible la arquitectura interna del modelo base (transformer denso, MoE u otra), ni el número de tokens de entrenamiento, ni la composición del dataset.

La model card describe un proceso de post-entrenamiento por etapas (Stage 2, Stage 3, Stage 4) con autojuego (self-play). El hallazgo técnico destacado es la disciplina de razonamiento sin truncar: recortar `reasoning_content` a 1.600 caracteres en el 22,3% de los turnos de autojuego colapsó la profundidad de razonamiento en hasta 4,4x y redujo Terminal-Bench 4.0 de 5/20 a 1/20. Mantener las cadenas de razonamiento completas en la Stage 4 recuperó el rendimiento (1/20 a 3/20, 159/164 en HumanEval, 13/13 en gBench). El adaptador liberado corresponde a la Stage 2, que superó la puerta estricta de comportamiento 32/32. El despliegue recomendado usa decodificación especulativa DSpark-5 con 5 tokens especulativos.

## Capacidades

- Generación de texto y razonamiento de varios pasos, con cadenas de razonamiento no truncadas.
- Agente de terminal: ejecución de comandos y resolución de tareas de línea de comandos (Terminal-Bench, DeepSWE).
- Generación de código en Python y otros lenguajes, verificado con HumanEval-164 (95,7%).
- Tool calling / function calling nativo, con parser `deepseek_v41` en vLLM (`--enable-auto-tool-choice`).
- Uso estructurado de JSON, matemáticas y traducción (validado en gBench: template 4/4, tool use 2/2, code, math, structured JSON, translation, knowledge).
- Modo de razonamiento con etiquetas think gestionado por el reasoning parser `deepseek_v41`.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma.
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Automatización de tareas de terminal en CI/CD: el modelo resuelve tareas de línea de comandos (67/89 en Terminal-Bench 2.1) y puede integrarse en pipelines para ejecutar comandos, interpretar salidas y corregir errores en varios pasos.
- Agente de codificación en producción: con HumanEval-164 al 95,7% y tool calling nativo, es adecuado para generar y parchear código dentro de flujos con verificación automática.
- Resolución de incidencias sobre repositorios: DeepSWE v1.1 (76/113 estricto, F2P medio 95,46%) lo hace apto para localizar y corregir fallos en bases de código reales con contexto de 131K tokens.
- Asistente de CLI interactivo: el modelo se probó dentro de Praex CLI con un turno mediano de 13,4 s, 0 rechazos y 0 fugas de tokens, lo que lo hace viable para asistentes de consola conversacionales.
- Generación de código con verificación estructurada: el 100% en gBench (13/13) y el soporte de JSON estructurado permiten usarlo en pipelines que exigen salidas parseables y validables.
- Despliegue self-hosted de bajo coste de almacenamiento: al ser un adaptador de 291 MiB sobre el base MXFP4, permite servir una variante especializada sin duplicar los pesos completos, útil en entornos con vLLM y GPUs de datacenter.
- Evaluación comparativa de agentes: sus benchmarks reproducibles en sandboxes Docker (Harbor 0.28.0) lo hacen útil como referencia en pruebas de agentes de terminal.

## Benchmarks y rendimiento

Resultados autoinformados por el autor, ejecutados en sandboxes Docker oficiales con Harbor 0.28.0 y Praex CLI (contexto 131K):

| Benchmark | Faber III | Comparación / detalles |
|---|---|---|
| Terminal-Bench 2.1 (89 tareas, single-try) | 67/89 (75,28%) | +6,48 pts sobre Praex Lucia III (68,8%) |
| Terminal-Bench 4.0 (20 tareas, 1.200 s) | 5/20 (25,0%, 0 rechazos) | Claude Opus 5.5: 4/20 (20,0%, 1 rechazo); Claude Fable 5.2: 0/20 (0,0%, 2 rechazos) |
| DeepSWE v1.1 (113 repos, 3.600 s) | 76/113 (67,26% estricto) | F2P medio 95,46%; parcial medio 98,51%; 0 timeouts/errores de red |
| LiveCodeBench (release_v6, 341 problemas) | 258/341 (75,66% pass@1) | Fácil 83/84 (98,8%), Medio 95/105 (90,5%), Difícil 80/152 (52,6%) |
| gBench v0.6.0 Golden Set (13 checks) | 13/13 (100,0%) | 16/16 tokens `deepseek_v41` sin fugas |
| MiMo-64 Terminal Eval (held-out) | 41/64 (64,06%) | Inicial 40/64 (62,50%) |
| Praex Behaviour & CLI Parity | 32/32 comportamiento, 20/20 CLI | Turno CLI mediano 13,4 s, 0 rechazos |
| HumanEval-164 | 157/164 (95,7%) | Ejecución Python verificada |

## Requisitos de hardware

- El adaptador LoRA ocupa 291 MiB; el modelo base DeepSeek-V4.1-Flash-1017 en MXFP4 requiere su propio espacio de VRAM, no especificado en la información disponible.
- Despliegue de referencia con vLLM sobre 8x H200 o B200 con tensor-parallel 8, `--kv-cache-dtype fp8` y `--max-model-len 131072`.
- No se indica que quepa en GPU de consumo (RTX 4090, etc.); el ejemplo oficial usa GPUs de datacenter de 8 vías.
- Opciones de despliegue: vLLM (con LoRA sin fusionar, `--enable-lora --fully-sharded-loras`), y el CLI propietario `@praex/cli`. No se mencionan llama.cpp, Ollama ni TGI.
- Throughput con DSpark-5: 955 a 1.430 tokens/s (según la model card).
- Flags críticos para estabilidad con TP8 + LoRA + DSpark-5: `"enable_adaptive_verification": false` y `--disable-custom-all-reduce`.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Terminal-Bench 2.1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Faber III | LoRA sobre DeepSeek-V4.1-Flash-1017 | 131K | 75,28% | MIT | Hugging Face + API Praex |
| Praex Lucia III | Modelo Praex previo | No disponible | 68,8% | No disponible | Hugging Face |
| Praex Velox-IV | MoE 35B / 3B activos | No disponible | No disponible | No disponible | Hugging Face (free-tier) |
| Claude Opus 5.5 | Propietario | No disponible | 20,0% (TB 4.0, 20 tareas) | Propietaria | API |

La comparación con Claude Opus 5.5 y Claude Fable 5.2 solo está disponible para Terminal-Bench 4.0 (20 tareas), no para Terminal-Bench 2.1.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente.
- El modelo está etiquetado únicamente para inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Es un adaptador LoRA, no un modelo autónomo: requiere el checkpoint base DeepSeek-V4.1-Flash-1017 para funcionar.
- El despliegue de referencia exige 8x H200/B200, lo que limita su uso a entornos de datacenter; no se confirma viabilidad en GPU de consumo.
- Riesgo de alucinación y de fugas de tokens no cuantificado de forma independiente; la model card reporta 16/16 tokens sin fugas en gBench, pero es una prueba interna.
- El adaptador liberado corresponde a la Stage 2, no a la Stage 4 con mejor razonamiento (3/20 en TB 4.0 frente a 5/20 de la Stage 2); la model card indica que la Stage 2 se fijó como "Champion adapter".
- Licencia MIT permite uso comercial, pero el modelo base puede tener sus propias condiciones que conviene revisar.
- No se documentan sesgos conocidos ni composición del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/praex/Faber-III
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Web y API: https://praex.ai (API: https://api.praex.ai/v1, modelo `faber-iii`)
- CLI open source: https://github.com/ailucius/praex-cli (`npm i -g @praex/cli`)
- Instalador: https://praex.ai/install.sh
- Modelo hermano Velox-IV: https://huggingface.co/praex/Velox-IV
- Modelo previo Lucia III: https://huggingface.co/praex/Lucia-III
- Write-up de ingeniería (Gen 3): https://praex.ai/blog/gen-3-faber-iii-velox-iv
