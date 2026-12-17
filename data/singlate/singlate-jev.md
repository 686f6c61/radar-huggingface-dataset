# Singlate/singlate-jev

## Resumen

Singlate JEV v1.0 es un adaptador LoRA de decisión y selección de opciones múltiples construido sobre el backbone de texto Qwen3.5-4B. Lo desarrolla Singlate y resuelve una tarea muy concreta: dado un estado, una pregunta y entre 2 y 16 opciones, devuelve la opción con mayor puntuación junto con una probabilidad para cada opción en el orden de entrada. No es un modelo generativo de chat, sino un cabezal de ranking entrenado para elegir.

La relevancia práctica está en su nicho: sustituye a un LLM generalista en pipelines donde la decisión debe ser determinista, barata y auditable, con salida probabilística calibrada. El release incluye 12.427.280 parámetros entrenados en un safetensors personalizado que combina pesos LoRA de rango 16 y un cabezal lineal de 16 vías, y se carga junto a Qwen3.5-4B mediante un runner propio.

El modelo está orientado exclusivamente al inglés, con ventana efectiva de 4.096 tokens (truncando a los primeros 512 y los últimos 3.584 si se supera). La licencia del adaptador no está declarada; la del modelo base se distribuye en el fichero `BASE_MODEL_LICENSE`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 16 (alpha 32) sobre Qwen3.5-4B + cabezal lineal de 16 vías |
| Parametros totales | 12.427.280 parámetros entrenados (adaptador); backbone Qwen3.5-4B aparte |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (truncado: primeros 512 + últimos 3.584) |
| Tipos de cuantizacion | no disponible; el runner se ha probado con BF16 |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible para el adaptador; licencia del base en `BASE_MODEL_LICENSE` |
| Formato de pesos | safetensors (fichero personalizado con LoRA + cabezal) |

## Arquitectura y entrenamiento

El modelo es un adaptador de decisión sobre el backbone Qwen3.5-4B: pesos LoRA de rango 16 con alpha 32 y un cabezal lineal de 16 salidas que puntúa cada opción. La inferencia requiere cargar el backbone por separado; el runner incluido restaura ambos componentes. La entrada es un JSON con `state`, `question` y `options` (lista de cadenas), y la salida es la opción de mayor puntuación más una probabilidad por opción. Existe un modo opcional de promediado por orden (`--order-average`) que alinea predicciones sobre el orden original, invertido y desplazamientos izquierdo y derecho, usando dos órdenes en preguntas binarias.

El entrenamiento partió de un checkpoint SFT e híbrido basado en Open-Jev. La fase adicional usó 104.208 decisiones procedentes de OpenJevData-140k, ARC-Challenge, OpenBookQA, CommonsenseQA, RACE, conversiones a opción múltiple de GSM8K y ejemplos de replay. Se entrenó durante 2.171 batches en tres RTX A6000 y se seleccionó el paso 1.600 según métricas de desarrollo. La pérdida combinó 75% entropía cruzada supervisada y 25% GRPO con recorte, con 16 acciones muestreadas por grupo.

## Capacidades

- Ranking de opciones múltiples: puntúa entre 2 y 16 opciones y devuelve probabilidades por opción en el orden de entrada.
- Decisión condicionada a estado y pregunta: acepta `state` en texto o JSON, útil para decisiones sobre contexto estructurado.
- Salida probabilística calibrada: permite umbrales de confianza y abstención en producción.
- Promediado por orden: reduce sensibilidad al orden de presentación de las opciones (dos o cuatro pasadas).
- Razonamiento implícito sobre preguntas de sentido común, ciencia y comprensión lectora (ARC, OpenBookQA, CommonsenseQA, RACE).
- Conversión de problemas aritméticos a opción múltiple (GSM8K), no generación de la solución.
- No soporta tool calling, agentes multi-paso ni modo de razonamiento explícito.
- Sin capacidades de visión, audio ni generación libre de texto.

