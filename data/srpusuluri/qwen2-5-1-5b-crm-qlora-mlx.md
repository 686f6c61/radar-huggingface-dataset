# srpusuluri/qwen2.5-1.5b-crm-qlora-mlx

## Resumen
`srpusuluri/qwen2.5-1.5b-crm-qlora-mlx` es un ajuste fino de Qwen2.5-1.5B-Instruct orientado a tres tareas concretas de CRM: puntuación de leads, triaje de casos de soporte y conversión de notas de llamada en registros de actividad. La adaptación se realizó con LoRA (rango 8, escala 20, sobre 16 de las 28 capas) y se fusionó posteriormente en un modelo cuantizado a 4 bits en formato MLX.

La particularidad principal es que todo el entrenamiento y las reglas de negocio son sintéticos, incluido el conjunto de evaluación, por lo que el autor lo presenta explícitamente como un modelo de demostración y no como un sistema apto para decisiones de CRM reales. Solo funciona en Apple Silicon mediante `mlx-lm`; no carga en `transformers` ni en GPU NVIDIA.

El modelo es relevante como ejemplo reproducible de QLoRA sobre un LLM pequeño: 1200 ejemplos sintéticos, 600 iteraciones y unos 12 minutos de entrenamiento, con un 88 % (318/360) de exactitud en su propio banco de pruebas, frente al 53/360 del modelo base 4-bit con las mismas reglas inyectadas mediante prompt.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (base Qwen2.5-1.5B-Instruct), adaptado con LoRA y cuantizado a 4 bits en MLX |
| Parámetros totales | No disponible (los parámetros no se verifican en la información proporcionada; el tamaño del repositorio es de 0,9 GB) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits en MLX (no NF4 de QLoRA); adaptador LoRA fusionado en los pesos |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` en formato MLX |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-1.5B-Instruct cuantizado a 4 bits con MLX y se afina con LoRA de rango 8, escala 20, aplicada a 16 de las 28 capas. Tras el entrenamiento, el adaptador se fusiona en los pesos. A diferencia del QLoRA original, que usa cuantización NF4, aquí se emplea la cuantización de 4 bits propia de MLX.

El dataset consiste en 1200 ejemplos de entrenamiento y 150 de validación, todos sintéticos, con la pérdida calculada únicamente sobre la respuesta. Se ejecutaron 600 iteraciones con batch de tamaño 4 y tasa de aprendizaje 1e-4, en aproximadamente 12 minutos y con un pico de 3,9 GB de memoria en un Apple M4 con 16 GB. El autor indica que no hubo una validación sobre datos reales por diferentes combinaciones de reglas no vistas en el entrenamiento; en concreto, las del test sobre «new combinations» y «paraphrased» son las mismas que se infieren del dataset sintético. No se menciona RLHF ni DPO.

## Capacidades
- Puntuación de leads: genera un JSON con `score`, `budget`, `authority`, `need`, `timeline` y `next_action` a partir de un prompt de sistema fijo.
- Triaje de casos de soporte: devuelve un JSON con `category`, `priority` y `queue` (categorías: login, billing, data, performance).
- Resumen de notas de llamada: produce líneas `ACCOUNT`, `STAGE`, `RISK` y `NEXT STEP`, con riesgos COMPETITOR, PRICE, CHAMPION o NONE.
- Generación de texto conversacional en inglés, heredada de la base instruct.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio. El modelo está diseñado para un único turno con prompt de sistema y formato de salida predefinidos.

## Casos de uso
- Clasificación de leads en campañas de captación: el modelo asigna una puntuación y una acción siguiente normalizada (por ejemplo `AE_CALL_24H` o `NURTURE_DEMO`) sobre descripciones en texto libre, útil para prototipos de automatización de marketing.
- Triaje inicial de tickets: convierte el texto de una incidencia en prioridad y cola (`IDENTITY`, `PLATFORM`, etc.), lo que permite construir prototipos de enrutado de soporte.
- Resumen de llamadas comerciales: transforma notas telegráficas en un registro estructurado con cuenta, etapa, riesgo y siguiente paso, para demos de integración con herramientas de CRM.
- Experimentación con QLoRA en local: sirve como receta reproducible para afinar un modelo de 1.5B en un Apple Silicon con 16 GB, con datos sintéticos y métricas de exactitud por campo.
- Investigación sobre evaluación de modelos pequeños: el repositorio incluye 360 casos y sus salidas para estudiar la variabilidad de la fusión de adaptadores frente a adaptadores sin fusionar.
- Educación y pruebas de concepto: permite demostrar en un Mac las diferencias entre prompting con reglas, few-shot y ajuste fino en una tarea de extracción estructurada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor informa de una evaluación propia sobre 360 casos sintéticos, con todos los campos correctos:

| Modelo o variante | Exactitud (campos correctos) |
|---|---|
| Modelo fusionado (este repositorio) | 318/360 (88 %) |
| Adaptador LoRA sin fusionar | 311/360 (86,4 %) |
| Base 4-bit con reglas en el prompt | 53/360 (14,7 %) |

Del adaptador sin fusionar se detalla: test 130/150, nuevas combinaciones 59/60, parafraseados 46/60, con distractores 54/60 y notas escritas a mano 22/30. La fusión modificó algunas respuestas. La tarea de notas de llamada obtuvo 120/120 en el conjunto de pruebas del autor.

## Requisitos de hardware
- Ejecutable únicamente en Apple Silicon (M1 o posterior) con `mlx-lm==0.32.2`; probado en Apple M4 con 16 GB.
- No carga en `transformers` ni funciona en GPU NVIDIA, Windows o Linux mediante esas herramientas.
- El repositorio ocupa 0,9 GB; no se especifica la VRAM o memoria unificada necesaria para inferencia.
- Latencia y throughput no disponibles.
- Opciones de despliegue: `mlx_lm.generate` o la API de `mlx-lm`. No se soportan vLLM, llama.cpp, Ollama ni TGI en el formato entregado.

## Comparativa con modelos similares

| Modelo | Base | Método | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `srpusuluri/qwen2.5-1.5b-crm-qlora-mlx` | Qwen2.5-1.5B-Instruct | LoRA fusionado | MLX 4-bit | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | Propio | Instrucción general | Múltiples | Apache 2.0 | Hugging Face |
| Adaptador LoRA sin fusionar (mismo autor) | Qwen2.5-1.5B-Instruct | LoRA | 4-bit + adaptador | Apache 2.0 | Repositorio del autor |

No se dispone de comparativas con otros modelos afinados para CRM en la información proporcionada.

## Limitaciones y advertencias
- Alcance exclusivo a las tres tareas y formatos descritos; no se ha probado su comportamiento fuera de ellos.
- Rendimiento inferior en textos alejados de la distribución de entrenamiento y en notas escritas a mano (22/30).
- Solo inglés.
- Todos los datos y reglas de negocio son inventados; el banco de pruebas lo ha elaborado el mismo autor, por lo que no refleja precisión en CRM real. No debe usarse para decisiones reales.
- Un único entrenamiento; no hay datos de reproducibilidad estadística más allá de lo indicado.
- Dependencia de un prompt de sistema exacto y de un formato de salida cerrado; desviaciones en el prompt pueden degradar los resultados.
- Restricción de plataforma: no funciona fuera de Apple Silicon con MLX.
- Licencia Apache 2.0 compatible con uso comercial, pero el propio autor desaconseja usar el modelo más allá de la demostración.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/srpusuluri/qwen2.5-1.5b-crm-qlora-mlx
- Código, datos y paper: https://github.com/srinipusuluri/aiworld_crm_llm_finetuning
- Fichero de resultados: `test_results.jsonl` (en el repositorio del modelo)
- Captura de comparativa: `scoreboard.png` (en el repositorio del modelo)
