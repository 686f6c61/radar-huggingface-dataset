# tensorhydra/gemma-4-developer-agent-adapters

## Resumen

`tensorhydra/gemma-4-developer-agent-adapters` es un repositorio de adaptadores LoRA (PEFT) entrenados sobre el modelo base `google/gemma-4-31b-it-qat-w4a16-ct`, un Gemma 4 de 31.000 millones de parametros en version instruction-tuned con cuantizacion QAT (quantization-aware training) w4a16. Los adaptadores fueron creados por el usuario tensorhydra para la competicion de Kaggle "Google - The Gemma 4 Developer Agent" (2026), orientada a tareas de ingenieria de software y agentes de programacion, y se publican ahora como archivo de investigacion una vez cerrada la competicion.

El modelo resuelve el problema de especializar un LLM generalista de 31B en tareas de agente de desarrollo (reparacion de codigo, edicion dirigida de repositorios y compactacion de contexto) mediante ajuste fino de bajo rango, sin necesidad de reentrenar el modelo completo. El repositorio contiene dos variantes: `v7-verra`, con LoRA de rango 16 y mejor puntuacion publica (0,18 en el leaderboard de Kaggle), y `v9-edit`, entrenada desde v7 con una funcion de perdida sobre tokens cambiados (NLL de 1,254 a 1,066 en ocho issues reservados, mejorando en 7 de 8).

