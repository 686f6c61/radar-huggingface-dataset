# nicomanet/fda-recall-sorter-embeddinggemma-2

## Resumen

El modelo `fda-recall-sorter-embeddinggemma-2` es un clasificador de texto multi-etiqueta desarrollado por el usuario nicomanet (con repositorios espejo en Hugging Face y Kaggle) que ordena los motivos de retirada de alimentos de la FDA estadounidense en siete categorías de peligro o causa: alérgeno, patógeno, contaminación, etiquetado incorrecto, fallo de procesamiento, infracción regulatoria y otros. Se construye sobre el backbone `google/embeddinggemma-2` de Google DeepMind, cargado en modo solo texto (con `vision_config=None` y `audio_config=None`), que aporta 271.002.624 parámetros al backbone y 271.008.007 parámetros totales al añadir una cabeza lineal de siete salidas.

La arquitectura es deliberadamente sencilla: el modelo base genera representaciones de dimensión oculta 768, se aplica un pooling de media consciente de la máscara, un `Dropout(0.1)` y una capa `Linear(768, 7)` entrenada con `BCEWithLogitsLoss`. La inferencia usa un umbral plano de 0,5 para todas las etiquetas, con supresión de la etiqueta `other` cuando se activa cualquier etiqueta de peligro y con reserva a la etiqueta de mayor probabilidad si ninguna supera el umbral.

