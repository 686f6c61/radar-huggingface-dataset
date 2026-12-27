# tototal999/photo-sql-v5-gguf

## Resumen

photo-sql-v5 es un modelo de texto a SQL especializado en consultas SQLite sobre una tabla llamada `photos`, desarrollado por el usuario tototal999 como componente del proyecto photo-query. Se trata de un ajuste fino (LoRA) del modelo base Qwen/Qwen3.5-2B, con 1.942.653.248 parámetros (aproximadamente 1,94 mil millones) y publicado en formato GGUF cuantizado Q8_0. Su propósito es convertir preguntas en chino tradicional sobre fotografías en una única consulta SQLite ejecutable en local.

El modelo no es un conversor genérico de texto a SQL: está entrenado exclusivamente para la tabla `photos` y el esquema definido por el system prompt de photo-query. Su relevancia radica en ofrecer una alternativa local y ligera (2,1 GB de repositorio) para búsquedas sobre catálogos fotográficos personales sin depender de servicios en la nube. No obstante, sus propios datos de evaluación indican un ajuste muy estrecho al dominio y posibles carencias de generalización.

La arquitectura heredada de Qwen3.5-2B y los datos concretos de entrenamiento del ajuste (825 ejemplos sintéticos de entrenamiento, 105 de validación) lo sitúan como una herramienta de nicho para el flujo de trabajo de photo-query más que como un modelo transversal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-2B); detalles internos no disponibles |
| Parametros totales | 1.942.653.248 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (2.076.672.576 bytes); otras cuantizaciones no disponibles |
| Idiomas soportados | chino tradicional (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero `photo-sql-v5-q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de aproximadamente 1,94 mil millones de parámetros sobre el que se aplicó un ajuste fino mediante LoRA con r=8, alpha=8 y dropout=0, usando Unsloth y TRL para el entrenamiento supervisado (SFT). Se utilizó una tasa de aprendizaje de 1e-4, tamaño de lote 1, duraci?n de 4 epocas y 3.300 pasos totales. No se especifica si hubo fases adicionales de RLHF o DPO.

Los datos de entrenamiento son sintéticos y generados programáticamente con plantillas fijas y fechas aleatorias: 825 preguntas de entrenamiento y 105 de validación, sin contenido de fotografías reales. El modelo solo se expuso a las reglas del system prompt de photo-query y al esquema de la tabla `photos`. No se dispone de información sobre la composición original del dataset del modelo base ni sobre técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de consultas SQLite a partir de preguntas en chino tradicional sobre fotografías.
- Especialización en una sola tabla (`photos`) y un único esquema de datos definido por el system prompt de photo-query.
- Generación de la cadena literal `SELECT 'UNSUPPORTED';` para preguntas que requieren información visual no disponible (contenido de la imagen, personas, parámetros de captura).
- Soporte de conversación en formato de chat (etiqueta `conversational` en los metadatos).
- No soporta tool calling ni function calling genérico; no se documenta soporte de agentes ni razonamiento multi-paso.
- Sin capacidades de visión, audio ni modos de razonamiento explícitos.
- Solo idioma chino tradicional.

## Casos de uso

- Búsqueda local sobre catálogos fotográficos personales: el modelo traduce preguntas como "¿cuántas fotos tomé en julio de 2023?" en consultas SQLite que photo-query ejecuta sobre la tabla `photos`.
- Integración en photo-query como motor de consulta por lenguaje natural: se carga el fichero GGUF en `models/` y el sistema usa el `system_prompt.txt` correspondiente; el modelo genera SQL ejecutable en local sin conexión.
- Filtrado por metadatos de fecha y ubicación: la evaluación indica buen rendimiento en preguntas sobre fechas y lugares (59/60 en el conjunto de fechas y 59/60 en el de sitios destacados), adecuado para filtrar por rango temporal o localización.
- Recuentos y estadísticas agregadas: el modelo responde preguntas de totales y eventos (55/60 en el conjunto correspondiente), útil para paneles simples de estadísticas sobre la colección.
- Prototipado de interfaz de consulta en local: al ejecutarse con cuantización Q8_0 en 2,1 GB, cabe en un portátil sin GPU dedicada y permite demostraciones de text-to-SQL sobre el dominio photo-query.
- Detección de consultas fuera de dominio: para preguntas sobre contenido visual o personas, el modelo devuelve `SELECT 'UNSUPPORTED';`, lo que permite avisar al usuario de que la petición no puede resolverse con la base de datos.

## Benchmarks y rendimiento

Evaluación sobre bases de datos sintéticas, ejecutando el SQL generado y comparando resultados:

| Conjunto | Resultado |
|---|---|
| test (general) | 100/100 |
| test2 | 57/60 |
| test3 (lugares destacados) | 59/60 |
| test4 (fechas) | 59/60 |
| test5 (totales y festivos) | 55/60 |
| test con modelo base Qwen3.5-2B sin ajustar | 9/100 |

Caveat del autor: los conjuntos de evaluación se reutilizaron entre versiones (v5 se entrenó después de que v4 evaluara test5), por lo que las puntuaciones pueden ser optimistas. Los elementos de evaluación son ficticios y no hay solapamiento de preguntas literales entre entrenamiento y evaluación.

## Requisitos de hardware

- Tamaño del fichero GGUF Q8_0: 2.076.672.576 bytes (aproximadamente 2,1 GB).
- VRAM estimada para inferencia: no se ha publicado un valor oficial; por el tamaño del fichero y la ventana de contexto del modelo base, alrededor de 2,5-4 GB pueden ser suficientes en GPU, aunque no hay cifra oficial.
- GPU recomendadas: no disponible; el tamaño permite ejecución en CPU.
- Cabe en GPU de consumo: previsiblemente en tarjetas con 4 GB o más de VRAM (p. ej. GTX 1650, RTX 3050), pero no está confirmado en la documentación.
- Opciones de despliegue: llama.cpp y derivados (formato GGUF). No se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. Como referencia, el único punto de comparación documentado es el modelo base Qwen/Qwen3.5-2B sin ajustar (9/100 en el conjunto test frente a 100/100 de photo-sql-v5), lo que evidencia la especialización del ajuste.

| Modelo | Parametros | Contexto | Evaluacion (test) | Licencia | Formato |
|---|---|---|---|---|---|
| photo-sql-v5-gguf | ~1,94 mil millones | no disponible | 100/100 | Apache-2.0 | GGUF Q8_0 |
| Qwen/Qwen3.5-2B (base) | ~1,94 mil millones | no disponible | 9/100 | Apache-2.0 | safetensors (no disponible en repo) |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de dominio ultraespecífico: solo consulta la tabla `photos` y depende del system prompt exacto de photo-query; fuera de ese contexto su utilidad es muy limitada.
- No accede al contenido visual de las fotografías; preguntas sobre personas, escenas o parámetros de captura devuelven `SELECT 'UNSUPPORTED';`.
- El SQL generado puede ser incorrecto; el autor recomienda ejecución con conexión de solo lectura y restricción de tablas accesibles.
- Entrenamiento exclusivamente con datos sintéticos y plantillas fijas; sin exposición a consultas reales de usuarios, riesgo alto de sobreajuste a los patrones de entrenamiento.
- Las evaluaciones se reutilizaron entre versiones y los elementos evaluados son ficticios, lo que puede inflar los resultados.
- Sin información sobre sesgos, alucinación, contexto máximo o comportamiento multilingüe fuera del chino tradicional.
- Licencia Apache-2.0 compatible con uso comercial, pero hereda las restricciones y condiciones de uso de Qwen/Qwen3.5-2B.
- Sin benchmarks de latencia, throughput ni requisitos oficiales de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tototal999/photo-sql-v5-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio del proyecto photo-query: https://github.com/tototal999/photo-query
