# TopMiner1001/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un modelo especializado publicado por el usuario TopMiner1001 en Hugging Face, derivado por ajuste fino (fine-tuning) del modelo base ibm-granite/granite-4.0-h-micro de IBM. Su proposito concreto es la compactacion de sesiones de agentes de programacion: lee la transcripcion completa de una sesion de un agente de codigo de hasta 120.000 tokens y genera un resumen estructurado en nueve apartados dentro de un presupuesto de tokens determinado. Esta pensado para el entorno competitivo (arena) `ctx_compress-3b-120k` de la plataforma Microtensor.

El modelo parte de un checkpoint intermedio (`0pentensor/sn129-ctx-compress-granite-2b-s5-final`, paso 180 de 240) y conserva exactamente los mismos tensores y ficheros que el modelo de partida, con la atencion de la capa 5 sin modificar. Aunque la nomenclatura del repositorio indica "3b", el recuento real de parametros en safetensors es de 1.996.019.456, es decir, ligeramente por debajo de los 2.000 millones, en precision bf16.

Su relevancia es acotada pero clara: se trata de un modelo pequeno (cabe en una unica GPU de consumo) disenado para una tarea de infraestructura de agentes (compresion de contexto largo), no para uso generalista. La licencia es propietaria y restringida a los terminos de Microtensor, lo que limita su uso fuera de ese ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (hibrida, segun tag del repositorio) |
| Parametros totales | 1.996.019.456 (~2B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 120.000 tokens de sesion de entrada |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | other (microtensor-submission), enlace a terminos de Microtensor |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base ibm-granite/granite-4.0-h-micro, etiquetada en el repositorio como `granitemoehybrid`, lo que sugiere una arquitectura hibrida con componentes de mezcla de expertos segun la familia Granite 4.0 de IBM. El ajuste fino no altera la estructura de tensores respecto al checkpoint de partida: mismos ficheros, mismos tensores y la atencion de la capa 5 intacta, lo que indica una intervencion de ajuste acotada sobre las capas superiores o sobre componentes especificos.

El entrenamiento se realizo sobre sesiones largas de agentes de codigo, con un formato canonico de entrada envuelto en etiquetas `session`. El prompt empleado es la plantilla de la arena, con decodificacion greedy, un maximo de 3.072 tokens nuevos y parada en el token `<|end_of_text|>`. El autor documenta la trazabilidad del entrenamiento en los ficheros `training/recipe.json` (linaje), `training/data/sources.json` (fuentes de datos), `training/runs/*/metrics.jsonl` (metricas por ejecucion) y `training/finetune.json` (configuracion y registro de validacion de la etapa propia). No se especifica el numero total de tokens de entrenamiento ni la composicion detallada del dataset en la informacion disponible.

## Capacidades

- Compactacion de sesiones de agentes: lee transcripciones de hasta 120.000 tokens y produce un resumen estructurado en nueve apartados.
- Generacion de resumenes con presupuesto de tokens controlado (maximo 3.072 tokens nuevos).
- Manejo de contexto muy largo (hasta 120.000 tokens de entrada), adecuado para sesiones de codificacion prolongadas.
- Decodificacion greedy determinista segun la configuracion recomendada por el autor.
- Capacidad de seguir una plantilla de prompt especifica (la de la arena Microtensor).
- Capacidades generales de generacion de texto y codigo heredadas del modelo base Granite 4.0 H Micro (no verificadas de forma independiente en esta ficha).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales o de audio: no disponibles.

## Casos de uso

- Compactacion de contexto en agentes de codigo: el modelo resume sesiones de hasta 120.000 tokens en un resumen de nueve apartados, lo que permite a un agente mantener memoria de trabajo entre turnos sin agotar la ventana de contexto del modelo principal.
- Reduccion de costes de inferencia en pipelines de agentes: al comprimir el historial de sesion en un resumen acotado (maximo 3.072 tokens), se reduce el numero de tokens enviados al modelo de razonamiento en cada turno posterior.
- Integracion en el entorno Microtensor: el modelo esta disenado especificamente para la arena `ctx_compress-3b-120k`, por lo que su uso natural es como participante o componente dentro de esa plataforma.
- Registro y auditoria de sesiones: la salida estructurada en nueve apartados facilita generar actas legibles de sesiones de agentes para revision humana o trazabilidad.
- Prototipado en una unica GPU: con ~2B parametros en bf16 (unos 4 GB de pesos), se puede desplegar en una RTX 4090 para experimentar con estrategias de compresion de contexto sin infraestructura dedicada.
- Investigacion en compresion de contexto: sirve como referencia para estudiar tecnicas de summarization de sesiones largas y evaluar la fidelidad de la compactacion (recall limpio) frente a checkpoints intermedios.

## Benchmarks y rendimiento

Evaluacion local del autor en RTX 4090, con la configuracion del motor de la arena y el grader oficial:

| Test | Modelo de partida | Este modelo |
|---|---|---|
| 299 originales de dev que cumplen la regla de items ocultos (>= 40K tokens): recall limpio | 0.965 | 0.972 |
| Mismos 299: bucles / encabezados omitidos | 2 / 1 | 2 / 1 |
| Conjunto H (100 originales + gemelos): recall limpio | 0.959 | 0.969 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB para los pesos en bf16, mas memoria para el contexto. Dado que el modelo procesa entradas de hasta 120.000 tokens, la cache KV puede dominar el consumo; se requiere planificacion cuidadosa de memoria o tecnicas de atencion eficiente.
- GPU recomendadas: RTX 4090 (validada por el autor), A100 o H100 para sesiones de 120K tokens con mayor comodidad de memoria.
- Cabe en GPU de consumo: si, en tarjetas con al menos 16-24 GB de VRAM para manejar contextos largos (RTX 4090, RTX 3090); contextos de 120K pueden requerir offloading o cuantizacion adicional.
- Opciones de despliegue: no especificadas por el autor; al ser safetensors bf16, es compatible con frameworks estandar (transformers, vLLM, TGI). No se menciona soporte GGUF ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k (este) | ~2B | 120K tokens de sesion | Compactacion de sesiones de agentes | other (microtensor-submission) | Hugging Face, 18 descargas |
| 0pentensor/sn129-ctx-compress-granite-2b-s5-final (modelo de partida) | ~2B | 120K tokens (segun linaje) | Compactacion de sesiones | no disponible | Hugging Face |
| ibm-granite/granite-4.0-h-micro (modelo base) | no disponible en esta ficha | no disponible | Proposito general | no disponible | Hugging Face (IBM) |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, salvo los del modelo de partida recogidos en la tabla de benchmarks.

## Limitaciones y advertencias

- Licencia restrictiva: la licencia `microtensor-submission` remite a los terminos de Microtensor (`https://www.microtensor.cloud/terms`); el uso comercial fuera de ese marco no esta garantizado y debe revisarse antes de cualquier despliegue en produccion.
- Especializacion estrecha: el modelo esta entrenado para una unica tarea (compactacion de sesiones en el formato de la arena); su rendimiento en tareas generales de generacion o razonamiento no esta documentado.
- Riesgo de alucinacion: como modelo de resumen, puede omitir o distorsionar informacion de la sesion; el autor reporta casos de bucles y encabezados omitidos (2 y 1 respectivamente en el conjunto de 299), lo que indica fallos residuales de fidelidad.
- Dependencia de formato: requiere la plantilla de prompt de la arena y el formato canonico con etiquetas `session`; fuera de ese formato el comportamiento no esta validado.
- Idiomas soportados no documentados: no se especifica cobertura multilingue, por lo que el uso en castellano no esta verificado.
- Contexto de 120K tokens: aunque soporta entradas largas, la memoria necesaria para la cache KV puede limitar el despliegue en GPU de consumo.
- Modelo poco adoptado: 18 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.
- Fecha de creacion futura en los metadatos (2026-12-01): conviene tratar los datos de la ficha con cautela y verificar el repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TopMiner1001/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Modelo de partida: https://huggingface.co/0pentensor/sn129-ctx-compress-granite-2b-s5-final
- Terminos de licencia Microtensor: https://www.microtensor.cloud/terms
