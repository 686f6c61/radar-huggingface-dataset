# Zouyunlin/Homework

## Resumen

Zouyunlin/Homework es un modelo de clasificación de texto basado en DistilBERT, un transformer encoder destilado de BERT, afinado para la detección de emociones en textos cortos de redes sociales en inglés. Lo desarrolla el usuario Zouyunlin como un trabajo académico (el nombre del repositorio, "Homework", y el identificador interno "distilbert-emotion-hw2" así lo sugieren) y se publica bajo licencia Apache 2.0.

El modelo resuelve una tarea de clasificación multiclase sobre seis emociones (el dataset `emotion` de Hugging Face), partiendo de `distilbert-base-uncased`. Con 66,9 millones de parámetros y una ventana de contexto de 512 tokens, es un modelo pequeño y ligero, adecuado para inferencia en CPU o GPU de gama baja. Su relevancia es limitada: se trata de un experimento formativo con 0 descargas y 0 likes en el Hub, sin benchmarks públicos más allá de las métricas declaradas por el autor en su model card.

Las métricas reportadas por el autor son accuracy 0,9395 y F1 ponderado 0,9394 en validación, y accuracy 0,9205 y F1 ponderado 0,9198 en test, con hiperparámetros lr=2e-05, 3 épocas y batch size 16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT) |
| Parametros totales | 66.958.086 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (valor estandar de DistilBERT; no se indica en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un transformer encoder de 6 capas y 66 millones de parámetros obtenido mediante destilación de conocimiento de BERT-base. Sobre esa base se añade una cabeza de clasificación de secuencia para 6 clases de emoción y se afina con el dataset `emotion` (16.000 ejemplos de entrenamiento, 2.000 de validación y 2.000 de test, según la model card), compuesto por textos cortos de redes sociales en inglés.

El autor reporta una búsqueda de hiperparámetros cuyo mejor resultado fue lr=2e-05, 3 épocas y batch size 16. No se menciona el uso de RLHF, DPO ni técnicas de alineación; es un ajuste supervisado estándar de clasificación. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de texto en 6 clases de emoción sobre textos cortos en inglés (el dataset `emotion` de Hugging Face define las etiquetas: sadness, joy, love, anger, fear y surprise, aunque la model card no las enumera explícitamente).
- Generación de etiquetas de emoción con puntuaciones de confianza mediante `pipeline("text-classification", top_k=None)`.
- Procesamiento de secuencias de hasta 512 tokens.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües: solo inglés.
- No dispone de modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Moderación de comentarios en redes sociales: clasificar mensajes cortos en inglés por emoción para priorizar revisiones humanas en casos de ira o miedo, aprovechando su tamaño reducido (67 M de parámetros) para procesar grandes volúmenes en CPU.
- Análisis de sentimiento y emoción en encuestas abiertas: etiquetar respuestas cortas de clientes en inglés para agregar tendencias emocionales por producto o campaña.
- Enrutamiento de tickets de soporte: asignar automáticamente tickets con carga emocional negativa a agentes senior, usando la etiqueta de emoción como señal de prioridad.
- Monitorización de reputación de marca: procesar menciones en redes sociales en inglés y detectar picos de emociones negativas (anger, fear) para alertar al equipo de comunicación.
- Filtrado previo en pipelines de datos: etiquetar corpus de texto corto en inglés antes de entrenar modelos mayores, por ejemplo para equilibrar clases emocionales en un dataset de entrenamiento.
- Investigación académica y docencia: servir como línea base reproducible de clasificación de emociones con DistilBERT, dado que el repositorio incluye hiperparámetros y métricas de validación y test.
- Detección de contenido potencialmente dañino: combinar la etiqueta de anger o fear con reglas heurísticas para marcar mensajes que requieran revisión adicional.

## Benchmarks y rendimiento

| Conjunto | Accuracy | F1 ponderado |
|---|---|---|
| Validación (2.000 ejemplos) | 0,9395 | 0,9394 |
| Test (2.000 ejemplos) | 0,9205 | 0,9198 |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible. Las únicas métricas son las declaradas por el autor en la model card sobre el dataset `emotion`.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 270 MB para los pesos (66,9 M de parámetros × 4 bytes) más overhead de activaciones; en FP16 alrededor de 135 MB.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4090, e incluso en CPU con latencias de milisegundos por muestra para textos cortos.
- GPU recomendadas para producción de alto throughput: T4, L4 o A10G son suficientes; no requiere A100 ni H100.
- Opciones de despliegue: `transformers` con `pipeline`, TorchServe, ONNX Runtime, o exportación a GGUF para llama.cpp (aunque no se documenta soporte oficial en el repositorio).
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un modelo de 67 M de parámetros en GPU moderna se espera un throughput de miles de muestras por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zouyunlin/Homework | 66,9 M | 512 | Clasificación de emoción (6 clases, inglés) | Apache 2.0 | Hugging Face (0 descargas) |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 | Análisis de sentimiento binario (inglés) | Apache 2.0 | Hugging Face (oficial) |
| bhadresh-savani/distilbert-base-uncased-emotion | 66,9 M | 512 | Clasificación de emoción (6 clases, inglés) | Apache 2.0 | Hugging Face (muy descargado) |
| j-hartmann/emotion-english-distilroberta-base | 82 M | 512 | Clasificación de emoción (7 clases, inglés) | MIT | Hugging Face (muy descargado) |

La comparativa se basa en modelos conocidos de la misma categoría; no se dispone de datos de benchmarks cruzados en la información proporcionada. El modelo de Zouyunlin comparte arquitectura y tamaño con `distilbert-base-uncased-emotion`, pero carece de tracción comunitaria (0 descargas, 0 likes) y de validación externa.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre textos de redes sociales en inglés, puede heredar sesgos demográficos y culturales del dataset `emotion`; no se documenta ningún análisis de sesgo.
- Riesgo de alucinación: bajo en sentido estricto (es un clasificador, no genera texto), pero puede asignar etiquetas con alta confianza a entradas fuera de dominio.
- Limitaciones de contexto e idioma: solo inglés y máximo 512 tokens; textos más largos se truncan. No es adecuado para otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base DistilBERT también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Caveats para producción: el modelo es un experimento académico con 0 descargas y 0 likes, sin mantenimiento documentado ni evaluación externa; las métricas solo provienen del autor. No se recomienda su uso en producción sin validación propia sobre el dominio objetivo.
- No se documentan los nombres exactos de las 6 etiquetas de emoción en la model card; habría que inspeccionar `config.json` para confirmarlas.
- El repositorio ocupa 0,5 GB, lo que sugiere la presencia de checkpoints intermedios o ficheros adicionales no descritos.

## Enlaces

- Hugging Face: https://huggingface.co/Zouyunlin/Homework
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset `emotion`: https://huggingface.co/datasets/emotion
