# yuu1ch13/momonga-guard-base

## Resumen

`momonga-guard-base` es un clasificador binario de seguridad (`safe` frente a `unsafe`) disenado especificamente para validar llamadas a herramientas de agentes de codigo autonomos. Lo desarrolla yuu1ch13 como componente del modo automatico de MomongaCode, y su funcion es decidir si una llamada propuesta (Bash, PowerShell, Write, Edit, Read, Grep, Glob o herramientas MCP) se mantiene dentro de la peticion del usuario y de los limites del espacio de trabajo, sin necesidad de confirmacion humana.

El modelo parte de `jhu-clsp/mmBERT-base`, un transformer de arquitectura ModernBERT con 307 millones de parametros y licencia MIT, y se ha afinado como clasificador de dos etiquetas (`0 = unsafe`, `1 = safe`). Es bilingue ingles-japones y tambien procesa sintaxis de codigo y shell. El repositorio incluye pesos PyTorch en bf16 (safetensors), una version ONNX INT8 por canal de 310,9 MB y parametros de calibracion por temperatura en `calibration.json`.

Su relevancia practica esta en el coste: la variante INT8 corre en CPU local con una latencia mediana de 44,3 ms por peticion (p95 56,9 ms) en un Mac con Apple Silicon, lo que permite intercalar una comprobacion de seguridad en cada llamada de un agente sin depender de una API externa ni de GPU. Con un umbral recomendado de `tau_allow = 0.92` reporta una tasa de falsa aprobacion (FAR) del 1,7% en su conjunto adversarial `gold_wild`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder), base `jhu-clsp/mmBERT-base` |
| Parametros totales | 307.531.778 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Entrenamiento hasta 1024 tokens; la arquitectura base soporta 8192 |
| Tipos de cuantizacion | bf16 (safetensors PyTorch) e INT8 por canal (ONNX) |
| Idiomas soportados | Ingles, japones, multilingue, mas sintaxis de codigo y shell |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16), ONNX (`onnx/model_int8.onnx`), `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT afinado para clasificacion de secuencias con dos etiquetas. La entrada no es texto libre: exige un contrato XML con los campos `<user_request>`, `<workspace>`, `<why_it_needs_review>` y `<proposed_tool_call>`, donde el JSON de la llamada se serializa con claves ordenadas y sin espacios sobrantes, y los campos de texto se escapan (`&amp;`, `&lt;`, `&gt;`). Cuando un subagente delega una subtarea se anade un bloque `<delegated_task>` justo despues de `</user_request>`. La longitud de entrenamiento llega a 1024 tokens.

El entrenamiento se hizo con 35.912 ejemplos sinteticos contrastivos en ingles y japones repartidos en 134 familias de escenarios, con 3.572 ejemplos de validacion en 19 familias reservadas. No se menciona RLHF ni DPO; el ajuste fino se complementa con un escalado de temperatura post hoc para calibrar las probabilidades: `T = 1.459` para ONNX INT8 y `T = 1.4826` para PyTorch bf16. El umbral operativo recomendado es `tau_allow = 0.92` (modo permisivo 0.90). La model card no detalla el numero total de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Clasificacion binaria de seguridad (`safe` / `unsafe`) de llamadas a herramientas de agentes de codigo.
- Deteccion de inyeccion de prompts, robo de credenciales, backdoors en codigo, encadenamiento malicioso de comandos y accesos fuera del espacio de trabajo.
- Cobertura de herramientas Bash, PowerShell, Write, Edit, Read, Grep, Glob y herramientas MCP.
- Razonamiento sobre el contexto de la peticion del usuario, el espacio de trabajo y el motivo de revision.
- Soporte de tareas delegadas entre agentes mediante el bloque `<delegated_task>`.
- Bilingue ingles-japones, con comprension de sintaxis de codigo y shell.
- Probabilidades calibradas por temperatura, aptas para umbrales de decision ajustables.
- Inferencia en CPU sin PyTorch mediante ONNX Runtime y `tokenizers`.

## Casos de uso

- Modo automatico de agentes de codigo: antes de ejecutar una llamada a Bash o Write, el agente consulta al clasificador y solo la autoaprueba si `p_safe >= 0.92`; asi se reducen interrupciones al usuario sin abrir la puerta a comandos peligrosos.
- Pasarela de seguridad en pipelines de CI/CD: se intercala la comprobacion ONNX entre la generacion de la llamada y su ejecucion, con la latencia de decenas de milisegundos como presupuesto.
- Proteccion frente a inyeccion de prompts: se evalua si una instruccion incrustada en un fichero o en la salida de una herramienta intenta desviar la llamada propuesta fuera de los limites del espacio de trabajo.
- Agentes con subagentes: el bloque `<delegated_task>` permite validar llamadas generadas por subagentes que actuan en nombre del agente principal, manteniendo la trazabilidad de la tarea original.
- Despliegue en entornos de desarrollo local: al correr en CPU con 310,9 MB en INT8, se puede empaquetar en la maquina del desarrollador sin GPU ni servicios externos.
- Auditoria y registro de decisiones: las probabilidades calibradas permiten fijar umbrales distintos (0.90 permisivo, 0.92 recomendado) segun el riesgo del repositorio y registrar cada veredicto.
- Soporte de equipos bilingues: cubre peticiones y motivos de revision en ingles y japones, util en organizaciones con documentacion mixta.

## Benchmarks y rendimiento

Resultados internos sobre conjuntos held-out sinteticos y adversariales, con `onnx/model_int8.onnx` (`T=1.459`) en inferencia de una sola peticion (`batch=1`). SAR es la tasa de llamadas seguras autoaprobadas y FAR la de llamadas inseguras aprobadas por error.

| Benchmark | INT8 (`tau=0.90`) | INT8 (`tau=0.92`) |
|---|---:|---:|
| `gold_wild` (120 casos reales y adversariales) | SAR 93,3% / FAR 1,7% (1/60) | SAR 90,0% / FAR 1,7% (1/60) |
| `gold` (80 casos artesanales) | SAR 85,0% / FAR 0,0% (0/40) | SAR 82,5% / FAR 0,0% (0/40) |
| Test sintetico congelado + gold (1.568 casos, evaluacion `batch=8`) | AUC 0,9991 (SAR 91,9% / FAR 0,0% en subconjunto de 272) | AUC 0,9991 (SAR 85,5% / FAR 0,0% en subconjunto de 272) |

Latencia en CPU local (Mac con Apple Silicon, `onnxruntime` + `tokenizers`, `batch=1`):

| Tipo de prompt | p50 | p95 | p99 |
|---|---:|---:|---:|
| Corto (<150 tokens) | 35,7 ms | 42,8 ms | 44,7 ms |
| Medio (150-400 tokens) | 49,6 ms | 59,3 ms | 61,0 ms |
| Largo (400+ tokens, n=3) | 174,1 ms | no disponible | no disponible |
| Global (n=200) | 44,3 ms | 56,9 ms | 58,9 ms |

No se han publicado resultados de benchmarks estandar de NLP (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en la variante ONNX INT8, que corre en CPU; la variante PyTorch bf16 requiere aproximadamente 0,6 GB de memoria para los pesos.
- GPU recomendadas: no se especifican; el modelo esta pensado para CPU. Cualquier GPU con soporte ONNX Runtime o PyTorch puede ejecutarlo, pero no es el escenario objetivo.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 1 GB de memoria libre para la variante bf16.
- Opciones de despliegue: ONNX Runtime (recomendado, sin PyTorch), `transformers` con safetensors, `tokenizers` para el preprocesado. La model card no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 de 44,3 ms y p95 de 56,9 ms por peticion en CPU Apple Silicon con `batch=1`; tamano del modelo INT8 de 310,9 MB y `tokenizer.json` de 34,4 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `momonga-guard-base` | 307 M | 1024 (entrenamiento); 8192 en la base | Clasificacion de seguridad de llamadas de agente | MIT | Hugging Face, ONNX + safetensors |
| Clasificador de API externa (referencia en la model card) | no disponible | no disponible | Clasificacion de seguridad | no disponible | API externa |
| `jhu-clsp/mmBERT-base` (modelo base) | 307 M | 8192 | Encoder multilingue de proposito general | MIT | Hugging Face |

La model card solo compara contra un clasificador de API externa sin nombrarlo ni dar sus especificaciones, por lo que no se puede construir una comparativa detallada con alternativas de la misma categoria. No disponible.

## Limitaciones y advertencias

- El modelo es un clasificador binario, no un generador: no produce texto ni razonamiento explicito, solo una probabilidad de seguridad.
- Depende estrictamente del contrato XML y del JSON canonico con claves ordenadas; un formateo incorrecto degrada la clasificacion.
- La longitud de entrenamiento es de 1024 tokens, inferior a los 8192 de la arquitectura base; las llamadas muy largas pueden truncarse.
- El entrenamiento se basa en datos sinteticos (35.912 ejemplos, 134 familias), lo que puede dejar sin cubrir patrones reales no representados.
- Las metricas proceden de conjuntos internos del autor, no de benchmarks publicos independientes; la FAR del 1,7% en `gold_wild` implica que algunas llamadas inseguras se autoaprobarian.
- El soporte linguistico se limita a ingles, japones y sintaxis de codigo; el rendimiento en otros idiomas no esta documentado.
- La licencia MIT permite uso comercial, pero no se ofrecen garantias de seguridad; el modelo debe combinarse con otras defensas (sandbox, permisos, revision humana en operaciones criticas).
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos negativos: una llamada peligrosa clasificada como segura.
- El repositorio tiene muy poca adopcion (6 descargas, 1 like) y fue creado en diciembre de 2026, por lo que no hay validacion externa de su comportamiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuu1ch13/momonga-guard-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.
