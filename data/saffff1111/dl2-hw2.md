# saffff1111/dl2-hw2

## Resumen

dl2-hw2 es un modelo de clasificación de tokens (token classification) obtenido mediante fine-tuning de BAAI/bge-small-en-v1.5, un encoder BERT de tipo small publicado originalmente por el Beijing Academy of Artificial Intelligence. Lo desarrolla el usuario saffff1111 y se distribuye en Hugging Face bajo licencia MIT. El modelo resuelve tareas de etiquetado a nivel de token, como reconocimiento de entidades nombradas (NER), etiquetado POS o chunking, partiendo de un backbone ya entrenado para representaciones densas de frases.

El modelo tiene 33.215.625 parámetros y un tamaño de repositorio de 0,3 GB, lo que lo sitúa en la gama de modelos ligeros aptos para inferencia en CPU y GPU de consumo. La model card no documenta el conjunto de datos de entrenamiento ni los idiomas soportados; solo se declaran las métricas de evaluación y los hiperparámetros del entrenamiento, generados automáticamente por el Trainer de Transformers.

Su relevancia es limitada y de carácter práctico: sirve como ejemplo de fine-tuning de un encoder pequeño para etiquetado de secuencias, con métricas de evaluación razonables (F1 de 0,9227 y accuracy de 0,9831 en el conjunto de validación), aunque con escasa documentación sobre el dataset, los idiomas y los casos de uso previstos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (base: BAAI/bge-small-en-v1.5) |
| Parametros totales | 33.215.625 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base bge-small-en-v1.5 admite hasta 512 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización estándar de transformers, no documentada) |
| Idiomas soportados | no disponible (el modelo base está orientado al inglés, pero no se declara en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de BAAI/bge-small-en-v1.5, un encoder BERT de tamaño small (33,2 millones de parámetros) que originalmente se utiliza para generar embeddings de frases. Sobre esa base se ha añadido una cabeza de clasificación de tokens para resolver una tarea de etiquetado de secuencias no especificada. No se documenta la composición del dataset de entrenamiento ni el número de tokens utilizados.

El entrenamiento se realizó con el Trainer de Transformers durante 10 épocas, con un learning rate de 5e-05, batch size de 8 (tanto en entrenamiento como en evaluación), semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, y un scheduler lineal. No se menciona el uso de RLHF, DPO ni ninguna innovación técnica adicional. Las versiones de framework declaradas son Transformers 5.18.0, PyTorch 2.11.0+cu130, Datasets 4.8.5 y Tokenizers 0.23.2.

## Capacidades

- Clasificación de tokens a nivel de secuencia: etiquetado de cada token de entrada con una clase del conjunto definido durante el fine-tuning.
- Aplicable a tareas estándar de token classification como NER, POS tagging o chunking, siempre que el dominio coincida con el dataset de entrenamiento (no documentado).
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el modelo base está orientado al inglés, pero la model card no declara idiomas.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Reconocimiento de entidades nombradas (NER): el modelo puede etiquetar tokens como personas, organizaciones o lugares si el fine-tuning se realizó sobre un corpus de NER; su F1 de 0,9227 en validación sugiere un rendimiento adecuado en el dominio de entrenamiento, aunque este no se documenta.
- Etiquetado POS en pipelines de procesamiento lingüístico: al ser un encoder pequeño, puede integrarse en flujos de preprocesado donde se requiere etiquetar cada token con su categoría gramatical con baja latencia.
- Chunking sintáctico: útil para segmentar oraciones en sintagmas dentro de sistemas de extracción de información o de análisis gramatical.
- Preetiquetado en anotación semiautomática: el modelo puede generar etiquetas preliminares que un humano revise, reduciendo el coste de anotación en proyectos de datos.
- Filtrado y enriquecimiento de datos: clasificar tokens en corpus grandes para enmascarar información sensible (por ejemplo, detección de PII) si el etiquetado entrenado lo contempla.
- Componente en pipelines de búsqueda o RAG: al derivar de un modelo de embeddings, puede combinarse con el backbone original para tareas de recuperación junto con etiquetado, aunque esta integración no está documentada por el autor.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluación (última época, época 10):

| Metrica | Valor |
|---|---|
| Loss | 0,0989 |
| Precision | 0,9140 |
| Recall | 0,9315 |
| F1 | 0,9227 |
| Accuracy | 0,9831 |

Evolución por épocas (extracto):

| Epoca | Validation loss | Precision | Recall | F1 | Accuracy |
|---|---|---|---|---|---|
| 1 | 0,0975 | 0,8637 | 0,9000 | 0,8815 | 0,9770 |
| 5 | 0,0844 | 0,9046 | 0,9283 | 0,9163 | 0,9821 |
| 10 | 0,0989 | 0,9140 | 0,9315 | 0,9227 | 0,9831 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (33,2 M de parámetros, unos 133 MB de pesos); en fp16, alrededor de 66 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe holgadamente en tarjetas de consumo como GTX 1650, RTX 3060, RTX 4090, así como en A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: transformers (pipeline de token-classification), TGI, vLLM (compatible con arquitecturas BERT), ONNX Runtime y llama.cpp no aplica (no es un modelo generativo GGUF).
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo se espera latencia de milisegundos por secuencia en GPU y de decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dl2-hw2 | 33,2 M | no disponible | Token classification | MIT | Hugging Face |
| BAAI/bge-small-en-v1.5 (base) | 33,2 M | 512 tokens (según modelo base) | Embeddings de frases | MIT | Hugging Face |
| bert-base-NER (dslim) | 108 M | 512 tokens | NER en inglés | MIT | Hugging Face |
| distilbert-base-NER | 66 M | 512 tokens | NER en inglés | MIT | Hugging Face |

La comparación con bert-base-NER y distilbert-base-NER es orientativa: son modelos de token classification ampliamente usados, pero no se dispone de métricas comparables en la misma tarea y dataset para dl2-hw2, ya que el corpus de evaluación no está documentado.

## Limitaciones y advertencias

- El dataset de entrenamiento y evaluación no está documentado ("unknown dataset" en la model card), por lo que se desconoce el dominio, los idiomas y las etiquetas reales del modelo.
- Riesgo de sobreajuste: la training loss cae hasta 0,0042 mientras la validation loss se estanca alrededor de 0,09-0,10 desde la época 2, lo que sugiere que el modelo ha memorizado parte del conjunto de entrenamiento.
- Sesgos conocidos: no documentados; al derivar de un modelo entrenado principalmente en inglés, es probable que herede sesgos lingüísticos y culturales de ese corpus, pero no se confirma.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí puede producir etiquetas incorrectas con alta confianza en dominios distintos al de entrenamiento.
- Limitaciones de contexto e idioma: no se declara la longitud máxima de secuencia ni los idiomas soportados; el modelo base está orientado al inglés.
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución con atribución, sin garantías.
- Para producción: la falta de documentación sobre el dataset y las etiquetas hace recomendable validar el modelo en el dominio objetivo antes de desplegarlo; el número de descargas (19) y de likes (0) indica una adopción muy baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saffff1111/dl2-hw2
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
