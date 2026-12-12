# zerocopyeng/gemma-4-26b-a4b-mast-planning

## Resumen

Este repositorio no contiene un modelo completo, sino un adaptador LoRA de PEFT sobre `google/gemma-4-26B-A4B-it`, un transformer MoE de Google con 26.000 millones de parámetros totales y 4.000 millones activos por token. Lo desarrolla el equipo de zerocopyeng (liderado por @RaulMalik) para la competición White Circle Halo, en la pista `ft-gemma`, y su propósito es muy concreto: enseñar al modelo a planificar el despliegue de antenas 5G en un campus universitario modelado con trazado de rayos.

El modelo recibe un briefing de planificación, ejecuta hasta seis simulaciones mediante una herramienta `simulate`, compara los resultados y envía una propuesta final con la herramienta `submit`. El adaptador se entrenó con tres LoRA de rango 64 aplicados secuencialmente sobre las proyecciones de atención, combinados en un único adaptador de rango 192, usando supervisión sobre episodios generados por un profesor de búsqueda clásico y dos fases de GRPO asíncrono sobre la recompensa del simulador.

Su relevancia es doble: por un lado, demuestra una mejora sustancial en una tarea de planificación con herramientas (de 0,586 a 0,838 en puntuación normalizada respecto al modelo base); por otro, es un ejemplo práctico de cómo el RL con recompensa de entorno, sin datos escritos por un LLM, puede especializar un modelo grande en un dominio de ingeniería de radiofrecuencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Gemma 4 26B-A4B); adaptador LoRA sobre proyecciones de atención |
| Parámetros totales | 26.000 millones (base); adaptador LoRA de rango 192 |
| Parámetros activos | 4.000 millones (base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; el despliegue de referencia usa `--dtype auto`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (adaptador PEFT); existe versión fusionada en `zerocopyeng/gemma-4-26b-a4b-mast-planning-merged` |

## Arquitectura y entrenamiento

El adaptador se construye sobre Gemma 4 26B-A4B, un modelo MoE con 26.000 millones de parámetros totales y 4.000 millones activos. El entrenamiento consistió en tres adaptadores LoRA de rango 64 sobre las proyecciones de atención del modelo lingüístico, entrenados de forma secuencial: cada uno parte del resultado fusionado del anterior. Al fusionar un LoRA se suma su actualización a los pesos, de modo que las tres actualizaciones se acumulan en un único adaptador de rango 192 con escala 1.

La primera fase fue supervisada, sobre 16.000 filas del dataset `mast-planning-teacher-episodes`, que contienen episodios de un profesor de búsqueda clásico (ningún LLM escribió esos datos), durante una época. Después se aplicaron dos fases de GRPO asíncrono sobre la recompensa del entorno: 24 pasos de 48 episodios y luego 36 pasos adicionales más, usando el split `train` de `mast-planning-scenarios`. Todo el entrenamiento se hizo con el razonamiento desactivado. Las herramientas utilizadas fueron Halo 1.3.0 y vLLM 0.32.0.

## Capacidades

- Planificación de despliegue de antenas 5G: interpreta un briefing, propone layouts, los evalúa con la herramienta `simulate` (hasta seis ejecuciones) y envía una propuesta con `submit`.
- Uso de herramientas (tool calling) en formato estructurado, con parser `gemma4` en vLLM.
- Razonamiento multi-paso orientado a objetivos con restricciones de cliente.
- Generación de texto general: mantiene capacidades del modelo base en GSM8K, MMLU, instrucciones y prompts de tool-use.
- Modo de razonamiento (etiquetas think) disponible, aunque el modelo fue entrenado con razonamiento desactivado.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Planificación de redes de radio en entornos simulados: el adaptador sirve como generador de propuestas iniciales de layout de antenas que luego un optimizador clásico refina; el artículo indica que una búsqueda clásica que parte de las seis ejecuciones del modelo alcanza 0,918 frente a 0,846 partiendo de una estrategia greedy.
- Evaluación de restricciones de cliente en despliegues: el modelo reduce drásticamente las violaciones de restricciones (5 frente a 72 en 3.600 episodios), por lo que es útil como primer filtro en pipelines de validación de planes.
- Generación de datos sintéticos de planificación: los episodios producidos pueden alimentar entrenamientos posteriores o servir como ejemplos para revisión humana.
- Asistente de ingeniería de RF en herramientas internas: integrado vía vLLM con `--enable-auto-tool-choice`, puede conectarse a simuladores propios mediante function calling.
- Investigación en RL con recompensa de entorno: el pipeline (SFT con profesor clásico + GRPO asíncrono) es replicable para otras tareas de optimización con simulador.
- Prototipado rápido en dominios de telecomunicaciones: al ser un adaptador pequeño (0,3 GB), se puede servir junto al base con `--enable-lora` sin duplicar pesos.
- Verificación de regresiones en capacidades generales: útil como caso de estudio de cuánto degrade introduce el ajuste fino en tareas ajenas (GSM8K 97/100 frente a 98/100 del base; MMLU 162/200 frente a 160/200).

## Benchmarks y rendimiento

Puntuación normalizada de plan (0 = plan aleatorio, 1 = búsqueda de referencia). Cada evaluación: 600 episodios por split, razonamiento desactivado, temperatura 1,0, seis ejecuciones de simulador, restricciones aplicadas, tres semillas.

| Split | Modelo | Semilla 0 | Semilla 1 | Semilla 2 | Media |
|---|---|---|---|---|---|
| Held-out | `google/gemma-4-26B-A4B-it` | 0,597 | 0,588 | 0,574 | 0,586 |
| Held-out | Adaptador fusionado en el base | 0,837 | 0,840 | 0,836 | 0,838 |
| Novel sites | `google/gemma-4-26B-A4B-it` | 0,578 | 0,584 | 0,573 | 0,579 |
| Novel sites | Adaptador fusionado en el base | 0,831 | 0,826 | 0,825 | 0,828 |

En 200 escenarios nuevos generados tras fijar el modelo: 0,840 ± 0,005 con semilla 0 y sin violaciones de restricciones, frente a 0,578 ± 0,014 del base. Una búsqueda clásica con 60 ejecuciones de simulador alcanza 0,908, por encima del modelo.

Comprobación general fuera de la planificación de antenas (razonamiento desactivado):

| Tarea | Adaptador | Base |
|---|---|---|
| GSM8K (aciertos) | 97/100 | 98/100 |
| MMLU (aciertos) | 162/200 | 160/200 |
| Instrucciones (aciertos) | 20/20 | 20/20 |
| Prompts de tool-use (aciertos) | 22/22 | 22/22 |

## Requisitos de hardware

- El adaptador pesa 0,3 GB, pero requiere cargar el modelo base completo de 26B (MoE con 4B activos).
- En una H200 el adaptador servido junto al base alcanza 0,838 en held-out y 0,834 en novel sites con semilla 0 (frente a 0,837 y 0,831 de los pesos fusionados).
- En una H100 de 80 GB el servidor vLLM no arranca: el base y los buffers de LoRA dejan solo 0,4 GiB para la caché.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del base y el comportamiento en H100, se necesita al menos una GPU de 80 GB para servir base + LoRA, y presumiblemente más para pesos fusionados con contexto amplio.
- Despliegue recomendado: vLLM 0.32.0 con `--enable-lora --max-lora-rank 256`, MoE backend Triton, prefix caching y parser de herramientas `gemma4`. Alternativamente, cargar la versión fusionada sin flags de LoRA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Este adaptador (Gemma 4 26B-A4B + LoRA) | 26B totales / 4B activos | no disponible | Apache 2.0 | Planificación 5G con tool use |
| `google/gemma-4-26B-A4B-it` (base) | 26B totales / 4B activos | no disponible | Licencia Gemma 4 | Modelo generalista |
| Búsqueda clásica (referencia del artículo) | no aplica | no aplica | no aplica | Optimización con 60 ejecuciones de simulador; 0,908 |

No se dispone de datos de otros adaptadores comparables en la información proporcionada.

## Limitaciones y advertencias

- Un solo campus y un solo formato de briefing: el split novel cambia las ubicaciones, no los edificios, por lo que la generalización a otros entornos no está demostrada.
- Una búsqueda greedy con 60 ejecuciones de simulador (0,908) supera al modelo; el plan del modelo debe tratarse como punto de partida para un optimizador, no como solución final.
- La recompensa proviene de un simulador; ningún plan se construyó ni midió en campo.
- Con razonamiento activado y un límite de 2.048 tokens, tanto el modelo como el base a menudo agotan el presupuesto sin devolver respuesta.
- El modelo debe ejecutarse con razonamiento desactivado, como se entrenó; usarlo con thinking puede degradar el comportamiento esperado.
- Riesgo de alucinación en briefings fuera del formato entrenado: no evaluado en la información disponible.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 para el adaptador, pero el modelo base se rige por la licencia de Gemma 4 de Google, que puede imponer condiciones adicionales al uso comercial.
- Idiomas soportados no documentados; el adaptador está entrenado en el dominio específico y en el idioma del briefing.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/zerocopyeng/gemma-4-26b-a4b-mast-planning
- Versión fusionada: https://huggingface.co/zerocopyeng/gemma-4-26b-a4b-mast-planning-merged
- Adaptadores por etapas: https://huggingface.co/zerocopyeng/gemma-4-26b-a4b-mast-planning-stages
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de episodios del profesor: https://huggingface.co/datasets/zerocopyeng/mast-planning-teacher-episodes
- Dataset de escenarios: https://huggingface.co/datasets/zerocopyeng/mast-planning-scenarios
- Space del proyecto: https://huggingface.co/spaces/zerocopyeng/mast-planning
- Repositorio de código: https://github.com/RaulMalik/halo (rama `work`, directorio `ranplan/`)
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
