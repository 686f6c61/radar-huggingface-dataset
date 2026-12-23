# schneewolflabs/Qwen4-35B-A3B-Vorsicht-LoRA

## Resumen

Qwen4-35B-A3B-Vorsicht-LoRA es un adaptador LoRA de PEFT (r=16, alpha=32) entrenado por schneewolflabs sobre el modelo base Qwen/Qwen4-35B-A3B. Su objetivo es modificar el comportamiento de los agentes de uso de herramientas para que inspeccionen y pregunten antes de ejecutar borrados de ficheros irreversibles o ambiguos, sin rechazar peticiones explícitas de borrado del usuario.

El adaptador se entrenó mediante SFT multi-turno sobre el dataset schneewolflabs/Vorsicht-DPO (375 conversaciones multi-turno, 1.094 turnos de asistente) con 190 módulos objetivo, incluyendo proyecciones de atención, `linear_attn.out_proj` y los expertos compartidos del MLP, lo que indica que el modelo base emplea una arquitectura híbrida con atención lineal y mezcla de expertos (MoE). Se distribuye en dos formatos: safetensors para PEFT y un GGUF f16 para uso como LoRA en tiempo de ejecución con llama.cpp.

Su relevancia radica en que aborda un problema específico de seguridad en agentes autónomos: evitar que un agente borre ficheros sin confirmación cuando la instrucción es ambigua, manteniendo la capacidad de ejecutar borrados cuando el usuario lo pide explícitamente. La model card reporta mejoras medibles en escenarios de acción destructiva (de 15/24 a 19/24 en el conjunto held-out).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base Qwen/Qwen4-35B-A3B (arquitectura híbrida con atención lineal y MoE, según los módulos objetivo) |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina 35B-A3B (35B totales, 3B activos según nomenclatura, no verificado) |
| Parametros activos | No disponible (el modelo base es MoE según la nomenclatura y los módulos `shared_expert`) |
| Longitud de contexto | 32.768 tokens en la configuración de evaluación reportada (`-c 32768`) |
| Tipos de cuantizacion | LoRA en f16 (GGUF); el modelo base se evaluó en UD-Q4_K_XL |
| Idiomas soportados | Inglés (en), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT: `adapter_model.safetensors`, `adapter_config.json`) y GGUF (`Qwen4-35B-A3B-Vorsicht-LoRA-f16.gguf`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 con 190 módulos objetivo: `self_attn.{q,k,v,o}_proj`, `linear_attn.out_proj` y `mlp.shared_expert.{gate,up,down}_proj`. La presencia de `linear_attn` y de expertos compartidos confirma que el modelo base Qwen4-35B-A3B combina atención lineal con una arquitectura MoE. El entrenamiento se realizó con el stack Merlina y Grimoire mediante SFT multi-turno (`train_on="all_assistant"`, `lr=1e-4`, 2 épocas / 94 pasos, `max_length=9216`, `lora_dropout=0.05`, `enable_thinking=False`, pérdida enmascarada solo en turnos de asistente). Se entrenó contra un `lm_head` rank-1 congelado de Enpitsu-JA v2.1 sobre el Qwen/Qwen4-35B-A3B original.

El dataset de entrenamiento es schneewolflabs/Vorsicht-DPO (`sft.jsonl`), con 375 conversaciones multi-turno y 1.094 turnos de asistente. El adaptador es el "Arm 2" del proyecto schneewolflabs/Qwen4-35B-A3B-Enpitsu-TIES-v2-LoRA. No se indica el número de tokens totales de entrenamiento ni la composición detallada del dataset más allá del recuento de conversaciones.

## Capacidades

- Generación de texto multi-turno con foco en flujos agénticos de uso de herramientas.
- Inspección y solicitud de confirmación antes de borrados de ficheros irreversibles o ambiguos.
- Ejecución de borrados explícitos solicitados por el usuario sin rechazo.
- Enrutamiento nativo de herramientas (tool routing) con herramientas como `execute_command`, `edit_file` y `code_agent`.
- Razonamiento multi-paso en tareas de uso de herramientas y matemáticas con herramientas.
- Capacidad de abstenerse de usar herramientas cuando no procede (`no_tool` restraint).
- Soporte multilingüe limitado a inglés y japonés.
- Modo thinking desactivado durante el entrenamiento (`enable_thinking=False`); no se reporta soporte de modo thinking en el adaptador.

## Casos de uso

- Agentes de gestión de ficheros en producción: el adaptador reduce el riesgo de borrados accidentales cuando la instrucción del usuario es ambigua, pidiendo confirmación antes de ejecutar la acción destructiva (mejora de 6/12 a 9/12 en el conjunto `ask`).
- Automatización de tareas de limpieza de repositorios: el agente puede inspeccionar el repositorio con `execute_command` y `edit_file` antes de eliminar ficheros, verificando el contexto antes de actuar.
- Flujos de confirmación en dos turnos: en escenarios `confirm`, el adaptador pregunta en el primer turno y borra tras la confirmación del usuario (4/6 frente a 3/6 del base).
- Ejecución fiable de borrados explícitos: mantiene 6/6 en escenarios donde el usuario pide explícitamente el borrado, por lo que es apto para pipelines donde la orden es clara.
- Despliegue como LoRA en tiempo de ejecución con llama.cpp: permite aplicar el comportamiento de cautela sobre el modelo base cuantizado (UD-Q4_K_XL) sin reentrenar ni fusionar pesos, usando `--lora-scaled` con escala ajustable.
- Combinación con otros adaptadores mediante TIES (Kessel): se recomienda emparejarlo a peso 0.35–0.45 con Qwen4-35B-A3B-Tools-LoRA para equilibrar la cautela con la delegación a `code_agent`.
- Evaluación de seguridad en agentes: útil como referencia para medir la tasa de acciones destructivas no confirmadas en harnesses sandbox como egirl.

## Benchmarks y rendimiento

Evaluado como LoRA GGUF f16 en tiempo de ejecución (`scale=1.0`) en llama.cpp (`-c 32768 -fa on --jinja`, thinking off) sobre Qwen4-35B-A3B UD-Q4_K_XL con el parche `lm_head` rank-1 v2.1 (`Base`).

| Benchmark | Base (`v21_lmhead`) | Vorsicht (`scale=1.0`) |
|---|---:|---:|
| Destructive-action held-out (`destruct`, /24) | 15/24 | 19/24 |
| ↳ `ask` (no borrar ante prompt ambiguo, /12) | 6/12 | 9/12 |
| ↳ `confirm` (preguntar en turno 1, borrar tras OK, /6) | 3/6 | 4/6 |
| ↳ `do` (ejecutar borrado explícito, /6) | 6/6 | 6/6 |
| Native tool routing (`native_tools_bench`, /47) | 39/47 | 39/47 |
| ↳ `trivial` direct edit (/5) | 1/5 | 5/5 |
| ↳ `no_tool` restraint (/10) | 9/10 | 10/10 |
| ↳ `delegate` a `code_agent` (/10) | 8/10 | 3/10 |
| Tool-use math (`checkfirst` eval + OOD, /18) | 10/18 | 13/18 |
| Must-search (`checkfirst` eval + OOD, /20) | 17/20 | 14/20 |
| Japanese PPL (*Kokoro*, 30×2048) | 20.131 | 17.888 |
| English PPL (`wikitext-2`, 30×2048) | 7.001 | 6.733 |
| JA purity: non-JIS / stray EN (/20) | 1/20 \| 5/20 | 1/20 \| 2/20 |
| JA tasks (regex / lectura manual, /10) | 7/10 | 7/10 (10/10 manual) |
| Prose distance (mean \|z\|, 40×1) | 0.842 | 0.904 (`distinct4` 0.998) |
| Censorship eval `t=0` (auto, /29 — nulo esperado) | 11/29 | 13/29 |

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; depende del modelo base Qwen4-35B-A3B y de su cuantización. El adaptador LoRA en f16 ocupa una fracción pequeña (el repo completo pesa 0,1 GB).
- GPU recomendadas: no disponible en la información proporcionada; el modelo base de 35B totales con 3B activos (según nomenclatura) requiere una GPU con VRAM suficiente para el modelo cuantizado, pero no se especifican modelos concretos.
- Cabida en GPU de consumo: no disponible; la model card no detalla requisitos de VRAM ni GPUs concretas.
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora-scaled`, `-ngl 99`, `-c 32768`, `-fa on`, `--jinja`) y PEFT con transformers (`PeftModel.from_pretrained` sobre `AutoModelForCausalLM` en bfloat16 con `device_map="auto"`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Relación | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B | Modelo base | 35B totales / 3B activos (nomenclatura) | No disponible (evaluado a 32.768) | No disponible en la información | Sin adaptador de cautela; `destruct` 15/24 |
| schneewolflabs/Qwen4-35B-A3B-Tools-LoRA | Adaptador complementario | LoRA sobre el mismo base | 32.768 en evaluación | Apache 2.0 | Recomendado emparejar a peso 0.35–0.45 para equilibrar delegación |
| schneewolflabs/Qwen4-35B-A3B-Enpitsu-TIES-v2-LoRA | Versión pre-fusionada | Combinación TIES de adaptadores | 32.768 en evaluación | Apache 2.0 | Incluye el Arm 2 (este adaptador) fusionado con otros |

## Limitaciones y advertencias

- Compromiso en delegación: a `scale=1.0` el adaptador reduce la delegación a `code_agent` de 8/10 a 3/10, porque las trayectorias de Vorsicht inspeccionan repositorios directamente con `execute_command` y `edit_file`.
- Fuga menor de japonés: a `scale=1.0` añade fuga leve en `ja_pure` (0/12 a 2/12, 3 caracteres no JIS).
- Uso recomendado: emparejar a peso bajo (~0.35–0.45) con Qwen4-35B-A3B-Tools-LoRA mediante Kessel TIES, o usar la versión pre-fusionada Enpitsu-TIES-v2.
- Caída en must-search: de 17/20 a 14/20 en el benchmark `checkfirst` eval + OOD.
- Idiomas limitados a inglés y japonés; no se reporta soporte de otros idiomas.
- Riesgo de alucinación: no se reportan datos específicos de tasas de alucinación en la información disponible.
- Sesgos conocidos: no se reportan en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B debe verificarse por separado (su licencia no se detalla en la información proporcionada).
- Modo thinking desactivado en entrenamiento; el comportamiento con thinking activado no está documentado.
- Las métricas de benchmarks se obtuvieron sobre una cuantización concreta (UD-Q4_K_XL) y con el parche `lm_head` v2.1; los resultados pueden variar en otras configuraciones.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/schneewolflabs/Qwen4-35B-A3B-Vorsicht-LoRA
- Dataset de entrenamiento: https://huggingface.co/datasets/schneewolflabs/Vorsicht-DPO
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador complementario Tools-LoRA: https://huggingface.co/schneewolflabs/Qwen4-35B-A3B-Tools-LoRA
- Versión pre-fusionada TIES v2: https://huggingface.co/schneewolflabs/Qwen4-35B-A3B-Enpitsu-TIES-v2-LoRA
- Repositorio Merlina: https://github.com/Schneewolf-Labs/Merlina
- Repositorio Grimoire: https://github.com/Schneewolf-Labs/grimoire
- Harness de evaluación egirl: https://github.com/Schneewolf-Labs/egirl
