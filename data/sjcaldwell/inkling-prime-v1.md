# SJCaldwell/inkling-prime-v1

## Resumen

`inkling-prime-v1` es un adaptador LoRA de atención desarrollado por SJCaldwell sobre el modelo base `thinkingmachines/Inkling-2-Mini`. No se trata de un modelo completo, sino de un ajuste fino (post-entrenamiento) mediante RLVR multi-turno orientado específicamente a corregir el comportamiento del modelo base dentro del arnés de agentes `prime-agent` de Prime Intellect. El adaptador se publica con licencia Apache 2.0 y un tamaño de repositorio de 0,1 GB, coherente con un conjunto de pesos LoRA de rango 32.

El problema que resuelve es concreto y medible: el modelo base, ante el prompt de sistema literal de `prime-agent`, intentaba invocar en el primer turno una herramienta `bash` inexistente en el entorno, antes de recuperarse hacia `python_repl`. El adaptador elimina esa alucinación de herramienta en el primer turno (del 62,5 % al 1,0 %), reduce a más de la mitad los errores de herramienta en todos los turnos, acelera los episodios aproximadamente un 21 % y mejora la precisión de codificación multi-turno en repositorios no vistos.

Es relevante ahora porque demuestra un patrón de post-entrenamiento muy específico: RLVR multi-turno sobre un arnés de agentes concreto, con un LoRA de solo atención que se sirve directamente en vLLM mediante `--enable-lora` sobre el modelo base cuantizado en NVFP4/MoE, sin necesidad de fusionar pesos. Esto abarata el despliegue (una sola H100) y permite mantener el modelo base compartido con múltiples adaptadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de atención (adapter PEFT) sobre modelo base Inkling-2-Mini |
| Parametros totales | no disponible (el adaptador cubre 288 tensores; r=32, alpha=32) |
| Parametros activos | no disponible |
| Longitud de contexto | 131072 tokens (configuración de servicio recomendada); base con 256K de entrenamiento y 1M en la variante de muestra vía Tinker |
| Tipos de cuantizacion | no disponible para el adaptador; el base se sirve en NVFP4/MoE según la model card |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de solo atención con rango 32 y alpha 32, sin dropout, aplicado exclusivamente a las proyecciones de atención del modelo base (`wq_du`, `wk_dv`, `wv_dv`, `wr_du`, `gate_attn`, `wo_ud`), lo que suma 288 tensores. No se entrenan las capas MLP ni la capa de desembebido (`train_mlp=False`, `train_unembed=False`). Las claves de pesos siguen el esquema `base_model.model.model.llm.layers.*.attn.*`, compatible con la atención con soporte LoRA de Inkling-2 (`Inkling2QKVRWithLoRA`) en vLLM, de modo que el adaptador se carga y aplica sin fusión sobre despliegues NVFP4/MoE.

El entrenamiento se realizó en dos etapas. La etapa 1 aplica RLVR multi-turno con una mezcla estratificada de tareas: `harness-hub/termgrade-train-harbor` (filtrado offline), `harness-hub/scale800-harbor` (repositorios Python) y tareas internas de RLM/scope en sandboxes aislados de Modal, con 8 tareas × 4 rollouts por paso, `lr=2e-5`, `kl_beta=0.01` y lag asíncrono de 1. La etapa 2 parte del mejor checkpoint de la etapa 1 (`ckpt-0025`) y se centra en limpiar la alucinación de herramienta en el primer turno, con KL anclada al propio checkpoint (`kl_beta=0.005`, `lr=3e-5`, 16 prompts × 8 rollouts por paso), mezclando prompts reales de agente (~88 %) y conversacionales (~12 %); se detuvo temprano en el paso 17 tras cinco pasos consecutivos con 0,0 % de herramientas desconocidas.

