# saitejabandaru/truthlens

## Resumen

TruthLens es un modelo de clasificación de texto en inglés especializado en detección de noticias falsas, desarrollado por Sai Teja Bandaru y publicado originalmente en Kaggle antes de su réplica en Hugging Face. Se construye mediante fine-tuning de Microsoft DeBERTa-v3-base sobre el conjunto de datos `clmentbisaillon/fake-and-real-news-dataset`, con el objetivo de clasificar artículos de noticias como reales o falsos.

El modelo cuenta con 141,9 millones de parámetros y una tarea de clasificación binaria de secuencias. Su relevancia radica en que ofrece una solución lista para producción con pesos en safetensors y ONNX, licencia MIT y soporte para `text-embeddings-inference`, lo que facilita su despliegue en infraestructuras existentes.

Es un modelo de tamaño medio, orientado a inferencia eficiente y explicabilidad, adecuado para tareas de moderación de contenido y verificación de información en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3 (transformer con atención disentangled y embeddings mejorados) |
| Parametros totales | 141.896.450 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada; el ejemplo de uso trunca a 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (`model.onnx`, `model.onnx.data`) |

## Arquitectura y entrenamiento

TruthLens se basa en la arquitectura DeBERTa-v3, un transformer encoder que mejora el mecanismo de atención estándar mediante atención disentangled y un esquema de embeddings mejorado. El modelo se ha obtenido por fine-tuning de `microsoft/deberta-v3-base` para una tarea de clasificación binaria de secuencias (`AutoModelForSequenceClassification`).

El entrenamiento se realizó sobre un subconjunto filtrado del dataset de Kaggle `fake-and-real-news-dataset`, que contiene decenas de miles de artículos de noticias reales y falsos agregados de diversas fuentes web. El texto se preprocesó eliminando URL, etiquetas de editor y espacios en exceso, y se pasó a minúsculas, con el fin de que el modelo se centre en el contenido semántico y no en artefactos. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación, ni el número exacto de tokens de entrenamiento.

## Capacidades

- Clasificación binaria de texto: distingue entre noticias reales (`LABEL_0`) y falsas (`LABEL_1`).
- Procesamiento de artículos de noticias en inglés, incluyendo titulares y cuerpos de texto.
- Inferencia en CPU y GPU gracias a los formatos safetensors y ONNX.
- Compatibilidad con la librería `transformers` y con `text-embeddings-inference`.
- Fine-tuning adicional sobre datasets propios (se recomiendan tasas de aprendizaje entre `2e-5` y `5e-5`).
- No se menciona soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Moderación de contenido en plataformas de noticias: el modelo puede clasificar artículos entrantes como reales o falsos antes de su publicación, filtrando desinformación de forma automática.
- Verificación de información en redes sociales: integrado en un pipeline que extrae texto de publicaciones y lo evalúa, permitiendo señalar contenido sospechoso en tiempo real.
- Sistemas de alerta temprana para redacciones: los equipos editoriales pueden usar el modelo para priorizar la revisión humana de artículos con alta probabilidad de ser falsos.
- Investigación en ciencias sociales y estudios de desinformación: el modelo sirve como herramienta de etiquetado automático para analizar grandes corpus de noticias políticas.
- Enriquecimiento de bases de datos de noticias: clasificación por lotes de archivos históricos para construir conjuntos de datos etiquetados y auditables.
- Detección de campañas de desinformación: combinado con agregación de predicciones sobre múltiples artículos de una misma fuente, permite identificar patrones de publicación falsa.
- Despliegue en entornos con recursos limitados: la versión ONNX permite ejecutar la inferencia en CPU, adecuada para servicios con presupuesto de cómputo reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que el modelo alcanzó "accuracy y F1 altamente competitivos" en un conjunto de test hold-out, pero no se proporcionan cifras concretas ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 141,9 millones de parámetros, una inferencia en fp32 requiere aproximadamente 0,6 GB de memoria, y en fp16 alrededor de 0,3 GB (estimación basada en el tamaño de parámetros, no confirmada por el autor).
- GPU recomendadas: no se especifican; el modelo es lo suficientemente pequeño para ejecutarse en GPUs consumer como RTX 3060, RTX 4090 o superiores, así como en A100/H100 para despliegues a gran escala.
- Cabe en GPU consumer: sí, por su tamaño reducido.
- Opciones de despliegue: `transformers`, ONNX Runtime, `text-embeddings-inference`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TruthLens | 141,9 M | No disponible (ejemplo a 512 tokens) | Clasificación binaria de noticias falsas | MIT | Hugging Face, Kaggle |
| microsoft/deberta-v3-base | 184 M (aprox.) | 512 tokens | Modelo base de propósito general | MIT | Hugging Face |
| Modelos de detección de fake news basados en BERT/RoBERTa | No disponible | No disponible | Clasificación binaria | Variable | Hugging Face |

No se dispone de datos comparativos de rendimiento entre TruthLens y alternativas específicas de detección de noticias falsas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se realizó sobre un dataset concreto de noticias políticas y mundiales; el modelo puede mostrar sesgos hacia los dominios y estilos presentes en ese corpus.
- Riesgo de alucinación: al ser un modelo de clasificación, no genera texto, pero puede producir falsos positivos o falsos negativos en artículos con estilo o temática diferentes a los del entrenamiento.
- Limitaciones de contexto o idioma: solo soporta inglés; la longitud máxima de contexto no está documentada explícitamente, aunque el ejemplo de uso trunca a 512 tokens.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución.
- Caveats para producción: no se han publicado métricas de evaluación detalladas ni validación externa; el preprocesado aplicado (minúsculas, eliminación de URL) debe replicarse en inferencia para mantener consistencia; el modelo está orientado a una tarea binaria específica y no debe usarse como verificador de hechos general.

## Enlaces

- Hugging Face: https://huggingface.co/saitejabandaru/truthlens
- Kaggle Models: https://www.kaggle.com/models/saitejabandaruin/truthlens
- DOI: https://doi.org/10.34740/kaggle/m/741176
- ORCID del autor: https://orcid.org/0009-0006-7797-2635
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
