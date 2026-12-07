# obergy/finetuning-sentiment-model-3000-sample

## Resumen

`finetuning-sentiment-model-3000-sample` es un modelo de clasificación de texto (análisis de sentimiento) publicado por el usuario obergy en Hugging Face. Se trata de un ajuste fino (fine-tuning) de `distilbert-base-uncased`, la versión destilada de BERT que reduce el tamaño del modelo original aproximadamente en un 40 % manteniendo en torno al 97 % de su rendimiento en tareas de comprensión del lenguaje.

El modelo resuelve una tarea acotada: clasificar texto en categorías de sentimiento. Con 66.955.010 parámetros totales y un repositorio de 1,1 GB en formato safetensors, está pensado para inferencia ligera y despliegues de bajo coste. El autor declara métricas de evaluación razonables (accuracy 0,8533, F1 0,8472), aunque no documenta el conjunto de datos de entrenamiento ni el número de etiquetas.

Su relevancia es limitada pero práctica: sirve como ejemplo reproducible de fine-tuning con la librería Transformers y como base para experimentos de clasificación de sentimiento en inglés. No es un modelo de propósito general ni compite con modelos generativos; su utilidad reside en la simplicidad y el bajo coste de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (DistilBERT base admite 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion via librerias externas) |
| Idiomas soportados | no disponibles (modelo base entrenado en ingles, `uncased`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en DistilBERT, un transformer encoder de 6 capas y 66 millones de parámetros obtenido mediante destilación de conocimiento a partir de BERT-base. La arquitectura es la estándar de clasificación: el encoder produce representaciones contextuales y una cabeza de clasificación lineal las proyecta a las etiquetas de sentimiento.

El ajuste fino se realizó con los siguientes hiperparámetros declarados por el autor: learning rate de 2e-05, batch size de entrenamiento y evaluación de 16, semilla 42, optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-08, scheduler lineal y 2 épocas. No se especifica el dataset de entrenamiento (la model card indica "unknown dataset"), ni el número de tokens, ni si hubo técnicas de alineación como RLHF o DPO. Las versiones de framework declaradas son Transformers 5.22.1, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3.

## Capacidades

- Clasificación de texto para análisis de sentimiento (tarea `text-classification`).
- Inferencia rápida y de bajo coste gracias al tamaño reducido del encoder.
- Compatible con la pipeline de Transformers y con Text Embeddings Inference (tag `text-embeddings-inference`).
- Compatible con endpoints gestionados (tag `endpoints_compatible`).
- No dispone de generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas; el modelo base está entrenado en inglés.
- Sin capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Análisis de opiniones en inglés: clasificar reseñas de productos o comentarios de usuarios en positivos y negativos, aprovechando el bajo coste de inferencia de DistilBERT para procesar grandes volúmenes.
- Moderación de contenido ligera: filtrar comentarios con sentimiento claramente negativo en foros o secciones de comentarios, como primera capa antes de revisión humana.
- Monitorización de redes sociales: procesar flujos de menciones en inglés y agregar la polaridad para detectar picos de sentimiento negativo sobre una marca.
- Enrutamiento de tickets de soporte: clasificar el tono de los mensajes entrantes para priorizar clientes insatisfechos en un sistema de atención al cliente.
- Etiquetado de datasets: usar el modelo como anotador automático para preetiquetar corpus de sentimiento antes de una revisión manual, reduciendo el esfuerzo de anotación.
- Prototipado y docencia: servir como ejemplo reproducible de fine-tuning con Transformers y como línea base en experimentos académicos de clasificación de texto.
- Clasificación por lotes en CPU: al tratarse de un encoder de 66 millones de parámetros, puede ejecutarse en CPU para trabajos por lotes sin GPU dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluación (model-index sin entradas adicionales):

| Metrica | Valor |
|---|---|
| Loss | 0,3851 |
| Accuracy | 0,8533 |
| Precision | 0,8133 |
| Recall | 0,8841 |
| F1 | 0,8472 |

No se han publicado resultados de benchmarks adicionales (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 250-300 MB en fp32 (66,9 M de parámetros), aproximadamente 130-150 MB en fp16 y menos de 100 MB en cuantización int8.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; A100, H100 o RTX 4090 son sobredimensionadas para este modelo.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 2060, RTX 3060, etc.) e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: pipeline de Transformers, Text Embeddings Inference (TEI), endpoints de Hugging Face, ONNX Runtime y llama.cpp no aplica (no es un modelo generativo).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamaño del modelo, se espera un throughput alto en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tarea |
|---|---|---|---|---|
| finetuning-sentiment-model-3000-sample | 66,9 M | no disponible (512 en DistilBERT) | apache-2.0 | Clasificación de sentimiento |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 | apache-2.0 | Clasificación de sentimiento |
| roberta-base | 125 M | 512 | mit | Base para clasificación |
| bert-base-uncased | 110 M | 512 | apache-2.0 | Base para clasificación |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, el número de etiquetas ni la composición de los datos, lo que impide evaluar sesgos y generalización.
- Riesgo de alucinación no aplica en sentido estricto (no genera texto), pero sí de clasificaciones erróneas fuera de la distribución de entrenamiento.
- El modelo base está entrenado en inglés (`uncased`); el rendimiento en castellano u otros idiomas no está garantizado.
- La ventana de contexto efectiva no está documentada en la ficha; DistilBERT admite hasta 512 tokens, pero textos más largos deben truncarse.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni documentación de procedencia de los datos de entrenamiento.
- Con solo 58 descargas y 0 likes, el modelo carece de validación comunitaria; las métricas declaradas no han sido verificadas de forma independiente.
- La model card indica explícitamente "More information needed" en descripción, usos previstos y datos de entrenamiento, lo que limita su uso en producción sin evaluación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/obergy/finetuning-sentiment-model-3000-sample
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Documentación de DistilBERT (paper): https://arxiv.org/abs/1910.01108
- Documentación de Transformers: https://huggingface.co/docs/transformers
