# sahar-atef/qwen-madar-lora

## Resumen

Qwen-madar-lora es un adaptador LoRA entrenado por sahar-atef sobre el modelo base Qwen2.5-0.5B-Instruct (en su versión distribuida por Unsloth). El adaptador está especializado en una única tarea de negocio: la clasificación de tickets de soporte en tres campos estructurados (queue, priority y sla), emitiendo la respuesta en formato JSON. El nombre «مدار» (Madar) hace referencia a la empresa ficticia o interna cuyos datos de ejemplo se usaron para el ajuste.

El modelo no es un modelo fundacional, sino un delta de pesos de tipo PEFT que se carga encima del base. Con 8.798.208 parámetros entrenables (el 1,7497 % de los 502.830.976 totales del base), el adaptador es extremadamente ligero y está pensado para demostrar que un modelo de 0,5B parámetros puede aprender una tarea de salida estructurada con muy pocos ejemplos (176 pares de instrucción-respuesta en formato ChatML).

Su relevancia es fundamentalmente didáctica y de prototipado: muestra un flujo completo de fine-tuning con Unsloth en una Tesla T4 de Google Colab (14,6 GB), con pérdida que baja de 2,2038 a 0,0003 en 0,94 minutos, y una mejora medida de 1/6 a 6/6 en generación de JSON válido sobre un conjunto de prueba de seis mensajes. No hay información publicada sobre licencia, idiomas soportados ni formato de pesos más allá de safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-0.5B-Instruct |
| Parametros totales | 502.830.976 (modelo base); 8.798.208 entrenables en el adaptador (1,7497 %) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen2.5-0.5B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Qwen2.5) |
| Idiomas soportados | arabe (etiqueta `ar` en la model card); el base Qwen2.5 es multilingue, pero no se documenta el alcance |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA); requiere cargar el base `unsloth/Qwen2.5-0.5B-Instruct` |
| Rango LoRA (r) | 16 |
| Alpha LoRA | 32 |
| Dropout LoRA | 0,05 |
| Dataset de entrenamiento | `sahar-atef/madar-chatml-176` (176 ejemplos, formato ChatML) |
| Epocas / pasos | 3 epocas, 132 pasos, batch 4, AdamW lr=2e-4 |
| Hardware de entrenamiento | Tesla T4 14,6 GB (Google Colab) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parámetros. La configuración LoRA usa r=16, alpha=32 y dropout=0,05, con 8.798.208 parámetros entrenables sobre los 502.830.976 del base. El entrenamiento se realizó con Unsloth en una Tesla T4 de 14,6 GB durante 3 épocas (132 pasos, batch de 4) con el optimizador AdamW y una tasa de aprendizaje de 2e-4. La pérdida pasó de 2,2038 a 0,0003 en 0,94 minutos de cómputo.

Los datos de entrenamiento son 176 ejemplos en formato ChatML construidos a partir del patrón de la empresa «مدار»: cada ejemplo pide clasificar un ticket de soporte en los campos queue, priority y sla, y la respuesta esperada es un objeto JSON. El autor indica que el fichero original `01_train_quick_176_chatml.jsonl` no es público, por lo que se reconstruyó un dataset con la misma estructura y número de ejemplos, publicado como `sahar-atef/madar-chatml-176`. No se documenta el uso de RLHF, DPO ni ninguna innovación de decodificación; el interés técnico está en la salida estructurada forzada por el formato de los datos.

## Capacidades

