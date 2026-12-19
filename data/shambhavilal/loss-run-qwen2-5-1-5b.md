# shambhavilal/loss-run-qwen2.5-1.5b

## Resumen

`shambhavilal/loss-run-qwen2.5-1.5b` es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct especializado en la clasificacion y extraccion estructurada de informacion de documentos de seguros, concretamente de los denominados "loss runs" (historiales de siniestros). Lo desarrolla el usuario shambhavilal para el Adaptive Intelligence Challenge de Adaption en HackCulture, y su proposito es convertir texto plano o texto linealizado por OCR en un JSON determinista con campos como tipo de documento, numero de poliza, aseguradora, fecha de valoracion y una lista de siniestros con importes pagados, reservados e incurridos.

El modelo parte de la arquitectura Qwen2 (transformer decoder-only) con 1.543.714.304 parametros, lo que lo situa en la categoria de modelos pequenos aptos para inferencia en GPU de consumo. Su relevancia radica en que aborda un caso de uso empresarial muy concreto (procesamiento de documentos de seguros) con un entrenamiento 100% sintetico de solo 400 ejemplos, sin datos propietarios ni PII, y demuestra que un ajuste fino ligero sobre un modelo de 1,5B puede alcanzar el 100% de validez JSON y precision perfecta en los campos numericos evaluados.

La ficha se elabora a partir de los metadatos del Hub y de la model card publicada; no se dispone de informacion adicional sobre hiperparametros de entrenamiento, composicion detallada del dataset ni resultados de benchmarks generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.543.714.304 (aproximadamente 1,54B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; admite cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,1 GB |
| Pipeline | No disponible |
| Fecha de creacion | 2026-12-19 |
| Fecha de actualizacion | 2026-12-19 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only denso de la familia Qwen2.5 con 1,54B de parametros. No se ha modificado la arquitectura base; el ajuste se orienta a una tarea de extraccion de informacion estructurada con salida JSON restringida a un esquema fijo.

El entrenamiento se realizo sobre un dataset 100% sintetico generado con el script `generate_dataset.py`, compuesto por 400 ejemplos (320 de entrenamiento y 80 de test estratificado reservado). No se emplearon PDFs de clientes reales ni datos propietarios, lo que elimina riesgos de PII en el conjunto de entrenamiento. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO; tampoco se especifican hiperparametros como learning rate, epocas o metodos de cuantizacion durante el ajuste. La evaluacion se realizo con decodificacion determinista sobre el conjunto de test reservado.

## Capacidades

- Clasificacion de documentos de seguros: distingue entre "Loss Run", "Certificate of Insurance", "ACORD Form" y "Declarations Page".
- Extraccion estructurada a JSON con esquema fijo: `document_type`, `has_claims`, `policy_number`, `carrier`, `valuation_date` y lista `claims` con `claim_number`, `date_of_loss`, `status`, `paid_amount`, `reserved_amount` y `total_incurred`.
- Manejo de loss runs con un solo siniestro y con multiples siniestros.
- Procesamiento de tablas linealizadas por OCR con ruido: simbolos de moneda ausentes, formatos de fecha inconsistentes y columnas desalineadas.
- Deteccion de documentos sin siniestros ("No Known Losses"), devolviendo `has_claims: false` y `claims: []`.
- Rechazo de documentos distractores (ACORD 125, certificados de seguro, paginas de declaraciones) sin alucinar siniestros.
- Generacion de JSON valido de forma consistente (100% de validez JSON en el conjunto de test).
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- No se documenta soporte de tool calling, function calling, modo agente ni razonamiento multi-paso.

## Casos de uso

- Procesamiento automatizado de loss runs en aseguradoras: el modelo recibe el texto linealizado por OCR de un historial de siniestros y devuelve un JSON con poliza, aseguradora y todos los siniestros con importes pagados, reservados e incurridos, listo para ingestar en un sistema de suscripcion o siniestros.
- Alimentacion de pipelines de suscripcion de riesgos comerciales: al extraer `total_incurred` y el numero de siniestros de forma determinista, el modelo permite automatizar la evaluacion de siniestralidad previa de un solicitante sin revision manual del documento.
- Filtrado y enrutamiento documental: la clasificacion `document_type` permite separar loss runs de certificados, formularios ACORD y paginas de declaraciones en un flujo de entrada documental, enviando cada tipo al proceso correspondiente.
- Normalizacion de documentos con OCR deficiente: el modelo esta entrenado especificamente para tablas mal alineadas y fechas inconsistentes, por lo que es adecuado en pipelines donde el OCR introduce ruido y se necesita una salida JSON limpia.
- Deteccion de documentos sin siniestros: en la suscripcion de polizas nuevas, el modelo identifica correctamente las declaraciones de "No Known Losses" y evita generar siniestros ficticios, un fallo frecuente en modelos base.
- Extraccion de importes para conciliacion financiera: la precision del 100% en coincidencia exacta de campos numericos en el conjunto de test lo hace util para cuadrar pagos y reservas contra sistemas contables.
- Generacion de conjuntos de datos etiquetados: dado que el modelo produce JSON estructurado de forma fiable, puede usarse como etiquetador automatico para construir datasets de entrenamiento adicionales en el dominio asegurador.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test reservado (n=80, Qwen2.5-1.5B-Instruct, decodificacion determinista):

| Metrica | Modelo base | Modelo ajustado | Delta |
|---|---:|---:|---:|
| Tasa de validez JSON | 100,00% | 100,00% | +0,00% |
| Precision tipo de documento / has_claims | 92,50% | 100,00% | +7,50% |
| Precision en numero de filas de siniestros | 95,00% | 100,00% | +5,00% |
| Coincidencia exacta de campos numericos | 97,89% | 100,00% | +2,11% |
| Precision del numero de poliza | 100,00% | 100,00% | +0,00% |

La model card menciona un analisis de fallos lado a lado en `results/comparison_report.md` con 8 casos corregidos, incluyendo siniestros alucinados en distractores ACORD 125 e importes o filas omitidos en loss runs con multiples siniestros. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 3,1 GB solo de pesos, mas overhead de activaciones y KV cache; en la practica se recomienda al menos 4-6 GB de VRAM.
- Cuantizacion a 8 bits: aproximadamente 1,6-2 GB de VRAM.
- Cuantizacion a 4 bits (GGUF Q4): aproximadamente 1 GB de VRAM, apto para GPU de consumo de gama media y baja.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4070, RTX 4090, A10, L4, A100, H100). En cuantizacion 4 bits puede ejecutarse en GPUs de 4 GB o incluso en CPU con llama.cpp.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con safetensors. La model card no especifica un runtime concreto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shambhavilal/loss-run-qwen2.5-1.5b | 1,54B | No disponible | Extraccion JSON de loss runs de seguros | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,54B | No disponible en la informacion | Instrucciones generales | Apache 2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | 3B | No disponible en la informacion | Instrucciones generales | Apache 2.0 | Hugging Face |

