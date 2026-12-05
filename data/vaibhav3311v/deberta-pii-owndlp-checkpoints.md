# Vaibhav3311v/deberta-pii-owndlp-checkpoints

## Resumen

deberta-pii-owndlp-checkpoints es un modelo de clasificación de tokens (token classification) obtenido mediante fine-tuning de microsoft/deberta-v3-base, publicado por el usuario Vaibhav3311v en Hugging Face. Su propósito declarado es la detección de información personal identificable (PII) en texto, con un conjunto de etiquetas que cubre entidades como direcciones, correos electrónicos, teléfonos, credenciales, fechas de nacimiento, datos bancarios, identificadores fiscales indios (Aadhaar, PAN, GSTIN, IFSC), nombres de personas, organizaciones, títulos profesionales y direcciones IP.

El modelo tiene 183.861.543 parámetros totales y se distribuye en formato safetensors con un tamaño de repositorio de 0,4 GB. La model card es la generada automáticamente por el Trainer de Hugging Face y no incluye descripción del modelo, datos de entrenamiento ni usos previstos; el autor no ha completado esa documentación. La licencia es MIT.

La relevancia de este modelo es limitada tal como está publicado: los resultados de evaluación que declara el autor en la model card son todos cero (F1 global 0.0, precisión 0.0, recall 0.0) y la pérdida de validación final es de 3,2529, lo que indica que el checkpoint final no es funcional para la tarea. Solo algunos checkpoints intermedios del entrenamiento muestran métricas razonables. Debe tratarse como un experimento en curso, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3), fine-tuning para token classification |
| Parametros totales | 183.861.543 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DeBERTa-v3-base admite hasta 512 tokens, dato no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16 según el repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | microsoft/deberta-v3-base |
| Tarea (pipeline) | token-classification |
| Etiquetas | 20 clases de PII (dirección, email, teléfono, secreto, fecha de nacimiento, cuenta bancaria, tarjeta, IBAN, IFSC, Aadhaar, GSTIN, ID nacional genérico, PAN, cargo, condición médica, IP, organización, nombre de persona, usuario) |
| Descargas | 146 |
| Tamaño del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo parte de microsoft/deberta-v3-base, un encoder transformer con atención desacoplada y embeddings de posición relativos, y se ha ajustado para la tarea de etiquetado a nivel de token (BIO o similar, no especificado). El entrenamiento se realizó con el Trainer de Hugging Face usando AdamW fused con betas (0,9, 0,999) y epsilon 1e-08, learning rate de 2e-06, batch size total de 32 (batch 8 con 4 pasos de acumulación de gradiente), scheduler coseno con 260 pasos de warmup, semilla 42 y 4 épocas.

No se especifica el dataset de entrenamiento: la model card indica "None dataset" y no detalla número de tokens, composición ni si hubo anotación manual o generación sintética. Tampoco se documenta ningún proceso de RLHF, DPO ni técnica de alineación, algo esperable en un modelo encoder para clasificación. El historial de entrenamiento muestra una inestabilidad severa: las métricas suben hasta valores cercanos a 1,0 en el paso 300 (F1 global 0,9812) y colapsan a cero a partir del paso 600, con pérdida de validación que pasa de 0,0397 a 3,2442. No hay innovaciones técnicas destacables documentadas.

## Capacidades

- Clasificación de tokens para detección de PII en texto, con 20 categorías de entidades definidas en la model card.
- Identificación de datos personales básicos: nombres de persona, organizaciones, cargos, direcciones, correos electrónicos y teléfonos.
- Detección de identificadores financieros: cuentas bancarias, tarjetas de crédito, IBAN e IFSC.
- Detección de identificadores fiscales y gubernamentales de India: Aadhaar, PAN, GSTIN y un identificador nacional genérico.
- Detección de credenciales y secretos, fechas de nacimiento, nombres de usuario, direcciones IP y condiciones médicas.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio: es un encoder discriminativo.
- No hay evidencia de soporte de tool calling, function calling ni razonamiento multi-paso.
- Capacidades multilingües: no documentadas; el conjunto de etiquetas sugiere un enfoque en documentos indios en inglés.

## Casos de uso

