# Younicorn/pplx-decider-flash-v1.3-ONNX

## Resumen

`pplx-decider-flash-v1.3-ONNX` es una conversión a ONNX del modelo base `perplexity-ai/pplx-decider-flash-v1.3`, publicada por el usuario Younicorn con licencia Apache-2.0. El modelo original es un clasificador de texto multimodal de Perplexity AI, orientado a tareas de decisión y clasificación (pipeline `text-classification`), y esta versión empaqueta grafos ONNX en tres precisiones (fp16, q8f16 y q4) con pesos externos (`*.onnx_data`), de modo que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlos directamente.

La relevancia práctica de esta conversión es el despliegue: permite ejecutar el modelo con ONNX Runtime en GPU CUDA o CPU sin depender de PyTorch, con un tamaño por precisión que va de 4,4 GB (q4) a 8,4 GB (fp16). El repositorio ocupa 22,2 GB en total porque incluye todas las precisiones y los pesos externos asociados. La model card reporta fidelidad (similitud coseno frente al grafo fp32) y puntuaciones por tarea en ocho conjuntos de clasificación.

No se dispone de información sobre el número de parámetros, la arquitectura interna, la longitud de contexto ni los idiomas soportados del modelo base en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `qwen3_5` en los tags; sin detalle en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8f16 (8 bits, computo fp16), q4 (4 bits, computo fp32) |
| Idiomas soportados | no disponible (la model card incluye evaluaciones en en, fr y de) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base `perplexity-ai/pplx-decider-flash-v1.3`. Los tags del repositorio incluyen `qwen3_5`, `multimodal`, `custom-code` y `decider`, lo que sugiere una base de la familia Qwen 3.5 con capacidades multimodales y código personalizado, pero no se detalla el tipo de transformer, el número de capas ni la dimensión de los estados ocultos.

Tampoco se documentan los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) ni innovaciones técnicas del modelo original. Lo que sí documenta esta conversión es el proceso de exportación a ONNX: se generan grafos por componente con nombre `onnx/{component}_{precision}.onnx` y pesos externos adyacentes; el grafo fp32 se usa como referencia de fidelidad pero no se publica. La model card indica que las variantes que perdían calidad o no aportaban nada fueron eliminadas.

## Capacidades

- Clasificación de texto en múltiples tareas: sentimiento, prioridad de tickets, asignación de equipo y detección de toxicidad, según los conjuntos evaluados en la model card.
- Clasificación zero-shot (conjunto `zeroshot-fr` evaluado).
- Capacidad multimodal declarada en los tags (`multimodal`), sin detalle de las modalidades concretas.
- Ejecución mediante ONNX Runtime en Python, C++, C# y transformers.js.
- Soporte de precisión mixta: fp16 y q8f16 para GPU y CPU, q4 para CPU.
- No se documenta soporte de tool calling, agentes, modo de razonamiento ni capacidades multilingües más allá de las evaluaciones en inglés, francés y alemán.

## Casos de uso

- Clasificación de sentimiento en francés: el modelo obtiene entre 79,00 % y 79,67 % en `sentiment-fr` según la precisión, por lo que es adecuado para enrutar reseñas o mensajes de clientes en un pipeline de atención al cliente con ONNX Runtime en CPU (q4) o GPU (fp16/q8f16).
- Detección de toxicidad en inglés y francés: con puntuaciones de 96,00 % a 98,33 % en `toxicity-en` y `toxicity-fr`, sirve como filtro previo a la publicación de comentarios o como capa de moderación en foros y chats.
- Priorización de tickets de soporte en inglés y alemán: las puntuaciones en `tickets-priority-en` (45,33 %–48,00 %) y `tickets-priority-de` (41,67 %–45,67 %) son bajas, por lo que este caso solo es viable como señal auxiliar combinada con reglas o con un modelo de mayor calidad.
- Asignación de tickets a equipos: `tickets-team-en` (28,00 %–29,00 %) y `tickets-team-de` (25,00 %–27,00 %) indican un rendimiento muy limitado; solo cabría usarlo como heurística de segundo nivel tras un filtrado previo.
- Clasificación zero-shot en francés: con 81,00 %–84,00 % en `zeroshot-fr`, permite definir categorías nuevas sin reentrenar, útil para prototipos de taxonomías de contenido.
- Despliegue en entornos sin PyTorch: al estar en ONNX con pesos externos, se integra en servicios C++, C# o aplicaciones web vía transformers.js, lo que facilita la inferencia en el borde o en backends no Python.
- Evaluación comparativa de cuantizaciones: el repositorio incluye las tres precisiones con métricas de fidelidad, lo que permite medir el compromiso calidad/memoria antes de elegir una para producción.

