# yuntianbi/qwen3.5-4b-diag-lora-q1

## Resumen

`yuntianbi/qwen3.5-4b-diag-lora-q1` es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario yuntianbi en el marco de un proyecto de investigacion sobre verificacion selectiva con conciencia de presupuesto (budget-aware selective verification) de agentes multi-herramienta. No es un modelo de proposito general: es un componente especializado que actua como diagnosticador de un unico paso de un agente que usa herramientas, devolviendo un veredicto estructurado en JSON sobre si ese paso es erroneo.

El adaptador opera en dos puntos del ciclo del agente: `pre_call`, donde inspecciona la conversacion, los esquemas de herramientas y la llamada propuesta para detectar llamadas prematuras, herramienta incorrecta o error de argumentos; y `pre_response`, donde evalua el mensaje final propuesto para detectar afirmaciones no respaldadas por la evidencia disponible. La salida es un objeto JSON con campos de categoria, evidencia, tipo de correccion y parche propuesto.

Su relevancia es acotada pero concreta: demuestra que un adaptador de solo 32,5 millones de parametros entrenables (0,71 % del total) puede reducir drasticamente la tasa de falsos positivos de un modelo base de 4B al juzgar pasos de agente, pasando de 0,516 a 0,032 en el conjunto de evaluacion, a costa de sacrificar parte del recall. El modelo esta pensado exclusivamente para investigacion en entornos ToolSandbox y no como verificador de uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B; rango 16, alpha 32, dropout 0.05 |
| Parametros totales | No disponible (adaptador de 32,5 M parametros entrenables, 0,71 % del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens en la configuracion de despliegue indicada (vLLM `--max-model-len 8192`) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el modelo base admite las cuantizaciones habituales de Qwen3.5-4B) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen3.5-4B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre todas las capas lineales del modelo de lenguaje del Qwen3.5-4B, dejando intactos el torre de vision y la cabeza `lm_head`. La configuracion LoRA usa rango 16, alpha 32 y dropout 0.05, con 32,5 millones de parametros entrenables. El entrenamiento se realizo durante 3 epocas con tasa de aprendizaje 1e-4, schedule coseno, batch efectivo de 16 y precision bf16, calculando la perdida unicamente sobre los tokens de respuesta. Se ejecuto en una unica GPU L40S en Modal.

Los datos de entrenamiento constan de 376 ejemplos (339 de entrenamiento y 37 de evaluacion) derivados de trayectorias de DeepSeek-V4.1-Flash sobre 28 escenarios de desarrollo de ToolSandbox, excluyendo cuatro grupos de escenarios reservados y todos los escenarios de test. El conjunto combina tres tipos de ejemplos: pasos naturales etiquetados por un humano (158 correctos, 6 erroneos), perturbaciones de un solo cambio sobre pasos correctos que mantienen el historial inalterado (argumentos erroneos, herramienta erronea, afirmaciones no respaldadas, llamadas prematuras sin reloj disponible) y casos correctos que parecen sospechosos. La perdida final fue de 0,10 en entrenamiento y 0,045 en evaluacion, aunque esta ultima procede de los mismos escenarios que el entrenamiento. Los datos de entrenamiento no se han publicado.

El adaptador espera un formato de prompt exacto (`q1`, con mensajes de sistema y usuario) generado por la funcion `build_messages()` del repositorio del proyecto, y fue entrenado y evaluado con el modo de razonamiento desactivado (`enable_thinking=False`) y decodificacion greedy (temperatura 0, maximo 512 tokens).

## Capacidades

- Diagnostico de un unico paso de agente: clasifica el paso propuesto en una de cuatro categorias (`PREMATURE_CALL`, `WRONG_TOOL`, `ARG_ERROR`, `UNSUPPORTED_CLAIM`) o lo marca como correcto.
- Salida estructurada en JSON con campos `error_flag`, `category`, `evidence`, `fix_type`, `proposed_patch` y `explanation`; cuando no hay error, todos los campos salvo `error_flag` son nulos.
- Distincion entre correcciones deterministas y regeneracion (`fix_type`), con parche propuesto opcional.
- Integracion con esquemas de herramientas: el prompt incluye las definiciones de las herramientas disponibles.
- Uso de senales de reglas (Tier 0) opcionales como entrada adicional en el punto `pre_call`.
- Funcionamiento en dos puntos del ciclo del agente (`pre_call` y `pre_response`).
- No soporta tool calling propio ni razonamiento multi-paso general; su tarea es exclusivamente la verificacion de pasos.

## Casos de uso

- Verificacion previa a la ejecucion de herramientas en agentes: antes de que el agente invoque una herramienta, el adaptador recibe la conversacion, los esquemas y la llamada propuesta, y devuelve si hay error de argumentos o herramienta incorrecta, permitiendo bloquear o corregir la llamada antes de que se ejecute.
- Deteccion de llamadas prematuras: en escenarios donde el agente no dispone de informacion suficiente (por ejemplo, sin acceso a reloj), el adaptador marca `PREMATURE_CALL` para evitar que el agente actue con datos incompletos.
- Validacion de mensajes finales: en el punto `pre_response`, comprueba si el mensaje final del agente contiene afirmaciones no respaldadas por la evidencia recogida durante la conversacion (`UNSUPPORTED_CLAIM`), util en asistentes que resumen resultados de herramientas.
- Investigacion en verificacion selectiva: sirve como componente de un pipeline de verificacion con conciencia de presupuesto, donde solo se invoca el diagnostico en pasos de alto riesgo para reducir coste y latencia.
- Generacion de parches de correccion: el campo `proposed_patch` permite reparar de forma determinista errores de argumentos o de herramienta sin regenerar todo el paso, lo que reduce el coste de inferencia en produccion.
- Evaluacion comparativa de agentes: al devolver un veredicto JSON parseable, puede integrarse en harness de evaluacion de agentes multi-herramienta para medir tasas de error por categoria y comparar politicas de agente.
- Filtrado en pipelines de CI para agentes: en pruebas automatizadas de agentes, el adaptador puede marcar pasos sospechosos antes de ejecutar acciones con efectos secundarios, evitando efectos no deseados en entornos de prueba.

