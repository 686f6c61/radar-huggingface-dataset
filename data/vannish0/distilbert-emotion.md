# vannish0/distilbert-emotion

## Resumen

DistilBERT fine-tuned on CARER Twitter emotions es un checkpoint de clasificación de emociones en seis categorías (tristeza, alegría, amor, ira, miedo y sorpresa) obtenido a partir de `distilbert-base-uncased`. Lo desarrolla el usuario vannish0 como parte de un experimento de curso sobre el conjunto de datos CARER, derivado del trabajo de Saravia et al. (EMNLP 2018). El modelo resuelve una tarea acotada y bien definida: asignar una de seis etiquetas emocionales a un tuit en inglés.

Se trata de un modelo encoder-only de 66.958.086 parámetros (aproximadamente 67 millones), con una longitud máxima de secuencia de 128 tokens durante el entrenamiento, lo que lo sitúa en la gama ligera y apta para inferencia en CPU o GPU de consumo. Su relevancia es fundamentalmente práctica: sirve como componente de análisis de sentimiento emocional en pipelines de monitorización de redes sociales, moderación o investigación académica, no como modelo generativo de propósito general.

El repositorio es de pequeño tamaño (0,3 GB), no acumula descargas ni likes en el momento de la consulta y no declara licencia ni idiomas soportados de forma explícita, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (DistilBERT, destilación de BERT-base) |
| Parametros totales | 66.958.086 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización dinámica de PyTorch, aunque no documentada) |
| Idiomas soportados | inglés (implícito en el dataset de tuits; no declarado formalmente) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un transformer encoder-only de 6 capas y 66 millones de parámetros obtenido por destilación de BERT-base. Sobre esa base se aplica un fine-tuning de clasificación con cabeza lineal de 6 salidas. El entrenamiento se realizó durante 2 épocas, con batch size 16, learning rate 5e-5 con decaimiento lineal y 10 % de warm-up, weight decay 0,01, optimizador AdamW y longitud máxima de secuencia de 128 tokens, sobre una GPU Apple M5 mediante PyTorch MPS.

Los datos proceden de `dair-ai/emotion` (16.000 tuits de entrenamiento, 2.000 de validación y 2.000 de test), derivado del corpus CARER. No se documenta uso de RLHF, DPO ni técnicas de aumentación de datos. La innovación técnica es mínima: se trata de un fine-tuning estándar de clasificación, sin decodificación especulativa ni mecanismos de atención lineal. El autor reporta que un baseline de regresión logística sobre vectores [CLS] congelados alcanza 63,4 % de accuracy, frente al 94-95 % aproximado del modelo ajustado.

## Capacidades

