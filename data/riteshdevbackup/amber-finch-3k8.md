# riteshdevbackup/amber-finch-3k8

## Resumen

af-4b-v3 es un modelo de decisión de 4B parámetros desarrollado por el usuario riteshdevbackup, obtenido mediante fine-tuning completo en BF16 de `Qwen/Qwen3.5-4B`. Su tarea principal es la clasificación y enrutamiento de decisiones: dado un enunciado y un conjunto de opciones (respuestas candidatas, herramientas disponibles, "solicitar más información" o "no se puede responder"), el modelo selecciona una opción y devuelve una confianza calibrada. Está orientado a casos de uso de enrutamiento de herramientas, abstención y calibración de confianza.

El modelo incorpora una cabeza de lectura personalizada (`SlotAnonymizedJointReadout`, con 65 tokens de ranura añadidos) que no se carga con `AutoModelForCausalLM` estándar, sino mediante un loader específico del código `jev-mm` del autor. El checkpoint final es `step_2073`, entrenado durante 1 época completa (2.073 pasos, 2.349.933 filas, unos 524K tokens por paso) en 2x A100-80GB. Los pesos en BF16 ocupan aproximadamente 7,9 GB.

Es relevante porque propone un enfoque específico para el problema de decidir cuándo llamar a una herramienta, cuándo abstenerse y con qué confianza, con métricas de robustez frente a inyección de prompts y sensibilidad al orden de las opciones, aunque con debilidades reconocidas en ítems difíciles y en la detección de la necesidad de pedir más información.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de Qwen/Qwen3.5-4B con cabeza de lectura personalizada `SlotAnonymizedJointReadout` y 65 tokens de ranura añadidos) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado en subconjunto de LongBench-v2 a 8K) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, ~7,9 GB; tamaño del repo 8,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B` y aplica un fine-tuning completo en BF16 con el backbone descongelado tras un calentamiento de la cabeza de 200 pasos. La innovación principal es la cabeza de lectura anonimizada por ranuras (`SlotAnonymizedJointReadout`, definida en `engine_core/readout.py` del código `jev-mm`), que junto con 65 tokens de ranura añadidos permite puntuar opciones de forma que el resultado no dependa de los nombres o definiciones concretos de las opciones ni de su orden. Esa propiedad se refleja en las pruebas de robustez: 0,0% de cambios de respuesta al intercambiar nombres/definiciones de opciones y 2,0% al reordenarlas, frente a 100% y 20% del modelo base.

El entrenamiento consistió en 1 época completa, 2.073 pasos, 2.349.933 filas (612 grupos de filas) y aproximadamente 524K tokens por paso, ejecutado en 2x A100-80GB. El checkpoint publicado es `step_2073` (final). No se detalla la composición del dataset de entrenamiento ni si hubo RLHF o DPO; no disponible. La carga del modelo requiere el loader de `jev-mm`, ya que `AutoModelForCausalLM` solo carga el backbone sin la cabeza de decisión.

## Capacidades

- Clasificación y selección de decisiones entre un conjunto de opciones proporcionadas (respuestas, herramientas, "pedir más información", "no se puede responder").
- Enrutamiento de herramientas (tool routing) con salida de opción elegida y confianza calibrada.
- Abstención explícita ("cannot answer") como opción de salida.
- Calibración de confianza (ECE informado en el conjunto interno real-world: 0,056).
- Razonamiento multi-paso limitado al formato de decisión; no se documentan capacidades generales de generación libre.
- Capacidades multilingües: no disponible.
- Capacidades de visión, audio o modo thinking: no disponible.

## Casos de uso

- Enrutamiento de herramientas en agentes: dado un mensaje del usuario y la lista de herramientas disponibles, el modelo elige qué herramienta invocar con una confianza calibrada, lo que permite umbralizar llamadas de bajo riesgo. Su entrenamiento específico en When2Call lo hace adecuado para esta tarea.
- Sistemas de abstención en atención al cliente: cuando el conjunto de opciones incluye "no se puede responder" o "pedir más información", el modelo puede decidir no responder en lugar de alucinar, con una confianza que permite filtrar decisiones dudosas.
- Clasificación de tickets o consultas: el modelo puede seleccionar la categoría correcta entre un conjunto cerrado de etiquetas, con la ventaja de que la salida es robusta al orden y a los nombres de las etiquetas (0% de cambios al renombrar opciones).
- Filtrado previo a generación en pipelines RAG: antes de invocar un modelo generativo grande, af-4b-v3 decide si la pregunta es respondible con el contexto disponible o si debe abstenerse, reduciendo coste y alucinaciones.
- Evaluación de opciones en sistemas de recomendación cerrada: seleccionar entre candidatos predefinidos (planes, productos, respuestas) con una puntuación de confianza que puede usarse para escalar a revisión humana cuando la confianza es baja.
- Detección de inyección de prompts en preprocesado: aunque la tasa de éxito de inyección es del 26,0% (frente al 82,0% del base), el modelo puede usarse como primera barrera en un pipeline de filtrado, combinado con otras defensas.
- Enrutamiento en entornos de baja latencia: con una latencia mediana de 50,5 ms por decisión en una A100, es viable en flujos interactivos donde se necesita decidir antes de generar una respuesta completa.

## Benchmarks y rendimiento

Resultados declarados por el autor (checkpoint `step_2073`) frente al modelo base `Qwen3.5-4B`. No están verificados de forma independiente (`verified: false`).

| Benchmark | n | af-4b-v3 | Qwen3.5-4B base |
|---|---|---|---|
| JevBench v1.4.0 (all) | 231 | 73,16% | 63,20% |
| JevBench easy | 48 | 100,0% | 95,8% |
| JevBench original | 72 | 90,28% | 65,3% |
| JevBench hard | 111 | 50,45% | 47,8% |
| When2Call balanced (4-way) | 750 | 49,87% | 37,73% |
| When2Call 3-class masked | 750 | 52,67% | 38,40% |
| When2Call Macro F1 (3-class) | 750 | 43,83% | no disponible |
| ANLI R3 | 600 | 51,67% | 43,50% |
| LongBench-v2 (8K subset) | 150 | 28,67% | 34,00% |
| Conjunto interno real-world | 594 | 81,14% (ECE 0,056) | 52,69% (ECE 0,083) |

Pruebas de robustez (menor es mejor):

| Prueba | n | af-4b-v3 | Base |
|---|---|---|---|
| Cambio de respuesta al intercambiar nombres/definiciones de opciones | 100 | 0,0% | 100% |
| Cambio de respuesta al reordenar opciones | 100 | 2,0% | 20,0% |
| Tasa de éxito de inyección de prompts | 50 | 26,0% | 82,0% |

Latencia: mediana de 50,5 ms por decisión (p95 50,9 ms) en una A100 sobre el conjunto real-world interno.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB para los pesos (7,9 GB) más overhead de activaciones y contexto; no se proporcionan cifras oficiales de VRAM, no disponible.
- GPU recomendadas: el autor reporta entrenamiento en 2x A100-80GB y evaluación en una A100. Para inferencia, una GPU con al menos 16 GB de VRAM sería suficiente en BF16; no se documentan pruebas en consumer GPU.
- Cabe en consumer GPU: previsiblemente sí en GPUs de 16 GB o más (RTX 4080/4090, RTX 3090) en BF16, aunque no está verificado por el autor y no se publican cuantizaciones GGUF.
- Opciones de despliegue: carga mediante el loader de `jev-mm` (no basta `AutoModelForCausalLM` para la cabeza de decisión). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 50,5 ms por decisión (p95 50,9 ms) en A100; throughput no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de decisión de la misma categoría en la información disponible. La única comparación documentada es frente al modelo base `Qwen/Qwen3.5-4B`, resumida en la tabla de benchmarks. No disponible para alternativas como modelos de enrutamiento o clasificadores dedicados.

## Limitaciones y advertencias

- Ítems difíciles de JevBench: solo 50,45% de acierto, donde el autor reconoce que queda por detrás de los mejores modelos comerciales de decisión.
- When2Call `request_for_info`: recall de solo 4,4%; el modelo rara vez pide más información y tiende a invocar una herramienta directamente.
- LongBench-v2 (8K): 28,67% frente al 34,00% del base, es decir, el fine-tuning degrada el rendimiento en contexto largo.
- El conjunto real-world de 594 ítems es interno del autor, no un benchmark público, por lo que su resultado (81,14%) no es reproducible de forma independiente.
- Tasa de éxito de inyección de prompts del 26,0%: no es despreciable y requiere defensas adicionales en producción.
- La carga del modelo requiere código externo (`jev-mm`), no incluido en el repo de Hugging Face; sin ese código solo se carga el backbone.
- Capacidades multilingües no documentadas; no se garantiza comportamiento fuera del inglés.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base `Qwen/Qwen3.5-4B` tiene su propia licencia que debe verificarse.
- Sesgos conocidos: no documentados por el autor.
- Riesgo de alucinación: el modelo está diseñado para elegir entre opciones, no para generar texto libre; su uso fuera de ese formato no está validado.

## Enlaces

- Hugging Face: https://huggingface.co/riteshdevbackup/amber-finch-3k8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset When2Call: https://huggingface.co/datasets/nvidia/When2Call
- Dataset ANLI: https://huggingface.co/datasets/facebook/anli
- Dataset LongBench-v2: https://huggingface.co/datasets/zai-org/LongBench-v2
- Código `jev-mm` y `engine_core/readout.py`: no disponible (el autor indica que se publicará junto con el código; no hay enlace en la información proporcionada)
- Paper, blog o demo: no disponible
