# samjam03/payable-or-hold-qwen2b-v6

## Resumen

Payable or hold V6 es un adaptador LoRA (PEFT) desarrollado por samjam03 sobre el modelo base Qwen/Qwen3.5-2B, orientado a una tarea muy concreta: extraer de texto de facturas en ingles el vendedor, la fecha de emision y el importe actual pagadero, o devolver "sin importe" cuando la evidencia es insuficiente. No realiza OCR, no aprueba pagos ni mueve fondos; el autor indica explicitamente que requiere revision humana.

El adaptador se entreno sobre 1.808 ejemplos sinteticos auditados con un metodo denominado AutoScientist LoRA. En 240 facturas sinteticas retenidas, el modelo base obtuvo 49/240 (20,4 %) de coincidencia exacta, la version V5 99/240 (41,3 %) y esta V6 112/240 (46,7 %). Es relevante como ejemplo de adaptacion de bajo coste de un modelo de 2.000 millones de parametros para una tarea de extraccion estructurada en un dominio acotado, aunque su rendimiento absoluto sigue siendo modesto y el autor reconoce fallos en facturas con totales contradictorios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-2B; arquitectura del base no disponible en la informacion |
| Parametros totales | No disponible (adaptador LoRA; base de ~2B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (tarea de extraccion de facturas en ingles); idiomas del base no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT adapter); no es un modelo fusionado |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA cargado mediante PEFT sobre el modelo base Qwen/Qwen3.5-2B en la revision 15852e8c16360a2fea060d615a32b45270f8a8fc. La arquitectura subyacente es la del modelo Qwen3.5-2B, cuyos detalles tecnicos (tipo de transformer, atencion, etc.) no se especifican en la informacion proporcionada. El repositorio pesa 0,0 GB, coherente con pesos de adaptador de bajo rango y no con un modelo completo.

El entrenamiento se realizo con un metodo llamado AutoScientist LoRA sobre 1.808 ejemplos sinteticos auditados. El autor reporta una tasa de victoria de preferencia del 66,29 %, aclarando que no es una precision exacta. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineamiento. La tarea objetivo es la extraccion de campos de facturas (vendedor, fecha de emision, importe pagadero) y la abstenccion cuando la evidencia no basta.

## Capacidades

- Extraccion de texto estructurado de facturas en ingles: vendedor, fecha de emision e importe pagadero actual.
- Abstenccion: devuelve "sin importe" cuando la evidencia es insuficiente.
- Procesamiento de texto de facturas (no OCR: el texto debe proporcionarse ya extraido).
- No realiza aprobacion de pagos ni movimiento de fondos.
- Soporte de tool calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: solo ingles documentado para la tarea.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion.

## Casos de uso

- Automatizacion de cuentas por pagar: el adaptador recibe el texto de una factura en ingles y devuelve el vendedor, la fecha y el importe pagadero, reduciendo la introduccion manual en sistemas ERP. Es adecuado por su especializacion en esta tarea concreta, pero requiere revision humana dado su ~46,7 % de coincidencia exacta en el conjunto retenido.
- Preliminar de revision documental: usar el modelo para proponer campos extraidos y que un operador los valide, aprovechando la capacidad de abstenerse cuando la evidencia es insuficiente.
- Deteccion de facturas con totales contradictorios: aunque el autor advierte que V6 aun acerto a adivinar en 9 de 20 facturas con totales en conflicto, puede emplearse como filtro inicial para marcar casos que requieran atencion manual.
- Clasificacion pagar/no pagar en triage: el modelo puede separar facturas con importe claro de aquellas sin evidencia suficiente, canalizando solo las primeras a procesos automatizados y las segundas a revision.
- Integracion en pipelines de extraccion de documentos: como etapa de post-procesado sobre texto ya extraido por OCR de terceros, ya que el adaptador no hace OCR.
- Prototipado y evaluacion de adaptadores LoRA: por su tamano reducido y licencia Apache 2.0, sirve como referencia para experimentos de ajuste fino de bajo coste sobre modelos de 2B en tareas de extraccion estructurada.
- Generacion de datos etiquetados de facturas sinteticas: el enfoque de entrenamiento con ejemplos sinteticos auditados puede replicarse para construir conjuntos de validacion en dominios financieros.

## Benchmarks y rendimiento

| Modelo | Coincidencia exacta en 240 facturas sinteticas retenidas |
|---|---|
| Qwen/Qwen3.5-2B (base) | 49/240 (20,4 %) |
| Payable or hold V5 | 99/240 (41,3 %) |
| Payable or hold V6 (este) | 112/240 (46,7 %) |

El autor reporta ademas una tasa de victoria de preferencia del 66,29 % con el metodo Adaption, aclarando que no equivale a precision exacta. En 20 facturas con totales contradictorios, V6 adivino en 9 de 20 casos. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion. Al ser un adaptador LoRA sobre un modelo base de ~2B, el requisito vendra determinado por el modelo base y la cuantizacion elegida, no por el adaptador.
- GPU recomendadas: no disponibles en la informacion.
- Cabe en GPU consumer: no disponible en la informacion; un modelo base de ~2B suele ser viable en GPU consumer, pero no se confirma en la documentacion proporcionada.
- Opciones de despliegue: carga mediante PEFT con el modelo base Qwen/Qwen3.5-2B en la revision indicada. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Payable or hold V6 (este) | Adaptador LoRA sobre base ~2B | No disponible | 112/240 (46,7 %) exact match | apache-2.0 | Hugging Face (samjam03) |
| Payable or hold V5 | Adaptador LoRA sobre base ~2B | No disponible | 99/240 (41,3 %) exact match | No disponible | Hugging Face (mismo autor) |
| Qwen/Qwen3.5-2B (base) | ~2B | No disponible | 49/240 (20,4 %) exact match | No disponible en la informacion | Hugging Face (Qwen) |

No se dispone de datos de otros modelos comparables de extraccion de facturas en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento modesto: 46,7 % de coincidencia exacta en el conjunto retenido; no es apto para automatizacion sin revision humana.
- El autor advierte explicitamente que el modelo requiere revision humana y que no realiza OCR, aprobacion de pagos ni movimiento de fondos.
- Fallos en facturas con totales contradictorios: adivino en 9 de 20 casos de este tipo.
- Sesgos conocidos: no disponibles en la informacion.
- Riesgo de alucinacion: el autor indica que el modelo "adivino" en algunos casos, lo que sugiere riesgo de inventar importes cuando la evidencia es ambigua.
- Limitaciones de contexto o idioma: solo se documenta ingles para la tarea; longitud de contexto no disponible.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse.
- Es un adaptador, no un modelo fusionado: requiere cargar el base en la revision exacta 15852e8c16360a2fea060d615a32b45270f8a8fc; la revision del espejo del proveedor de entrenamiento no se divulga.
- Datos de entrenamiento sinteticos: el rendimiento en facturas reales puede diferir del reportado en facturas sinteticas.

## Enlaces

- Hugging Face: https://huggingface.co/samjam03/payable-or-hold-qwen2b-v6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
