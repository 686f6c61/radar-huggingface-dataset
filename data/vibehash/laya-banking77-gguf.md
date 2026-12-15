# VibeHash/laya-banking77-GGUF

## Resumen

`laya-banking77-GGUF` es la versión cuantizada en formato GGUF del modelo de clasificación de texto `VibeHash/laya-banking77`, un fine-tune de la arquitectura Laya desarrollada por Convai Innovations. El modelo clasifica mensajes de clientes bancarios en 77 intenciones distintas (el conjunto Banking77) y devuelve, en un único forward pass, una probabilidad para cada una de las opciones, lo que permite aplicar umbrales de confianza y derivar casos dudosos a revisión humana.

La relevancia de esta versión radica en que expone el modelo a través de `llama.cpp` mediante el endpoint `/v1/systemone`, pensado para modelos de decisión que evalúan preguntas de opción múltiple en un solo lote. El repo incluye dos cuantizaciones (BF16 y Q8_0) y documenta una validación frente al modelo original sobre las primeras 200 muestras del test set de Banking77, con coincidencia del 100 % en la respuesta elegida y diferencias de confianza inferiores a 0,09 en el peor caso.

El modelo base tiene 421.029.889 parámetros y el repo GGUF ocupa 1,3 GB. Está publicado bajo licencia Apache 2.0 y su uso previsto es la clasificación de intenciones bancarias en entornos de producción con `llama-server`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de decisión Laya, fine-tune de `convaiinnovations/laya`) |
| Parametros totales | 421.029.889 |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens en el modelo original (límite de entrenamiento; `llama.cpp` lee el texto completo) |
| Tipos de cuantizacion | BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`laya-banking77-BF16.gguf` de 844 MB y `laya-banking77-Q8_0.gguf` de 449 MB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del backbone Laya ni el volumen o composición de los datos de entrenamiento. Se trata de un fine-tune de `convaiinnovations/laya` (Apache 2.0) sobre el conjunto Banking77, que contiene mensajes de clientes bancarios etiquetados con 77 intenciones. El modelo se enmarca en la categoría de "decision models": en lugar de generar texto libre, formula una pregunta con opciones (definida en `questions.json`) y devuelve una distribución de probabilidad sobre las opciones en un único forward pass.

La cuantización se realizó con `convert_hf_to_gguf.py` y `llama-quantize` de `llama.cpp` (build b13269). La validación frente al modelo original (`laya.load`) sobre las primeras 200 muestras del test de Banking77 muestra coincidencia total en la opción elegida: en BF16 la confianza difiere 0,0002 en la mediana y 0,05 como máximo; en Q8_0, 0,0004 en la mediana y 0,09 como máximo. Las divergencias aparecen en textos con puntuaciones próximas al empate y en textos muy largos, porque Laya trunca a 512 tokens mientras `llama.cpp` procesa el texto completo.

## Capacidades

- Clasificación de intenciones bancarias en 77 categorías con probabilidad por opción.
- Evaluación de la pregunta completa en un solo lote (`/v1/systemone`), sin generación autoregresiva.
- Soporte de umbral de confianza: la model card recomienda actuar solo con probabilidad ≥ 0,979 y derivar el resto a una persona o fallback.
- Compatible con `endpoints_compatible` y con el servidor `llama-server`.
- Extracción de características (`feature-extraction`) según los tags del repo.
- No dispone de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Enrutamiento de tickets bancarios: clasificar cada mensaje entrante en una de las 77 intenciones y asignarlo automáticamente al equipo o flujo correspondiente, aplicando el umbral de 0,979 para no enrutar casos ambiguos.
- Triaje en atención al cliente: usar la probabilidad devuelta para decidir si el mensaje se responde con una plantilla o se escala a un agente humano, reduciendo el volumen de revisión manual.
- Etiquetado y auditoría de conversaciones: procesar históricos de chat o correo para poblar métricas de demanda por intención y detectar cambios en la distribución de consultas.
- Detección de consultas fuera de catálogo: si ninguna intención supera el umbral, marcar el mensaje como no cubierto para ampliar el conjunto de intenciones o revisarlo manualmente.
- Integración en pipelines de `llama.cpp`: desplegar el GGUF Q8_0 (449 MB) en un servidor CPU con `llama-server -hf VibeHash/laya-banking77-GGUF:Q8_0 -c 4096 -b 4096 -ub 4096` para entornos sin GPU.
- Prototipado y evaluación offline: usar la versión BF16 para comparar contra el modelo original y validar el umbral de decisión antes de pasar a producción.
- Moderación previa a sistemas generativos: clasificar la intención del usuario antes de invocar un LLM de respuesta, para seleccionar el prompt o el flujo adecuado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la comparación de la versión GGUF frente al modelo original sobre las primeras 200 muestras del test de Banking77:

| Cuantizacion | Coincidencia de respuesta | Diferencia mediana de confianza | Diferencia maxima |
|---|---|---|---|
| BF16 | 200 de 200 | 0,0002 | 0,05 |
| Q8_0 | 200 de 200 | 0,0004 | 0,09 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,9 GB para BF16 y 0,5 GB para Q8_0, más el overhead de contexto y batch de `llama-server`.
- Cabe en cualquier GPU de consumo actual (RTX 3060, RTX 4070, RTX 4090, etc.) y también en CPU gracias al tamaño reducido del Q8_0.
- Despliegue mediante `llama.cpp` (`llama-server`, build b13269 o posterior) usando el endpoint `/v1/systemone`.
- Se recomienda configurar `-c 4096 -b 4096 -ub 4096` para que el prompt completo (texto más las 77 opciones) quepa en un único lote.
- Latencia y throughput: no disponibles. La model card solo indica que la validación se ejecutó en CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables en la información proporcionada. Como referencia estructural, el propio repo cita `convaiinnovations/laya` (modelo base, Apache 2.0) y `VibeHash/laya-banking77` (versión no cuantizada del mismo fine-tune), pero no se ofrecen métricas comparativas frente a otros clasificadores de Banking77.

## Limitaciones y advertencias

- La pregunta debe enviarse exactamente como aparece en `questions.json`: misma instrucción y mismas opciones en el mismo orden. Cualquier cambio puede alterar las probabilidades.
- El umbral de 0,979 debe aplicarse en el cliente; `llama.cpp` devuelve las probabilidades sin aplicar el umbral.
- Laya trunca el texto a 512 tokens (768 en LEDGAR), mientras que `llama.cpp` procesa el texto completo; en mensajes muy largos pueden aparecer diferencias respecto al modelo original.
- Las diferencias entre cuantizaciones y modelo original se concentran en textos con puntuaciones próximas al empate.
- No se especifican sesgos conocidos ni idiomas soportados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de atribución y el archivo `NOTICE` con los datos de entrenamiento.
- Al ser un modelo de decisión, no genera texto libre; no debe usarse como LLM conversacional.

## Enlaces

- Repo Hugging Face: https://huggingface.co/VibeHash/laya-banking77-GGUF
- Modelo base (no cuantizado): https://huggingface.co/VibeHash/laya-banking77
- Modelo Laya original: https://huggingface.co/convaiinnovations/laya
- llama.cpp: https://github.com/ggml-org/llama.cpp
