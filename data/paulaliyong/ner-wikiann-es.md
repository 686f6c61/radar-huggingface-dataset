# paulaliyong/ner-wikiann-es

## Resumen

ner-wikiann-es es un modelo de reconocimiento de entidades nombradas (NER) para castellano, obtenido mediante fine-tuning del checkpoint dccuchile/bert-base-spanish-wwm-cased sobre un conjunto de datos que el autor no especifica en la model card (el nombre sugiere WikiANN, pero no se confirma). Lo publica el usuario paulaliyong en Hugging Face y esta pensado para la tarea de token-classification dentro del ecosistema Transformers.

Tecnicamente es un encoder BERT base en variante whole-word-masking con casing, adaptado al castellano por el equipo de dccuchile, con 109.265.671 parametros y un repositorio de 0,4 GB en formato safetensors. El fine-tuning se realizo durante 3 epocas con AdamW fused, learning rate 5e-05, batch de 32 y scheduler lineal, alcanzando una perdida de validacion de 0,1985.

Su relevancia es limitada: no declara licencia, idiomas, dataset de entrenamiento ni resultados de benchmarks, y no tiene descargas ni likes en el momento de la consulta. Es util como punto de partida para pipelines de extraccion de entidades en castellano, pero requiere validacion propia antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (base, whole-word-masking, cased) |
| Parametros totales | 109.265.671 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el modelo base BERT admite hasta 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo; no se documentan variantes GGUF u ONNX) |
| Idiomas soportados | no disponible (el modelo base es de castellano) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | token-classification (NER) |
| Modelo base | dccuchile/bert-base-spanish-wwm-cased |
| Tamano del repositorio | 0,4 GB |
| Libreria | transformers |
| Version de transformers usada en entrenamiento | 5.26.0 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo de dccuchile/bert-base-spanish-wwm-cased, un BERT base entrenado con whole word masking y casing sobre corpus en castellano. La cabeza de clasificacion es la estandar de token-classification de Transformers, que proyecta la representacion contextual de cada token a las etiquetas de entidad del dataset de entrenamiento.

El entrenamiento consta de 3 epocas con learning rate 5e-05, batch de 32 tanto en entrenamiento como en evaluacion, semilla 42, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-08, y scheduler lineal. La evolucion de la perdida muestra sobreajuste a partir de la segunda epoca: la perdida de entrenamiento baja de 0,2906 a 0,0937 mientras la de validacion se estanca en torno a 0,198 (0,1980 en la epoca 1, 0,1984 en la 2 y 0,1985 en la 3). No se documenta el dataset, el numero de tokens, la composicion del corpus ni si hubo etapas de RLHF o DPO, algo esperable en un modelo de este tipo.

## Capacidades

- Reconocimiento de entidades nombradas sobre texto en castellano, con etiquetas dependientes del dataset de entrenamiento (no declaradas).
- Clasificacion a nivel de token, adecuada para extraer personas, organizaciones, localizaciones y categorias similares si el esquema de etiquetas del dataset coincide.
- Integracion directa con el pipeline `token-classification` de Transformers.
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documentan capacidades multilingues mas alla del castellano del modelo base.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Extraccion de entidades en articulos de prensa: el modelo puede procesar parrafos y devolver entidades para indexacion o analisis de medios, aunque conviene validar el esquema de etiquetas contra el corpus objetivo.
- Enriquecimiento de bases de datos CRM: deteccion de nombres de personas y organizaciones en correos o notas para poblar campos estructurados.
- Anonimizacion de documentos: localizar menciones a personas y lugares antes de aplicar sustitucion o redaccion en pipelines de proteccion de datos.
- Analisis de reseñas y redes sociales: extraccion de marcas y localizaciones para estudios de opinion, con la cautela de que el dominio de entrenamiento no esta documentado.
- Preprocesado para sistemas de busqueda: etiquetado de entidades para construir indices o filtros facetados sobre corpus en castellano.
- Base para fine-tuning adicional: al ser un checkpoint pequeno y ligero (0,4 GB), sirve como inicializacion para tareas NER especificas de dominio con presupuesto de computo reducido.
- Prototipado rapido en notebooks: inferencia en CPU o GPU de gama media con el pipeline de Transformers para validar esquemas de etiquetas antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

La model card declara un `model-index` con la lista de resultados vacia. El unico dato numerico publicado es la perdida de validacion.

| Metrica | Valor |
|---|---|
| Perdida de validacion (epoca 1) | 0,1980 |
| Perdida de validacion (epoca 2) | 0,1984 |
| Perdida de validacion (epoca 3) | 0,1985 |
| Perdida de entrenamiento (epoca 3) | 0,0937 |

No se han publicado resultados de benchmarks (F1, precision, recall, MMLU, HumanEval, GSM8K ni equivalentes) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,45 GB solo para pesos, mas activaciones y overhead del runtime; en la practica menos de 2 GB para secuencias de longitud moderada.
- VRAM estimada en fp16: aproximadamente 0,22 GB para pesos, con overhead adicional del runtime.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; A100, H100, RTX 4090, RTX 3090, RTX 3060 o T4 funcionan sin problema.
- Cabe holgadamente en GPU de consumo e incluso en CPU para cargas moderadas.
- Opciones de despliegue: pipeline de Transformers, Text Generation Inference no aplica (es encoder), vLLM no es la via natural para token-classification, y llama.cpp u Ollama requeririan conversion a GGUF no documentada. La opcion mas directa es Transformers con `AutoModelForTokenClassification` y `pipeline("token-classification")`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| paulaliyong/ner-wikiann-es | 109.265.671 | no disponible | NER castellano | no disponible | Hugging Face |
| dccuchile/bert-base-spanish-wwm-cased | ~110 M | 512 tokens (BERT base) | MLM / base para fine-tuning | no disponible en esta ficha | Hugging Face |
| PlanTL-GOB-ES/roberta-base-bne | ~125 M | 512 tokens (RoBERTa base) | MLM / base para fine-tuning | no disponible en esta ficha | Hugging Face |
| mrm8488/bert-spanish-cased-finetuned-ner | ~110 M | 512 tokens | NER castellano | no disponible en esta ficha | Hugging Face |

La comparativa se limita a modelos de la misma familia y tamano; no se dispone de resultados de F1 de este checkpoint para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- La model card no declara el dataset de entrenamiento, el esquema de etiquetas ni el numero de ejemplos, lo que impide reproducir el entrenamiento o conocer su cobertura.
- No se publica licencia, por lo que el uso comercial queda sin amparo explicito hasta que el autor la defina.
- No se declaran idiomas soportados; el modelo base es de castellano, pero no hay confirmacion de que el fine-tuning se haya hecho solo con datos en castellano.
- El sobreajuste es visible: la perdida de validacion deja de mejorar tras la primera epoca mientras la de entrenamiento sigue bajando.
- Riesgo de alucinacion y de falsos positivos en entidades no vistas durante el entrenamiento, especialmente en dominios alejados del corpus original.
- Sin resultados de F1, precision ni recall, no es posible estimar su calidad real frente a alternativas.
- El modelo tiene cero descargas y cero likes, sin evidencia de uso o validacion por parte de la comunidad.
- La longitud de contexto no esta confirmada en la model card; asumir 512 tokens sin verificacion puede provocar truncamientos silenciosos.
- Para produccion se recomienda evaluar sobre un conjunto etiquetado propio y, si la licencia no se aclara, contactar con el autor antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paulaliyong/ner-wikiann-es
- Modelo base: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
