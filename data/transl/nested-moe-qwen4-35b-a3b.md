# Transl/Nested-MoE-Qwen4-35B-A3B

## Resumen

Nested-MoE-Qwen4-35B-A3B es un fine-tune por destilación del modelo multimodal Qwen4-35B-A3B, publicado por el usuario Transl bajo el repositorio `Transl/Nested-MoE-Qwen4-35B-A3B`. Su singularidad no reside en una arquitectura nueva, sino en el método de exportación: el modelo permite escoger entre 16 y 256 expertos por capa enrutada sin reentrenar, manteniendo siempre 8 expertos activos por token. El checkpoint publicado corresponde a la exportación completa con 256 expertos por capa (104,24 GiB de pesos), pero la herramienta `nmoe` permite recortar el modelo a presupuestos menores, reduciendo el tamaño en disco hasta 47,96 GiB con 16 expertos.

El modelo se destiló sobre 16.000 pares imagen-pregunta durante aproximadamente una época (125 pasos), partiendo del modelo base Qwen/Qwen4-35B-A3B. La relevancia práctica está en que ofrece un mecanismo de ajuste de presupuesto de cómputo y memoria a posteriori: el usuario elige cuántos expertos conservar por capa según su restricción de VRAM o disco, con una curva de rendimiento documentada en 15 tamaños evaluados. Con 128 de 256 expertos, los pesos bajan de 104,24 a 74,22 GiB y la media en nueve benchmarks se mantiene en el 97,3 % del profesor congelado (74,66 frente a 76,73).

