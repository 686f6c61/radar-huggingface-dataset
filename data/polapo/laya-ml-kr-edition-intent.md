# polapo/laya-ml-kr-edition-intent

## Resumen

laya-ml-kr-edition-intent es un modelo de clasificación de texto obtenido por fine-tuning del modelo base convaiinnovations/laya-multilingual, publicado por el usuario polapo bajo licencia Apache-2.0. Su tarea es muy concreta: clasificar preguntas sobre la KR Notation Guide (una guía de notación de Go) según si piden comparar sus ediciones de 2022 y 2026, y de qué manera. La salida es una etiqueta entre cinco posibles: none, added, removed, changed o differ.

El modelo tiene 321.908.998 parámetros (dato extraído de los pesos en safetensors) y un tamaño de repositorio de 0,7 GB, lo que sugiere pesos en precisión de 16 bits. Los idiomas declarados son coreano (ko) e inglés (en), coherente con el dominio de aplicación: preguntas sobre una guía de notación coreana en un contexto bilingüe.

Es relevante como ejemplo de modelo pequeño y especializado para enrutamiento o clasificación de intenciones dentro de un asistente conversacional sobre documentación técnica. No obstante, su alcance es muy limitado: el entrenamiento se hizo sobre unas 2.300 preguntas sintéticas y no se han publicado benchmarks ni métricas de evaluación en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de convaiinnovations/laya-multilingual; detalles no disponibles) |
| Parametros totales | 321.908.998 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el tamaño del repo sugiere fp16/bf16) |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de convaiinnovations/laya-multilingual, un modelo base multilingüe del que no se detallan en la información disponible ni la arquitectura exacta (número de capas, atención, etc.) ni el volumen de datos de preentrenamiento. Sobre esa base se aplicó un fine-tuning supervisado para una tarea de clasificación con una única pregunta de tipo `choice` denominada `edition`, con cinco opciones: none, added, removed, changed y differ.

El conjunto de entrenamiento consistió en aproximadamente 2.300 preguntas sintéticas. No se indica si hubo RLHF, DPO, aumento de datos adicional ni una partición de validación. La carga del modelo se realiza mediante `laya.load(path, vegaml=False)` y el esquema de la pregunta está documentado en `questions.json`, lo que indica que el modelo se integra en un framework propio (laya) con un formato de entrada estructurado.

## Capacidades

- Clasificación de intenciones: determina si una pregunta sobre la KR Notation Guide solicita comparar las ediciones de 2022 y 2026.
- Clasificación multiclase con cinco etiquetas: none, added, removed, changed, differ.
- Comprensión bilingüe coreano-inglés en el dominio de la notación de Go.
- Integración con el framework laya mediante un esquema de pregunta definido en `questions.json`.
- No se documentan capacidades de generación de texto libre, tool calling, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Enrutamiento de consultas en un asistente sobre documentación de Go: el modelo recibe la pregunta del usuario y decide si debe activar el módulo de comparación de ediciones de la KR Notation Guide y con qué variante (adición, eliminación, cambio o diferencia genérica).
- Desambiguación en un chatbot de soporte documental: permite separar preguntas que comparan ediciones de las que solo consultan una edición concreta, evitando respuestas irrelevantes.
- Preprocesado en pipelines de recuperación aumentada (RAG): la etiqueta de intención puede seleccionar qué fragmentos de la guía recuperar (2022, 2026 o ambos).
- Clasificación por lotes de un corpus de preguntas de usuarios para analítica: permite cuantificar qué proporción de consultas pide comparativas entre ediciones.
- Filtrado previo en sistemas de moderación o triaje: descarta o reetiqueta consultas fuera del ámbito de comparación de ediciones antes de pasarlas a un modelo mayor.
- Componente de un clasificador jerárquico: la salida `edition` se combina con otras preguntas del framework laya para construir una intención completa del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,7 GB en fp16 (tamaño del repositorio) y aproximadamente 0,35 GB en cuantización de 8 bits; una cuantización de 4 bits rondaría los 0,2 GB, aunque no se ofrecen pesos GGUF oficiales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; A100, H100 o RTX 4090 no son necesarias para este tamaño.
- Cabe holgadamente en GPU de consumo (GTX 1650, RTX 3060, RTX 4060, etc.) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: al no publicarse pesos GGUF, la vía natural es PyTorch con Transformers o el cargador propio `laya.load`; llama.cpp u Ollama requerirían conversión previa no documentada. vLLM y TGI son viables si el modelo expone una interfaz estándar de clasificación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laya-ml-kr-edition-intent | 321,9 M | No disponible | Clasificación de intención (5 clases) | Apache-2.0 | Hugging Face |
| convaiinnovations/laya-multilingual (base) | No disponible | No disponible | Modelo multilingüe general | Apache-2.0 | Hugging Face |
| Modelos de clasificación tipo BERT multilingüe | 100-300 M típicamente | 512 tokens típicamente | Clasificación de texto general | Apache-2.0 / MIT | Hugging Face |

No se dispone de datos de rendimiento comparado con alternativas; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Entrenado con unas 2.300 preguntas sintéticas: riesgo elevado de sobreajuste al estilo y vocabulario de esas preguntas y baja generalización a formulaciones reales.
- Dominio extremadamente estrecho: solo cubre preguntas sobre la KR Notation Guide y la comparación entre sus ediciones de 2022 y 2026; fuera de ese ámbito las etiquetas carecen de significado.
- Idiomas limitados a coreano e inglés; no se garantiza comportamiento en castellano ni en otras lenguas.
- No se han publicado métricas de evaluación, matrices de confusión ni particiones de validación, por lo que no es posible estimar la precisión real.
- Riesgo de alucinación de etiqueta: al ser un clasificador, puede asignar una clase con alta confianza ante entradas ambiguas o fuera de distribución.
- Sesgos: no documentados; al derivar de un modelo base multilingüe, puede heredar sesgos de este.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de evaluación hace recomendable validar el modelo con datos propios antes de producción.
- Dependencia del framework laya y del esquema `questions.json`: la integración fuera de ese ecosistema requiere trabajo adicional.
- Fecha de creación del repositorio (2026-11-29) y cero descargas: no hay evidencia de uso ni validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/polapo/laya-ml-kr-edition-intent
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
