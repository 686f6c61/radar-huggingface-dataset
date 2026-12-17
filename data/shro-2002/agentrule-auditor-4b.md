# shro-2002/AgentRule-Auditor-4B

## Resumen

AgentRule-Auditor-4B es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario shro-2002 y entrenado con la herramienta Adaption AutoScientist. Su proposito es auditar ficheros de instrucciones de agentes de programacion (AGENTS.md, CLAUDE.md, .github/copilot-instructions.md): recibe una regla del fichero y un cambio de codigo, y devuelve una etiqueta JSON con uno de cinco valores (POLICY_CONFLICT, STALE_FACT, SUPERSEDED_DECISION, VALID o INSUFFICIENT_EVIDENCE), junto con evidencia y una reparacion propuesta.

El modelo resuelve un problema concreto en flujos de desarrollo asistidos por IA: mantener sincronizadas las reglas normativas del repositorio con el codigo real. Es relevante porque los ficheros de instrucciones para agentes se han vuelto habituales en repositorios publicos y su desactualizacion genera conflictos silenciosos entre la politica del proyecto y las contribuciones. El autor lo publica como prototipo de investigacion para auditoria asistida por humanos, no como sistema autonomo de cumplimiento.

Con 4.000 millones de parametros en el modelo base y un adaptador de aproximadamente 0,2 GB en el repositorio, el modelo esta disenado para ejecutarse en GPU de consumo. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen/Qwen3.5-4B) |
| Parametros totales | 4B en el modelo base; adaptador LoRA de ~0,2 GB en el repositorio |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el benchmark se ejecuto en fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) acoplado a Qwen/Qwen3.5-4B, un transformer de 4.000 millones de parametros. El entrenamiento se realizo con Adaption AutoScientist, una herramienta de adaptacion automatica de modelos. No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La tarea esta formulada como clasificacion con salida estructurada: el modelo recibe una regla de un fichero de instrucciones y un cambio de codigo, y emite un JSON con los campos `label`, `evidence` y `repair`. El autor advierte que las explicaciones generadas a menudo no estan fundamentadas en la violacion real, lo que sugiere que el entrenamiento priorizo la etiqueta sobre la justificacion. Se menciona un guard determinista post-hoc (`guard.py`) que bloquea reparaciones sobre reglas formuladas como obligaciones o prohibiciones, pero no forma parte del modelo entrenado.

## Capacidades

- Clasificacion de conflictos entre reglas de ficheros de instrucciones de agentes y cambios de codigo, con cinco etiquetas definidas.
- Generacion de salida JSON estructurada con etiqueta, evidencia y reparacion propuesta.
- Deteccion de hechos obsoletos y decisiones superseded en entradas normativas.
- Propuesta de entradas corregidas cuando detecta un hecho desactualizado.
- Capacidad multilingue: no disponible (no se especifican idiomas soportados).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales: no disponible.

## Casos de uso

- Auditoria de pull requests en repositorios con AGENTS.md o CLAUDE.md: el modelo revisa cada cambio contra las reglas del fichero y marca posibles conflictos antes de la revision humana, reduciendo el tiempo de revision de politicas.
- Deteccion de reglas obsoletas tras refactors: cuando un cambio de codigo invalida un hecho documentado (por ejemplo, una version o un endpoint), el modelo propone la entrada corregida para que un mantenedor la valide.
- Mantenimiento de ficheros de instrucciones para agentes de codigo: integrado en un pipeline de CI, genera un informe de candidatos a actualizacion en cada merge, sin bloquearlo.
- Revision de contribuciones externas en proyectos open source: ayuda a los mantenedores a identificar contribuciones que contradicen normas del repositorio sin tener que releer el fichero completo.
- Investigacion sobre evaluacion de agentes: el benchmark publico de 232 items reales de 172 repositorios sirve como referencia para estudiar la alineacion entre politicas declaradas y codigo.
- Formacion de revisores: el modelo puede usarse como asistente en sesiones de revision para senalar casos dudosos que luego un humano confirma o descarta.
- Analisis de deuda documental: ejecutado por lotes sobre el historial de commits de un repositorio, identifica que reglas han quedado desactualizadas con el tiempo.

## Benchmarks y rendimiento

El autor publica un benchmark congelado de 232 items reales de 172 repositorios publicos, ninguno visto en entrenamiento. Las etiquetas de referencia fueron escritas por un anotador de IA (OpenAI Codex), no por humanos, y el benchmark no esta validado humanamente. La evaluacion se ejecuto en Kaggle con 2xT4 en fp16 y decodificacion greedy.