- Clasificación de texto en seis emociones: `0 = sadness`, `1 = joy`, `2 = love`, `3 = anger`, `4 = fear`, `5 = surprise`.
- Inferencia sobre textos cortos en inglés, típicamente tuits de menos de 128 tokens.
- Integración directa con la pipeline `text-classification` de Hugging Face Transformers.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- Capacidad multilingüe no declarada; el entrenamiento es monolingüe en inglés.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Monitorización de sentimiento en redes sociales: clasificar en tiempo real grandes volúmenes de tuits en inglés para detectar picos de ira, miedo o alegría asociados a eventos concretos; el modelo es lo bastante ligero para procesar lotes en CPU.
- Moderación de comunidades: etiquetar mensajes cortos de foros o chats con una emoción dominante para priorizar revisiones humanas en casos de ira o tristeza extrema.
- Investigación en psicología computacional: analizar corpus de texto informal en inglés con una taxonomía emocional de seis clases y comparar distribuciones entre poblaciones o periodos.
- Enriquecimiento de datasets: añadir una columna de emoción a un corpus de tuits antes de entrenar otros modelos o de construir dashboards analíticos.
- Filtrado previo en pipelines de atención al cliente: descartar o escalar mensajes con carga emocional negativa (ira, tristeza) antes de que lleguen a un agente humano.
- Docencia y experimentación: servir como ejemplo reproducible de fine-tuning de DistilBERT para clasificación, con hiperparámetros y baseline documentados.
- Análisis de campañas de marketing: medir la reacción emocional agregada a lanzamientos o anuncios a partir de menciones cortas en inglés.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (validación) | no disponible en la información (remite a `experiments/results/best_model_metrics.json`) |
| Macro-F1 (validación) | no disponible en la información (remite al mismo fichero) |
| Weighted-F1 (validación) | no disponible en la información (remite al mismo fichero) |
| Accuracy aproximada reportada en texto | 94-95 % |
| Baseline regresión logística sobre [CLS] | 63,4 % accuracy |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, algo esperable en un modelo de clasificación y no generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,3 GB en fp32 (67 M de parámetros), menos de 0,2 GB en fp16; cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, Apple Silicon (MPS) y cualquier GPU NVIDIA desde una GTX 1050 en adelante. Para lotes grandes, una RTX 3060 o superior es más que suficiente.
- Cabe en GPU de consumo: sí, en todas las gamas actuales, incluidas integradas.
- Opciones de despliegue: pipeline de Transformers, TorchScript, ONNX Runtime, TGI (soporte limitado para encoder-only), así como exportación a llama.cpp no aplicable por no ser un modelo generativo.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamaño, se espera del orden de milisegundos por muestra en CPU y sub-milisegundo en GPU para lotes pequeños, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vannish0/distilbert-emotion | 66,9 M | 128 tokens | Clasificación de 6 emociones (inglés) | no disponible | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | ~67 M | 512 tokens | Análisis de sentimiento binario | Apache 2.0 | Hugging Face |
| bhadresh-savani/distilbert-base-uncased-emotion | ~67 M | 512 tokens | Clasificación de 6 emociones | no disponible | Hugging Face |
| roberta-base-go_emotions | ~125 M | 512 tokens | Clasificación de 28 emociones | MIT | Hugging Face |

La comparación con `bhadresh-savani/distilbert-base-uncased-emotion` es la más directa: misma base y misma taxonomía de seis emociones, aunque con contexto de 512 tokens y mayor adopción comunitaria. `roberta-base-go_emotions` ofrece una taxonomía más fina (28 emociones) a costa del doble de parámetros. El modelo de la ficha no declara licencia, lo que supone una desventaja frente a alternativas con licencia permisiva.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre tuits en inglés, hereda sesgos de género, edad, origen y registro lingüístico presentes en CARER; no se documenta ningún análisis de sesgo.
- Riesgo de alucinación: no aplica en sentido generativo, pero el modelo puede asignar etiquetas erróneas con alta confianza en textos ambiguos.
- Limitaciones de contexto: 128 tokens; los textos más largos se truncan, perdiendo información relevante.
- Limitaciones de idioma: solo inglés; el rendimiento en castellano u otros idiomas no está evaluado y previsiblemente será deficiente.
- Dependencia de palabras clave emocionales: el propio autor advierte que la negación, el contraste, el sarcasmo, las expresiones idiomáticas y las emociones mixtas pueden confundir al modelo.
- Restricciones de licencia: no se declara licencia, por lo que el uso comercial queda en un limbo legal; conviene contactar con el autor o sustituirlo por una alternativa con licencia explícita.
- Caveat para producción: el autor indica explícitamente que no debe usarse para decisiones clínicas ni de seguridad crítica; además, el modelo se entrenó como experimento de curso, sin validación externa ni test independiente reportado.
- Métricas no verificables: los valores de accuracy, macro-F1 y weighted-F1 remiten a un fichero del repositorio no incluido en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vannish0/distilbert-emotion
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Dataset de entrenamiento: https://huggingface.co/datasets/dair-ai/emotion
- Paper de CARER (Saravia et al., EMNLP 2018): no disponible en la información proporcionada
- Repositorio o demo adicional: no disponible en la información proporcionada