## Casos de uso

- Enrutado de tickets de soporte: el modelo recibe el estado de la conversación y una pregunta de clasificación con 4-8 opciones (categoría, prioridad, equipo) y devuelve la etiqueta con probabilidad, permitiendo escalar automáticamente los casos de baja confianza.
- Evaluación de opciones múltiples en pipelines de QA: puntúa preguntas de exámenes o benchmarks con 2-16 opciones y contexto de hasta 4.096 tokens, con salida auditable por opción.
- Clasificación de documentos con contexto largo: gracias al truncado controlado (512 + 3.584 tokens) puede procesar informes extensos manteniendo el inicio y el final, útil para decidir entre categorías documentales.
- Moderación y política de contenido: selección entre etiquetas discretas de política (permitir, revisar, bloquear) con probabilidades que alimentan un sistema de revisión humana.
- Selección de respuesta en sistemas RAG: dado un contexto recuperado y una pregunta, el modelo elige entre respuestas candidatas generadas por otro LLM, funcionando como reranker de respuestas.
- Decisión en agentes con opciones discretas: integrado como cabezal de política para elegir entre acciones predefinidas (2-16) en lugar de generar texto libre, reduciendo coste y latencia.
- Evaluación de consistencia de modelos: el modo de promediado por orden permite medir estabilidad de decisiones frente a permutaciones de las opciones, útil en auditoría de benchmarks.

## Benchmarks y rendimiento

Resultados publicados por el autor, en porcentaje de acierto, con ajustes BF16 por lotes. La columna "Cambio" compara con el checkpoint híbrido previo de Qwen3.5-4B del mismo autor; el promediado por orden no se incluye en el cambio.

| Evaluacion | Evaluados | Antes | v1.0 | Cambio (pp) | Promediado por orden |
|---|---:|---:|---:|---:|---:|
| JevBench public | 231 | 77,06 | 81,39 | +4,33 | 81,82 |
| JevBench-240 respuestas conocidas | 1.938 | 89,53 | 89,53 | 0,00 | 89,63 |
| ARC-Challenge test | 1.172 | 92,66 | 94,62 | +1,96 | 94,45 |
| OpenBookQA test | 500 | 86,80 | 90,20 | +3,40 | 91,00 |
| CommonsenseQA validation | 1.221 | 79,93 | 83,13 | +3,19 | 83,05 |
| RACE test | 4.934 | 87,54 | 90,64 | +3,10 | 91,16 |
| Test interno | 1.982 | 95,81 | 95,61 | -0,20 | 95,61 |
| Interno fuera de distribucion | 2.000 | 90,55 | 89,85 | -0,70 | 90,05 |

Comparativa de JevBench-240 (respuestas conocidas, 1.938 preguntas) entre modelos de 4B:

| Modelo | Correctas | Precision (%) | Ventaja de Singlate (pp) |
|---|---:|---:|---:|
| Singlate JEV v1.0 | 1.735 | 89,53 | — |
| onejev-4b | 1.729 | 89,22 | +0,31 |
| jevany-qwen-4b | 1.721 | 88,80 | +0,72 |
| decider-4b | 1.719 | 88,70 | +0,83 |
| jevany-qwen-4b-direct | 1.718 | 88,65 | +0,88 |
| jevk5-4b | 1.708 | 88,13 | +1,39 |
| kev-4b | 1.703 | 87,87 | +1,65 |
| jevany-gemma-4b | 1.698 | 87,62 | +1,91 |
| tinyjev-4b | 1.678 | 86,58 | +2,94 |

