# technobasant/qwen3.5-4b-trino-sql-v6

## Resumen

`technobasant/qwen3.5-4b-trino-sql-v6` es un modelo de lenguaje decoder-only de 4B parámetros, derivado de Qwen3.5-4B mediante un fine-tune LoRA (rango 16, alpha 16, 0,667 % de pesos entrenables) fusionado en la base y cuantizado a Q4_K_M en formato GGUF. Lo desarrolla Basant Bhattarai (usuario `technobasant`) y está especializado en text-to-SQL para el motor Trino: dada una pregunta en inglés y las definiciones `CREATE TABLE` de las tablas implicadas, genera una única consulta `SELECT` de solo lectura.

El modelo se publica como artefacto de investigación de un estudio de viabilidad preregistrado que, según el propio autor, **no superó la barrera preregistrada**: sobre 900 preguntas ciegas (fresh3, fresh4 y fresh5, 36 plantillas no vistas) el pipeline P6 (modelo + 3 ejemplos recuperados + hasta 3 turnos de reparación, no incluido en el repositorio) alcanzó 61,6 % de exactitud de ejecución y 88,8 % de SQL válido, frente a la barrera fijada del 98 % de SQL válido. El archivo GGUF por sí solo (configuración C6, zero-shot + un reintento) obtuvo 55,0 % de exactitud de ejecución y 85,3 % de SQL válido sobre fresh3 (300 preguntas).

Su relevancia práctica es acotada pero concreta: es un modelo pequeño, con licencia Apache-2.0, ejecutable en hardware de consumo, pensado para entornos donde la pregunta y el esquema no pueden salir de la red local. El propio autor lo posiciona como ayuda de redacción supervisada por un analista, no como componente de BI desatendido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-4B), fine-tune LoRA fusionado y cuantizado |
| Parametros totales | 4B (modelo base Qwen3.5-4B); recuento no verificado en la información disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (límite usado en la evaluación; prompts fuera de ese rango quedan fuera de alcance) |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado y medido) |
| Idiomas soportados | Inglés para preguntas, Trino SQL para respuestas |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`qwen3.5-4b-trino-sql-v6-end-Q4_K_M.gguf`, 2.815.884.448 bytes / 2,82 GB / 2,62 GiB) |

Datos adicionales del archivo: SHA-256 `25ac582d8bfa2b8fff9acb9e1619cfb70caf9f64f2a2a75988a8d64031bfb81e`; tamaño del prompt medio de 910 tokens en configuración C6, frente a 2.357 tokens en la configuración base (A).

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B (referenciado en la model card como `unsloth/Qwen3.5-4B`, espejo de `Qwen/Qwen3.5-4B`, Apache 2.0), un transformer decoder-only. Sobre él se aplicó un fine-tune LoRA de rango 16 y alpha 16, con el 0,667 % de los pesos entrenables, que se fusionó en los pesos base antes de cuantizar a Q4_K_M. La versión publicada es el checkpoint final (v6, diciembre de 2026).

Los datos de entrenamiento combinan Trino sobre los conectores `tpch` y `tpcds` (esquema `tiny`) junto con preguntas de BIRD y Spider transpiladas a Trino. El dataset asociado es `technobasant/lakehouse-sql-slm`. La tarea entrenada es estricta: generar un único `SELECT` de solo lectura a partir de una pregunta y de las definiciones `CREATE TABLE` de las tablas implicadas. No se documenta en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni el uso de RLHF o DPO. La evaluación se realiza ejecutando el SQL en Trino 484 y comparando conjuntos de resultados, no comparando el texto de la consulta.

## Capacidades

- Generación de consultas Trino `SELECT` de solo lectura a partir de una pregunta en inglés y un esquema dado.
- Condicionamiento sobre definiciones `CREATE TABLE` incluidas en el prompt.
- Funcionamiento en modo zero-shot con reintento (configuración C6) y en pipeline con ejemplos recuperados y turnos de reparación (configuración P6, fuera del repositorio).
- Salida en formato conversacional compatible con endpoints (`endpoints_compatible`, `conversational`).
- Ejecución local mediante llama.cpp (etiqueta `llama.cpp` y librería `gguf`).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada: inglés como idioma de entrada y Trino SQL como salida; preguntas no inglesas quedan explícitamente fuera de alcance.

## Casos de uso