| Sistema (Kaggle 2xT4, fp16, greedy) | Balanced accuracy | Policy-conflict recall | VALID recall | False flags on VALID | Rule rewrites |
|---|---|---|---|---|---|
| Qwen3.5-4B, prompt simple | 0.185 | 0/73 | 86/155 | 44.5% | 45 |
| Qwen3.5-4B, mejor prompt (comparador pre-registrado) | 0.245 | 1/73 | 112/155 | 27.7% | 50 |
| Qwen3.5-9B, mejor prompt | 0.277 | 7/73 | 114/155 | 26.5% | 47 |
| AgentRule-Auditor-4B (4B ajustado) | 0.462 | 41/73 | 128/155 | 17.4% | 8 |
| AgentRule-Auditor-4B + guard post-hoc | 0.462 | 41/73 | 128/155 | 17.4% | 1 |

- El modelo ajustado supera al 4B con mejor prompt en +0.217 de balanced accuracy (IC 95% [+0.170, +0.274]) y al 9B en +0.185.
- Significacion por permutacion: p <= 1e-4 (el minimo reportable con 10.000 permutaciones).
- El criterio de seguridad pre-registrado (cero reescrituras de reglas) no se cumplio: el modelo propuso ediciones a 8 reglas normativas que el codigo habia violado.
- El guard post-hoc reduce las reescrituras a 1, pero provoca una regresion en datos de desarrollo: bloquea 4 de 18 reparaciones genuinas de hechos obsoletos, bajando el recall de stale-fact de 1.00 a 0.78 y la balanced accuracy de desarrollo de 0.892 a 0.818.

## Requisitos de hardware

- VRAM estimada: el benchmark se ejecuto en 2xT4 en fp16; un modelo de 4B en fp16 requiere aproximadamente 8-10 GB de VRAM, y en cuantizacion de 4 bits puede bajar a unos 3-4 GB.
- GPU recomendadas: T4 (validada en el benchmark), A100, H100 para mayor throughput; RTX 3090/4090 son suficientes en fp16.
- Cabe en GPU de consumo: si, en RTX 3090/4090 en fp16 y en GPUs de 8 GB o menos con cuantizacion.
- Opciones de despliegue: al ser un adaptador PEFT sobre Qwen3.5-4B, se puede servir con vLLM, TGI o llama.cpp tras fusionar el adaptador con el modelo base y convertir a GGUF. No se documentan opciones especificas en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Balanced accuracy (benchmark del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentRule-Auditor-4B | 4B (base) + LoRA | no disponible | 0.462 | Apache-2.0 | Hugging Face, Kaggle |
| Qwen3.5-4B (mejor prompt) | 4B | no disponible | 0.245 | Apache-2.0 | Hugging Face |
| Qwen3.5-9B (mejor prompt) | 9B | no disponible | 0.277 | Apache-2.0 | Hugging Face |

La comparativa se limita a los modelos evaluados en el benchmark del autor. No se dispone de datos de otros auditores de politicas de repositorio comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. El benchmark de referencia fue anotado por una IA (OpenAI Codex), no por humanos, y no esta validado humanamente.
- Riesgo de alucinacion: el autor advierte que las explicaciones generadas a menudo no estan fundamentadas en la violacion real.
- El criterio de seguridad pre-registrado (cero reescrituras de reglas normativas) no se cumplio: el modelo propone editar reglas que el codigo ha violado, lo que puede llevar a relajar politicas validas.
- El guard post-hoc que mitiga ese riesgo no forma parte del modelo y provoca regresiones en reparaciones genuinas de hechos obsoletos.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache-2.0, pero el autor senala que los terminos de Adaption no especifican que licencia aplica a los pesos exportados.
- Uso previsto: prototipo de investigacion para auditoria asistida por humanos. No debe usarse para bloquear merges, aplicar reparaciones ni certificar cumplimiento sin revision humana.
- 33 de los 232 items del benchmark tienen los extractos de origen retenidos por problemas de licencia; sus etiquetas se conservan, pero la verificacion publica de esas filas es parcial.
- El modelo tiene 8 descargas y 0 likes en Hugging Face, lo que indica una adopcion minima y ausencia de validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shro-2002/AgentRule-Auditor-4B
- Repositorio de codigo y documentacion: https://github.com/shro-2002/agentrule-auditor-4b
- Modelo en Kaggle: https://www.kaggle.com/models/sonika20000002/agentrule-auditor-4b
- Dataset del benchmark en Kaggle: https://www.kaggle.com/datasets/sonika20000002/agentrule-auditor-bench
- Notebook de reproduccion en Kaggle: https://www.kaggle.com/code/sonika20000002/agentrule-auditor-4b-eval
