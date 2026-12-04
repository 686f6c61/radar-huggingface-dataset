# Sahari15/lakeshore-ticket-sorter

## Resumen

Lakeshore Ticket Sorter es un modelo de clasificación de texto obtenido mediante ajuste fino completo de DistilBERT sobre un conjunto de datos sintético de tickets de soporte de un servicio ficticio de bicicletas compartidas. Lo desarrolla el usuario Sahari15 y se publica como ejemplo didáctico de aula para ilustrar el flujo completo de un clasificador de tickets: generación de datos, entrenamiento, validación y comparación con líneas base. Clasifica cada mensaje en una de cuatro categorías: facturación, avería de bicicleta, incidencias de estación y problemas de cuenta.

El modelo no aporta innovaciones arquitectónicas: es un transformer encoder de tipo DistilBERT, destilado de BERT-base, con 66.956.548 parámetros y una ventana de contexto de 512 tokens, el máximo nativo de la familia BERT. Su relevancia no reside en el rendimiento absoluto, sino en que documenta con rigor metodológico la comparación frente a alternativas simples (TF-IDF con regresión logística, clasificador mayoritario y ajuste solo de la cabeza de clasificación) sobre un mismo conjunto de datos.

El autor lo restringe explícitamente a un uso educativo y no lo aprueba para atención al cliente desatendida ni para tratar datos personales. Está entrenado únicamente en inglés y su licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT-base) |
| Parametros totales | 66.956.548 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (máximo nativo de BERT) |
| Tipos de cuantizacion | no disponible en la model card (formato safetensors compatible con cuantización dinámica a int8 en PyTorch) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificación de texto (4 clases: billing, bike faults, station issues, account issues) |
| Modelo base | distilbert/distilbert-base-uncased |
| Tamaño del repositorio | 0,3 GB |
| Descargas | 26 |
| Fecha de creación | 2026-12-01 |

## Arquitectura y entrenamiento

La arquitectura es DistilBERT: un transformer encoder con 6 capas, 12 cabezas de atención y dimensión oculta de 768, obtenido por destilación de conocimiento de BERT-base. Sobre la representación del token `[CLS]` se añade una cabeza de clasificación lineal con 4 salidas, una por categoría de ticket. El entrenamiento descrito es un ajuste fino completo (todos los pesos actualizados), no un ajuste solo de la cabeza.

Los datos proceden de un generador que produce 1.200 tickets ficticios; el modelo se entrena solo con el subconjunto de entrenamiento y la comparación final se hace con la muestra de entrenamiento más grande estudiada, 300 mensajes. La configuración seleccionada corresponde a la semilla 42 y la época 2. No se documentan en la model card el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron RLHF, DPO u otras técnicas de alineación; en un clasificador de este tipo no son habituales. La innovación metodológica destacable es la evaluación controlada con tres ejecuciones por configuración y la comparación sistemática contra líneas base triviales y clásicas.

## Capacidades

- Clasificación de texto en cuatro categorías cerradas: facturación, avería de bicicleta, incidencia de estación y problema de cuenta.
- Procesamiento de mensajes cortos de soporte en inglés, con una ventana de hasta 512 tokens.
- Inferencia rápida y de bajo coste gracias al tamaño reducido del modelo (67 M de parámetros).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de pensamiento ni de etiquetas think.
- No tiene capacidades de visión, audio ni generación de texto libre.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Clasificación de tickets en un prototipo de mesa de ayuda: el modelo asigna una etiqueta a cada mensaje entrante para enrutarlo al equipo correspondiente, con la salvedad de que solo debe usarse en entornos de prueba con datos ficticios.
- Material docente para enseñar ajuste fino de transformers: sirve como ejemplo reproducible de comparación entre ajuste completo, ajuste de cabeza, TF-IDF con regresión logística y línea base mayoritaria.
- Filtro de primera pasada en un pipeline de triaje: dado su bajo coste computacional, puede etiquetar grandes volúmenes de mensajes cortos antes de una revisión humana.
- Evaluación de técnicas de destilación: permite medir cuánto rinde un modelo destilado frente a alternativas clásicas con pocos datos de entrenamiento (300 ejemplos).
- Generación de datos sintéticos y validación de pipelines: el generador de tickets descrito puede reutilizarse para probar sistemas de clasificación sin exponer datos reales de clientes.
- Referencia para experimentos de reproducibilidad: la semilla 42, la época 2 y las tres ejecuciones por configuración permiten replicar los resultados y estudiar la varianza del entrenamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card. La validación usa 300 tickets de entrenamiento y tres ejecuciones por método; el test retenido consta de 240 tickets.

