# vaclavpechtor/swiss-german-decisions-qwen3.5-0.8b

## Resumen

swiss-german-decisions-qwen3.5-0.8b es un adaptador LoRA con cabeza de decisión entrenado sobre el modelo base unsloth/Qwen3.5-0.8B (891 millones de parámetros) para responder dos preguntas concretas sobre sentencias judiciales suizas redactadas en alemán: clasificar el área jurídica del caso (`law_area`, entre derecho público, civil, penal y social) y predecir si el tribunal admite la demanda (`approved`, sí/no). Lo desarrolla el usuario vaclavpechtor como parte del capítulo 5 del tutorial "A Hugging Face tour with German decision models", y no pretende ser un modelo generativo de propósito general, sino un clasificador especializado con salida probabilística sobre un conjunto cerrado de respuestas.

El modelo es relevante como ejemplo reproducible de cómo adaptar un LLM pequeño (menos de mil millones de parámetros) a una tarea jurídica vertical con muy pocos recursos: 38 millones de parámetros entrenados mediante LoRA de rango 16, 1.000 pasos de entrenamiento en una única NVIDIA A10G durante 26 minutos. Sobre el split de test de 1.000 casos (2018-2022) alcanza un 97,8% de acierto en `law_area`, claramente por encima del baseline del 44,9%, mientras que en `approved` se queda en el 72,8%, exactamente igual que el baseline de responder siempre "no", por lo que no demuestra capacidad predictiva en esa segunda pregunta.

