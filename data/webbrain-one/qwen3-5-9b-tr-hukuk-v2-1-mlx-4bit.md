# webbrain-one/qwen3.5-9b-tr-hukuk-v2.1-MLX-4bit

## Resumen

Qwen 3.5 9B Türkçe Hukuk v2.1 (MLX 4-bit) es un ajuste fino del modelo base Qwen/Qwen3.5-9B desarrollado por webbrain-one, orientado específicamente al dominio jurídico turco. El modelo forma parte del motor de la aplicación de escritorio PekBilen y se distribuye en formato MLX cuantizado a 4 bits para su ejecución en Macs con Apple Silicon. Con 8.953.803.264 parámetros (aproximadamente 9B), es un modelo exclusivamente de texto que hereda del base el tokenizador y la plantilla de chat.

El ajuste se construyó en dos fases: una primera LoRA (v2, rango 32, alfa 64) entrenada sobre 6.013 ejemplos generados en el formato de prompt propio de la aplicación, con respuestas filtradas por validadores de citas y tareas; y una segunda fase de DPO (v2.1) sobre 202 pares de preferencia, donde la respuesta rechazada era la propia salida del modelo v2 que no superaba la validación (frecuentemente por citas jurisprudenciales inexistentes en la fuente). El resultado es un modelo especializado en redacción jurídica, consulta de legislación y generación de escritos con control de alucinaciones de citas.

La relevancia actual del modelo radica en su enfoque vertical: no compite en capacidades generales, sino en fiabilidad dentro de un dominio regulado donde la cita inventada es un fallo crítico. Su licencia es propietaria y privada, lo que restringe su reutilización fuera del ecosistema del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (model_type: qwen3_5_text), derivado de Qwen3.5-9B |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, grupo 64 (MLX); existe variante GGUF IQ4_XS y paquete MLX 5-bit del mismo autor |
| Idiomas soportados | Turco (tr) |
| Licencia | Propietaria privada (proprietary-private); distribución no autorizada prohibida |
| Formato de pesos | safetensors (MLX), 5,04 GB; repo total 5,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 9B parámetros derivado de Qwen3.5-9B, sin capa de visión (modelo solo texto). Sobre el base se aplicaron secuencialmente dos adaptadores LoRA en bf16: el primero (v2) con rango 32 y alfa 64, entrenado sobre 6.013 ejemplos generados en el formato de prompt de la aplicación PekBilen (documentos como fuente en el prompt, reglas de la aplicación, esqueletos de escritos jurídicos y pasos de plantilla). Cada respuesta objetivo pasó por los validadores de citas y tareas de la aplicación antes de incorporarse al dataset.

La segunda fase (v2.1) aplica DPO sobre 202 pares de preferencia construidos a partir de las propias salidas del modelo v2: la respuesta rechazada es la que no superó la validación (mayoritariamente por citar jurisprudencia ausente en la fuente) y la elegida es la que sí la superó para el mismo prompt. El tokenizador y la plantilla de chat se heredan del base. El modelo soporta un modo de razonamiento controlable mediante el parámetro `enable_thinking` (verdadero o falso), y la aplicación recomienda temperatura 0,3 y top-p 0,9.

## Capacidades

- Generación de texto jurídico en turco: redacción de escritos, demandas, recursos y dictámenes con estructura de plantilla.
- Consulta de legislación: respuesta a preguntas sobre artículos y normativa con el documento fuente en el prompt.
- Control de citas: entrenado explícitamente para reducir citas jurisprudenciales inventadas mediante DPO sobre salidas no validadas.
- Modo de razonamiento activable o desactivable (`enable_thinking`), con impacto medido en la puntuación de tareas.
- Generación conversacional multi-turno con plantilla de chat de Qwen3.5.
- Sin capacidades de visión, audio ni tool calling documentadas.
- Sin soporte multilingüe declarado más allá del turco.

## Casos de uso

- Redacción de escritos jurídicos en despachos turcos: el modelo genera borradores de demandas y recursos siguiendo los esqueletos de plantilla de la aplicación, con el expediente como fuente en el prompt para anclar las referencias normativas.
- Asistencia en consulta de legislación: dado un artículo o una pregunta sobre normativa turca, el modelo responde con el texto legal como contexto, reduciendo el riesgo de citas incorrectas gracias a la fase DPO.
- Revisión de borradores con verificación de citas: el modelo puede señalizar referencias ausentes en el documento fuente, ya que fue entrenado para evitar jurisprudencia no respaldada.
- Despliegue local en Mac para profesionales: con 5,04 GB de pesos y MLX, se ejecuta en Macs con 16 GB o más de memoria unificada, permitiendo uso offline de material confidencial sin enviar datos a la nube.
- Generación de respuestas en aplicaciones de asistencia legal: integrado en el motor MLX de PekBilen, gestiona conversaciones multi-turno con documentos adjuntos como contexto.
- Evaluación interna de pipelines jurídicos: sirve como referencia de calidad en tareas de citación y redacción para comparar con otros modelos del mismo dominio mediante los conjuntos de evaluación del autor (139 tareas de aplicación, 40 preguntas de normativa).