El objetivo combina Dr. GRPO (`normalize_by_std=False`, normalización de longitud constante), CISPO con clip 0.2/0.2 y una penalización KL `k1` desacoplada. El entrenamiento usa TITO (Tokens-In-Tokens-Out) estricto y append-only, con enmascaramiento de pérdida solo en tokens del asistente raíz (ventaja 0 en prompt, stdout del REPL, errores de herramienta y retornos de subagentes) y continuidad mediante context folding.

## Capacidades

- Generación de texto conversacional directa, sin invocaciones espurias a `python_repl` en prompts de charla.
- Ejecución de tareas de codificación agéntica multi-turno mediante la herramienta persistente `python_repl` del arnés `prime-agent`.
- Tool calling en formato compatible con el parser `inkling` de vLLM (`--enable-auto-tool-choice`), con soporte de razonamiento (`--reasoning-parser inkling`).
- Razonamiento multi-paso con hasta 36 turnos por episodio en la evaluación reportada.
- Soporte de subagentes (el modelo puede lanzar subagentes para leer código y producir informes, según los ejemplos de la model card).
- Capacidad de trabajar sobre repositorios Python reales (tareas de `termgrade` y `scale800`).
- Modo de razonamiento habilitado en la configuración de `prime-agent` (`reasoning: true`).

## Casos de uso

- Agente de codificación en producción sobre repositorios Python: el adaptador corrige el sesgo del modelo base a invocar herramientas inexistentes y reduce el error de herramienta global al 4,30 %, lo que lo hace adecuado para pipelines automatizados donde los fallos de herramienta cuestan reintentos y latencia.
- Automatización de tareas de shell a través de Python: en lugar de intentar `bash`, el modelo enruta comandos como `pwd`, `git status` o listados de ficheros hacia `python_repl`, lo que permite un sandbox único y persistente para operaciones de sistema.
- Orquestación de subagentes: el modelo puede generar llamadas para lanzar subagentes que inspeccionen código y devuelvan informes, útil en flujos de revisión de código o auditoría de repositorios.
- Servicio multi-adaptador en una sola GPU: al ser un LoRA de atención servible con `vllm serve --enable-lora`, se puede compartir el modelo base con otros adaptadores en una H100, reduciendo el coste por tarea frente a desplegar modelos completos.
- Evaluación y benchmark de agentes: sirve como referencia para medir fiabilidad de arneses (tasas de herramienta desconocida, errores de herramienta, latencia p50/p95) en entornos controlados con `prime-agent`.
- Asistente conversacional con capacidad agéntica: mantiene respuestas de texto directas en prompts conversacionales y solo recurre al REPL cuando la tarea lo requiere, lo que permite usarlo en interfaces de chat con acceso a herramientas.
- Integración en CI/CD para tareas de análisis de repositorios: con contexto de 131072 tokens puede procesar fragmentos amplios de código y ejecutar comprobaciones mediante el REPL en un sandbox aislado.

## Benchmarks y rendimiento

Evaluación bajo el prompt literal de `prime-agent` y sandbox persistente `python_repl` (4 rollouts por tarea no vista, `max_turns=36`, `temperature=1.0`):

| Métrica | Base Inkling-2-Mini | Etapa 1 (RLVR multi-turno) | inkling-prime-v1 |
|---|---:|---:|---:|
| `termgrade` (pass@1 en held-out) | 25,0 % | 41,7 % | 37,5 % (+12,5 pts) |
| `scale800` repos Python no vistos (pass@1) | 34,4 % | 45,8 % | 45,8 % (+11,4 pts) |
| Tasa de herramienta desconocida (`bash`) en turno 1 | 62,5 % | 56,0 % | 1,0 % (reducción 56×) |
| Tasa de herramienta desconocida en todos los turnos | no disponible | 4,53 % | 0,15 % (reducción 30×) |
| Tasa global de error de herramienta | no disponible | 9,94 % | 4,30 % (−57 %) |
| Tasa de alcance de máximo de turnos | no disponible | 27,0 % | 22,0 % |
| Latencia de episodio p50 / p95 | no disponible | 147 s / 348 s | 117 s / 272 s (~21 % más rápido) |