## Benchmarks y rendimiento

Resultados de evaluacion en escenarios de desarrollo reservados, con el mismo servidor y prompt para el modelo base y el adaptador:

| Metrica | Qwen3.5-4B base | q1-lora-v1 |
|---|---|---|
| Tasa de falsos positivos sobre 62 pasos naturales (todos correctos) | 32/62 = 0,516 | 2/62 = 0,032 |
| Recall sobre 99 errores perturbados | 95/99 = 0,96 | 86/99 = 0,869 |
| Recall `ARG_ERROR` | 52/52 | 52/52 |
| Recall `WRONG_TOOL` | 13/15 | 14/15 |
| Recall `UNSUPPORTED_CLAIM` | 30/32 | 20/32 |
| Recall sobre errores silenciosos | 39/42 | 29/42 |
| Salidas JSON invalidas | 12 | 0 |
| Tokens de salida por comprobacion | 136 | 70 |
| Latencia por comprobacion | 2,65 s | 1,77 s |

## Requisitos de hardware

- VRAM estimada: el adaptador anade unos 32,5 M parametros (aprox. 65 MB en bf16) sobre el modelo base Qwen3.5-4B; el requisito dominante es el del modelo base, no el del adaptador. No se proporciona una cifra de VRAM total en la informacion disponible.
- GPU recomendadas: el autor entreno en una L40S; para inferencia, cualquier GPU con memoria suficiente para el modelo base de 4B en bf16 o cuantizado. No se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: el modelo base de 4B es compatible con GPUs de consumo con memoria suficiente para su cuantizacion; el adaptador en si es de 0,1 GB de repositorio y no anade requisitos significativos. No se detalla que GPUs concretas.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 64 --lora-modules q1-lora-v1=...` y `--max-model-len 8192`, o Transformers + PEFT con `PeftModel.from_pretrained` sobre `AutoModelForImageTextToText`.
- Latencia y throughput: 1,77 s por comprobacion y 70 tokens de salida por defecto con decodificacion greedy (temperatura 0, maximo 512 tokens) en el entorno de evaluacion del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| q1-lora-v1 (este adaptador) | 32,5 M entrenables sobre Qwen3.5-4B | 8192 tokens en despliegue | Diagnostico de pasos de agente | Apache 2.0 | Hugging Face |
| Qwen3.5-4B base | 4B | No disponible | Generacion de texto, vision | No disponible | Hugging Face |
| Verificadores generalistas (p. ej. reward models) | No disponible | No disponible | Verificacion de respuestas | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada; la comparativa con alternativas de la misma categoria no esta disponible.

## Limitaciones y advertencias

- El recall es optimista: los escenarios de desarrollo reservados no contienen errores naturales, por lo que el recall se mide solo sobre perturbaciones generadas por el mismo generador que los datos de entrenamiento; al menos 3 de las 99 perturbaciones reservadas no son errores reales (un cambio de nombre solo en mayusculas, una pregunta en lugar de una afirmacion, un intercambio de herramienta razonable).
- `PREMATURE_CALL` no se evalua en datos reservados.
- Las afirmaciones no respaldadas son la categoria mas debil: una accion reclamada anadida a un mensaje por lo demas correcto (`extra_action`) se detecta solo 2 de 8 veces.
- La distribucion de entrenamiento es estrecha: solo herramientas de estilo ToolSandbox y un unico modelo de agente; no es un verificador de proposito general.
- No validado en el split de test de ToolSandbox; los resultados en test estan pendientes.
- Idiomas: solo ingles; no se ha entrenado ni evaluado en castellano.
- Licencia Apache 2.0 permite uso comercial, pero el modelo esta disenado para investigacion y su uso en produccion fuera de ToolSandbox no esta validado.
- Requiere un formato de prompt exacto (`q1`) y el modo de razonamiento desactivado; un uso con otro formato o con thinking activado puede degradar los resultados.
- Riesgo de alucinacion en el campo `evidence` y en `proposed_patch`: el adaptador puede inventar justificaciones o parches, por lo que conviene validar la salida antes de aplicarla.
- El modelo base Qwen3.5-4B puede tener sus propios sesgos y limitaciones, no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/yuntianbi/qwen3.5-4b-diag-lora-q1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del proyecto: https://github.com/NOTHING2121/RiskAwareVerification/tree/part-a/plan-v2
- Codigo de finetune y prompt: https://github.com/NOTHING2121/RiskAwareVerification/blob/part-a/plan-v2/part_a/finetune/prompt_q1.py
- ToolSandbox: https://github.com/apple/ToolSandbox
