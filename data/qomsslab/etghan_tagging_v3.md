# QomSSLab/etghan_tagging_v3

## Resumen

`QomSSLab/etghan_tagging_v3` es un modelo de etiquetado de tokens (*token classification*) obtenido mediante ajuste fino de `FacebookAI/xlm-roberta-large`, publicado por el laboratorio QomSSLab. Su tarea es la anotación secuencial de texto en persa (`fa`), presumiblemente orientada a etiquetado morfosintáctico o de entidades, aunque la model card no detalla las etiquetas concretas del esquema.

El modelo cuenta con 558.867.482 parámetros y se distribuye en formato `safetensors` bajo la librería `transformers`, con un tamaño de repositorio de 6,7 GB. Al estar construido sobre XLM-RoBERTa large, hereda un encoder multilingüe con contexto de 512 tokens, adecuado para tareas de clasificación por token más que para generación.

Su relevancia es limitada y muy específica: se trata de un checkpoint de nicho con 24 descargas y sin métricas publicadas. Su acceso está restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de la descarga. No se dispone de información sobre licencia, idiomas declarados ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large) |
| Parametros totales | 558.867.482 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (arquitectura base XLM-RoBERTa: 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (etiqueta de idioma `fa` en los metadatos del Hub) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en `FacebookAI/xlm-roberta-large`, un encoder Transformer de tipo RoBERTa multilingüe con 24 capas y 558,9 millones de parámetros. Sobre esta base se ha realizado un ajuste fino supervisado para clasificación de tokens (`token-classification`), es decir, se asigna una etiqueta a cada token de la secuencia de entrada.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens utilizados, la composición del corpus, el esquema de etiquetas ni si hubo técnicas de regularización o aumento de datos. Tampoco se documenta ninguna innovación técnica adicional más allá del ajuste fino estándar del encoder.

## Capacidades

- Etiquetado de tokens (*token classification*) sobre texto en persa, según la etiqueta de idioma `fa` de los metadatos.
- Clasificación por token adecuada para tareas como reconocimiento de entidades nombradas (NER), etiquetado morfosintáctico (POS tagging) o chunking, aunque el esquema exacto no está documentado.
- Representaciones contextuales multilingües heredadas de XLM-RoBERTa large.
- No es un modelo generativo: no produce texto libre.
- No dispone de soporte documentado de *tool calling*, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe no confirmada: los metadatos solo indican `fa`.

## Casos de uso

- Reconocimiento de entidades nombradas en persa: el modelo puede etiquetar secuencias de texto y extraer personas, organizaciones o lugares si el ajuste fino se orientó a NER, integrándose en pipelines de extracción de información.
- Etiquetado morfosintáctico (POS tagging): útil para preprocesar corpus en persa en proyectos de lingüística computacional o análisis sintáctico posterior.
- Anonimización de documentos: si el esquema incluye entidades sensibles, puede emplearse para detectar y enmascarar nombres o identificadores en textos antes de su publicación.
- Indexación y búsqueda semántica en persa: las representaciones por token del encoder pueden alimentar sistemas de recuperación de información o motores de búsqueda especializados.
- Construcción de corpus anotados: como etiquetador automático para preanotar grandes volúmenes de texto que luego se revisan manualmente.
- Clasificación de segmentos en pipelines de procesamiento de lenguaje natural: por ejemplo, detección de términos clave o etiquetado de dominios en documentos administrativos en persa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 2,2 GB solo de pesos, más overhead de activaciones; en fp16/bf16 alrededor de 1,1 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en fp16; A100, H100 o RTX 4090 son sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: `transformers` (pipeline de `token-classification`), servidores de inferencia compatibles con `transformers` y exportación a ONNX; no se documenta soporte GGUF ni llama.cpp al no ser un modelo generativo.
- Latencia y throughput: no disponibles.
- Nota: el repositorio ocupa 6,7 GB, lo que sugiere la presencia de múltiples checkpoints o ficheros adicionales además de los pesos principales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QomSSLab/etghan_tagging_v3 | 558,9 M | no disponible (base 512) | Token classification (fa) | no disponible | Gated en Hugging Face |
| FacebookAI/xlm-roberta-large | 558,9 M | 512 | Encoder multilingüe base | MIT (según el repositorio original) | Pública |
| Otros ajustes de XLM-R large para persa | variable | 512 | Token classification | variable | variable |

La comparación directa con alternativas específicas para persa no está disponible en la información proporcionada. El modelo base XLM-RoBERTa large es el referente natural, con la misma arquitectura y número de parámetros, pero sin ajuste específico a la tarea.

## Limitaciones y advertencias

- No se documenta licencia, lo que impide confirmar si el uso comercial está permitido.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- No se publican métricas de evaluación, por lo que no es posible valorar su calidad frente a alternativas.
- El esquema de etiquetas no está documentado, lo que dificulta su integración directa en producción.
- Al ser un modelo de clasificación por token, no genera texto y no sirve para tareas generativas.
- La ventana de contexto está limitada por la arquitectura base (512 tokens en XLM-RoBERTa), lo que restringe el procesamiento de documentos largos sin fragmentación.
- Riesgo de sesgos heredados del corpus de entrenamiento de XLM-RoBERTa y del conjunto de ajuste fino, no evaluado.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de etiquetados incorrectos en dominios no representados en el entrenamiento.
- El bajo número de descargas (24) y la ausencia de documentación sugieren un modelo experimental o de investigación, no validado para producción.

## Enlaces

- Hugging Face: https://huggingface.co/QomSSLab/etghan_tagging_v3
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