El modelo tiene 55.964.637.075 parámetros totales según los metadatos del Hub, pipeline `image-text-to-text`, licencia Apache 2.0 y se distribuye en formato safetensors compatible con `transformers`. No se han publicado datos sobre longitud de contexto, idiomas soportados ni cuantizaciones en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) anidada, tipo `qwen4_moe`, multimodal imagen-texto |
| Parametros totales | 55.964.637.075 (metadatos del Hub); pesos del checkpoint completo: 104,24 GiB |
| Parametros activos | 8 expertos activos por token (el número de parámetros activos no está disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 111,9 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE multimodal de Qwen4-35B-A3B y añade el mecanismo Nested-MoE: en cada capa enrutada se ordenan los expertos y se destilan conjuntamente dos tamaños muestreados por paso durante 125 pasos. Las exportaciones más pequeñas conservan los primeros expertos del ranking de cada capa. El resultado es un conjunto de checkpoints anidados donde un mismo entrenamiento produce modelos de 16 a 256 expertos por capa, siempre con 8 expertos activos por token.

El entrenamiento se realizó sobre 16.000 pares imagen-pregunta durante aproximadamente una época. Se evaluaron 15 tamaños de exportación, ocho de ellos muestreados durante el entrenamiento y siete nunca vistos; en estos últimos, la media de cada tamaño quedó entre las de los dos tamaños muestreados vecinos (por ejemplo, 64, 80 y 96 expertos obtuvieron 63,04, 66,20 y 69,68 respectivamente). El checkpoint publicado con 256 expertos es el destilado; el profesor congelado obtiene una media de 76,73 frente a 78,01 del modelo destilado completo. No se detalla en la información disponible si hubo RLHF, DPO ni la composición exacta del dataset.

## Capacidades

- Generación de texto y razonamiento multimodal imagen-texto (pipeline `image-text-to-text`).
- Comprensión de imágenes y preguntas visuales: el ejemplo de la model card muestra una pregunta sobre un gráfico de barras con respuesta de opción múltiple.
- Exportación ajustable de expertos por capa entre 16 y 256 sin reentrenamiento, con 8 expertos activos por token en todos los casos.
- Inferencia en CPU mediante mapeo de memoria (`--mmap-ngram`) con una tabla n-gram de 38,15 GiB leída bajo demanda.
- Verificación local del tokenizador y del código del procesador antes de cargarlos.
- Soporte de `transformers` y de endpoints compatibles según las etiquetas del Hub.
- No se documentan en la información disponible capacidades de tool calling, agentes, modo thinking, audio ni multilingüismo explícito.

## Casos de uso

- Despliegue con presupuesto de VRAM limitado: usando `nmoe export --experts 40` se obtiene un modelo de 53,58 GiB con media 56,24, adecuado para servidores con una sola GPU de 80 GB o para inferencia en CPU con mmap.
- Evaluación de compromiso precisión-memoria: la curva de 15 tamaños permite elegir el punto de operación (por ejemplo, 96 expertos con 66,72 GiB y media 69,68) según el SLA de latencia y la memoria disponible.
- Análisis de gráficos y documentos visuales: el pipeline imagen-texto permite responder preguntas sobre figuras, tablas o capturas, como en el ejemplo de la model card con un gráfico de barras.
- Investigación sobre destilación de MoE: el repositorio incluye documentación de método y entrenamiento (`docs/METHODS.md`, `docs/TRAINING.md`) para reproducir el esquema de destilación anidada sobre datos propios.
- Inferencia offline en CPU: con `nmoe run --device cpu --mmap-ngram` se puede ejecutar el modelo sin GPU, reservando RAM para la caché KV y la tabla n-gram.
- Prototipado de asistentes visuales en entornos con `transformers`: al ser compatible con la librería y con safetensors, se integra en pipelines existentes de imagen-texto.
- Validación de exportaciones antes de producción: `nmoe verify` comprueba la integridad de una exportación, útil en pipelines de CI que generan checkpoints recortados.

## Benchmarks y rendimiento

La model card publica la media no ponderada de nueve benchmarks de precisión (escala 0-100) para 15 tamaños de exportación. No se detallan los nombres individuales de los nueve benchmarks en la información disponible.

| Expertos por capa | Pesos (GiB) | Media (0-100) | Muestreado en entrenamiento |
|---:|---:|---:|:---:|
| 16 | 47,96 | 43,08 | Sí |
| 24 | 49,83 | 49,54 | No |
| 32 | 51,71 | 54,02 | Sí |
| 40 | 53,58 | 56,24 | No |
| 48 | 55,46 | 58,76 | Sí |
| 56 | 57,34 | 60,59 | No |
| 64 | 59,21 | 63,04 | Sí |
| 80 | 62,97 | 66,20 | No |
| 96 | 66,72 | 69,68 | Sí |
| 112 | 70,47 | 73,34 | No |
| 128 | 74,22 | 74,66 | Sí |
| 160 | 81,73 | 75,70 | No |
| 192 | 89,23 | 77,56 | Sí |
| 224 | 96,74 | 77,74 | No |
| 256 | 104,24 | 78,01 | Sí |

Referencia del profesor congelado: media 76,73. El modelo con 128 expertos retiene el 97,3 % de esa media. No se han publicado resultados por benchmark individual (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Pesos en disco según exportación: 47,96 GiB (16 expertos) hasta 104,24 GiB (256 expertos); el checkpoint publicado ocupa 104,24 GiB en pesos y el repo 111,9 GB.
- La primera exportación descarga 104,25 GiB, un shard cada vez; se recomienda reservar el espacio de la exportación objetivo más hasta 4,56 GiB para un shard temporal, además de metadatos y cachés.
- Tabla n-gram de 38,15 GiB leída bajo demanda mediante mapeo de memoria, lo que permite inferencia en CPU con RAM adicional para la caché KV y el runtime.
- No se especifican GPU recomendadas (A100, H100, RTX 4090) ni si cabe en GPU de consumo en la información disponible.
- Opciones de despliegue: herramienta propia `nmoe` (`plan`, `download`, `verify`, `run`, `export`) con soporte de CPU y mmap; compatible con `transformers` y safetensors. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nested-MoE-Qwen4-35B-A3B (256 expertos) | 55,96 B totales, 8 activos | no disponible | Media 78,01 en 9 benchmarks | Apache 2.0 | Hugging Face, safetensors |
| Nested-MoE-Qwen4-35B-A3B (128 expertos) | 8 activos, 128 expertos/capa | no disponible | Media 74,66 (97,3 % del profesor) | Apache 2.0 | Exportación con `nmoe` |
| Qwen4-35B-A3B (profesor congelado) | no disponible | no disponible | Media 76,73 en 9 benchmarks | no disponible en la información | Hugging Face |
| Qwen4-35B-A3B (base) | no disponible | no disponible | no disponible | no disponible en la información | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La precisión cae de forma marcada al reducir expertos: de 78,01 con 256 expertos a 43,08 con 16, una pérdida de casi 35 puntos en la media de nueve benchmarks.
- La model card advierte explícitamente de que la precisión puede degradarse en tamaños pequeños y recomienda probar la exportación en las tareas propias antes de desplegar.
- El modelo es un fine-tune por destilación sobre 16.000 pares imagen-pregunta durante una época; el alcance del ajuste es limitado y no se documenta la composición del dataset, por lo que pueden existir sesgos heredados del profesor y del conjunto de destilación.
- Riesgo de alucinación no cuantificado en la información disponible.
- No se documentan idiomas soportados ni longitud de contexto, lo que impide garantizar comportamiento multilingüe o conversaciones de contexto largo.
- La licencia Apache 2.0 permite uso comercial, pero el fichero NOTICE describe una importación opcional de XGrammar en el tokenizador cuyos términos deben revisarse.
- El despliegue requiere la herramienta `nmoe` y Python 3.11; no se documenta compatibilidad con servidores de inferencia estándar como vLLM u Ollama.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, sin historial de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Transl/Nested-MoE-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de código: https://github.com/Transl9/Nested-MoE
- Checkpoints: https://github.com/Transl9/Nested-MoE#checkpoints
- Guía de despliegue: https://github.com/Transl9/Nested-MoE/blob/main/docs/INFERENCE.md
- Guía de despliegue en chino: https://github.com/Transl9/Nested-MoE/blob/main/docs/INFERENCE.zh-CN.md
- Método: https://github.com/Transl9/Nested-MoE/blob/main/docs/METHODS.md
- Entrenamiento: https://github.com/Transl9/Nested-MoE/blob/main/docs/TRAINING.md
- Memoria GPU: https://github.com/Transl9/Nested-MoE/blob/main/docs/MEMORY.md
- Validación: https://github.com/Transl9/Nested-MoE/blob/main/docs/VALIDATION.md
- Resultados Qwen4: https://github.com/Transl9/Nested-MoE/tree/main/results/qwen4
- Resultados por presupuesto: https://github.com/Transl9/Nested-MoE/blob/main/results/budgets.csv
