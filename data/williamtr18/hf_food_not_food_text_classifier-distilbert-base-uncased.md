# williamtr18/hf_food_not_food_text_classifier-distilbert-base-uncased

## Resumen

El modelo `hf_food_not_food_text_classifier-distilbert-base-uncased` es un clasificador de texto binario obtenido mediante fine-tuning de DistilBERT base uncased. Lo publica el usuario williamtr18 en Hugging Face y su propósito, a juzgar por el identificador, es discriminar si un texto está relacionado con comida o no. Se trata de un modelo pequeño y ligero, orientado a tareas de clasificación de secuencias cortas más que a generación de texto libre.

Arquitectura DistilBERT, con 66.955.010 parámetros totales, lo que corresponde a la versión destilada de BERT-base (6 capas, 768 dimensiones ocultas, 12 cabezas de atención) más una cabeza de clasificación de dos etiquetas. La longitud de contexto heredada del modelo base es de 512 tokens. El repositorio ocupa 1,9 GB y los pesos se distribuyen en formato safetensors.

Su relevancia es acotada: se trata de un experimento de fine-tuning con muy pocas descargas (98) y sin documentación sustantiva en la model card. El autor declara una accuracy de 1,0 en el conjunto de evaluación, pero no describe el dataset ni el protocolo de evaluación, por lo que ese resultado debe interpretarse con cautela. Es útil como referencia de un clasificador ligero desplegable en CPU, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT), 6 capas, 768 dim. ocultas, 12 cabezas |
| Parametros totales | 66.955.010 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de distilbert-base-uncased) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantizacion dinamica via PyTorch) |
| Idiomas soportados | no disponible (el modelo base es uncased en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Etiquetas de salida | 2 clases (food / not food, segun el identificador) |
| Tamano del repositorio | 1,9 GB |
| Libreria | transformers (compatible con text-embeddings-inference y endpoints) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un encoder transformer destilado de BERT-base que conserva el 97 % del rendimiento de BERT en GLUE con un 40 % menos de parámetros y un 60 % más de velocidad. Sobre esa base se ha añadido una cabeza de clasificación de secuencia con dos etiquetas y se ha realizado un fine-tuning supervisado.

Los hiperparámetros declarados son: learning rate 1e-4, batch de entrenamiento y evaluación de 32, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal y 10 épocas. El entrenamiento se completó en 70 pasos, lo que implica un dataset muy reducido (aproximadamente 224 ejemplos de entrenamiento con batch 32). No se documenta la composición del dataset, ni si hubo aumentación de datos, ni el tamaño del conjunto de evaluación. La pérdida de validación final fue de 0,0006 y la accuracy declarada de 1,0. No consta RLHF, DPO ni ninguna innovación técnica adicional; el modelo se generó con el `Trainer` de Transformers (versión 5.17.0) y PyTorch 2.14.0.

## Capacidades

- Clasificación de texto binaria: asigna una de dos etiquetas a una secuencia de entrada (presumiblemente "comida" frente a "no comida").
- Procesamiento de secuencias de hasta 512 tokens, suficiente para frases, titulares, descripciones de producto o reseñas cortas.
- Inferencia rápida en CPU y GPU de gama baja gracias a sus 67 M de parámetros.
- Compatible con pipelines de `transformers` (`text-classification`) y con text-embeddings-inference.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe: no disponible; el modelo base es uncased y entrenado principalmente en inglés.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Filtrado de reseñas gastronómicas: clasificar comentarios de usuarios como relacionados con comida o no, para enrutarlos al módulo de análisis de sentimiento gastronómico o descartarlos.
- Moderación de catálogos de e-commerce: etiquetar títulos y descripciones de productos para separar artículos alimentarios del resto del inventario antes de aplicar reglas de categoría.
- Enrutamiento en atención al cliente: detectar si la consulta de un usuario trata sobre pedidos de comida y derivarla al equipo correspondiente, con latencia de milisegundos en CPU.
- Preprocesado de datasets: limpiar corpus web o de redes sociales eliminando entradas no relacionadas con alimentación antes de entrenar modelos mayores.
- Clasificación de titulares y noticias: separar piezas periodísticas de temática food de otras secciones en un agregador o pipeline de recomendación.
- Prototipado rápido y pruebas de concepto: servir como baseline ligero en un endpoint de Hugging Face Inference o en un contenedor pequeño sin GPU, dado su tamaño reducido.
- Etiquetado asistido en anotación humana: preetiquetar grandes volúmenes de texto para que los anotadores solo revisen los casos dudosos, reduciendo el coste de anotación.

## Benchmarks y rendimiento

El autor declara los siguientes resultados en el conjunto de evaluación, sin especificar su composición ni tamaño:

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,0006 |
| Accuracy (evaluacion) | 1,0 |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible. El model-index del repositorio está vacío. El resultado de accuracy 1,0 debe considerarse no concluyente al no documentarse el conjunto de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 270 MB para los pesos, más activaciones; cabe holgadamente en cualquier GPU con 1 GB o más.
- En fp16: aproximadamente 135 MB de pesos.
- GPU recomendadas: cualquier GPU consumer (GTX 1050, RTX 2060, RTX 3060, RTX 4090) e incluso CPU. No requiere A100 ni H100.
- Cabe en GPU consumer y en CPU sin problemas; el cuello de botella es el throughput, no la memoria.
- Opciones de despliegue: `transformers` pipeline, text-embeddings-inference, Hugging Face Inference Endpoints, ONNX Runtime, TorchScript y cuantización dinámica de PyTorch.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño del modelo se espera un throughput de cientos a miles de secuencias por segundo en GPU moderna con batch, y decenas por segundo en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (DistilBERT fine-tuned) | 66,9 M | 512 | Clasificacion binaria food/not food | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | 66,9 M | 512 | Encoder general (masked LM) | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 | Encoder general | Apache 2.0 | Hugging Face |
| ModernBERT-base | 149 M | 8192 | Encoder general | Apache 2.0 | Hugging Face |

La comparación de rendimiento con alternativas no está disponible, ya que no existen métricas publicadas sobre el mismo conjunto de evaluación. Frente a BERT-base, este modelo ofrece un 39 % menos de parámetros a costa de una ligera pérdida de capacidad representacional; frente a ModernBERT, pierde contexto largo (512 frente a 8192 tokens) pero es más ligero.

## Limitaciones y advertencias

- Dataset de entrenamiento no documentado: se desconoce su composición, tamaño, dominio y posibles sesgos, lo que impide evaluar la generalización.
- Accuracy de 1,0 en evaluación con solo 70 pasos de entrenamiento y un conjunto presumiblemente mínimo: alta probabilidad de sobreajuste y de métricas poco representativas.
- Riesgo elevado de falsos positivos y negativos fuera de la distribución de entrenamiento; no se han publicado curvas de calibración ni matrices de confusión.
- Modelo uncased en inglés: no soporta adecuadamente texto en castellano ni otros idiomas, y pierde información de mayúsculas y acentos.
- Ventana de 512 tokens: los textos más largos se truncan, lo que puede eliminar la señal relevante.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Sin documentación sobre sesgos de género, raza o cultura alimentaria; no recomendable para decisiones automatizadas sensibles sin validación adicional.
- El repositorio tiene 0 likes y 98 descargas: no hay evidencia de uso en producción ni de validación por terceros.
- No apto para generación de texto, razonamiento ni tareas fuera de la clasificación binaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/williamtr18/hf_food_not_food_text_classifier-distilbert-base-uncased
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Paper de DistilBERT: https://arxiv.org/abs/1910.01108
- Documentación de DistilBERT en Transformers: https://huggingface.co/docs/transformers/model_doc/distilbert
- Documentación de text-embeddings-inference: https://huggingface.co/docs/text-embeddings-inference
