# triagetrail/qwen3.5-4b-cloudtrail-triage-lora

## Resumen

`triagetrail/qwen3.5-4b-cloudtrail-triage-lora` es un adaptador LoRA (formato PEFT) para el modelo base Qwen/Qwen3.5-4B, especializado en el triaje de eventos de AWS CloudTrail dentro de flujos de seguridad. Ha sido desarrollado por el usuario triagetrail y responde a un problema muy concreto: dado un evento JSON de CloudTrail, devuelve en tres lineas un veredicto (benign, suspicious o malicious), la senal que lo justifica y el siguiente paso operativo recomendado.

El adaptador se apoya en el modelo base de 4.000 millones de parametros de Qwen y anade 3,0 millones de parametros entrenables mediante LoRA con rango 16 y alpha 32 sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` de las capas de atencion. Es la version reducida del adaptador hermano de 9B, pensada para portatiles y GPUs pequenas.

Es relevante porque demuestra que un ajuste fino con LoRA sobre un modelo abierto y pequeno puede llevar la precision de triaje de un 3,2% (modelo base sin ajustar) al 94,2% en un conjunto de 190 prompts nunca vistos, todo con un entrenamiento de 1.374 segundos en una H100 y bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-4B, transformers |
| Parametros totales | No disponible (adaptador: 3,0M parametros entrenables) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (entrenamiento con `max_sequence` 768) |
| Tipos de cuantizacion | Base en bfloat16 o 4-bit NF4 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT, libreria peft) |

Detalles adicionales del adaptador: r=16, alpha=32, dropout 0, targets `q_proj`, `k_proj`, `v_proj`, `o_proj` de las capas de atencion. El modelo base referenciado es la revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`.

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA: el modelo base Qwen3.5-4B se congela en cuantizacion 4-bit NF4 y se insertan matrices LoRA de rango 16 y alpha 32 exclusivamente en las cuatro proyecciones de la atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`), con dropout 0 y gradient checkpointing. La optimizacion usa AdamW con learning rate 1e-4, batch effectivo 8 (con acumulacion de 2 pasos), 3 epocas, longitud de secuencia maxima 768 y 2.118 pasos totales, entrenados en una H100 en 1,374 segundos.

Los datos de entrenamiento suman 5.819 filas de instrucciones (5.759 de entrenamiento y 60 reservadas para comprobaciones) y provienen de fuentes publicas de deteccion y simulacion de ataques en AWS: 136 reglas de CloudTrail de panther-labs/panther-analysis (462 eventos de match y no-match con el texto de la regla), 36 ficheros de detonacion reales de DataDog/stratus-red-team, 67 capturas de AWS CloudTrail de splunk/attack_data y 55 ficheros del conjunto invictus-ir/aws_dataset (ataque del 2023-07-10). Ademas se incluyen pequenas partes escritas por el autor con saludos, prompts negativos, respuestas de codigo y respuestas de informe. Se acortaron 281 de las 5.653 filas para que el JSON del evento cupiera en la ventana, pero sin cortar nunca la linea de respuesta. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Triaje de eventos CloudTrail: clasificar un evento JSON en `benign`, `suspicious` o `malicious`.
- Explicacion de la senal que decide el veredicto, citando reglas concretas de deteccion (por ejemplo, reglas de Panther tipo `AWS.CloudTrail.StopLogging`).
- Propuesta de siguiente paso operativo con referencias a tecnicas de investigacion.
- Especializacion en llamadas de gestion relacionadas con IAM, politicas de S3, STS y cambios de configuración de trails de CloudTrail.
- Buen rendimiento sobre el conjunto de 136 reglas de deteccion con el que se entreno.
- Responde a peticiones generales basicas: saludos, resumenes, respuestas a peticiones de log, severidad y preguntas sin disparador (comprobado en 19 prompts nuevos: saludo 3/3, resumen 3/3, log 3/3, comando 1/3, severidad 3/3, sin disparador 3/3 y prompt mixto log+severidad correcto).
- Soporte de tool calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado; no disponible informacion sobre otros idiomas.
- Modo de pensamiento (etiquetas think): el autor advierte que la plantilla de Qwen3.5 con `add_generation_prompt=True` anade una cabecera de razonamiento cuya tokenizacion difiere del texto de entrenamiento; con el prompt de generacion plano el adaptador se queda callado y responde el modelo base.

## Casos de uso

- Triaje automatizado de eventos CloudTrail en pipelines de SIEM: el adaptador toma un evento JSON y devuelve un veredicto y una siguiente accion, de modo que el sistema puede priorizar alertas antes de que las vea un analista. Es adecuado porque el modelo se entreno especificamente sobre eventos de CloudTrail reales y sinteticos de ataques conocidos.
- Enriquecimiento de alertas con explicacion de la regla: al devolver la senal que decide el veredicto y citar reglas de Panther concretas, permite al analista entender por que una llamada de gestion (por ejemplo, `StopLogging`) es sospechosa sin consultar manualmente la regla.
- Generacion de siguiente paso en playbooks de respuesta: el modelo sugiere acciones como localizar todos los cambios de configuracion de logging en una ventana de 48 horas alrededor del evento, lo que sirve como borrador para el analista humano.
- Clasificacion de eventos de detonacion simulada (stratus-red-team): durante ejercicios controlados de red team, el adaptador ayuda a verificar que las tecnicas simuladas se detectan como maliciosas o sospechosas.
- Triage en portatil o GPU pequena para equipos de seguridad: al ser un adaptador de 3,0M parametros sobre un base de 4B que carga en bfloat16 o 4-bit, puede desplegarse en equipos con recursos limitados.
- Filtrado previo de volumen alto de logs: el modelo clasifica rapidamente eventos de CloudTrail y descarta los benignos (48/50 correctos en el conjunto de evaluacion) antes de escalarlos a revision humana.
- Evaluacion comparativa de modelos de seguridad: como banco de pruebas para comprobar como un LoRA r=16 sobre un 4B vs 9B se comporta en triaje bajo las mismas condiciones.

## Benchmarks y rendimiento

Precision de veredicto sobre 150 eventos reales retenidos (190 prompts, nunca vistos; prompt `Triage this log event: <event>`, decodificacion greedy):

| Modelo | Veredicto correcto |
|---|---:|
| Qwen3.5-4B sin ajustar | 6 / 190 (3,2%) |
| Este adaptador | 179 / 190 (94,2%) |
| Adaptador hermano 9B | 178 / 190 (94,2% aprox.) |

Desglose por etiqueta del adaptador 4B: malicious 123/124, suspicious 8/16, benign 48/50. Desglose por fuente: Invictus 95/95, Stratus 8/8, attack_data 27/28, Panther 49/59.

En un cuestionario general de seguridad de 30 preguntas (redaccion de detecciones, mala configuracion de AWS, evaluado por un juez LLM contra una rubrica de puntos clave), el base sin ajustar obtiene 12, este adaptador 10 y el hermano 9B 5. El autor senala que es un modelo de triaje, no un asistente general de seguridad, y que el 4B conserva mas conocimiento general que el 9B.

Comprobacion de usos en 19 prompts nuevos: saludo 3/3, resumen 3/3, log 3/3, comando 1/3, severidad 3/3, sin disparador 3/3 y prompt mixto log-severidad correcto.

No se ofrecen resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor indica que el adaptador carga sobre el base en bfloat16 o 4-bit y que esta pensado para portatiles y GPUs pequenas. Un base de 4B en 4-bit NF4 cabe aproximadamente en el rango de 8-10 GB de VRAM, pero no es un dato publicado en la ficha.
- GPU recomendadas: el adaptador se entreno en una H100; para inferencia no se detalla una recomendacion especifica. El modelo hermano 9B y este 4B se presentan como opciones para "laptops and small GPUs".
- Cabe en GPU de consumo: si, segun el autor, por el tamano del base (4B) y la cuantizacion 4-bit; no se enumeran modelos concretos de GPU de consumo.
- Opciones de despliegue: PEFT + transformers (ejemplo oficial con `peft.PeftModel.from_pretrained` y `AutoModelForImageTextToText.from_pretrained`), con carga en bfloat16 o en 4-bit. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible; solo se informa del tiempo de entrenamiento (1.374 segundos en una H100).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| triagetrail/qwen3.5-4b-cloudtrail-triage-lora | Adaptador de 3,0M sobre base 4B | no disponible | 179/190 (94,2%) | Apache-2.0 | Hugging Face |
| triagetrail/qwen3.5-9b-cloudtrail-triage-lora | Adaptador sobre base 9B (tamano de adaptador no disponible) | no disponible | 178/190 (~93,7%) | no disponible | Hugging Face |
| Qwen/Qwen3.5-4B (sin ajustar) | 4B | no disponible | 6/190 (3,2%) | Apache-2.0 | Hugging Face |

No se han identificado en la informacion proporcionada otros adaptadores especializados en triaje de CloudTrail con los que comparar.

## Limitaciones y advertencias

- Etiquetas benignas sesgadas: los ejemplos benignos provienen solo de los tests de no-match de Panther. No hay una fuente publica con etiquetas benignas verificadas sobre logs reales sin procesar, por lo que el lado benigno es mas debil y los veredictos benignos son conservadores.
- Riesgo de aprender la cuenta en lugar del comportamiento: las filas de ataque y las benignas proceden de cuentas AWS distintas, de modo que el modelo puede aprender parcialmente la cuenta (por ejemplo, el ARN o el account ID) en lugar del comportamiento. El autor no ha construido un conjunto de test que controle esta variable.
- Etiquetado a nivel de ataque, no de evento: las filas de Invictus estan etiquetadas como maliciosas por ejecucion de ataque, no por evento individual. La separacion entre llamada firma y llamada de contexto de attack_data es heuristica y se basa en el nombre del directorio.
- Curva de aprendizaje en suspicious: solo acierta 8/16 en la etiqueta suspicious en el conjunto retenido.
- Conocimiento general de seguridad reducido: en el cuestionario general de 30 preguntas el adaptador baja del base sin ajustar (10 frente a 12), por lo que no debe usarse como asistente general de seguridad.
- Tokenizacion sensible: si se usa la plantilla de Qwen3.5 con `add_generation_prompt=True`, la cabecera de razonamiento (etiquetas think) tokeniza de forma distinta al texto de entrenamiento y el adaptador deja de activarse; el autor recomienda usar el prompt de generacion plano con `prefix = text[: text.rindex("<|im_end|>")]`.
- Idioma: solo se declara ingles; no disponible informacion sobre rendimiento en castellano u otros idiomas.
- Los veredictos son un punto de partida: el propio autor recomienda revisar el evento y el siguiente paso manualmente antes de actuar.
- Licencia Apache-2.0 heredada del modelo base; no se indican restricciones adicionales para uso comercial en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/triagetrail/qwen3.5-4b-cloudtrail-triage-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de reglas CloudTrail de Panther: https://github.com/panther-labs/panther-analysis
- Logs de detonacion de Stratus Red Team: https://github.com/DataDog/stratus-red-team
- Capturas de AWS CloudTrail de Splunk attack_data: https://github.com/splunk/attack_data
- Conjunto de datos de ataques AWS de Invictus: https://github.com/invictus-ir/aws_dataset
