# samjam03/payable-or-hold-qwen2b

## Resumen

Payable or Hold es un adaptador LoRA de extracción de información sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario samjam03 para el HackCulture Adaptive Intelligence Challenge. Su tarea es concreta: a partir de texto de facturas en inglés, extraer tres campos estructurados (`seller`, `issue_date` y `final_total`), donde el último representa el saldo pendiente actual en formato de código de divisa con dos decimales, cero si la factura está liquidada, o `null` cuando la evidencia no permite determinar un importe definitivo.

El adaptador se entrenó con una única iteración supervisada de LoRA sobre 1.491 pares sintéticos de instrucción-completado auditados, de los cuales 218 son ejemplos difíciles adicionales que cubren casos abiertos, liquidados y en espera. El modelo está pensado como prototipo de investigación para facturas en formato texto, no para documentos escaneados, y el propio autor recomienda revisión humana antes de cualquier decisión de pago o retención.

Su relevancia es limitada pero clara: demuestra un flujo de adaptación ligera (PEFT/LoRA) sobre un modelo pequeño de 2B parámetros para una tarea de extracción estructurada con abstención explícita, un patrón útil para automatización de cuentas a pagar con verificación humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen/Qwen3.5-2B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (modelo base de 2B; el adaptador LoRA no especifica su número de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos del adaptador se distribuyen en safetensors; la cuantización dependería del modelo base fusionado) |
| Idiomas soportados | Inglés (según la model card: "English-text invoice extraction") |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT; requiere fusión con el base para obtener pesos completos) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre el checkpoint público Qwen/Qwen3.5-2B (revisión `15852e8c16360a2fea060d615a32b45270f8a8fc`). El repositorio contiene únicamente el adaptador, no el modelo fusionado; para reconstruir los pesos completos se debe ejecutar el script incluido `load_and_merge.py` con Transformers, PEFT y PyTorch.

El entrenamiento consistió en una única iteración supervisada de LoRA, una época, sin aumentación adicional, sobre 1.491 pares sintéticos de instrucción-completado auditados, incluyendo 218 ejemplos difíciles nuevos procedentes de casos abiertos, liquidados y en espera. El proveedor de entrenamiento (Adaption AutoScientist) exportó el adaptador para el espejo de Qwen 2B, cuya revisión exacta no fue divulgada. No se documenta uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Extracción de campos estructurados de facturas en texto en inglés: `seller`, `issue_date` y `final_total`.
- Normalización del importe pendiente como código de divisa con dos decimales, valor cero para facturas liquidadas y `null` cuando la fuente no respalda un importe definitivo.
- Abstención explícita (salida `null`) ante evidencia insuficiente, orientada a flujos con revisión humana.
- Generación de texto básica heredada del modelo base Qwen3.5-2B.
- No realiza OCR ni procesa imágenes de facturas.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento específico del adaptador.

## Casos de uso

- Extracción de campos de facturas en texto para cuentas a pagar: el adaptador devuelve `seller`, `issue_date` y `final_total` en un formato fijo, adecuado para alimentar un sistema de registro contable con validación posterior.
- Clasificación de facturas liquidadas frente a pendientes: cuando `final_total` es cero, la factura se marca como saldada; cuando es `null`, se envía a revisión humana.
- Preprocesado en pipelines de automatización de pagos: el resultado del modelo se usa como borrador que un revisor confirma antes de autorizar una retención o un pago.
- Prototipado de asistentes de back-office: integración en un flujo donde el texto de la factura proviene de un OCR externo y el adaptador estructura los campos clave.
- Investigación sobre adaptación ligera: sirve como ejemplo reproducible de LoRA de una iteración sobre un modelo de 2B para extracción de información con abstención.
- Evaluación comparativa de estrategias de abstención: los casos `null` permiten medir la fiabilidad de la decisión de no extraer un importe cuando la evidencia es ambigua.
- Generación de datos etiquetados para entrenamiento posterior: las salidas del adaptador, tras revisión, pueden servir como semillas para ampliar el conjunto de ejemplos.

## Benchmarks y rendimiento

| Evaluación | Resultado | Notas |
|---|---|---|
| Win rate head-to-head frente a Qwen 2B base (casos derivados de la plataforma) | 59,86 % | Reportado por Adaption; no es exactitud de coincidencia exacta en facturas |
| Primera ejecución sobre casos propios de la plataforma | 55,66 % | Los conjuntos de casos pueden diferir entre ejecuciones |
| Conjunto ciego reservado de 240 casos | No disponible | Sin evaluación independiente completada |
| Facturas escaneadas reales | No disponible | El modelo no realiza OCR |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; como referencia, un modelo base de 2B parámetros en precisión completa requiere aproximadamente 4-5 GB de VRAM, y en cuantización de 4 bits alrededor de 1,5-2 GB, más el adaptador LoRA.
- GPU recomendadas: no especificadas por el autor; el modelo base de 2B es ejecutable en GPU consumer como RTX 3060, RTX 4060, RTX 4090 o superiores.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM tras cuantización del base fusionado.
- Opciones de despliegue: Transformers con PEFT para cargar el adaptador y fusionarlo con el base; una vez fusionado, es compatible con vLLM, llama.cpp, Ollama y TGI si se convierte a los formatos correspondientes (no documentado por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Payable or Hold (este adaptador) | Base 2B + LoRA | No disponible | Extracción de campos de facturas en inglés con abstención | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Alternativas de extracción de facturas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables específicos de extracción de facturas en la documentación proporcionada.

## Limitaciones y advertencias

- Prototipo de investigación: el autor lo describe explícitamente como tal, sin evaluación independiente completada.
- No realiza OCR: solo procesa texto de facturas; las facturas escaneadas requieren un paso previo de OCR externo.
- No aprueba facturas ni ejecuta pagos: cualquier decisión de pago o retención debe confirmarla un revisor humano.
- Riesgo de alucinación en los campos extraídos: la divisa, el importe pendiente y la decisión de abstenerse deben verificarse siempre contra la evidencia original.
- Evaluación limitada: el 59,86 % de win rate no equivale a exactitud de coincidencia exacta; los conjuntos de evaluación no son públicos ni idénticos entre ejecuciones.
- Idiomas: solo inglés documentado; no hay información sobre otros idiomas.
- Dependencia del modelo base: el adaptador no es autónomo; requiere fusionarse con la revisión específica del checkpoint Qwen3.5-2B, y la revisión exacta del espejo del proveedor no fue divulgada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el adaptador deben cumplir sus respectivas condiciones.
- Sin datos de sesgos conocidos, longitud de contexto ni cuantizaciones probadas.

## Enlaces

- Hugging Face: https://huggingface.co/samjam03/payable-or-hold-qwen2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Script de fusión incluido en el repositorio: `load_and_merge.py` (referenciado en la model card, sin URL directa disponible)
