# nicomanet/fda-recall-sorter-ettin-150m

## Resumen

El modelo `fda-recall-sorter-ettin-150m` es un clasificador de texto multi-etiqueta desarrollado por el usuario nicomanet (publicado también bajo el alias mxwashington) que ordena textos de motivos de retirada de alimentos de la FDA en siete categorías de peligro o causa: `allergen`, `pathogen`, `contamination`, `mislabeling`, `processing_failure`, `regulatory_violation` y `other`. Se trata de un ajuste fino del encoder `jhu-clsp/ettin-encoder-150m` del Johns Hopkins University Center for Language and Speech Processing, una arquitectura ModernBERT de aproximadamente 149 millones de parámetros.

El modelo se publica como comparación frente a EmbeddingGemma 2 (271M) en el mismo conjunto de datos, y se presenta explícitamente como una vista previa de investigación, no apta para decisiones de seguridad alimentaria. Resuelve el problema de triaje y categorización automática de retiradas alimentarias, una tarea de clasificación de texto corto y dominio muy específico donde el contexto necesario es reducido (256 tokens).

Es relevante por su tamaño compacto (0,6 GB de repositorio), su licencia MIT y su rendimiento reportado (Micro F1 de 0,9452 y Exact Match del 93,0 % en la clave de test v6), lo que lo hace desplegable en hardware modesto. No obstante, sus etiquetas de entrenamiento son sintéticas, generadas por un modelo docente, y la clave de test tiene anotación asistida por modelo, lo que condiciona la interpretación de sus métricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertModel (encoder transformer) con pooling medio sensible a máscara, Dropout(0.1) y cabeza lineal de 7 salidas |
| Parametros totales | 149.019.655 (149.014.272 de backbone + 7 salidas de cabeza) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | MIT (conserva Copyright (c) 2025 Johns Hopkins University Center for Language and Speech Processing) |
| Formato de pesos | safetensors (repositorio de 0,6 GB, librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es un encoder ModernBERT (`ModernBertModel`, dimensión oculta 768) seguido de un pooling medio que tiene en cuenta la máscara de atención, una capa de Dropout con probabilidad 0,1 y una capa lineal de 768 a 7. El entrenamiento emplea `BCEWithLogitsLoss`, lo que permite clasificación multi-etiqueta con umbral plano de 0,5 por etiqueta; la etiqueta `other` se suprime cuando cualquier etiqueta de peligro supera el umbral, y si ninguna lo alcanza se recurre a la etiqueta de mayor probabilidad.

Los datos de entrenamiento provienen de `FDARecall_train_v2.csv` (7.582 eventos), una versión de la que se eliminaron 73 eventos casi duplicados (211 filas coincidentes con motivos de test tras normalización) para evitar solapamiento con la clave de test v6. Las etiquetas fueron escritas por el modelo docente Kimi K3.1 Pro, no por personas. El split fue estratificado por etiquetas raras en proporción 90/10 (6.824 eventos de entrenamiento y 758 de validación). Se usó AdamW con `lr=5e-5`, `weight_decay=0.01`, schedule coseno con 10 % de warmup lineal, 6 épocas (mejor checkpoint en la época 6), batch size 32, `max_length=256` y autocast `bf16` con pesos maestros en FP32. El entrenamiento se ejecutó en una NVIDIA L4 en Modal durante 209,19 segundos de GPU (3,49 minutos), 3,2 veces más rápido que EmbeddingGemma 2 según el autor. Semilla: 20261203.

## Capacidades

- Clasificación multi-etiqueta de texto corto en siete categorías de peligro o causa de retirada alimentaria.
- Salida de probabilidades por etiqueta con umbral plano de 0,5 y regla de supresión de `other`.
- Procesamiento de motivos de retirada en inglés, con vocabulario propio del dominio FDA (alérgenos, patógenos, contaminación física, fallos de proceso, etc.).
- Manejo de textos de hasta 256 tokens, suficiente para motivos de retirada típicos.
- Inferencia en CPU y GPU; el autor reporta ejecución verificada en CPU de Modal.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- No dispone de modo thinking ni etiquetas think.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Triaje automático de retiradas alimentarias: el modelo clasifica motivos de retirada en categorías de peligro para priorizar la revisión humana, aprovechando su alta precisión en `allergen` (0,9608) y `pathogen` (0,9688).
- Enrutamiento de casos en sistemas de gestión de calidad: las etiquetas predichas pueden dirigir cada retirada al equipo correspondiente (alérgenos, patógenos, etiquetado) en un flujo interno.
- Etiquetado asistido de grandes volúmenes de registros históricos de la FDA: con 149M de parámetros y 0,6 GB, puede procesar lotes en CPU y generar etiquetas preliminares para revisión.
- Filtrado y monitorización de alertas: integrado en un pipeline que consuma comunicaciones de retirada, el modelo puede marcar automáticamente las de categorías de alto riesgo para alerta temprana interna.
- Investigación sobre clasificación de texto en dominio sanitario: sirve como línea base compacta y reproducible (semilla y hiperparámetros documentados) para comparar con modelos mayores como EmbeddingGemma 2.
- Detección de motivos mal etiquetados: al comparar la predicción del modelo con la etiqueta existente en un registro, puede señalar discrepancias para revisión manual, especialmente en `mislabeling` y `other`.
- Generación de datos sintéticos etiquetados: su salida de probabilidades puede usarse para preetiquetar corpus y acelerar la anotación humana en proyectos de seguridad alimentaria.

## Benchmarks y rendimiento

Evaluación final sobre la clave de test v6 (500 eventos, umbral plano de 0,5, nunca usada en entrenamiento ni en selección de umbral):

| Etiqueta / metrica | Soporte test (v6) | Precision | Recall | F1 (Ettin 150M) | F1 docente kimi-k3.1-pro |
|---|---:|---:|---:|---:|---:|
| `allergen` | 196 | 0,9608 | 1,0000 | 0,9800 | 0,9949 |
| `pathogen` | 160 | 0,9688 | 0,9688 | 0,9688 | 0,9907 |
| `contamination` | 84 | 0,9310 | 0,9643 | 0,9474 | 0,9882 |
| `mislabeling` | 48 | 0,9000 | 0,7500 | 0,8182 | 0,8989 |
| `processing_failure` | 12 | 0,8000 | 0,6667 | 0,7273 | 0,9565 |
| `regulatory_violation` | 11 | 1,0000 | 0,7273 | 0,8421 | 1,0000 |
| `other` | 10 | 0,7273 | 0,8000 | 0,7619 | 0,8889 |
| Micro F1 | 521 | 0,9462 | 0,9443 | 0,9452 | 0,9817 |
| Macro F1 | — | — | — | 0,8637 | 0,9597 |
| Exact Match | 500 | — | — | 465/500 (93,0 %) | 486/500 (97,2 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (149M de parámetros), aproximadamente 0,3 GB en bf16/fp16 y menos de 0,2 GB en cuantización de 8 bits; el repositorio completo ocupa 0,6 GB.
- GPU recomendadas: cualquier GPU moderna es suficiente; el autor entrenó en una NVIDIA L4. Funciona en RTX 4090, A100, H100 y GPUs de gama baja.
- Cabe en cualquier GPU de consumo, incluidas GTX 1650, RTX 3060 y superiores, y también en CPU.
- Opciones de despliegue: transformers (versión de referencia), con posibilidad de exportación a ONNX o uso en pipelines de clasificación de texto; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta 209,19 segundos de GPU para 6 épocas de entrenamiento sobre 6.824 eventos en una L4; no se publican cifras de latencia de inferencia. El ejemplo verificado se ejecutó en CPU de Modal.
- Requisitos de software del ejemplo de inferencia: `torch==2.6.0`, `transformers==5.26.0`, `safetensors`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Micro F1 (v6) | Exact Match | Licencia | Disponibilidad |
|---|---|---:|---|---:|---:|---|---|
| Ettin Encoder 150M (este modelo) | 149M | 256 | Clasificación multi-etiqueta FDA | 0,9452 | 93,0 % | MIT | Hugging Face |
| EmbeddingGemma 2 | 271M | no disponible | Clasificación multi-etiqueta FDA (comparación) | no disponible | no disponible | no disponible | no disponible |
| Modelo docente kimi-k3.1-pro | no disponible | no disponible | Etiquetado y clasificación FDA | 0,9817 | 97,2 % | no disponible | Servicio propietario |

El autor menciona EmbeddingGemma 2 (271M) como modelo de comparación entrenado en paralelo, pero no se publican sus métricas finales en la información disponible. El modelo docente Kimi K3.1 Pro supera al clasificador en todas las métricas, con una diferencia de 3,65 puntos de Micro F1 y 4,2 puntos de Exact Match.

## Limitaciones y advertencias

- Vista previa de investigación: el autor indica explícitamente que no debe usarse para decisiones de seguridad alimentaria, determinaciones de cumplimiento ni alertas públicas de retirada.
- Etiquetas de entrenamiento sintéticas generadas por Kimi K3.1 Pro, no por personas, lo que introduce sesgos y errores del docente en el modelo estudiante.
- Clave de test con anotación asistida por modelo (GPT Astra, revisión de Claude y arbitraje de Marcus); 37 de los 500 eventos de test siguen marcados como `unsure=true`.
- Deriva de reglas sin reentrenamiento: las etiquetas de entrenamiento se escribieron antes de las resoluciones 8 a 16, por lo que el modelo aprendió reglas anteriores y no se reentrenó.
- Varianza alta en etiquetas raras: `processing_failure` (12 ejemplos), `regulatory_violation` (11) y `other` (10) tienen pocos casos de test, por lo que sus F1 pueden variar notablemente.
- Riesgo de alucinación y falsos negativos en categorías minoritarias, especialmente `mislabeling` (recall 0,7500) y `processing_failure` (recall 0,6667).
- Limitación de idioma: solo inglés; no se ha validado en otros idiomas.
- Contexto limitado a 256 tokens, insuficiente para documentos largos o motivos de retirada extensos.
- Licencia MIT permite uso comercial, pero conserva el copyright del Johns Hopkins University Center for Language and Speech Processing; conviene revisar el archivo LICENSE incluido.
- Sin datos publicados sobre cuantización, latencia de inferencia ni despliegue en servidores de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nicomanet/fda-recall-sorter-ettin-150m
- Repositorio del autor citado en la model card: `mxwashington/fda-recall-sorter-ettin-150m`
- Modelo en Kaggle: `mwashington4/fda-recall-sorter-ettin-150m`
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-150m
- Johns Hopkins University Center for Language and Speech Processing: no disponible enlace directo en la información proporcionada
- Paper, blog o demo adicionales: no disponible