- Clasificación de tickets de soporte en tres campos: queue (cola), priority (prioridad) y sla (nivel de servicio).
- Generación de salida JSON estructurada como formato principal de respuesta.
- Conversación multi-turno heredada del base Qwen2.5-0.5B-Instruct (no validada específicamente en el adaptador).
- Comprensión y generación en árabe para la tarea de clasificación (idioma de los datos de entrenamiento).
- Capacidad multilingüe potencial heredada del base, sin evaluación documentada.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Triaje automático de tickets de soporte: el adaptador recibe el texto de un ticket y devuelve un JSON con queue, priority y sla, lo que permite enrutar la incidencia al equipo correcto sin intervención humana. Es su caso de uso nativo y el único validado con datos.
- Prototipado rápido de clasificadores estructurados: sirve como plantilla para equipos que quieran reproducir el flujo (Unsloth + LoRA + ChatML) sobre un modelo de 0,5B antes de escalar a un modelo mayor.
- Enrutamiento en mesas de ayuda en árabe: al estar entrenado con datos en árabe, puede clasificar tickets redactados en ese idioma en entornos de atención al cliente regionales.
- Etiquetado asistido de datos: el modelo puede pre-etiquetar colas y prioridades en lotes de tickets históricos para que un humano revise y corrija, acelerando la construcción de un dataset mayor.
- Pruebas de concepto en hardware modesto: con un base de 0,5B y un adaptador de 8,8M de parámetros, cabe en GPUs de consumo y permite demos locales sin infraestructura dedicada.
- Evaluación de pipelines de salida estructurada: útil para comparar estrategias de validación de JSON (parseo, reintentos, esquemas) en un modelo pequeño antes de aplicarlas a producción con modelos mayores.

## Benchmarks y rendimiento

Los únicos resultados publicados son una evaluación interna sobre 6 mensajes de prueba, no benchmarks estándar:

| Metrica | Base (sin LoRA) | Con LoRA |
|---|---|---|
| JSON valido | 1/6 | 6/6 |
| Queue + Priority correctos | 0/6 | 6/6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La muestra de 6 mensajes es demasiado pequeña para extraer conclusiones de generalización.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Qwen2.5-0.5B-Instruct ocupa aproximadamente 1 GB en fp16; con el adaptador LoRA (unos 35 MB en safetensors) el consumo total ronda 1-1,5 GB en fp16 y menos de 1 GB en cuantización de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una Tesla T4 (14,6 GB, la usada para entrenar) es más que suficiente. También funciona en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs modernas con 4 GB o más.
- Opciones de despliegue: carga mediante `peft` (`PeftModel.from_pretrained`) sobre el base; el base puede servirse con vLLM, TGI, llama.cpp u Ollama, aunque la integración del adaptador LoRA en estos servidores requiere verificar el soporte de adaptadores (vLLM y TGI lo soportan; llama.cpp permite fusionar el adaptador en un GGUF).
- Latencia y throughput: no disponibles. Con 0,5B parámetros se espera una latencia baja en GPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-madar-lora (este) | 0,5B base + 8,8M adaptador | no disponible | Clasificacion de tickets en JSON | no disponible | Hugging Face, 20 descargas |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 tokens (según documentación de Qwen) | Generacion general | Apache 2.0 (según Qwen) | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (según documentación de Qwen) | Generacion general | Apache 2.0 (según Qwen) | Hugging Face |
| Adaptadores LoRA comunitarios para clasificacion | variable | variable | Clasificacion especifica | variable | Hugging Face |

La comparación directa con alternativas especializadas en clasificación de tickets en árabe no está disponible en la información proporcionada. El base Qwen2.5-0.5B-Instruct y su variante de 1,5B son los referentes naturales por tamaño y familia.

## Limitaciones y advertencias

- Entrenado con solo 176 ejemplos y evaluado sobre 6 mensajes: la evidencia de generalización es muy limitada y no permite garantizar un comportamiento robusto en producción.
- Riesgo alto de sobreajuste al formato y vocabulario de los datos de «مدار»; tickets con redacción, jerga o dominios distintos pueden degradar la calidad del JSON o de las etiquetas.
- Riesgo de alucinación en los valores de queue, priority y sla cuando la entrada es ambigua; se recomienda validar el JSON contra un esquema y aplicar reglas de negocio posteriores.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución. Hay que contactar con el autor antes de usarlo en producción.
- Idiomas no documentados más allá de la etiqueta `ar`; el comportamiento en castellano u otros idiomas no está validado.
- El dataset original no es público; el publicado es una reconstrucción del autor, por lo que la reproducibilidad exacta del entrenamiento no está garantizada.
- Modelo de 0,5B: capacidad limitada para razonamiento complejo, contextos largos o instrucciones matizadas; no sustituye a modelos mayores en tareas generales.
- Sin información sobre sesgos, filtrado de datos o evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sahar-atef/qwen-madar-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/sahar-atef/madar-chatml-176
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-0.5B-Instruct
- Notebook de entrenamiento en Google Colab: https://colab.research.google.com/drive/1nKz0aQWm0N4n9KcGkGOiCQaMXAWe9Ov2
