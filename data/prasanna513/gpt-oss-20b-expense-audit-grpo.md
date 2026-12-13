# prasanna513/gpt-oss-20b-expense-audit-grpo

## Resumen

El modelo `prasanna513/gpt-oss-20b-expense-audit-grpo` es un adaptador LoRA (PEFT) sobre el modelo base `unsloth/gpt-oss-20b-BF16`, que a su vez deriva de `openai/gpt-oss-20b`. Lo desarrolla el usuario prasanna513 en el contexto de la competición White Circle Halo (pista `ft-gpt-oss`) y su propósito es especializar el modelo base en la auditoría automática de declaraciones de gastos corporativos, detectando fraudes contra políticas de gasto mediante ocho reglas deterministas alineadas con controles reales de auditoría IRS/MCC/T&E.

El adaptador se entrena con Halo 1.3.0 Offline GRPO (un método de optimización de política con recompensas verificables, sin necesidad de un bucle online) sobre una GPU B200 de Modal, usando LoRA con rango 32 y alpha 64. La relevancia práctica es clara: mejora el F1 global del modelo base de 0,4798 a 0,7647 en un conjunto de evaluación retenido de 100 declaraciones, un incremento del 59,4 % respecto al original, con mejoras especialmente marcadas en casos de dificultad media (2,06×) y difícil (+85 %).

