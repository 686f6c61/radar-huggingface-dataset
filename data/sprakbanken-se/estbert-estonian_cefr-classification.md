# sprakbanken-se/estbert-estonian_CEFR-classification

## Resumen

EstBERT-estonian_CEFR-classification es un modelo de clasificación de texto basado en BERT, desarrollado por el grupo Computational SLA de Språkbanken Text (Universidad de Gotemburgo) y publicado por Ricardo Muñoz Sánchez. Su función es asignar un nivel del Marco Común Europeo de Referencia (CEFR) a redacciones escritas en estonio por aprendices de segunda lengua. El modelo se afina a partir de tartuNLP/EstBERT, un BERT específico para estonio, y se entrena siguiendo la metodología descrita en el paper de NLP4CALL 2024.

El modelo cubre únicamente cuatro niveles de la escala (A2, B1, B2 y C1), omitiendo A1 y C2 por falta de datos de entrenamiento suficientes. Con 124,4 millones de parámetros y un tamaño de repositorio de 1,0 GB, es un modelo compacto orientado a tareas de evaluación lingüística asistida, no a evaluación de alto riesgo.

Es relevante en el contexto de la investigación en adquisición de segundas lenguas (SLA computacional) y en el desarrollo de herramientas de retroalimentación para aprendices de estonio, un idioma con recursos limitados. Su licencia es GPL-3.0 según la model card, aunque el campo de licencia de Hugging Face aparece como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) para clasificación de texto |
| Parametros totales | 124.444.420 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | estonio (et) |
| Licencia | GPL-3.0 (segun la model card); campo de licencia en Hugging Face: no disponible |
| Formato de pesos | safetensors |
| Modelo base | tartuNLP/EstBERT |
| Dataset de entrenamiento | UniversalCEFR/elle_et |
| Pipeline | text-classification |
| Tamano del repositorio | 1,0 GB |

## Arquitectura y entrenamiento

El modelo es un BERT afinado para clasificación de secuencias. Parte de tartuNLP/EstBERT, un encoder BERT entrenado específicamente para estonio, y se ajusta sobre la versión UniversalCEFR del corpus ELLE en estonio (UniversalCEFR/elle_et). La tarea es una clasificación multiclase con cuatro etiquetas correspondientes a los niveles A2, B1, B2 y C1 del CEFR.

El procedimiento de entrenamiento sigue el descrito en el paper de Muñoz Sánchez et al. (2024) presentado en NLP4CALL. La model card incluye secciones de detalles de entrenamiento marcadas como pendientes de completar (preprocesamiento, hiperparámetros, datos de test y métricas), por lo que no se dispone de información pública sobre número de tokens de entrenamiento, composición exacta del dataset, uso de técnicas de aumento de datos ni hiperparámetros concretos. No se menciona RLHF ni DPO, algo esperable en un modelo encoder de clasificación.

## Capacidades

- Clasificación de textos escritos en estonio por aprendices en uno de cuatro niveles CEFR: A2, B1, B2 y C1.
- Asignación de una única etiqueta de nivel por documento de entrada.
- Procesamiento de redacciones de aprendices con variedad de temas y formatos, gracias al dataset heterogéneo de entrenamiento.
- Integración con la librería transformers y con text-embeddings-inference (según los tags del repositorio).
- Compatibilidad con endpoints de Hugging Face (tag endpoints_compatible).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: es un clasificador encoder, no un modelo generativo.
- Capacidad multilingüe limitada al estonio; no se documenta soporte para otras lenguas.

## Casos de uso

- Herramientas de retroalimentación para aprendices de estonio: el modelo puede etiquetar automáticamente una redacción con un nivel CEFR aproximado, ofreciendo al estudiante una referencia orientativa sobre su progreso. Es adecuado por su entrenamiento específico en textos de aprendices de estonio.
- Investigación en SLA computacional: permite analizar corpus de redacciones y estudiar la distribución de niveles, la evolución de aprendices o el efecto de la lengua materna, tal como plantea el grupo Computational SLA.
- Prototipos y demos educativas: su tamaño compacto (124 M de parámetros) facilita desplegarlo en entornos docentes o demos interactivas sin infraestructura pesada.
- Filtrado y organización de corpus de aprendices: clasificar grandes colecciones de redacciones por nivel para construir subconjuntos anotados o para tareas de recuperación de material didáctico.
- Evaluación formativa en plataformas de aprendizaje de estonio: integrar el modelo como señal auxiliar (no autoritativa) que oriente al alumno hacia materiales de su nivel.
- Estudio de sesgos por lengua materna: el modelo puede emplearse como instrumento de medida en investigaciones sobre equidad en evaluación automática, dado que el equipo declara estar estudiando este aspecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye las secciones de evaluación y resultados marcadas como pendientes de completar, por lo que no se dispone de métricas (exactitud, F1, MAE, etc.) sobre el conjunto de test.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB para los pesos (124 M de parámetros), más overhead de activaciones y tokenizador; en la práctica, menos de 1 GB.
- VRAM estimada en fp16: alrededor de 0,25 GB para los pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; A100, H100 o RTX 4090 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1060 en adelante, RTX 2060, RTX 3060, RTX 4090, etc.) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (Pipeline de text-classification), text-embeddings-inference, endpoints de Hugging Face. No se documenta soporte explícito para vLLM, llama.cpp u Ollama, que están orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sprakbanken-se/estbert-estonian_CEFR-classification | 124,4 M | no disponible | Clasificación CEFR (A2-C1) en estonio | GPL-3.0 (model card) | Hugging Face |
| tartuNLP/EstBERT | no disponible | no disponible | Encoder BERT para estonio (modelo base) | no disponible | Hugging Face |
| Otros clasificadores CEFR de Språkbanken Text | no disponible | no disponible | Clasificación CEFR en otras lenguas | no disponible | Hugging Face |

No se dispone de información sobre modelos comparables adicionales de la misma categoría (clasificación CEFR en estonio) en la documentación proporcionada.

## Limitaciones y advertencias

- Solo cubre los niveles A2, B1, B2 y C1; no predice A1 ni C2 por falta de datos de entrenamiento.
- Las predicciones deben considerarse ilustrativas, no autoritativas; la model card desaconseja explícitamente su uso en evaluación lingüística real o en decisiones sobre migración, trabajo o educación.
- El rendimiento es relativamente bajo para contextos de alto riesgo, según reconoce el propio autor.
- Sesgos potenciales derivados de la heterogeneidad del dataset de entrenamiento: pueden existir sesgos de tema y formato.
- El impacto de la lengua materna de los autores de las redacciones está en estudio y podría afectar a la equidad de las predicciones.
- Licencia GPL-3.0 según la model card: implica obligaciones de copyleft para uso comercial y redistribución; conviene verificar este punto antes de integrarlo en productos propietarios.
- Solo soporta estonio; no es un modelo multilingüe.
- No es un modelo generativo: no admite instrucciones, tool calling ni conversación.
- La model card está incompleta en varias secciones (entrenamiento, evaluación, impacto ambiental), lo que limita la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/sprakbanken-se/estbert-estonian_CEFR-classification
- Modelo base: https://huggingface.co/tartuNLP/EstBERT
- Dataset: https://huggingface.co/datasets/UniversalCEFR/elle_et
- Paper de referencia: https://aclanthology.org/2024.nlp4call-1.11/
- Grupo Computational SLA: https://spraakbanken.gu.se/en/projects/computational-sla
- Språkbanken Text: https://spraakbanken.gu.se/en
- Perfil del autor: https://huggingface.co/rimusa
- Contacto: ricardo.munoz.sanchez@gu.se, elena.volodina@gu.se