El modelo se publica como vista previa de investigación y el propio autor advierte explícitamente de que no debe emplearse para decisiones de seguridad alimentaria, determinaciones de cumplimiento ni alertas públicas de retirada. Su relevancia actual es la de un experimento reproducible de clasificación multi-etiqueta de bajo coste computacional (666,93 segundos de GPU L4 para el entrenamiento completo) sobre un dominio regulado y con datos escasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `EmbeddingGemma2Model` (solo texto) + pooling de media consciente de máscara + Dropout(0.1) + Linear(768, 7) |
| Parametros totales | 271.008.007 (271.002.624 de backbone + 5.383 de cabeza) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (`max_length=256` en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 (con Gemma Prohibited Use Policy aplicable) |
| Formato de pesos | safetensors (repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-2`, un backbone multimodal de Google DeepMind que aquí se carga en modo exclusivamente textual desactivando las configuraciones de visión y audio. Sobre las representaciones de dimensión 768 se aplica un pooling de media que respeta la máscara de atención, seguido de un dropout del 10% y una capa lineal que proyecta a siete logits, uno por etiqueta. La función de pérdida es `BCEWithLogitsLoss`, adecuada para clasificación multi-etiqueta donde varias categorías pueden activarse simultáneamente.

El entrenamiento se realizó con semilla `20261203` sobre un split estratificado 90/10 por etiquetas raras del conjunto `FDARecall_train_v2.csv` (6.824 eventos de entrenamiento y 758 de validación). Se usó AdamW con `lr=3e-5` y `weight_decay=0.01`, schedule coseno con 10% de warmup lineal, 6 épocas con selección del mejor checkpoint en validación (época 4), batch efectivo de 32 (16 x 2), `max_length=256`, autocast `bf16` con pesos maestros en FP32 y hardware NVIDIA L4 en Modal durante 666,93 segundos de GPU (11,12 minutos). Un detalle técnico relevante es la limpieza de 73 eventos casi duplicados (211 filas coincidentes con motivos del test tras normalización de mayúsculas, espacios y caracteres de control) eliminados de `FDARecall_train_v1.csv` para formar la v2, garantizando cero solapamiento con el test v6.

Las etiquetas de entrenamiento no las escribieron personas: las generó el modelo `kimi-k3.1-pro` sobre 7.582 eventos. La clave de test de 500 eventos fue etiquetada por un modelo (GPT Astra), revisada por Claude y con los casos difíciles arbitrados por una persona (Marcus), quedando 37 de los 500 eventos marcados aún como `unsure=true`. Además, varias reglas de etiquetado se escribieron después de inspeccionar los fallos del test, por lo que las etiquetas de entrenamiento reflejan reglas anteriores a las sentencias 8 a 16 y no se reentrenó el modelo con las reglas actualizadas.

## Capacidades

- Clasificación multi-etiqueta de texto en siete categorías de peligro o causa de retirada alimentaria de la FDA.
- Detección de alérgenos no declarados en descripciones de retirada.
- Identificación de patógenos (por ejemplo, *Listeria monocytogenes*) en motivos de retirada.
- Detección de contaminación física o química (plástico, cuerpos extraños, sustancias).
- Clasificación de etiquetado incorrecto y fallos de procesamiento.
- Identificación de infracciones regulatorias y categoría residual `other`.
- Salida de probabilidades por etiqueta, lo que permite umbrales ajustables por el usuario.
- Procesamiento de texto en inglés exclusivamente.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Triaje automatizado de retiradas alimentarias: el clasificador puede etiquetar automáticamente los motivos de retirada que llegan a un sistema interno de gestión de incidentes, permitiendo enrutar cada caso al equipo de alérgenos, patógenos o etiquetado según la categoría detectada, con una latencia muy baja gracias a sus 271 millones de parámetros.
- Enriquecimiento de bases de datos regulatorias: dado un histórico de retiradas de la FDA, el modelo puede añadir etiquetas de causa a cada registro para facilitar análisis de tendencias por tipo de peligro a lo largo del tiempo, sin necesidad de anotación manual.
- Monitorización de flujos de alertas: integrado en un pipeline que consume comunicados de la FDA, el modelo puede clasificar cada nuevo motivo en milisegundos y disparar alertas internas cuando se detecte `allergen` o `pathogen`, categorías con mayor criticidad.
- Investigación académica en seguridad alimentaria: sirve como línea base reproducible (entrenamiento en 11 minutos sobre una L4) para comparar aproximaciones de clasificación multi-etiqueta en dominios regulados con datos escasos y etiquetas generadas por modelos.
- Filtrado previo en herramientas de análisis de incidentes: el modelo puede pre-etiquetar grandes volúmenes de texto de retiradas antes de una revisión humana, reduciendo el coste de anotación en auditorías internas.
- Prototipado rápido de clasificadores de dominio: al ser un fine-tuning ligero sobre un backbone de embeddings, sirve como plantilla para adaptar la misma arquitectura (pooling + cabeza lineal) a otros dominios regulados con pocos datos etiquetados.
- Generación de datasets sintéticos etiquetados: las probabilidades por etiqueta permiten seleccionar casos de alta confianza para construir conjuntos de entrenamiento o validación en proyectos posteriores.

## Benchmarks y rendimiento

Evaluación final sobre la clave de test v6 (500 eventos, umbral plano de 0,5, nunca usada en entrenamiento ni en selección de umbral):

| Etiqueta / métrica | Soporte test (v6) | Precisión | Recall | F1 (EmbeddingGemma 2, umbral 0,5) | F1 del profesor `kimi-k3.1-pro` (v6) |
|---|---:|---:|---:|---:|---:|
| `allergen` | 196 | 0,9799 | 0,9949 | 0,9873 | 0,9949 |
| `pathogen` | 160 | 0,9748 | 0,9688 | 0,9718 | 0,9907 |
| `contamination` | 84 | 0,9011 | 0,9762 | 0,9371 | 0,9882 |
| `mislabeling` | 48 | 0,8810 | 0,7708 | 0,8222 | 0,8989 |
| `processing_failure` | 12 | 0,7273 | 0,6667 | 0,6957 | 0,9565 |
| `regulatory_violation` | 11 | 1,0000 | 0,8182 | 0,9000 | 1,0000 |
| `other` | 10 | 0,7778 | 0,7000 | 0,7368 | 0,8889 |
| **Micro F1** | **521** | **0,9481** | **0,9463** | **0,9472** | **0,9817** |
| **Macro F1** | | | | **0,8644** | **0,9597** |
| **Exact Match** | **500** | | | **465/500 (93,0%)** | **486/500 (97,2%)** |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo de pesos ocupa 0,6 GB, por lo que en FP32 cabría en aproximadamente 1,1 GB de VRAM (271 millones de parámetros x 4 bytes) más overhead de activaciones; en `bf16` se reduciría a unos 0,55 GB.
- GPU recomendadas: NVIDIA L4 (usada en entrenamiento), A100, H100, RTX 4090, RTX 3090 y cualquier GPU con al menos 2 GB de VRAM libre.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares; también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` (versión 5.26.0 según el ejemplo verificado), con dependencias `torch==2.6.0`, `safetensors`, `sentencepiece` y `protobuf`; también es compatible con endpoints de Hugging Face (tag `endpoints_compatible`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el autor solo reporta el tiempo de entrenamiento (666,93 segundos de GPU L4).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nicomanet/fda-recall-sorter-embeddinggemma-2` | 271 M | no disponible (entrenado a 256) | Clasificación multi-etiqueta de motivos de retirada FDA | apache-2.0 | Hugging Face y Kaggle |
| `kimi-k3.1-pro` (profesor de las etiquetas) | no disponible | no disponible | Etiquetado de motivos de retirada FDA | no disponible | DigitalOcean Serverless Inference |
| `google/embeddinggemma-2` (base) | 271 M (backbone) | no disponible | Embeddings multimodales | apache-2.0 | Hugging Face |

No se dispone de información sobre otros clasificadores especializados de retiradas alimentarias con los que comparar directamente. El profesor `kimi-k3.1-pro` supera al modelo en micro F1 (0,9817 frente a 0,9472) y en exact match (97,2% frente a 93,0%), pero requiere un modelo generativo de mayor tamaño y no está especializado en esta tarea.

## Limitaciones y advertencias

- Vista previa de investigación: el autor indica explícitamente que no debe usarse para decisiones de seguridad alimentaria, determinaciones de cumplimiento ni alertas públicas de retirada.
- Etiquetas de entrenamiento generadas por un modelo (`kimi-k3.1-pro`), no por personas, lo que puede introducir sesgos y errores sistemáticos del profesor.
- La clave de test contiene 37 de 500 eventos marcados como `unsure=true`, lo que añade incertidumbre a las métricas reportadas.
- Reglas de etiquetado escritas después de inspeccionar los fallos del test y sin reentrenamiento posterior: el modelo aprendió reglas anteriores a las sentencias 8 a 16, lo que puede generar deriva entre las etiquetas aprendidas y las reglas actuales.
- Etiquetas raras con muy pocos ejemplos en test (`processing_failure`: 12, `regulatory_violation`: 11, `other`: 10), por lo que sus F1 pueden variar notablemente con pocos eventos.
- Riesgo de alucinación en el sentido de asignar etiquetas de peligro a motivos que no las contienen, especialmente en categorías poco representadas; el umbral plano de 0,5 no está calibrado por etiqueta.
- Solo admite inglés (`language: en`), lo que limita su uso en entornos multilingües.
- Restricciones de licencia: aunque el modelo se distribuye bajo Apache 2.0, el backbone upstream `google/embeddinggemma-2` exige cumplir la Gemma Prohibited Use Policy, que puede restringir ciertos usos comerciales o de alto riesgo.
- El modelo base upstream no incluye un fichero `LICENSE` independiente en su repo de Hugging Face; la licencia se declara en el README y enlaza a la licencia Apache 2.0 de Google.
- No se documentan cuantizaciones ni formatos alternativos a safetensors, lo que limita el despliegue en entornos con restricciones de memoria muy estrictas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nicomanet/fda-recall-sorter-embeddinggemma-2
- Modelo en Kaggle: https://www.kaggle.com/models/mwashington4/fda-recall-sorter-embeddinggemma-2
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Licencia Gemma: https://ai.google.dev/gemma/docs/gemma_4_license
- Política de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