- Borrador de consultas para analistas en red aislada: el modelo recibe la pregunta y los `CREATE TABLE` y devuelve un `SELECT` que el analista revisa antes de ejecutar. Es el caso de uso declarado por el autor y el único recomendado, dado que el 30,7 % de las respuestas P6 que se ejecutaron devolvieron filas incorrectas.
- Asistencia a ingenieros de datos sobre esquemas tipo `tpch`/`tpcds`: el entrenamiento cubre esos conectores con el esquema `tiny`, por lo que las consultas sobre ese dominio son las más fiables.
- Explotación de datos en entornos con requisitos de confidencialidad: al ser un GGUF de 2,82 GB ejecutable en local, la pregunta y el esquema no salen de la red, que es la justificación explícita del autor frente a alternativas alojadas.
- Generación de SQL como paso previo a revisión humana en pipelines de análisis: el prompt medio de 910 tokens en C6 reduce el coste de contexto frente a la configuración base (2.357 tokens), lo que abarata la integración en flujos con muchos esquemas.
- Evaluación comparativa de text-to-SQL en Trino: el modelo sirve como referencia reproducible (SHA-256 publicado, dataset y splits identificados) para medir exactitud de ejecución y tasa de SQL válido en preguntas ciegas.
- Prototipado de asistentes de consulta con reparación iterativa: combinado con ejemplos recuperados y hasta tres turnos de reparación (pipeline P6) sube la exactitud de ejecución del 55,0 % al 61,6 %, útil para estudiar estrategias de auto-corrección.
- Filtrado previo de preguntas fuera de dominio: la tasa de SQL válido del 93,8 % en UniQL (BIRD dev transpilado a Trino) indica que el modelo produce SQL sintácticamente ejecutable con frecuencia, aunque la exactitud de ejecución cae al 46,8 %.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Configuracion | Conjunto de evaluacion | Exactitud de ejecucion | Tasa de SQL valido |
|---|---|---|---|
| P6 (modelo + 3 ejemplos recuperados + hasta 3 turnos de reparacion; no incluido en el repositorio) | fresh3 + fresh4 + fresh5, 900 preguntas ciegas, 36 plantillas | 61,6 % | 88,8 % (barrera de release: 98 %) |
| C6 (archivo solo, zero-shot + un reintento) | fresh3, 300 preguntas ciegas | 55,0 % | 85,3 % (barrera de release: 98 %) |
| C6 (archivo solo, zero-shot + un reintento) | UniQL (BIRD dev transpilado a Trino, 1.514 preguntas), fuera de dominio | 46,8 % | 93,8 % |

Datos de contexto aportados por el autor: la línea base sin ajustar (modelo base con prompt de reglas, configuración A) obtuvo 256 de 900 (28,4 %) correctas y 72,3 % de SQL válido. La referencia alojada Claude Haiku 5.5, con prompt de línea base y un reintento, obtuvo 798 de 900 (88,7 %) con 100,0 % de SQL válido, a 1,10 USD por 1.000 preguntas en tarifas de lista y esfuerzo de razonamiento alto (0,87 USD con esfuerzo bajo en fresh5). De las respuestas P6 que se ejecutaron, el 30,7 % devolvió filas incorrectas.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 2,82 GB (2,62 GiB), por lo que la inferencia completa cabe en torno a 3-4 GB de VRAM sumando la caché KV para el contexto evaluado de 8.192 tokens; la información disponible no publica una medición de VRAM.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño del archivo, cualquier GPU consumer con 4 GB o más de VRAM debería poder cargarlo, pero no hay datos medidos.
- Cabe en GPU consumer: sí, por tamaño del archivo; no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp (etiqueta explícita), GGUF como formato de pesos y `endpoints_compatible` en los metadatos. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud de ejecucion | Tasa de SQL valido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-4B (base, configuracion A con prompt de reglas) | 4B | 8.192 tokens (usado en la evaluacion) | 28,4 % (256/900) | 72,3 % | Apache-2.0 | Hugging Face |
| Claude Haiku 5.5 (referencia alojada, prompt de linea base + un reintento) | No disponible | No disponible | 88,7 % (798/900) | 100,0 % | Propietaria | API de Anthropic |
| technobasant/qwen3.5-4b-trino-sql-v6 (C6, archivo solo) | 4B | 8.192 tokens | 55,0 % (165/300) | 85,3 % | Apache-2.0 | Hugging Face |
| technobasant/qwen3.5-4b-trino-sql-v6 (P6, pipeline completo) | 4B | 8.192 tokens | 61,6 % (554/900) | 88,8 % | Apache-2.0 | Hugging Face (pipeline no incluido) |

## Limitaciones y advertencias

- El modelo no superó la barrera preregistrada del estudio: falla el umbral fijado del 98 % de SQL válido en todos los conjuntos evaluados (88,8 % en P6, 85,3 % en C6, 93,8 % en UniQL).
- Riesgo alto de respuestas incorrectas silenciosas: el 30,7 % de las respuestas P6 ejecutadas devolvieron filas equivocadas y Trino no informa de error alguno. Uso desaconsejado en BI desatendido o en cualquier ruta donde nadie lea el SQL antes de usar el resultado.
- Fuera de alcance las cargas de escritura (`INSERT`, DDL, `CALL`, `SET SESSION`); el modelo está entrenado para devolver un único `SELECT` de solo lectura y el script `run_example.py` rechaza cualquier otra cosa.
- Solo se midió el archivo Q4_K_M y el modelo base Qwen3.5-4B; otras cuantizaciones y otras bases no están evaluadas.
- Prompts por encima de los 8.192 tokens de contexto usados en la evaluación y preguntas que no sean en inglés quedan fuera de alcance.
- Dialecto restringido a Trino: BIRD y Spider se transpilaron a Trino durante el entrenamiento, por lo que el rendimiento en otros dialectos SQL no está medido.
- Datos de entrenamiento sesgados al dominio `tpch`/`tpcds` (esquema `tiny`) y a plantillas de BIRD y Spider; el rendimiento fuera de dominio cae al 46,8 % de exactitud de ejecución en UniQL.
- Licencia Apache-2.0 en los pesos; el autor remite a la sección de procedencia de datos y licencias de la model card para detalles sobre el dataset de entrenamiento.
- Métricas declaradas por el autor y marcadas como no verificadas en el model-index; no hay evaluación independiente disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/technobasant/qwen3.5-4b-trino-sql-v6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/technobasant/lakehouse-sql-slm
- Repositorio de evaluacion (referenciado en la model card, `results/main_table.json` y `python -m eval.figure`): no disponible como URL en la informacion proporcionada
- Paper, blog, demo: no disponible en la informacion proporcionada
