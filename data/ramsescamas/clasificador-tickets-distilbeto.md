# RamsesCamas/clasificador-tickets-distilbeto

## Resumen

`RamsesCamas/clasificador-tickets-distilbeto` es un modelo de clasificación de texto en español obtenido mediante fine-tuning de DistilBETO (`dccuchile/distilbert-base-spanish-uncased`) sobre tickets de soporte de una empresa ficticia. Clasifica el campo `descripcion` de cada ticket en cinco categorías cerradas: falla, solicitud, proveedor, facturacion y otro. Es un artefacto docente de la Clase 16 del Bootcamp AI Engineer con Python (2.ª edición) de Código Facilito.

El modelo tiene 67.325.957 parámetros y procesa entradas truncadas a 128 tokens. Se publica en dos formatos: pesos safetensors (compatibles con la librería Transformers) y un `model.onnx` que se ejecuta con onnxruntime junto a `tokenizer.json` de la librería tokenizers, sin necesidad de PyTorch. El repositorio ocupa 1,6 GB.

Su relevancia es acotada: no es un modelo de propósito general, sino un clasificador de dominio muy estrecho que sirve como ejemplo reproducible de fine-tuning de un encoder pequeño en español y de despliegue ligero en ONNX. Los resultados declarados por el autor son 97,5 % de acierto en validación (400 tickets generados por un LLM) y 98/100 en prueba con tickets escritos a mano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DistilBERT (DistilBETO, destilado de BETO) |
| Parametros totales | 67.325.957 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (truncado segun la model card) |
| Tipos de cuantizacion | No disponible (se distribuye en safetensors y ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | Español (es) |
| Licencia | No disponible (la model card remite a revisar la licencia del modelo base) |
| Formato de pesos | safetensors y ONNX (`model.onnx`) |

## Arquitectura y entrenamiento

La base es `dccuchile/distilbert-base-spanish-uncased`, un DistilBERT entrenado en español con 6 capas y 67,3 millones de parámetros. Sobre ella se ha aplicado un fine-tuning de clasificación con cabeza de 5 clases. El modelo recibe únicamente el campo `descripcion` del ticket, truncado a 128 tokens, y devuelve una de las cinco etiquetas.

El conjunto de datos consta de 1600 tickets de entrenamiento y 400 de validación, ambos generados por un LLM, más 100 tickets de prueba escritos a mano. La model card no detalla hiperparámetros, número de épocas, tasa de aprendizaje, función de pérdida ni si hubo aumentación de datos. Tampoco se documenta el uso de técnicas de alineación como RLHF o DPO, algo esperable en un clasificador de este tipo. El resultado declarado es 97,5 % en validación y 98/100 en prueba manual.

## Capacidades

- Clasificación de texto en español en cinco categorías cerradas: falla, solicitud, proveedor, facturacion y otro.
- Entrada de un solo campo (`descripcion`), truncado a 128 tokens.
- Inferencia sin PyTorch mediante `model.onnx` con onnxruntime y `tokenizer.json` con tokenizers.
- Compatible con el pipeline `text-classification` de Hugging Face mediante los pesos safetensors.
- No soporta generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe no disponible: solo español.

## Casos de uso

- Enrutado de tickets en una mesa de ayuda: el modelo asigna cada ticket entrante a una de las cinco categorías para dirigirlo al equipo correspondiente (por ejemplo, facturacion a administración y falla a soporte técnico), con un coste de inferencia muy bajo al ser un encoder de 67 millones de parámetros.
- Etiquetado previo en un pipeline de triaje: como primera capa antes de un LLM generador, se usa para filtrar y agrupar tickets y reservar el modelo grande solo para los casos ambiguos o de la categoría "otro".
- Clasificación por lotes en un backend sin GPU: al ejecutarse con onnxruntime sobre CPU, encaja en servicios contenedorizados pequeños que procesan colas de tickets de forma periódica.
- Prototipado docente y evaluación de pipelines: sirve como ejemplo reproducible de fine-tuning de un encoder en español y de exportación a ONNX para comparar latencias frente a la versión en Transformers.
- Monitorización de volumen por categoría: al clasificar históricos de tickets permite construir series temporales de incidencias por tipo (por ejemplo, picos de "proveedor" o "facturacion") para informes operativos.
- Filtrado de entradas antes de un sistema de respuesta automática: descartar o marcar como "otro" los tickets que no encajan en los flujos definidos, evitando que lleguen a un asistente conversacional sin contexto suficiente.

## Benchmarks y rendimiento

| Conjunto | Tamano | Origen de los datos | Resultado |
|---|---|---|---|
| Entrenamiento | 1600 tickets | Generados por un LLM | No disponible |
| Validación | 400 tickets | Generados por el mismo LLM | 97,5 % |
| Prueba | 100 tickets | Escritos a mano | 98/100 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la información disponible. Las cifras anteriores son las declaradas por el autor en la model card y no se acompañan de matriz de confusión ni métricas por clase.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 270 MB en fp32 (67,3 M de parámetros × 4 bytes) más el overhead de activaciones; en fp16 o int8 bajaría a unos 135 MB o 70 MB respectivamente, aunque no se distribuyen variantes cuantizadas.
- GPU recomendadas: cualquier GPU con más de 1 GB de VRAM es suficiente; no requiere A100, H100 ni RTX 4090. Funciona en CPU con onnxruntime.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU con soporte ONNX; en la práctica el cuello de botella será el tokenizador y el servicio HTTP, no el modelo.
- Opciones de despliegue: onnxruntime con `model.onnx` y `tokenizer.json` (vía documentada por el autor), pipeline `text-classification` de Transformers con los safetensors, y exportación adicional a otros runtimes si se necesita.
- Latencia y throughput estimados: no disponibles en la información proporcionada; con 128 tokens de entrada y 67 M de parámetros se espera latencia de milisegundos por petición en CPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `RamsesCamas/clasificador-tickets-distilbeto` | 67,3 M | 128 tokens | Clasificación de tickets en 5 clases (es) | No disponible | Hugging Face, safetensors y ONNX |
| `dccuchile/distilbert-base-spanish-uncased` | 67,3 M | 512 tokens | Modelo base en español (encoder) | No disponible en la información | Hugging Face |
| `dccuchile/bert-base-spanish-wwm-uncased` (BETO) | 110 M | 512 tokens | Modelo base en español (encoder) | No disponible en la información | Hugging Face |
| `PlanTL-GOB-ES/roberta-base-bne` | 125 M | 512 tokens | Modelo base en español (encoder) | No disponible en la información | Hugging Face |

La comparación relevante es con los modelos base en español, ya que no se han identificado clasificadores públicos de tickets con las mismas cinco categorías. Frente a ellos, este modelo reduce el contexto útil a 128 tokens y añade una cabeza de clasificación específica, pero pierde generalidad.

## Limitaciones y advertencias

- Solo reconoce las cinco categorías definidas (falla, solicitud, proveedor, facturacion, otro); cualquier ticket fuera de ese esquema se forzará a una de ellas.
- Entrenado con 1600 tickets generados por un LLM y validado con 400 del mismo origen: el 97,5 % de validación está sesgado por compartir distribución con el entrenamiento y no es representativo de tráfico real.
- La prueba con 100 tickets manuales (98/100) es una muestra muy pequeña y no se acompaña de métricas por clase ni de matriz de confusión.
- Contexto limitado a 128 tokens: descripciones largas se truncan y pueden perder la información que determina la categoría.
- Solo español; no se ha evaluado en otros idiomas ni en variantes dialectales.
- Licencia no disponible: la propia model card advierte de revisar la licencia del modelo base antes de usar el modelo en producción. No debe asumirse uso comercial libre.
- Riesgo de alucinación bajo en sentido generativo (es un clasificador), pero sí de errores de asignación y de confianza mal calibrada en entradas fuera de distribución.
- No se documentan sesgos ni evaluaciones de robustez frente a texto ruidoso, erratas o jerga de soporte.
- El modelo es un artefacto docente de un bootcamp; no hay evidencia de mantenimiento ni de versiones posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/RamsesCamas/clasificador-tickets-distilbeto
- Modelo base: https://huggingface.co/dccuchile/distilbert-base-spanish-uncased
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información disponible.
