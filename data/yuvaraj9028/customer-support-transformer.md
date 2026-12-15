# Yuvaraj9028/customer-support-transformer

## Resumen

Yuvaraj9028/customer-support-transformer es un repositorio experimental de clasificación de intenciones para atención al cliente bancaria, publicado por el usuario Yuvaraj9028. No es un modelo único, sino un paquete que incluye dos aproximaciones entrenadas y evaluadas sobre el dataset Banking77: un baseline clásico de TF-IDF con regresión logística y un DistilBERT fine-tuned desde distilbert/distilbert-base-uncased. El objetivo es asignar consultas bancarias en inglés a una de 77 categorías de intención predefinidas (retirada de efectivo rechazada, tipos de cambio, transferencias, transacciones duplicadas, problemas de tarjeta, etc.).

El proyecto es relevante como material didáctico y de investigación: demuestra que, en una tarea de clasificación de texto acotada, un baseline tradicional puede superar a un transformer. En la partición de test oficial de Banking77 (3.080 ejemplos), el modelo TF-IDF + regresión logística obtiene un 88,65 % de F1 macro, frente al 82,93 % del DistilBERT. El repositorio ocupa 0,3 GB e incluye los artefactos de inferencia de ambos modelos, aunque carece de licencia declarada y de código fuente enlazado en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Dos componentes: DistilBERT (transformer encoder, 6 capas) fine-tuned para clasificación de secuencias; y pipeline clásico TF-IDF + regresión logística |
| Parámetros totales | 66 millones (DistilBERT base); el componente TF-IDF + regresión logística no tiene parámetros de red neuronal |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de distilbert-base-uncased) |
| Tipos de cuantización | No disponible (pesos en safetensors en precisión estándar; no se documentan versiones cuantizadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (DistilBERT) y joblib (TF-IDF + regresión logística) |

## Arquitectura y entrenamiento

El componente principal es un DistilBERT (destilación de BERT-base, 6 capas, 66 millones de parámetros) con una cabeza de clasificación de secuencias para 77 clases, fine-tuned sobre PolyAI/banking77. El segundo componente es un baseline clásico: vectorización TF-IDF seguida de regresión logística multiclase. Ambos se entrenaron y evaluaron sobre la misma partición: 10.003 ejemplos de entrenamiento en total, divididos en 9.002 de entrenamiento y 1.001 de validación, con una partición de test oficial de 3.080 ejemplos.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de ajuste adicionales como DPO o RLHF. Tampoco se detallan hiperparámetros de fine-tuning (learning rate, épocas, batch size) ni innovaciones técnicas destacables más allá del propio enfoque comparativo entre ML tradicional y transformer.

## Capacidades

- Clasificación de texto en inglés en 77 categorías de intención bancaria (Banking77).
- Clasificación de consultas de atención al cliente: retirada de efectivo, tipos de cambio, transferencias, transacciones duplicadas, incidencias con tarjetas, etc.
- Inferencia mediante la librería transformers (pipeline text-classification) para el componente DistilBERT.
- Inferencia mediante joblib para el componente TF-IDF + regresión logística.
- No soporta generación de texto, razonamiento multi-paso, tool calling, function calling ni uso como agente.
- No dispone de capacidades multimodales (visión, audio) ni de modo de razonamiento explícito.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Enrutamiento de tickets de soporte bancario: clasificar cada consulta entrante en una de las 77 intenciones para dirigirla al equipo o flujo adecuado; el modelo TF-IDF + regresión logística ofrece el mejor F1 macro (88,65 %) en la partición de test y un coste de inferencia muy bajo.
- Investigación educativa sobre clasificación de texto: comparar un baseline clásico con un transformer fine-tuned en la misma tarea y partición, usando los resultados publicados como referencia reproducible.
- Detección de intenciones frecuentes en chats de atención al cliente: preprocesar mensajes en inglés y asignar etiquetas para análisis de volumen y tendencias por tipo de consulta.
- Filtrado y priorización de consultas: identificar intenciones críticas (por ejemplo, transferencias o transacciones duplicadas) para escalarlas antes en la cola de atención, siempre con revisión humana posterior.
- Prototipado de asistentes conversacionales: usar la intención clasificada como primer paso de un pipeline de diálogo que seleccione respuestas o acciones predefinidas.
- Evaluación de modelos en entornos con recursos limitados: el componente TF-IDF + regresión logística permite desplegar clasificación de intenciones sin GPU y con latencia mínima, útil como línea base en producción o en entornos embebidos.
- Análisis de calidad y auditoría de clasificadores: emplear las métricas publicadas (accuracy, precisión, recall y F1 macro y ponderado) como referencia para calibrar expectativas antes de adoptar un transformer en tareas acotadas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre la partición de test oficial de Banking77 (3.080 ejemplos):

| Métrica | TF-IDF + regresión logística | DistilBERT |
|---|---:|---:|
| Accuracy | 88,60 % | 83,83 % |
| Precisión macro | 89,20 % | 83,64 % |
| Recall macro | 88,60 % | 83,83 % |
| F1 macro | 88,65 % | 82,93 % |
| F1 ponderado | 88,65 % | 82,93 % |

El propio autor señala que estos resultados no deben interpretarse como rendimiento en producción bancaria real.

## Requisitos de hardware

- VRAM estimada para el componente DistilBERT: aproximadamente 0,3-0,5 GB en FP32 para 66 millones de parámetros, más el overhead de activaciones y tokenizador; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se requieren GPU dedicadas; el modelo funciona en CPU con latencia baja para clasificación de texto corto. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) ofrece margen sobrado.
- El componente TF-IDF + regresión logística se ejecuta en CPU sin requisitos de VRAM apreciables.
- Opciones de despliegue: pipeline de transformers (PyTorch), joblib para el baseline, y exportación a ONNX si se desea optimizar inferencia; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yuvaraj9028/customer-support-transformer (DistilBERT) | 66 M | 512 tokens | Clasificación de intenciones (77 clases) | No disponible | Hugging Face |
| Yuvaraj9028/customer-support-transformer (TF-IDF + regresión logística) | No aplica | No aplica | Clasificación de intenciones (77 clases) | No disponible | Hugging Face |
| distilbert-base-uncased (modelo base) | 66 M | 512 tokens | Representaciones y clasificación general | Apache 2.0 | Hugging Face |
| BERT-base-uncased | 110 M | 512 tokens | Clasificación y representaciones generales | Apache 2.0 | Hugging Face |