La arquitectura subyacente es la del Qwen3.5-0.8B, un transformer denso de la familia Qwen3.5, sobre el que se aplica un adaptador PEFT y una cabeza de decisión que devuelve una distribución de probabilidad sobre las respuestas permitidas. El contexto de entrenamiento se limita a 4.096 tokens por caso, y los resultados se midieron truncando cada sentencia a 25.000 caracteres. La licencia es Apache-2.0, igual que la del modelo base, aunque el dataset de entrenamiento tiene licencia CC BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-0.8B) con adaptador LoRA y cabeza de decisión |
| Parametros totales | 891 millones (modelo base); 38 millones entrenados en el adaptador |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens en entrenamiento; evaluación con truncado a 25.000 caracteres |
| Tipos de cuantizacion | No disponible (el repo solo contiene el adaptador en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | Alemán (`de`), en particular alemán jurídico suizo |
| Licencia | Apache-2.0 (modelo); CC BY-SA 4.0 (dataset de entrenamiento) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base se carga desde su propio repo |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen3.5-0.8B, un transformer denso de 891 millones de parámetros, y añade un adaptador LoRA de rango 16 y alpha 16 junto con una cabeza de decisión que transforma la representación del modelo en una distribución de probabilidad sobre un conjunto cerrado de respuestas por pregunta. El entrenamiento se realizó con Unsloth (versión 2026.11.13) mediante el script `scripts/train_and_publish.py` del repositorio del tutorial, con 1.000 pasos sobre 8 casos por paso, lo que equivale a dos pasadas sobre los 4.000 casos del split `train` del dataset `vaclavpechtor/swiss-german-decisions` (configuración `swiss_de`). Se usó una tasa de aprendizaje constante de 0,0002 tras 10 pasos de calentamiento, semilla 3407, y el entrenamiento completo consumió 26 minutos en una NVIDIA A10G a 1,56 segundos por paso.

No se aplicaron técnicas de RLHF ni DPO: el ajuste es supervisado sobre las dos preguntas etiquetadas del dataset. La innovación principal no está en la arquitectura, sino en el formato de "decision model": en lugar de generar texto libre, el modelo produce probabilidades calibradas (aunque sin ajuste de temperatura) sobre respuestas permitidas, lo que facilita su integración en pipelines de clasificación jurídica. El archivo `training_results.json` del repo recoge las métricas y la curva de pérdida del entrenamiento.

## Capacidades

- Clasificación del área jurídica (`law_area`) de una sentencia suiza en alemán entre cuatro categorías: `public_law`, `civil_law`, `penal_law` y `social_law`.
- Predicción binaria (`approved`) de si el tribunal admite la demanda, con salida de probabilidad.
- Salida probabilística sobre un conjunto cerrado de respuestas permitidas, no generación de texto libre.
- Procesamiento de hechos de casos judiciales en alemán de hasta 4.096 tokens en entrenamiento.
- Capacidad limitada y no validada en preguntas adyacentes: en la prueba con cinco mensajes a una administración municipal acertó 5/5 en `stelle` (departamento), 4/5 en `beschwerde` (recurso) y solo 2/5 en `dringlichkeit` (urgencia).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; no es un modelo conversacional.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Triaje de expedientes judiciales: clasificar automáticamente miles de sentencias por área jurídica antes de asignarlas a un equipo especializado, aprovechando el 97,8% de acierto en `law_area` sobre el split de test.
- Enrutamiento en sistemas de gestión documental: usar la etiqueta `law_area` para dirigir cada caso al departamento o flujo de trabajo correspondiente dentro de un juzgado o bufete.
- Análisis exploratorio de corpus jurídicos: etiquetar colecciones históricas de sentencias suizas en alemán para construir índices temáticos o estadísticas por materia.
- Filtrado previo en pipelines de revisión: descartar o priorizar casos según la probabilidad de admisión (`approved`), siempre con revisión humana dado que esa métrica no supera el baseline.
- Prototipado e investigación: servir de ejemplo reproducible para adaptar un LLM pequeño a una tarea vertical con LoRA en menos de media hora de GPU.
- Docencia y formación técnica: ilustrar el flujo completo de un "decision model" con Unsloth, desde el dataset hasta la publicación en Hugging Face, tal como se describe en el tutorial asociado.
- Preprocesado para modelos mayores: usar las etiquetas de área jurídica como metadato de entrada para un modelo generativo de mayor tamaño que redacte resúmenes o respuestas.

## Benchmarks y rendimiento

Resultados medidos el 2 de diciembre de 2026 sobre el split `test` de 1.000 casos (2018-2022), no vistos en entrenamiento:

| Pregunta | Acierto | Intervalo 95% | Baseline | ¿Intervalo por encima del baseline? |
|---|---|---|---|---|
| `law_area` | 97,8% (978/1.000) | 96,7% – 98,5% | 44,9% (`social_law`) | Sí |
| `approved` | 72,8% (728/1.000) | 70,0% – 75,5% | 72,8% (`nein`) | No |

Resultados durante el entrenamiento sobre el split `calibration` de 500 casos (2016-2017):

| Pregunta | Tras pasada 1 | Tras pasada 2 | Baseline |
|---|---|---|---|
| `law_area` | 477/500 | 486/500 | 232/500 (`social_law`) |
| `approved` | 355/500 | 355/500 | 355/500 (`nein`) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no está diseñado para esas tareas.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,1 GB; el modelo base de 891 millones de parámetros requiere aproximadamente 1,8 GB en fp16, 0,9 GB en int8 y alrededor de 0,5 GB en cuantización de 4 bits (estimaciones para el base, no publicadas en el repo).
- GPU recomendadas: cualquier GPU consumer moderna sirve para inferencia; el entrenamiento se realizó en una NVIDIA A10G (24 GB) en 26 minutos.
- Cabe en GPU consumer: sí, en tarjetas con 4 GB o más de VRAM (RTX 3050, RTX 4060, etc.) usando cuantización; en fp16 basta con unos 2 GB.
- Opciones de despliegue: la carga oficial es mediante Unsloth (`FastDecisionModel.from_pretrained`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al tratarse de un adaptador con cabeza de decisión no es directamente compatible con esos servidores sin trabajo adicional.
- Latencia y throughput: no disponibles; el único dato publicado es el tiempo de entrenamiento (1,56 s por paso).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| swiss-german-decisions-qwen3.5-0.8b | 891 M (38 M entrenados) | 4.096 tokens | Clasificación jurídica suiza (2 preguntas) | Apache-2.0 | Hugging Face, 17 descargas |
| Qwen3.5-0.8B (base) | 891 M | No disponible en la información | Generación de texto general | Apache-2.0 | Hugging Face |
| Modelos jurídicos suizos especializados | No disponible | No disponible | Clasificación jurídica | No disponible | No disponible |

No se dispone de información sobre alternativas directamente comparables en la misma tarea (clasificación de sentencias suizas en alemán con salida probabilística), por lo que la comparativa con modelos de la misma categoría queda como "no disponible".

## Limitaciones y advertencias

- Solo responde a dos preguntas (`law_area` y `approved`); fuera de ese ámbito su comportamiento no está garantizado, como muestra el rendimiento irregular en las preguntas adicionales de prueba (2/5 en `dringlichkeit`).
- En `approved` no supera el baseline de responder siempre "no": el intervalo de confianza incluye el valor del baseline, por lo que no hay evidencia de capacidad predictiva real en esa pregunta.
- No se ajustó temperatura, por lo que la calibración de las probabilidades no está validada; el propio autor remite a otra medición separada.
- Entrenado exclusivamente con hechos de sentencias suizas en alemán; no se ha evaluado en otros idiomas ni en otros géneros textuales.
- Contexto de entrenamiento limitado a 4.096 tokens y evaluación con truncado a 25.000 caracteres; casos más largos pueden degradar el rendimiento.
- Riesgo de alucinación no aplicable en el sentido generativo (salida cerrada), pero sí riesgo de clasificación errónea en casos atípicos o ambiguos.
- Sesgos potenciales derivados del dataset de 4.000 casos, cuya composición y distribución no se detallan en la información disponible.
- Uso comercial permitido por Apache-2.0 en el modelo, pero el dataset de entrenamiento es CC BY-SA 4.0, lo que puede imponer obligaciones de atribución y compartir igual sobre obras derivadas de los datos.
- No debe usarse como asesoramiento jurídico: es una herramienta de clasificación que requiere supervisión humana en cualquier flujo de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vaclavpechtor/swiss-german-decisions-qwen3.5-0.8b
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/vaclavpechtor/swiss-german-decisions
- Tutorial "A Hugging Face tour with German decision models": https://github.com/vp-82/pdi-tutorial-german-decision-models
- Documentación de Unsloth para decision models: https://unsloth.ai/docs/basics/train-your-own-decision-model-with-unsloth
