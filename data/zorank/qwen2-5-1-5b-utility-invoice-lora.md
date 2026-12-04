# zorank/qwen2.5-1.5b-utility-invoice-lora

## Resumen

El modelo `zorank/qwen2.5-1.5b-utility-invoice-lora` es un adaptador LoRA entrenado mediante SFT (supervised fine-tuning) con la librería TRL sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`. Lo desarrolla el usuario de Hugging Face `zorank` y su propósito es específico: clasificar líneas de factura del sector de infraestructuras y utilities en una de tres categorías de auditoría (`MATERIAL`, `LABOR` o `ANOMALY`). No es un modelo de propósito general, sino un clasificador de dominio muy acotado que reutiliza la capacidad conversacional de Qwen2.5 para emitir una etiqueta textual.

El problema que resuelve es la auditoría semiautomática de facturación en proyectos de construcción de infraestructuras (tuberías, cables, obra civil). El adaptador distingue entre suministro físico de materiales, mano de obra de campo y anomalías de facturación como horas imposibles en un turno, duplicados, tarifas por encima de contrato o partidas sin desglosar. Es relevante para equipos que necesitan un clasificador ligero, desplegable en hardware modesto, sin depender de APIs externas.

Técnicamente es un adaptador PEFT de aproximadamente 0,1 GB sobre un transformer decoder-only de 1.500 millones de parámetros. Hereda la ventana de contexto de Qwen2.5-1.5B-Instruct (32.768 tokens según la documentación oficial de Qwen, aunque la model card del adaptador no la declara explícitamente). El idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.500 millones (modelo base); adaptador LoRA de ~0,1 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el base Qwen2.5-1.5B-Instruct soporta 32.768 tokens |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantización estándar) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `Qwen2.5-1.5B-Instruct`, un transformer decoder-only con atención causal, RoPE y normalización RMSNorm, preentrenado por Alibaba Qwen. Sobre esa base se aplica un fine-tuning supervisado (SFT) con TRL que ajusta matrices de bajo rango (LoRA), manteniendo congelados los pesos del modelo base. El repositorio declara las etiquetas `lora`, `sft` y `trl`, lo que confirma el pipeline de entrenamiento.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO adicionales. Tampoco se detalla el rango LoRA, el alpha ni qué módulos se adaptaron. La innovación técnica es la especialización de dominio: el adaptador fuerza al modelo a emitir una de tres etiquetas mediante un prompt de sistema ("Classify text into MATERIAL, LABOR, or ANOMALY.") y decodificación determinista (`do_sample=False`, `max_new_tokens=10`), lo que convierte un modelo generativo en un clasificador de tres clases.

## Capacidades

- Clasificación de líneas de factura en tres categorías: `MATERIAL`, `LABOR` y `ANOMALY`.
- Detección de anomalías de facturación: horas de turno imposibles en 24 horas, cargos duplicados de factura u orden de trabajo, tarifas unitarias por encima de techos de contrato, desajustes de cantidad, desajustes rol-tarifa y sumas globales sin desglosar.
- Reconocimiento de materiales de infraestructura: tuberías HDPE, cables, válvulas, fittings, losas, transformadores y cinta de señalización.
- Reconocimiento de mano de obra de campo: cuadrillas, excavación, empalme, pruebas, control de tráfico y reposición.
- Generación de texto conversacional heredada del modelo base (formato chat con roles system/user).
- No se declara soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Auditoría automática de facturas de obra: el adaptador recibe cada línea de factura y devuelve la etiqueta, permitiendo filtrar automáticamente las partidas marcadas como `ANOMALY` para revisión humana antes del pago.
- Control de costes en proyectos de utilities: clasificar el desglose material/mano de obra de cada factura para comparar contra el presupuesto y detectar desviaciones por categoría.
- Detección de fraude en facturación de contratistas: las reglas de anomalía cubren horas imposibles, duplicados y tarifas por encima de contrato, lo que permite un primer triaje sin revisión manual línea a línea.
- Preprocesado para sistemas ERP: integrar el clasificador como paso previo a la contabilización, asignando cuentas contables distintas a `MATERIAL` y `LABOR` de forma automática.
- Validación de órdenes de trabajo: cruzar las líneas de factura con las órdenes de trabajo emitidas y marcar como `ANOMALY` los cargos duplicados o sin orden asociada.
- Despliegue en entornos con hardware limitado: al ser un adaptador sobre un modelo de 1,5B, puede ejecutarse en una GPU de consumo o incluso en CPU para lotes pequeños, sin enviar datos de facturación a servicios externos.
- Etiquetado asistido de datasets: usar el adaptador para preetiquetar grandes volúmenes de líneas de factura y acelerar la construcción de un corpus de auditoría revisado por humanos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, el modelo base de 1,5B ocupa aproximadamente 3 GB de pesos; el adaptador LoRA añade ~0,1 GB. En cuantización de 4 bits (por ejemplo, bitsandbytes NF4) puede reducirse a ~1 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090, A100, H100). En CPU es viable para inferencia por lotes pequeños.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 y similares.
- Opciones de despliegue: transformers + PEFT (el quickstart de la model card usa esta vía), vLLM con soporte de adaptadores LoRA, TGI con adaptadores, y llama.cpp/Ollama si se fusiona el adaptador con el base y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La generación está limitada a `max_new_tokens=10` con decodificación greedy, lo que mantiene la latencia baja en comparación con generación libre.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zorank/qwen2.5-1.5b-utility-invoice-lora | 1,5B (base) + LoRA | no disponible (base 32.768) | Clasificación de facturas en 3 clases | no disponible | Hugging Face (adaptador PEFT) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Generación general | Apache 2.0 (según Qwen) | Hugging Face |
| Modelos de clasificación BERT-base (p. ej. bert-base-uncased) | ~110M | 512 | Clasificación de texto general | Apache 2.0 | Hugging Face |

La comparación directa con otros adaptadores de auditoría de facturas no está disponible en la información proporcionada. Frente a un BERT-base, este adaptador ofrece contexto mucho mayor y formato conversacional, a costa de un modelo base más pesado; frente al Qwen2.5-1.5B-Instruct sin ajustar, ofrece especialización de dominio pero pierde generalidad.

## Limitaciones y advertencias

- El adaptador está entrenado únicamente para tres etiquetas; fuera de ese esquema su salida no es fiable.
- Idioma declarado solo inglés: las líneas de factura en castellano u otros idiomas pueden clasificarse de forma errónea.
- Licencia no disponible: no se puede confirmar el uso comercial sin contactar con el autor; además, la licencia del adaptador debe ser compatible con la del modelo base Qwen2.5-1.5B-Instruct.
- Riesgo de alucinación: al ser un modelo generativo forzado a una etiqueta, puede emitir texto distinto de las tres clases si el prompt no se construye exactamente como en el quickstart; el código de ejemplo toma solo la primera línea de la salida.
- El adaptador no incluye validación de formato de salida; en producción conviene añadir un parser que rechace respuestas fuera de `MATERIAL`/`LABOR`/`ANOMALY`.
- Sesgos del dominio: el dataset de entrenamiento no se documenta, por lo que se desconoce su cobertura geográfica, tipos de factura y posibles sesgos hacia ciertos formatos de línea.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precisión, recall o F1 en el repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/zorank/qwen2.5-1.5b-utility-invoice-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Notebook Colab: https://colab.research.google.com/drive/1g52-WOUGHxG4ANl-Txt22zPBN60MpEO-?usp=sharing