El adaptador es ligero (0,1 GB en el repositorio) y se distribuye bajo licencia Apache 2.0, lo que lo hace apto para uso comercial. No obstante, su especialización es muy estrecha: está pensado exclusivamente para la tarea de auditoría de gastos y no como un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base gpt-oss-20b) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (el adaptador LoRA ocupa 0,1 GB; el modelo base gpt-oss-20b no especifica recuento exacto en la informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre `openai/gpt-oss-20b` (concretamente la versión `unsloth/gpt-oss-20b-BF16`). Emplea atención con "attention sinks" congelados (`reset_sinks: false`), Flash Attention 4 y la plantilla de chat OpenAI Harmony (`gpt-oss-harmony.jinja`). El entrenamiento se realizó con Halo 1.3.0 Offline GRPO sobre Modal con 1× B200, un método de optimización de política con recompensas verificables que no requiere un bucle online.

El dataset de entrenamiento es `prasanna513/expense-audit-offline-grpo` (`@v1-300x8`), con 287 grupos disjuntos y 2.295 completaciones Harmony calificadas: 6 intentos on-policy de `openai/gpt-oss-20b` vía OpenRouter más 2 intentos de contraste del profesor `openai/gpt-oss-120b` vía Nebius Token Factory. El benchmark de auditoría consta de 8 reglas deterministas de fraude contra políticas de gasto, fundamentadas en controles reales de auditoría IRS/MCC/T&E mediante Firecrawl. La evaluación se hizo sobre `prasanna513/expense-audit-eval` (`@v1-100-heldout`), 100 declaraciones disjuntas con semillas `20000000..20000099`. La versión publicada es `@v1-grpo-r32-ep2` (rama `main`).

## Capacidades

- Generacion de texto conversacional orientada a la auditoria de declaraciones de gastos corporativos.
- Deteccion de fraude y violaciones de politica de gasto mediante 8 reglas deterministas (IRS/MCC/T&E).
- Razonamiento multi-paso sobre transacciones y politicas de gasto.
- Formato de salida estructurado segun la plantilla Harmony de OpenAI.
- Capacidades generales heredadas del modelo base gpt-oss-20b (texto, razonamiento, codigo), aunque el adaptador esta especializado en la tarea de auditoria.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking (etiquetas think): heredado del modelo base gpt-oss, no confirmado explicitamente para el adaptador.

## Casos de uso

- Auditoria automatizada de informes de gastos: el modelo clasifica cada transaccion contra las 8 reglas de politica y marca posibles fraudes, con un F1 global de 0,7647 en el conjunto retenido.
- Revision de politicas T&E (travel and expenses): se usa para verificar que los gastos cumplen los controles internos alineados con IRS/MCC antes de aprobar reembolsos.
- Triaje de casos de dificultad media y alta: dado el salto de F1 en medio (0,7759) y dificil (0,7103), es adecuado para prefiltrar declaraciones complejas que requieren revision humana.
- Generacion de informes de auditoria estructurados: produce completaciones en formato Harmony que pueden integrarse en pipelines de contabilidad.
- Deteccion de patrones de gasto anomalos por categoria MCC: el modelo aprende a cruzar codigos de comercio con reglas de politica.
- Integracion en flujos de compliance: al ser un adaptador ligero (0,1 GB) sobre gpt-oss-20b, puede desplegarse junto al modelo base en entornos de auditoria interna.
- Evaluacion comparativa de controles: util para probar la eficacia de reglas de politica antes de desplegarlas en produccion.

## Benchmarks y rendimiento

Resultados en el conjunto retenido de 100 declaraciones disjuntas (semillas 42, 43, 44) con vLLM en 1× B200:

| Metrica | Base `openai/gpt-oss-20b` | Entrenado (`@v1-grpo-r32-ep2`) | Delta |
|---|---:|---:|---:|
| F1 global (principal) | 0,4798 ± 0,0114 | 0,7647 ± 0,0128 | +0,2849 (+59,4 %) |
| F1 facil (24 declaraciones) | 0,7949 | 0,8412 | +0,0463 |
| F1 medio (35 declaraciones) | 0,3761 | 0,7759 | +0,3998 (2,06×) |
| F1 dificil (41 declaraciones) | 0,3839 | 0,7103 | +0,3264 (+85,0 %) |
| Precision | 0,5187 | 0,8396 | +0,3209 |
| Recall | 0,4853 | 0,7421 | +0,2568 |
| Tasa de declaraciones perfectas | 27,0 % | 41,0 % | +14,0 pts |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; requiere cargar el modelo base `unsloth/gpt-oss-20b-BF16` (20B parametros) para inferencia.
- VRAM estimada: no disponible de forma explicita; para un modelo de 20B en BF16 se necesitan aproximadamente 40 GB, y menos con cuantizacion (estimacion general, no confirmada en la informacion).
- GPU recomendadas: el autor uso 1× B200 de Modal para entrenamiento y evaluacion con vLLM; para inferencia son adecuadas A100/H100 de 80 GB o GPUs consumer de gama alta con cuantizacion.
- Cabe en GPU consumer: no confirmado en la informacion; probablemente si con cuantizacion de 4 bits en GPUs de 24 GB o mas (estimacion no verificada).
- Opciones de despliegue: vLLM (usado por el autor), PEFT para cargar el adaptador, y potencialmente llama.cpp/Ollama si se fusiona y cuantiza (no confirmado).
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 auditoria (retenido) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `prasanna513/gpt-oss-20b-expense-audit-grpo` | Adaptador sobre 20B | No disponible | 0,7647 | Apache 2.0 | Hugging Face |
| `openai/gpt-oss-20b` (base) | 20B | No disponible | 0,4798 | Apache 2.0 | Hugging Face |
| `openai/gpt-oss-120b` (profesor) | 120B | No disponible | No evaluado en la tabla | Apache 2.0 | Hugging Face |

No se dispone de comparativas con otros adaptadores de auditoria de gastos en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el adaptador esta entrenado solo para auditoria de declaraciones de gastos; su rendimiento en tareas generales no esta validado.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar infracciones o pasar por alto fraudes reales; el F1 de 0,7647 implica errores residuales significativos.
- Dependencia del formato: espera la plantilla Harmony de OpenAI; usarlo con otra plantilla puede degradar los resultados.
- Datos de evaluacion limitados: 100 declaraciones disjuntas; la generalizacion a otros dominios de gasto o paises no esta comprobada.
- Idiomas: no se especifica que idiomas soporta; el benchmark parece orientado a controles IRS/MCC/T&E (contexto estadounidense).
- Uso comercial permitido por Apache 2.0, pero el autor no ofrece garantias sobre la exactitud de las auditorias.
- No sustituye la revision humana en entornos de compliance regulados.
- El modelo base gpt-oss-20b puede tener sus propias limitaciones (sesgos, contexto) no documentadas aqui.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/prasanna513/gpt-oss-20b-expense-audit-grpo
- Modelo base (Unsloth): https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Modelo base original: https://huggingface.co/openai/gpt-oss-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/prasanna513/expense-audit-offline-grpo
- Dataset de evaluacion: https://huggingface.co/datasets/prasanna513/expense-audit-eval
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
