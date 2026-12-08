# tfwe/soc-triage-lora-r16

## Resumen

soc-triage-lora-r16 es un adaptador LoRA de precisión bf16 entrenado sobre el modelo base Qwen3.5-4B, desarrollado por el usuario tfwe. Resuelve una tarea muy concreta dentro del ámbito de la seguridad: dado un resumen normalizado de una alerta de seguridad procedente de múltiples fabricantes, el modelo debe emitir exactamente una acción de respuesta (BLOCK_IP, ISOLATE_HOST o IGNORE) junto con citas de evidencia textuales extraídas del propio resumen. No es un modelo generalista, sino un clasificador de un solo turno sin uso de herramientas ni bucles de agente.

La relevancia del modelo radica en su enfoque de "citación de evidencia": cada decisión debe ir acompañada de referencias a filas concretas del resumen con una cita literal, lo que facilita la auditabilidad en entornos SOC. El adaptador se publica bajo licencia MIT y ocupa apenas 0,2 GB, lo que lo hace muy ligero para despliegue.

Los datos de evaluación del propio autor muestran que el adaptador mejora al modelo base en accuracy (64,4% frente a 57,8%) y en validez de JSON (97,8% frente a 73,3%), aunque queda por debajo de un sistema de reglas deterministas en accuracy (88,9%) y de un baseline agéntico de 35B en el conjunto golden (90,3%). Es, por tanto, un experimento de investigación más que una solución lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=16, alpha=32) sobre transformer Qwen3.5-4B, proyecciones de atención y MLP |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3.5-4B tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | No disponible (entrenado en bf16; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre las proyecciones de atención y MLP del modelo base Qwen3.5-4B. Se entrenó en bf16 durante 3 épocas con una longitud máxima de secuencia de 4096 tokens, usando pérdida solo sobre la respuesta (completion-only loss) mediante la utilidad `train_on_responses_only` de Unsloth, donde la respuesta es el JSON del asistente. La semilla fue 20261125 y el entrenamiento se realizó en una única GPU RTX 5070 Ti de 16 GB. La pérdida final de entrenamiento fue 0,1207.

El conjunto de entrenamiento contiene 194 registros: 14 casos reales de triaje de desarrollo y 180 escenarios sintéticos (60 por clase). Por etiqueta: BLOCK_IP 61, ISOLATE_HOST 66 e IGNORE 67. El generador de escenarios sintéticos aplica salvaguardas explícitas: cada cita de evidencia debe ser una subcadena literal del resumen renderizado (verificado por tests), las citas no contienen comillas dobles, barras invertidas ni caracteres de control, y se diseñaron los escenarios para que ninguna característica individual o par de características prediga la etiqueta BLOCK_IP con precisión y recall de 0,90. Además, los 180 casos sintéticos se contrastaron contra las reglas deterministas del harness con acuerdo 180/180.

## Capacidades

- Clasificación de alertas de seguridad en una de tres acciones: BLOCK_IP, ISOLATE_HOST o IGNORE.
- Generación de un único objeto JSON con la decisión y las citas de evidencia.
- Citación de evidencia: cada cita es una referencia a fila cualificada por tabla con una cita literal del resumen de entrada.
- Procesamiento de resúmenes multi-fabricante: IDS Snort/ET, firewall ASA, syslog de Linux, XML de eventos de Windows, ecar de Zeek, historial de bash y NetFlow.
- Clasificación de un solo turno, sin uso de herramientas ni bucles de agente.
- No dispone de capacidades de generación general, razonamiento abierto, código, matemáticas, visión ni audio.
- No se documentan capacidades multilingües.

## Casos de uso

- Triaje automatizado de alertas IDS: el modelo recibe un resumen de alerta Snort/ET y devuelve una acción propuesta con la cita de la fila que la justifica, lo que permite a un analista revisar la decisión con trazabilidad.
- Priorización de alertas de firewall ASA: ante filas de conexión Built/Teardown rutinarias, el modelo puede clasificarlas como IGNORE citando la evidencia de flujo, reduciendo el ruido en la cola de triaje.
- Detección de fuerza bruta en syslog: con evidencia de syslog y bash history, el modelo puede proponer ISOLATE_HOST citando las filas relevantes de intentos fallidos.
- Correlación de eventos de endpoint Windows: el modelo aprende a citar filas de eventos Windows con comillas simples, útil para alertas que solo contienen evidencia de endpoint.
- Análisis de flujos de red con Zeek: para casos externos sin eventos de endpoint, el modelo puede citar evidencia de flujo (NetFlow/Zeek) para sustentar una decisión de IGNORE o BLOCK_IP.
- Generación de informes auditables de triaje: al producir JSON estricto con citas literales, la salida puede integrarse en pipelines que requieran validación automática de la evidencia citada.
- Evaluación comparativa de sistemas de triaje: sirve como referencia ligera (0,2 GB) frente a reglas deterministas o modelos agénticos de mayor tamaño en experimentos de investigación.

## Benchmarks y rendimiento

Resultados del autor sobre 45 casos de evaluación reservados (9 BLOCK_IP, 17 IGNORE, 19 ISOLATE_HOST):

| Sistema | N | Accuracy | Validez JSON | Recall de evidencia | Tasa de falsos positivos | Detecciones perdidas | Latencia p50 |
|---|---|---|---|---|---|---|---|
| LoRA (Qwen3.5-4B + adaptador) | 45 | 64,4% | 97,8% | 83,0% | 47,1% | 21,4% | 4,1 s |
| Qwen3.5-4B base | 45 | 57,8% | 73,3% | 43,7% | 17,6% | 28,6% | 7,3 s |
| Reglas deterministas | 45 | 88,9% | n/a | n/a | 29,4% | 0,0% | 3,6 ms |
| Baseline 35B (ornith-1.5-35b, agéntico, golden set) | 31 | 90,3% | n/a | 88,5% | 16,7% | 0,0% | 28,7 s |
| Baseline 35B (agéntico, holdout) | 14 | 78,6% | n/a | 100,0% | 60,0% | 0,0% | 47,3 s |

Nota del autor: las filas de 35B no son una comparación equivalente con los sistemas de un solo turno.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB; el modelo base Qwen3.5-4B requiere memoria adicional según cuantización (no se documentan cifras concretas en la información disponible).
- Entrenamiento realizado en una única RTX 5070 Ti de 16 GB con bf16 y longitud de secuencia 4096.
- Al ser un modelo de 4B, cabe previsiblemente en GPUs de consumo con cuantización adecuada, aunque no se proporcionan estimaciones de VRAM específicas.
- Opciones de despliegue: al ser un adaptador PEFT, se carga junto al modelo base mediante la librería PEFT; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia p50 medida de 4,1 s para el sistema LoRA en la evaluación del autor (sin especificar hardware de inferencia).
- No se documentan throughput ni latencia en otros entornos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy (eval del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| soc-triage-lora-r16 | Adaptador sobre 4B | 4096 | 64,4% | MIT | Hugging Face |
| Qwen3.5-4B base | 4B | No disponible | 57,8% | No disponible | Hugging Face (unsloth) |
| Reglas deterministas (harness) | No aplica | No aplica | 88,9% | No disponible | Incluido en el repo del harness |
| ornith-1.5-35b (agéntico) | 35B | No disponible | 90,3% (golden) / 78,6% (holdout) | No disponible | No disponible |

La comparación no es homogénea: las reglas deterministas y el baseline de 35B no son modelos de un solo turno y sus métricas se calculan sobre conjuntos parcialmente distintos.

## Limitaciones y advertencias

- Accuracy del 64,4% en el conjunto de evaluación, por debajo de las reglas deterministas (88,9%) y del baseline de 35B (90,3% en golden).
- Tasa de falsos positivos elevada: 47,1% de los casos benignos fueron tratados con alguna acción.
- Detecciones perdidas del 21,4% de los casos de ataque.
- Modo de fallo documentado: IGNORE → ISOLATE_HOST en 7 casos (escáner interno benigno, actividad RDP-admin y errores de contraseña que disparan firmas IDS).
- Modo de fallo documentado: ISOLATE_HOST → IGNORE en 3 casos con binarios Windows de aspecto benigno.
- El recall de evidencia (83,0%) mide disciplina de citación, no calidad del grounding.
- Entrenado con solo 194 registros, de los cuales 180 son sintéticos; riesgo de sobreajuste a los patrones del generador.
- Clasificador de un solo turno sin herramientas ni bucle de agente; no apto para tareas conversacionales o de razonamiento abierto.
- No se documentan sesgos, idiomas soportados ni comportamiento fuera del dominio de alertas de seguridad.
- Licencia MIT permite uso comercial, pero el rendimiento medido no respalda su uso en producción sin supervisión humana.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/tfwe/soc-triage-lora-r16
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