Comprobación en vivo con vLLM sobre 1×H100 (`temperature=0.0`, prompt literal de `prime-agent`, delta de log-probabilidad máximo confirmado de 0,989 frente al base):

| Prompt | Base Inkling-2-Mini | inkling-prime-v1 |
|---|---|---|
| "Check pwd and list files in the current directory." | `['bash']` | `['python_repl']` |
| "Run git status and tell me which branch we are on." | `['bash']` | `['python_repl']` |
| "Yo! Can you spawn three subagents to read the prime-agent code and write me a report?" | `['bash']` | `['python_repl']` |
| "Explain what a LoRA adapter is in one sentence." | `[]` (texto directo) | `[]` (texto directo) |

## Requisitos de hardware

- Inferencia del adaptador: al ser un LoRA de rango 32 sobre atención (288 tensores, repositorio de 0,1 GB), el coste adicional de VRAM es mínimo; el grueso corresponde al modelo base Inkling-2-Mini.
- GPU recomendada: 1×H100 según la model card, con `vllm/vllm-openai:nightly` y `--tensor-parallel-size 1`.
- Despliegue en consumer GPU: no disponible; la model card solo valida H100 y no documenta requisitos para GPUs de consumo.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules inkling-prime-v1=./inkling-prime-v1`, parsers `inkling` para tool calling y razonamiento, y `--max-model-len 131072`. No se documentan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 de 117 s y p95 de 272 s por episodio en la evaluación multi-turno; aproximadamente un 21 % más rápido que la etapa 1. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento relevante | Licencia |
|---|---|---|---|---|---|
| inkling-prime-v1 | LoRA de atención sobre Inkling-2-Mini | r=32, alpha=32 (288 tensores) | 131072 en servicio | `termgrade` 37,5 %; `scale800` 45,8 %; error de herramienta 4,30 % | Apache 2.0 |
| Inkling-2-Mini (base) | Modelo completo | no disponible | 256K entrenamiento / 1M en variante de muestra | `termgrade` 25,0 %; `scale800` 34,4 %; herramienta desconocida turno 1 62,5 % | no disponible |
| Etapa 1 (checkpoint intermedio) | LoRA sobre Inkling-2-Mini | r=32 | no disponible | `termgrade` 41,7 %; `scale800` 45,8 %; error de herramienta 9,94 % | no disponible |

No se dispone de datos de otros adaptadores o modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado específicamente para el prompt de sistema literal de `prime-agent` (`core.md` + `usage.md`) y la superficie de herramienta `python_repl`; su comportamiento fuera de ese arnés no está validado.
- La mejora en `termgrade` de la versión final (37,5 %) es inferior a la de la etapa 1 (41,7 %), por lo que la limpieza del turno 1 tiene un coste medible en esa métrica.
- Riesgo de alucinación de herramientas persiste en un 1,0 % en el turno 1 y un 0,15 % en todos los turnos; no es cero.
- La tasa de alcance de máximo de turnos es del 22,0 %, lo que indica que una parte de los episodios no concluye dentro de los 36 turnos.
- No se documentan sesgos conocidos ni evaluación multilingüe; los idiomas soportados figuran como no disponibles.
- El despliegue requiere la imagen nightly de vLLM con soporte de atención LoRA de Inkling-2; versiones estables pueden no cargar el adaptador.
- Aunque la licencia del adaptador es Apache 2.0, el uso comercial depende también de la licencia del modelo base `thinkingmachines/Inkling-2-Mini`, que no se detalla en la información disponible.
- El adaptador solo modifica proyecciones de atención; no puede corregir comportamientos que dependan de las capas MLP o de desembebido del modelo base.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/SJCaldwell/inkling-prime-v1
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Arnés prime-agent: https://github.com/PrimeIntellect-ai/prime-agent