## Benchmarks y rendimiento

La model card proporciona puntuaciones por tarea y precisión (similitud coseno frente al grafo fp32 entre paréntesis no se reporta; se indica que la fidelidad se midió, pero la tabla muestra las puntuaciones de clasificación):

| Tarea | fp16 | q8f16 | q4 |
|---|---|---|---|
| sentiment-fr | 79,33 % | 79,67 % | 79,00 % |
| tickets-priority-de | 41,67 % | 42,00 % | 45,67 % |
| tickets-priority-en | 45,33 % | 45,33 % | 48,00 % |
| tickets-team-de | 26,00 % | 27,00 % | 25,00 % |
| tickets-team-en | 28,67 % | 29,00 % | 28,00 % |
| toxicity-en | 98,33 % | 98,33 % | 97,00 % |
| toxicity-fr | 97,00 % | 97,33 % | 96,00 % |
| zeroshot-fr | 84,00 % | 84,00 % | 81,00 % |

Rendimiento y memoria medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precisión | Tamano | Ejecuta en | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 8.418 MB | GPU, CPU | 7,6 runs/s (GPU) | 9.829 MB |
| q8f16 | 5.071 MB | GPU, CPU | 6,5 runs/s (GPU) | 6.459 MB |
| q4 | 4.447 MB | CPU | 0,082 runs/s | 2.000 MB |

Una "run" se define como una llamada de todos los componentes sobre entradas grabadas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 9.829 MB en fp16, 6.459 MB en q8f16 y 2.000 MB en q4, medidos a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.
- GPU recomendadas: los datos se midieron en una RTX 4070 Ti (12 GB); fp16 y q8f16 caben en GPUs consumer de 8–12 GB. No hay mediciones en A100, H100 ni otras GPUs de datacenter.
- Cabe en GPU consumer: sí, fp16 y q8f16 en tarjetas de 8 GB o más; q4 está pensado para CPU.
- Opciones de despliegue: ONNX Runtime con backend CUDA o CPU; carga directa desde Python, C++, C# y transformers.js.
- Latencia y throughput: 7,6 runs/s en fp16 y 6,5 runs/s en q8f16 sobre RTX 4070 Ti; 0,082 runs/s en q4 sobre i7-8700K. No se reportan latencias por petición.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia interna, las tres precisiones del propio repositorio se comparan así:

| Variante | Tamano | Calidad relativa | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 8.418 MB | referencia | 7,6 runs/s (GPU) | 9.829 MB |
| q8f16 | 5.071 MB | prácticamente idéntica a fp16 | 6,5 runs/s (GPU) | 6.459 MB |
| q4 | 4.447 MB | ligeramente inferior (p. ej., zeroshot-fr 81 % frente a 84 %) | 0,082 runs/s (CPU) | 2.000 MB |

## Limitaciones y advertencias

- El rendimiento en las tareas de tickets es bajo (25 %–48 %), por lo que no debe usarse como clasificador único en producción para esas categorías.
- No se documentan sesgos conocidos, pero el modelo se evaluó solo en inglés, francés y alemán; el comportamiento en otros idiomas es desconocido.
- Riesgo de alucinación no aplica directamente a un clasificador, pero no se documenta calibración de probabilidades ni umbrales recomendados.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y esta conversión dependen de código personalizado (`custom-code`) cuyo comportamiento no se detalla.
- La model card advierte de que la memoria medida corresponde a carga ligera; en producción con lotes grandes o el pool por defecto de ONNX Runtime el consumo será mayor.
- El repositorio de 22,2 GB incluye todas las precisiones; descargar solo la variante necesaria requiere seleccionar archivos concretos.
- No se publica el grafo fp32 de referencia, lo que dificulta reproducir las mediciones de fidelidad.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/pplx-decider-flash-v1.3-ONNX
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