| Metodo | Tamano de entrenamiento | Ejecuciones | Precision media de validacion | Rango min-max |
|---|---:|---:|---:|---:|
| DistilBERT ajuste fino completo | 300 | 3 | 89,58% | 88,75% - 90,42% |
| DistilBERT solo cabeza | 300 | 3 | 73,47% | 70,42% - 78,75% |
| Mayoritario | 300 | 3 | 29,17% | 29,17% - 29,17% |
| TF-IDF + regresion logistica | 300 | 3 | 86,25% | 85,83% - 86,67% |

| Metodo (test retenido, 240 tickets) | Precision | F1 macro |
|---|---:|---:|
| DistilBERT seleccionado | 91,25% | 0,914 |
| Mayoritario | 28,75% | 0,112 |
| TF-IDF + regresion logistica | 87,08% | 0,871 |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB de pesos (67 M de parámetros × 4 bytes), más overhead de activaciones y del runtime; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- En fp16 o int8 la huella se reduce a unos 135 MB o 67 MB respectivamente, sin necesidad de GPU dedicada.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) e incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer y en CPU; el cuello de botella es el throughput, no la memoria.
- Opciones de despliegue: Transformers con PyTorch, pipeline de Hugging Face, ONNX Runtime, TorchScript, FastAPI con batching, o llama.cpp no aplica (no hay pesos GGUF publicados).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en lotes, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Lakeshore Ticket Sorter (este) | 66,9 M | 512 | Clasificación de tickets (4 clases) | Apache 2.0 | Hugging Face, 26 descargas |
| DistilBERT base uncased | 66,9 M | 512 | Modelo base general | Apache 2.0 | Hugging Face, ampliamente usado |
| BERT-base uncased | 110 M | 512 | Modelo base general | Apache 2.0 | Hugging Face, ampliamente usado |
| TF-IDF + regresión logística (línea base del propio autor) | no aplica | no aplica | Clasificación de tickets | no aplica | reproducible con scikit-learn |

Frente a DistilBERT base, este modelo aporta la cabeza de clasificación ajustada y los resultados documentados, pero pierde generalidad. Frente a BERT-base, es un 39% más pequeño y más rápido, a costa de cierta precisión en tareas generales. Frente a la línea base TF-IDF, mejora la precisión en test de 87,08% a 91,25% y el F1 macro de 0,871 a 0,914, con un coste computacional mayor.

## Limitaciones y advertencias

- El autor indica explícitamente que no está aprobado para atención al cliente desatendida ni para tratar datos personales.
- El entrenamiento usa datos sintéticos generados automáticamente: el generador repite formulaciones y etiqueta los mensajes con dos temas según el primero, lo que puede introducir sesgos sistemáticos.
- Algunos mensajes del conjunto no contienen pistas útiles para la clasificación; los mensajes confusos o vagos deben derivarse a una persona.
- Los clientes reales escriben de forma muy distinta a los datos sintéticos, por lo que el rendimiento en producción puede degradarse respecto al 91,25% del test.
- Solo admite inglés; no hay soporte multilingüe.
- Ventana de contexto de 512 tokens: los mensajes más largos se truncan.
- Riesgo de alucinación no aplica en sentido estricto (es un clasificador, no un generador), pero sí existe riesgo de clasificación errónea con alta confianza en entradas fuera de distribución.
- El modelo tiene 26 descargas y 0 likes: no hay evidencia de uso en producción ni de validación externa.
- Licencia Apache 2.0: permite uso comercial, pero el autor desaconseja el uso desatendido; conviene respetar esa advertencia en cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sahari15/lakeshore-ticket-sorter
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