## Benchmarks y rendimiento

Las mediciones se realizaron sobre los mismos pesos en formato GGUF (IQ4_XS, llama.cpp); el paquete MLX no se midió por separado en las tareas de la aplicación. El conjunto incluye 20 decisiones judiciales de 2026 no vistas en entrenamiento, 139 tareas de una sola llamada de la aplicación y 40 preguntas de normativa con artículos no usados en entrenamiento. Cada respuesta se puntuó con los validadores de citas y tareas de la aplicación.

| Metrica | v1 | v2 | v2.1 |
|---|---:|---:|---:|
| Tareas de aplicación, thinking activo (por defecto) | 82 / 139 | 96–97 | 102 |
| Tareas de aplicación, thinking desactivado | 87 / 139 | 89–93 | 97 |
| Preguntas de normativa (40) | 5 / 40 | 39 | 38 |
| TRLawBench (97 preguntas ÖSYM, thinking desactivado) | 44 | 46 | 47 |
| HukukBERT cloze (750 preguntas) | 47,7 % | 47,3 % | 47,7 % |

En TRLawBench, con 97 preguntas, el margen de ruido es de ±5 preguntas, por lo que las diferencias entre versiones no son significativas. El autor indica además que, en las mismas 139 tareas de la aplicación con el motor MLX, el paquete 4-bit obtuvo 80 frente a 97 del GGUF IQ4_XS de los mismos pesos, y que el paquete MLX 5-bit alcanza el nivel del GGUF.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 5,04 GB de pesos en 4-bit; se recomienda un Mac con 16 GB o más de memoria unificada.
- GPU: exclusivamente Apple Silicon (MLX); no está pensado para GPUs NVIDIA ni CUDA.
- Cabe en Macs consumer con Apple Silicon de 16 GB en adelante; no aplica a GPUs consumer tipo RTX.
- Despliegue: `mlx-lm==0.32.2` con el cargador `qwen3_5` (`model_config={"model_type": "qwen3_5"}`), ya que la versión 0.32.x no reconoce el tipo `qwen3_5_text`. Existe variante GGUF para llama.cpp y paquete MLX 5-bit.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-9B Türkçe Hukuk v2.1 MLX 4-bit | ~9B | no disponible | Jurídico turco, ajuste LoRA + DPO | Propietaria privada | safetensors MLX |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | Propósito general | según modelo base | safetensors |
| Qwen3.5-9B Türkçe Hukuk v2.1 GGUF (mismo autor) | ~9B | no disponible | Jurídico turco, mismos pesos | Propietaria privada | GGUF IQ4_XS |
| Qwen3.5-9B Türkçe Hukuk v2.1 MLX 5-bit (mismo autor) | ~9B | no disponible | Jurídico turco, cuantización superior | Propietaria privada | safetensors MLX |

No se dispone de datos de benchmarks comparativos con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Las salidas no constituyen asesoramiento jurídico; deben verificarse artículos, referencias de sentencias e importes en la fuente primaria.
- Riesgo de alucinación persistente en citas jurisprudenciales, aunque la fase DPO se diseñó específicamente para mitigarlo; la puntuación de tareas con thinking activo es de 102 sobre 139, lo que implica un margen de error relevante.
- El modelo solo cubre turco; no se declaran capacidades multilingües.
- La longitud de contexto no está documentada en la información disponible.
- Licencia propietaria privada: la distribución no autorizada está prohibida y el uso comercial queda sujeto a las condiciones del autor.
- El paquete MLX 4-bit rinde por debajo del GGUF IQ4_XS en las tareas de la aplicación (80 frente a 97); el autor recomienda el paquete MLX 5-bit para el motor MLX.
- Requiere una versión específica de `mlx-lm` y un cargador alternativo por incompatibilidad del tipo de modelo.
- No dispone de capa de visión ni de soporte documentado de tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webbrain-one/qwen3.5-9b-tr-hukuk-v2.1-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante GGUF: https://huggingface.co/webbrain-one/qwen3.5-9b-tr-hukuk-v2.1-GGUF
- Variante MLX 5-bit: https://huggingface.co/webbrain-one/qwen3.5-9b-tr-hukuk-v2.1-MLX-5bit
- Dataset de entrenamiento: https://huggingface.co/webbrain-one/hukuk-dataset-v2
- Sitio del autor: https://webbrain.one/
