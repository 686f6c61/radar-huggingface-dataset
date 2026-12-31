# triagetrail/qwen3.5-9b-cloudtrail-triage-lora

## Resumen

El modelo `triagetrail/qwen3.5-9b-cloudtrail-triage-lora` es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario triagetrail y publicado bajo licencia Apache-2.0. Su funcion es especializar un modelo de lenguaje general de 9.000 millones de parametros en el triaje automatico de eventos de AWS CloudTrail: recibe un unico evento en formato JSON y devuelve tres lineas con un veredicto (benign, suspicious o malicious), la senal que lo determina y el siguiente paso recomendado.

El adaptador resuelve un problema muy concreto de los equipos de seguridad en la nube: la clasificacion rapida de llamadas de gestion relacionadas con IAM, politicas de S3, STS y cambios en trails, apoyandose en las 136 reglas de deteccion de Panther Labs como fuente de datos. Es relevante porque demuestra como un adaptador de solo 3,93 millones de parametros entrenables puede convertir a un LLM generalista (que acierta apenas un 6,8% de los veredictos) en un tri­a­dor especializado con un 93,7% de acierto en eventos reales de validacion.

No es un asistente de seguridad general: el propio autor documenta que, en preguntas abiertas, el adaptador rinde por debajo del modelo base. Su valor esta en la tarea acotada y repetitiva del triaje de logs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer de atencion completa; r=16, alpha=32, targets `q_proj`, `k_proj`, `v_proj`, `o_proj` en las 8 capas de atencion completa |
| Parametros totales | 9B en el modelo base + 3,93M entrenables en el adaptador (no se indica el total exacto de parametros base en la informacion disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (secuencia maxima de entrenamiento: 768 tokens) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 para el entrenamiento; el adaptador se carga sobre el base en bfloat16 o 4-bit |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) de las 8 capas de atencion completa del modelo base Qwen/Qwen3.5-9B (revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a`, Apache-2.0). Entrenado con QLoRA: base congelado en 4-bit NF4, LoRA r=16 y alpha=32, dropout 0, `gradient checkpointing`, optimizador AdamW con learning rate 1e-4, batch 8 con acumulacion de 2 pasos, 3 epocas y secuencia maxima de 768 tokens, lo que supone 2.157 pasos sobre una unica H100 en 1.495 segundos. El adaptador suma 3,93 millones de parametros entrenables.

El conjunto de entrenamiento tiene 5.819 filas de instrucciones (5.759 de entrenamiento y 60 reservadas para comprobaciones). Los datos provienen de cuatro fuentes principales: 136 reglas CloudTrail y 462 eventos de prueba (positivos y negativos) de panther-labs/panther-analysis (Apache-2.0); 36 archivos de logs de ataque real de DataDog/stratus-red-team (Apache-2.0); 67 capturas de AWS CloudTrail de splunk/attack_data (Apache-2.0), donde la llamada firma de la tecnica se etiqueta como maliciosa y las llamadas de contexto como sospechosas; y 55 archivos de invictus-ir/aws_dataset (MIT) etiquetados por ejecucion de ataque. El propio autor anade pequenas porciones de prompts de saludo y negativos, respuestas de codigo y respuestas de informe. De las 5.759 filas de entrenamiento, 292 tuvieron el JSON del evento acortado para caber en la ventana, nunca la linea de respuesta.

Una peculiaridad importante del uso es el renderizado del prompt: la plantilla de Qwen3.5 con `add_generation_prompt=True` anade una cabecera de razonamiento cuya tokenizacion difiere del texto de entrenamiento; el autor recomienda cortar en el ultimo `<|im_end|>` para que el adaptador responda en lugar de callar y dejar contestar al modelo base.

## Capacidades

- Triaje de eventos AWS CloudTrail en un formato fijo de tres lineas: veredicto (`benign`, `suspicious`, `malicious`), senal determinante y siguiente paso.
- Especializacion en llamadas de gestion alrededor de IAM, politicas de S3, STS y cambios en CloudTrail trails.
- Clasificacion contra las firmas de las 136 reglas de deteccion de Panther Labs, con referencia textual a la regla en la respuesta.
- Generacion determinista con decodificacion greedy (`do_sample=False`) y limite recomendado de 260 tokens nuevos.
- Vinculacion del evento con la regla que lo dispara y enumeracion de acciones de seguimiento investigatorio.
- Capacidades multilingues limitadas: el modelo esta entrenado y etiquetado solo para ingles.
- Compatibilidad con el formato de chat de Qwen3.5 (system, user, assistant), con requisito de recortar la cabecera de razonamiento.
- No soporta de forma fiable preguntas abiertas de seguridad general (ver la seccion de limitaciones).

## Casos de uso

- Triaje automatico de guardrail en un pipeline de seguridad: cada evento CloudTrail nuevo se pasa por el adaptador para obtener un veredicto inicial y una senal explicable, que se usa para enrutar alertas a nivel 1 o a investigacion humana en lugar de abrir un ticket para todo.
- Enriquecimiento de alertas SIEM: dado un evento que ya ha disparado una regla de deteccion, el adaptador anade una referencia a la regla concreta (por ejemplo, `AWS.CloudTrail.StopLogging`) y un siguiente paso operativo en el ticket o en el canal de incidentes.
- Deteccion de manipulacion de la propia auditoria: los eventos como `StopLogging`, cambios en trails o alteraciones de configuracion de logging se clasifican con veredicto y senal, porque el adaptador es mas fuerte justo en esa familia de llamadas.
- Analisis forense asistido: sobre capturas de ataque real (alineado con los datos de stratus-red-team y attack_data), el modelo resume en tres lineas la naturaleza del evento de la tecnica y sugiere investigacion sobre el ARN de usuario y la IP de origen.
- Filtrado de ruido para equipos pequenos: al ser benign/suspicious/malicious una clasificacion de bajo coste, un equipo sin SOC 24x7 puede ejecutar el adaptador en local sobre un pequeno lote de eventos para priorizar revision manual.
- Generacion de borradores de informe de incidente: la linea de "next step" sirve como texto base revisable en un postmortem o en una nota de queja de un cambio de configuracion sospechoso.
- Pruebas de reglas de deteccion: al generar respuestas desde las reglas de Panther, el adaptador se puede usar en practicas de detection engineering para contrastar un evento de prueba con la regla que deberia activarse.

## Benchmarks y rendimiento

Precision de veredicto sobre 190 prompts derivados de 150 eventos reales reservados (evento nunca visto, decodificacion greedy):

| Modelo | Veredictos correctos |
|---|---:|
| Qwen3.5-9B sin modificar | 13 / 190 (6,8%) |
| Este adaptador | 178 / 190 (93,7%) |

Desglose del adaptador por etiqueta: malicious 124/124, benign 50/50 y suspicious 4/16. Por fuente de datos: Invictus 95/95, Stratus 8/8, attack_data 24/28 y Panther 51/59.

En un cuestionario general de seguridad de 30 preguntas (escritura de detecciones y mala configuracion en AWS, evaluado con un juez LLM frente a una rubrica de puntos clave), el modelo base sin adaptar obtiene 12 puntos y el adaptador 5 puntos. Esto confirma que el adaptador pierde rendimiento fuera de su tarea.

No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada en inferencia: no se indica cifra concreta en la informacion disponible. Por el tamano del base (9B) y la carga indicada (bfloat16 o 4-bit), se necesita VRAM proporcional al modelo base, no al adaptador de 3,93M de parametros.
- GPU recomendadas: el entrenamiento se realizo en una unica H100; no se detallan recomendaciones de inferencia en la model card.
- No se confirma si cabe en GPU de consumo; no hay datos publicados de latencia ni throughput.
- La carga confirmada es con `transformers` + `peft` (`AutoModelForImageTextToText`, bfloat16 o 4-bit). No se documentan otros despliegues (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- El ejemplo de uso recomienda `max_new_tokens=260`, `do_sample=False` y `pad_token_id` definido, que son los parametros tecnicos documentados; no hay cifras de latencia publicadas.

## Comparativa con modelos similares

No se han documentado comparativas con otros adaptadores o modelos equivalentes en la informacion proporcionada. La unica comparacion cuantitativa disponible es con el propio modelo base Qwen3.5-9B sin modificar, recogida en la seccion de benchmarks.

| Modelo | Parametros | Contexto | Veredictos en eventos reales | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador sobre Qwen3.5-9B | 3,93M entrenables sobre 9B base | no disponible | 178/190 (93,7%) | Apache-2.0 | Hugging Face |
| Qwen3.5-9B sin modificar | 9B | no disponible | 13/190 (6,8%) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Las etiquetas benign provienen solo de los tests no-match de Panther; no existe una fuente publica con etiquetas benignas verificadas sobre logs reales en crudo, asi que las respuestas benign son conservadoras y esa clase es el lado debil.
- Las filas de ataque y las benign usan cuentas de AWS distintas: el modelo puede estar aprendiendo la cuenta en lugar del comportamiento. No se ha construido un conjunto de prueba que controle ese confundidor.
- Las filas de Invictus estan etiquetadas como maliciosas por ejecucion de ataque, no por evento; la separacion firma/contexto de attack_data es una heuristica basada en el nombre del directorio.
- En preguntas abiertas el adaptador rinde peor que el modelo base (5 frente a 12 en el cuestionario general) y a veces responde con la plantilla de triaje o inventa un evento. Es un modelo de triaje para un evento dado, no un asistente de seguridad general.
- Las etiquetas `suspicious` son las mas debiles: 4 de 16 aciertos, debido a que su etiquetado es el mas grueso.
- Ventana de contexto limitada: el entrenamiento usa 768 tokens y 292 de las 5.759 filas tuvieron el JSON acortado, por lo que eventos muy extensos pierden detalle (nunca la linea de respuesta).
- Solo ingles; el modelo no esta entrenado para castellano ni otros idiomas.
- Riesgo de alucinacion en la propuesta de pasos siguientes: el propio autor advierte de que los veredictos son un punto de partida y deben verificarse antes de actuar.
- Licencia Apache-2.0 heredada del modelo base: no impone restricciones de uso comercial conocidas, pero exige atribucion y conservar los avisos de copyright.
- Requisito de integracion: si se usa `add_generation_prompt=True` sin recortar la cabecera de razonamiento, el adaptador queda callado y responde el modelo base; hay que seguir el helper de dos lineas documentado.

## Enlaces

- Hugging Face: https://huggingface.co/triagetrail/qwen3.5-9b-cloudtrail-triage-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Revision del base: `c202236235762e1c871ad0ccb60c8ee5ba337b9a`
- panther-labs/panther-analysis: https://github.com/panther-labs/panther-analysis
- DataDog/stratus-red-team: https://github.com/DataDog/stratus-red-team
- splunk/attack_data: https://github.com/splunk/attack_data
- invictus-ir/aws_dataset: https://github.com/invictus-ir/aws_dataset