- Anonimización de registros antes de compartir datos: el modelo puede etiquetar entidades PII en documentos y permitir su enmascaramiento previo a la exportación de datasets, siempre que se use un checkpoint intermedio validado y no el final.
- Cumplimiento normativo en pipelines de datos: integrado como paso de escaneo en flujos ETL para detectar correos, teléfonos y cuentas bancarias antes de almacenar logs, con revisión humana de los falsos negativos.
- Filtrado de PII en atención al cliente: procesamiento de transcripciones de chat o correo para redactar datos sensibles antes de enviarlos a sistemas de analítica o modelos externos.
- Detección de secretos y credenciales en repositorios y documentos: la etiqueta "credential secret" permite construir un clasificador auxiliar para alertar sobre claves expuestas en texto plano.
- Preprocesamiento para sistemas de DLP (data loss prevention): uso como componente de un pipeline de clasificación de documentos que marque identificadores fiscales indios (PAN, Aadhaar, GSTIN) en facturas y formularios.
- Investigación en NLP para PII: punto de partida para experimentos de fine-tuning con DeBERTa-v3 sobre datasets propios de etiquetado de entidades, dado el bajo coste computacional del encoder (183 M de parámetros).

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card corresponden al checkpoint final y son todos cero. La tabla siguiente recoge la evolución de las métricas globales durante el entrenamiento, tal como aparecen en la model card:

| Paso | Época | F1 global | Precisión | Recall | Pérdida de validación |
|---|---|---|---|---|---|
| 100 | 0,1538 | 0,0589 | 0,1247 | 0,0385 | 2,0031 |
| 200 | 0,3077 | 0,9557 | 0,9811 | 0,9317 | 0,0772 |
| 300 | 0,4615 | 0,9812 | 0,9764 | 0,9859 | 0,0397 |
| 400 | 0,6154 | 0,8986 | 0,8581 | 0,9431 | 0,1106 |
| 500 | 0,7692 | 0,5937 | 0,5845 | 0,6033 | 0,7189 |
| 600 | 0,9231 | 0,0 | 0,0 | 0,0 | 3,2442 |
| 700 | 1,0769 | 0,0 | 0,0 | 0,0 | 3,2475 |

El mejor punto observado es el paso 300, con F1 global de 0,9812 y pérdida de validación de 0,0397. El checkpoint publicado, sin embargo, corresponde al estado final con F1 0,0. No hay comparación con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en fp32 (183 M de parámetros) y unos 0,4 GB en fp16; el repositorio ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe holgadamente en GPU de consumo, incluidas GTX 1650, RTX 2060 o superiores, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: transformers con pipeline de token-classification, ONNX Runtime, TGI y endpoints de Hugging Face; llama.cpp y Ollama no aplican porque no es un modelo generativo en formato GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del encoder, se espera un throughput alto en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Estado |
|---|---|---|---|---|---|
| deberta-pii-owndlp-checkpoints | 183,9 M | no disponible | Token classification (PII) | MIT | Checkpoint final con F1 0,0 |
| microsoft/deberta-v3-base | 183,9 M | 512 tokens | Modelo base encoder | MIT | Modelo base de referencia |
| Modelos NER genéricos tipo dslim/bert-base-NER | ~110 M | 512 tokens | NER (PER, ORG, LOC, MISC) | MIT/Apache-2.0 | Alternativa consolidada para NER general |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- El checkpoint publicado tiene F1, precisión y recall de 0,0 en el conjunto de evaluación según la model card; no es utilizable para inferencia fiable en su estado actual.
- El entrenamiento muestra colapso a partir del paso 600, con pérdida de validación de 3,2442; el autor no documenta la causa ni publica checkpoints intermedios utilizables.
- La model card no describe el dataset de entrenamiento, su procedencia ni el proceso de anotación, lo que impide evaluar sesgos y cobertura.
- No hay información sobre sesgos conocidos, riesgo de alucinación (limitado al ser un clasificador) ni comportamiento en idiomas distintos del inglés.
- El conjunto de etiquetas está fuertemente orientado a identificadores indios (Aadhaar, PAN, GSTIN, IFSC), lo que limita su uso en otros marcos regulatorios.
- La licencia MIT permite uso comercial, pero la ausencia de documentación y las métricas nulas desaconsejan su despliegue en producción sin un reentrenamiento y validación propios.
- No se especifican limitaciones de longitud de contexto en la model card; debe asumirse el límite de 512 tokens de DeBERTa-v3-base y trocear documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vaibhav3311v/deberta-pii-owndlp-checkpoints
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paper de DeBERTa-v3: https://arxiv.org/abs/2111.09543
- Repositorio DeBERTa: https://github.com/microsoft/DeBERTa