El modelo ajustado comparte arquitectura y licencia con su base Qwen2.5-1.5B-Instruct, pero sustituye la capacidad generalista por una especializacion en extraccion estructurada de documentos de seguros. Frente al modelo base, mejora entre 2,11 y 7,50 puntos porcentuales en las metricas del dominio evaluadas. No se dispone de comparativas con otros modelos especializados en extraccion de documentos de seguros en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo esta entrenado exclusivamente para loss runs y documentos de seguros relacionados en ingles; su comportamiento fuera de ese dominio no esta evaluado y probablemente sea deficiente.
- Entrenamiento con solo 400 ejemplos sinteticos: el rendimiento en documentos reales con distribuciones distintas (aseguradoras, formatos, idiomas o calidades de OCR no representadas) puede degradarse respecto al 100% reportado en el test sintetico.
- Sesgos conocidos: no se documentan sesgos especificos, pero al derivar de Qwen2.5-1.5B-Instruct hereda los sesgos del modelo base.
- Riesgo de alucinacion: aunque el ajuste reduce las alucinaciones de siniestros en distractores ACORD 125, el modelo puede generar campos o importes incorrectos ante entradas ambiguas o fuera de distribucion; se recomienda validacion posterior del JSON.
- Idioma: solo se declara soporte de ingles; no hay evidencia de funcionamiento en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la model card.
- Caveat de produccion: el modelo no ha sido validado en documentos reales ni en entornos regulados; para uso en produccion aseguradora conviene auditar la salida y considerar validacion de esquema JSON y reglas de negocio.
- No se documenta longitud de contexto soportada, por lo que documentos muy extensos pueden requerir troceado previo.

## Enlaces

- Hugging Face: https://huggingface.co/shambhavilal/loss-run-qwen2.5-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Referencia del reto: Adaptive Intelligence Challenge by Adaption en HackCulture (no se proporciona URL en la informacion disponible)
- Informe de comparacion de fallos: `results/comparison_report.md` (ruta interna del repositorio, no se proporciona URL directa)
- Script de generacion de dataset: `generate_dataset.py` (ruta interna del repositorio, no se proporciona URL directa)