No se dispone de comparativas publicadas frente a otros modelos específicos de clasificación de intenciones sobre Banking77 en la información proporcionada.

## Limitaciones y advertencias

- El dataset cubre un conjunto fijo de 77 intenciones; las consultas fuera de esas categorías pueden clasificarse incorrectamente.
- Determinadas peticiones, como bloquear o congelar una tarjeta, pueden etiquetarse mal porque Banking77 no incluye una intención específica para ello.
- Las puntuaciones de confianza no están calibradas como probabilidades; son posibles predicciones erróneas con alta confianza.
- El rendimiento en el test de Banking77 no garantiza el rendimiento en conversaciones bancarias reales.
- Se recomienda revisión humana antes de actuar sobre las predicciones.
- Licencia no disponible: no se especifican condiciones de uso comercial, por lo que debe contactarse con el autor antes de un despliegue productivo.
- El proyecto es experimental y no está destinado a tomar decisiones financieras, ejecutar transacciones ni sustituir a agentes humanos.
- Solo soporta inglés.
- El repositorio no incluye código fuente enlazado en el momento de la consulta; el autor indica que se publicará en GitHub más adelante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yuvaraj9028/customer-support-transformer
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Modelo base DistilBERT: https://huggingface.co/distilbert/distilbert-base-uncased
