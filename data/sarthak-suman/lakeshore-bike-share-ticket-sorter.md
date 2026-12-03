# Sarthak-suman/lakeshore-bike-share-ticket-sorter

## Resumen

Lakeshore Bike Share Ticket Sorter es un modelo de clasificación de texto en inglés obtenido mediante ajuste fino completo de DistilBERT-base-uncased. Lo desarrolla el usuario Sarthak-suman como prototipo de aula para revisar el enrutamiento de tickets de soporte en un servicio ficticio de bicicletas compartidas. Dada una queja o consulta de un cliente, el modelo devuelve puntuaciones para cuatro categorías de cola: facturación (billing), avería de bicicleta (bike_fault), estación (station) y cuenta (account).

Se trata de un modelo pequeño (66,9 millones de parámetros) con una ventana de contexto heredada de DistilBERT (512 tokens), lo que lo sitúa en el rango de modelos ligeros aptos para CPU y GPUs de consumo. Su relevancia es limitada y muy acotada: sirve como ejemplo docente de comparación entre un clasificador clásico (TF-IDF + regresión logística) y un transformer ajustado, y no como solución lista para producción.

El modelo se entrenó con datos sintéticos generados por un laboratorio (1.200 tickets inventados, de los que solo 300 se usaron para el ajuste fino publicado). La licencia Apache 2.0 permite uso comercial, pero la naturaleza sintética y repetitiva del corpus limita seriamente su generalización a mensajes reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT-base) |
| Parametros totales | 66.956.548 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de DistilBERT-base-uncased) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; compatible con cuantizaciones estándar de PyTorch/ONNX, no documentadas por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificación de texto multietiqueta (4 clases: billing, bike_fault, station, account) |
| Modelo base | distilbert/distilbert-base-uncased |
| Tamaño del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de DistilBERT-base-uncased, un transformer encoder de 6 capas y 66 millones de parámetros destilado de BERT-base. La cabeza de clasificación se sustituye por una capa lineal con cuatro salidas (billing, bike_fault, station, account), entrenada con entropía cruzada sobre etiquetas únicas por ticket.

Los datos proceden de un generador de laboratorio que produjo 1.200 tickets inventados, divididos de forma estratificada fija en 720 de entrenamiento, 240 de validación y 240 de prueba. El modelo publicado se ajustó únicamente sobre una muestra estratificada de 300 tickets de entrenamiento, con semilla 1, tres épocas y tasa de aprendizaje 0,00002. No se documenta uso de RLHF, DPO ni aumentación de datos; el autor advierte que los mensajes sintéticos reutilizan patrones de redacción, lo que reduce la variabilidad lingüística del corpus.

## Capacidades

- Clasificación de texto en inglés en cuatro categorías de soporte: facturación, avería de bicicleta, estación y cuenta.
- Devuelve puntuaciones por clase, pensadas para que un agente humano revise la sugerencia de enrutamiento.
- Entrada de hasta 512 tokens, suficiente para mensajes cortos de atención al cliente.
- No soporta tool calling ni function calling.
- No implementa razonamiento multi-paso ni comportamiento agente.
- No tiene capacidades multimodales (sin visión ni audio).
- No dispone de modo de razonamiento extendido (thinking mode).
- Monolingüe: solo inglés.

## Casos de uso