Es relevante porque muestra un caso real de adaptacion eficiente de un modelo de 31B a un dominio tecnico concreto, con trazabilidad completa de checksums, codigo de entrenamiento en Apache-2.0 y un analisis honesto de la variabilidad estadistica del leaderboard (los reruns identicos discrepaban en un 8,7% de comparaciones emparejadas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA PEFT sobre transformer causal (Gemma 4 31B IT, base QAT w4a16) |
| Parametros totales | 31B en el modelo base (adaptadores LoRA: rango 16, alpha 32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El base es w4a16 (QAT); los adaptadores son safetensors en precision de entrenamiento |
| Idiomas soportados | no disponibles |
| Licencia | Gemma Terms of Use (adaptadores como Model Derivatives); codigo de entrenamiento Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA: adapter_model.safetensors + adapter_config.json) |

## Arquitectura y entrenamiento

Los adaptadores son LoRA PEFT de rango 16, alpha 32 y dropout 0,0, aplicados sobre los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` del modelo base. La tarea es modelado de lenguaje causal. El modelo base es `google/gemma-4-31b-it-qat-w4a16-ct`, un Gemma 4 de 31B instruction-tuned con cuantizacion aware de entrenamiento en formato w4a16 (pesos de 4 bits, activaciones de 16 bits), lo que reduce el footprint de memoria para inferencia en produccion.

El entrenamiento se realizo en el contexto de la competicion de Kaggle, con dos iteraciones documentadas: `v7-verra` (ref. 59099835) es un adaptador "compaction-aware" con la mejor puntuacion publica (0,18); `v9-edit` (ref. 59245737) continua desde v7 y se entrena con una perdida NLL sobre tokens cambiados, modificando 54 de 820 tensores. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y modelado de lenguaje causal en el dominio de ingenieria de software.
- Edicion dirigida de codigo y reparacion de issues (el adaptador v9-edit reduce la NLL de tokens cambiados de 1,254 a 1,066 en ocho issues reservados, con mejora en 7 de 8).
- Compactacion de contexto ("compaction-aware", segun la descripcion de v7-verra), orientada a mantener coherencia en sesiones largas de agente.
- Comportamiento de agente de programacion multi-paso dentro del pipeline de la competicion (tareas de reparacion con tests ocultos, segun la naturaleza de la competicion).
- Capacidades multilingues: no disponibles (los idiomas del base no aparecen en la informacion proporcionada).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- **Reparacion automatica de issues en repositorios**: el adaptador v9-edit se entrena especificamente para reducir el coste de los tokens modificados, lo que encaja con la tarea de generar parches minimos y correctos ante un issue y un snapshot del repositorio. Adecuado por su especializacion en el dominio.
- **Asistentes de edicion en IDE con contexto de agente**: v7-verra introduce un componente "compaction-aware", pensado para entornos donde la sesion acumula historial de herramientas y hay que compactar sin perder la tarea activa.
- **Investigacion reproducible sobre LoRA y evaluacion**: el repositorio publica checksums SHA-256, codigo de entrenamiento en Apache-2.0 y documentacion de historia de submissions, lo que lo convierte en material de estudio para analizar variabilidad estadistica de benchmark y efectos de adaptadores pequenos en modelos grandes.
- **Punto de partida para adaptadores de dominio en empresa**: los scripts y prompts del repositorio fuente (Apache-2.0) permiten reutilizar la receta de LoRA r16 sobre un base cuantizado w4a16 para afinar sobre un corpus interno de codigo.
- **Evaluacion de inferencia cuantizada QAT**: el base w4a16 permite medir en produccion como un adaptador LoRA se comporta sobre un modelo comprimido, un escenario relevante para despliegues con presupuesto de VRAM.
- **Estudio de metodos de perdida para edicion de codigo**: la comparacion entre la perdida estandar de v7 y la perdida de tokens cambiados de v9-edit es un caso concreto para experimentos sobre funciones de coste en tareas de patch generation.

## Benchmarks y rendimiento

Los unicos datos de evaluacion publicados corresponden al leaderboard publico de Kaggle y a una metrica interna de NLL:

| Variante | Kaggle ref | Puntuacion publica | Notas |
|---|---:|---:|---|
| `v7-verra` | 59099835 | 0,18 | Mejor resultado publico; LoRA r16 "compaction-aware" |
| `v9-edit` | 59245737 | 0,13 | Continuacion de v7; NLL de tokens cambiados de 1,254 a 1,066 (7/8 issues mejorados) |
| v8 | 59193994 | 0,13 | Reutiliza el adaptador v7, no duplicado |

La model card advierte de que el leaderboard publico es una muestra ruidosa: un bundle 31B sin cambios obtuvo entre 7 y 12 aciertos de 58 tareas publicas en 11 reruns, y reruns con bytes identicos discreparon en un 8,7% de comparaciones emparejadas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El modelo base tiene 31B de parametros en formato QAT w4a16, lo que reduce el peso de los pesos a aproximadamente 4 bits por parametro; aun asi el presupuesto de memoria es sustancial para inferencia en precision de activaciones bf16/fp16.
- GPU recomendadas para el modelo base: A100 40/80 GB, H100 80 GB o configuraciones multigpu para servir en paralelo. En consumer GPU no cabe con holgura el base completo a 31B; habria que recurrir a cuantizaciones adicionales o a offload a CPU, no documentadas en la informacion disponible.
- Los adaptadores en si son pequenos (dos ficheros `adapter_model.safetensors` de unos 489,8 MB cada uno, ~1,0 GB en total para el repo completo) y se cargan sobre el base con `peft`.
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` (`AutoModelForCausalLM` + `PeftModel.from_pretrained`). No se documentan en la informacion disponible opciones con vLLM, llama.cpp, Ollama ni TGI; la presencia de un base cuantizado w4a16 sugiere que el soporte dependera del backend elegido.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especialidad | Disponibilidad |
|---|---|---|---|---|---|
| `tensorhydra/gemma-4-developer-agent-adapters` | 31B (base) + LoRA r16 | no disponible | Gemma Terms | Agente de desarrollo, edicion de codigo | HF (base gated) |
| `google/gemma-4-31b-it-qat-w4a16-ct` | 31B | no disponible | Gemma Terms | Modelo general instruction-tuned cuantizado QAT | HF (gated) |
| Adaptadores PEFT sobre bases similares | variable | variable | segun base | no disponible | no disponible |

No se dispone en la informacion proporcionada de otros adaptadores comparables de agente de programacion sobre Gemma 4, ni de datos de rendimiento de modelos alternativos de la misma categoria para una comparativa numerica.

## Limitaciones y advertencias

- Los adaptadores derivan de la competicion de Kaggle; no se ha completado la comparativa emparejada de reparacion de v9-edit (la cuota de GPU se agoto antes), por lo que el efecto de reparacion queda sin medir.
- El leaderboard publico es ruidoso: los reruns identicos discreparon en un 8,7% y un bundle sin cambios obtuvo entre 7 y 12 de 58 tareas en 11 reruns, por lo que las puntuaciones 0,18 y 0,13 deben interpretarse con cautela.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Limitaciones de idioma y contexto: no disponibles (los idiomas del base no aparecen listados).
- La licencia Gemma Terms of Use y la Gemma Prohibited Use Policy se aplican a los adaptadores como Model Derivatives; el modelo base esta gated en Hugging Face y requiere aceptar los terminos.
- No se incluyen en el repositorio textos de tareas de la competicion, snapshots de repositorios, parches oro, tests ocultos ni transcripciones por tarea, lo que limita la reproducibilidad exacta de la evaluacion.
- Para uso comercial debe revisarse que se cumplan los terminos de Gemma y la politica de uso prohibido, ademas de las condiciones del dataset sobre el que se haya afinado en un caso de uso concreto.

## Enlaces

- Hugging Face: https://huggingface.co/tensorhydra/gemma-4-developer-agent-adapters
- Modelo base: https://huggingface.co/google/gemma-4-31b-it-qat-w4a16-ct
- Repositorio fuente (Apache-2.0): https://github.com/kelvinweijun/gemma-4-developer-agent
- Research findings: https://github.com/kelvinweijun/gemma-4-developer-agent/blob/main/docs/research-findings.md
- Submission history: https://github.com/kelvinweijun/gemma-4-developer-agent/blob/main/docs/submission-history.md
- Reproducibility: https://github.com/kelvinweijun/gemma-4-developer-agent/blob/main/docs/reproducibility.md
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