Frente a OpenJev-4B, Singlate JEV gana en ARC-Challenge (+0,34 pp, 4 respuestas) y RACE (+0,14 pp, 7 respuestas) y pierde en JevBench public (-6,93 pp, 16 respuestas), OpenBookQA (-1,40 pp) y CommonsenseQA (-0,33 pp). El autor indica que las ventajas en ARC-Challenge y RACE quedan dentro de la incertidumbre de muestreo (McNemar exacto bilateral p = 0,68 y p = 0,72).

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; al cargar Qwen3.5-4B en BF16 junto con el adaptador, se espera del orden de 8-10 GB, pero es una estimación no confirmada por el autor.
- GPU recomendadas: el autor probó con tres RTX A6000 para entrenamiento y ejecución con BF16 en GPU NVIDIA con soporte CUDA.
- GPU de consumo: no disponible; no se documenta ejecución en GPUs de gama consumer.
- Despliegue: runner propio (`infer.py`) con `huggingface_hub` y PyTorch CUDA; no se mencionan vLLM, llama.cpp, Ollama ni TGI. La variable `SINGLATE_JEV_BASE` permite apuntar a un directorio local de Qwen3.5-4B.
- Latencia y throughput: no disponibles. El promediado por orden multiplica las pasadas (dos o cuatro forward passes).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JevBench-240 (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Singlate JEV v1.0 | 12,4M entrenados sobre Qwen3.5-4B | 4.096 tokens | 89,53 | no disponible (base en `BASE_MODEL_LICENSE`) | Hugging Face, revision v1.0 |
| OpenJev-4B | 4B | no disponible | 89,53 (mismo 1.735 en JevBench-240 según el autor) | no disponible | Hugging Face |
| OneJev-4B | 4B | no disponible | 89,22 | no disponible | Hugging Face |
| Decider-4B | 4B | no disponible | 88,70 | no disponible | Hugging Face |

En JevBench public, OpenJev-4B obtiene 88,31% frente al 81,39% de Singlate JEV, según la model card de OpenJev citada por el autor. En ARC-Challenge y RACE las diferencias son inferiores a 0,4 pp y no significativas.

## Limitaciones y advertencias

- Modelo de decisión, no generativo: no produce texto libre ni explicaciones; solo puntúa opciones.
- Solo inglés: no hay soporte multilingüe declarado.
- Contexto truncado: las entradas de más de 4.096 tokens pierden el tramo intermedio, conservando solo los primeros 512 y los últimos 3.584 tokens.
- Requiere opciones distintas: el autor advierte explícitamente de usar opciones no duplicadas.
- Licencia del adaptador no declarada: la licencia del modelo base está en `BASE_MODEL_LICENSE`; conviene revisarla antes de uso comercial.
- Riesgo de alucinación bajo en el sentido generativo, pero puede asignar alta probabilidad a opciones incorrectas en dominios fuera de distribución (el test interno OOD baja 0,70 pp respecto al checkpoint previo).
- Sensibilidad al orden de las opciones: mitigada con el promediado por orden, que multiplica el coste de inferencia.
- Métricas de JevBench-240 limitadas a respuestas conocidas: el autor aclara que no establecen un ranking global ni incluyen las pruebas de consistencia oficiales.
- Repositorio sin descargas ni likes en el momento de la consulta y creado en diciembre de 2026: madurez y soporte comunitario limitados.
- No se documentan cuantizaciones ni despliegue en motores estándar (vLLM, llama.cpp, Ollama), lo que complica la integración en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Singlate/singlate-jev
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- OpenJev-4B (referencia): https://huggingface.co/shenjunhao/OpenJev-4B
- Dataset OpenJevData-140k: https://huggingface.co/datasets/shenjunhao/OpenJevData-140k
- Dataset JevBench-240: https://huggingface.co/datasets/JevBench/jevbench
- Repositorio JevBench: https://github.com/fstandhartinger/jevbench
- Dataset ARC: https://huggingface.co/datasets/allenai/ai2_arc
- Dataset OpenBookQA: https://huggingface.co/datasets/allenai/openbookqa
- Dataset CommonsenseQA: https://huggingface.co/datasets/tau/commonsense_qa
- Dataset RACE: https://huggingface.co/datasets/ehovy/race
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