- Triaje de tickets en un servicio de bicicletas compartidas: el modelo asigna una cola probable (billing, bike_fault, station, account) a cada mensaje entrante, y un agente revisa la sugerencia antes de derivar el caso. Es adecuado por su bajo coste de inferencia y su latencia reducida en CPU.
- Prototipo docente de comparación de clasificadores: permite contrastar en un aula el rendimiento de TF-IDF + regresión logística frente a un transformer ajustado sobre el mismo conjunto de 300 tickets.
- Filtrado previo en un buzón de soporte: clasificar mensajes cortos para priorizar los de avería de bicicleta frente a los administrativos, con revisión humana obligatoria.
- Etiquetado asistido de datos: usar las predicciones como preetiquetas para acelerar la anotación manual de un corpus real de tickets, corrigiendo los errores antes de reentrenar.
- Prueba de concepto de enrutamiento en un chatbot: integrar el modelo como clasificador auxiliar que decide a qué cola derivar una conversación antes de que intervenga un agente.
- Benchmark interno de modelos ligeros: servir como línea base de 66 millones de parámetros para medir coste y precisión frente a clasificadores más grandes en tareas de enrutamiento con pocas clases.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, evaluados sobre los mismos 240 tickets de prueba reservados:

| Método | Precisión en prueba | F1 macro en prueba |
|---|---:|---:|
| Etiqueta mayoritaria | 29,17 % | 0,1129 |
| TF-IDF + regresión logística | 85,83 % | 0,8540 |
| DistilBERT completo | 88,75 % | 0,8856 |

El autor indica además que, promediando tres semillas de validación con 300 tickets de entrenamiento, DistilBERT completo alcanzó un 91,39 % de precisión media y TF-IDF un 86,25 %. No se han publicado resultados en benchmarks estándar (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,3 GB de pesos, más overhead de activaciones y del runtime; cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con latencia de milisegundos por muestra. Cualquier GPU de consumo (GTX 1650, RTX 3060, RTX 4090) es sobrada.
- Cabe en GPU de consumo y en entornos sin GPU (portátiles, contenedores pequeños, funciones serverless).
- Opciones de despliegue: Transformers con PyTorch, ONNX Runtime, TorchScript, o exportación a formatos ligeros; no se documenta soporte específico de vLLM, llama.cpp u Ollama (son runtimes orientados a modelos generativos, no a este clasificador).
- Throughput y latencia: no disponibles de forma oficial; por el tamaño del modelo, se espera un throughput alto en CPU y muy alto en GPU, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Lakeshore Bike Share Ticket Sorter | 66,9 M | 512 | Clasificación de tickets en 4 clases | Apache 2.0 | Hugging Face |
| distilbert-base-uncased (base) | 66,4 M | 512 | Modelo de lenguaje enmascarado, sin cabeza de clasificación | Apache 2.0 | Hugging Face |
| TF-IDF + regresión logística (línea base del autor) | no aplica | no aplica | Clasificación de tickets en 4 clases | no aplica | Implementación propia |
| BERT-base-uncased | 110 M | 512 | Clasificación y tareas NLU en general | Apache 2.0 | Hugging Face |

La comparación directa con clasificadores de tickets reales no está disponible en la información proporcionada. Frente a la línea base TF-IDF, el modelo gana unos 2,9 puntos de precisión en prueba (88,75 % frente a 85,83 %), a costa de un mayor tamaño y de requerir infraestructura de inferencia de transformers.

## Limitaciones y advertencias

- Entrenado con datos sintéticos generados por un laboratorio: los mensajes reutilizan patrones de redacción y el rendimiento sobre tickets reales puede diferir del reportado.
- Solo 300 tickets de entrenamiento en el ajuste fino publicado, lo que limita la cobertura de vocabulario y de casos límite.
- Los mensajes vagos o que tratan dos temas a la vez son difíciles de enrutar, según el propio autor.
- Monolingüe (inglés); no se ha validado en castellano ni en otros idiomas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza; las puntuaciones deben usarse como sugerencia revisable por un agente humano.
- No se documentan evaluaciones de sesgo; al ser un corpus sintético, los sesgos presentes dependen del generador del laboratorio.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- No apto como sistema autónomo de enrutamiento en producción sin validación previa sobre datos reales y sin revisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sarthak-suman/lakeshore-bike-share-ticket-sorter
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Repositorio de referencia encontrado en la búsqueda web (no relacionado con el modelo): https://github.com/pionxzh/chatgpt-exporter
