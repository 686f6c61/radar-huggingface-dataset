# Transl/Nested-MoE-Qwen3.6-35B-A3B

## Resumen

Nested-MoE-Qwen3.6-35B-A3B es un fine-tuning por destilación del modelo multimodal Qwen/Qwen3.6-35B-A3B, publicado por el usuario Transl bajo licencia Apache 2.0. Su rasgo diferencial es que permite exportar el modelo con un número variable de expertos por capa enrutada (entre 16 y 256) sin reentrenar, manteniendo siempre 8 expertos activos por token. Esto convierte al modelo en una familia de checkpoints de tamaño ajustable: desde 9,11 GiB de pesos con 16 expertos por capa hasta 65,39 GiB con los 256 originales.

El método consiste en ordenar los expertos de cada capa y destilar conjuntamente dos tamaños muestreados por paso durante 125 pasos (aproximadamente una época) sobre 16K pares imagen-pregunta. Las exportaciones más pequeñas conservan los primeros expertos del ranking de cada capa. Con 128 de 256 expertos por capa, los pesos bajan de 65,39 a 35,37 GiB y el modelo conserva el 97,9 % de la puntuación media del profesor congelado (70,29 frente a 71,78 en nueve benchmarks).

Es relevante porque ofrece un mecanismo de poda estructurada de MoE con presupuesto de memoria configurable en el momento del despliegue, sin necesidad de reentrenar para cada tamaño, y con una curva de compromiso tamaño-rendimiento documentada y reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, clases Qwen3.5 MoE de Transformers; exportación con MoE anidado |
| Parametros totales | No disponible de forma verificada (el recuento de parámetros del repo no está verificado; el nombre indica 35B-A3B) |
| Parametros activos | 8 expertos activos por token (el nombre indica A3B, no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (exportación por número de expertos, no por cuantización numérica) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (exportaciones generadas por la herramienta `nmoe`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.6-35B-A3B, un transformer MoE multimodal con pipeline `image-text-to-text`. Sobre ese profesor congelado se aplica un proceso de destilación con expertos anidados: en cada capa enrutada se ordenan los expertos y, en cada paso de entrenamiento, se destilan conjuntamente dos tamaños muestreados del rango 16-256. Las exportaciones de menor tamaño retienen los primeros expertos del ranking de cada capa, de modo que un mismo checkpoint entrenado sirve para generar variantes de distinto presupuesto de memoria.

El entrenamiento se realizó sobre 16K pares imagen-pregunta durante aproximadamente una época (125 pasos). El runner utiliza las clases Qwen3.5 MoE de Transformers y permite solicitar modo de razonamiento mediante la bandera `--reasoning` (etiquetas think). No se detalla en la información disponible la composición del dataset, el uso de RLHF/DPO ni innovaciones adicionales como decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline es `image-text-to-text`, con ejemplos de preguntas sobre gráficos e imágenes.
- Modo de razonamiento opcional mediante `--reasoning` (etiquetas think).
- Comprensión de imágenes y preguntas visuales (el ejemplo de validación pregunta por la barra más alta de un gráfico).
- Exportación configurable con 16-256 expertos por capa sin reentrenamiento.
- Reutilización offline de exportaciones para generar tamaños más pequeños (por ejemplo, de 96 a 64 expertos).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no especificados).

## Casos de uso

- Despliegue con presupuesto de memoria ajustado: exportar con 64 o 96 expertos por capa (20,36 o 27,87 GiB de pesos) para servidores con VRAM limitada, aceptando la caída de precisión documentada (59,42 y 66,72 de media respectivamente).
- Análisis de gráficos e imágenes en producción: el modelo responde preguntas visuales concretas, como identificar la barra más alta de un gráfico, útil en pipelines de extracción de información de informes y dashboards.
- Evaluación de compromiso tamaño-rendimiento: usar la curva de ocho exportaciones (9,11 a 65,39 GiB) para elegir el punto de operación según la tarea y el hardware disponible.
- Investigación en poda de MoE: el método de ranking de expertos y destilación conjunta de dos tamaños sirve como referencia reproducible para estudiar la poda estructurada de modelos Mixture-of-Experts.
- Generación de variantes bajo demanda: a partir de una exportación de 96 expertos, generar una de 64 sin volver a descargar los 65,41 GiB del modelo completo, útil en entornos con ancho de banda limitado.
- Razonamiento asistido con modo think: activar `--reasoning` para tareas que requieren cadena de razonamiento antes de la respuesta final.

## Benchmarks y rendimiento

La model card publica la puntuación media (sin ponderar) de nueve benchmarks de precisión en escala 0-100 para cada tamaño de exportación:

| Expertos por capa | Pesos (GiB) | Puntuación media |
|---:|---:|---:|
| 16 | 9,11 | 38,16 |
| 32 | 12,86 | 48,99 |
| 48 | 16,61 | 53,99 |
| 64 | 20,36 | 59,42 |
| 96 | 27,87 | 66,72 |
| 128 | 35,37 | 70,29 |
| 192 | 50,38 | 72,94 |
| 256 | 65,39 | 74,71 |

El profesor congelado obtiene una media de 71,78; la exportación de 128 expertos alcanza el 97,9 % de esa media. No se detallan en la información disponible los nombres individuales de los nueve benchmarks ni sus resultados por separado.

## Requisitos de hardware

- VRAM estimada: depende del tamaño de exportación; los pesos ocupan entre 9,11 GiB (16 expertos) y 65,39 GiB (256 expertos). Hay que añadir memoria para la caché KV y el runtime, no cuantificada en la información disponible.
- Descarga inicial: la primera exportación descarga 65,41 GiB, un shard cada vez; se recomienda reservar 27,87 GiB en disco para los pesos de una exportación de 96 expertos y hasta 1,78 GiB para un shard temporal, más espacio para metadatos y cachés.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; la documentación enlazada incluye una guía de memoria (`docs/MEMORY.md`) para comprobar el uso de VRAM antes del despliegue.
- Opciones de despliegue: herramienta propia `nmoe` (comandos `plan`, `download`, `verify`, `run`, `export`) sobre las clases Qwen3.5 MoE de Transformers; se menciona ejecución en CPU para comprobaciones, con una build de PyTorch compatible y RAM adicional para la caché KV.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nested-MoE-Qwen3.6-35B-A3B (128 expertos) | 35B-A3B (no verificado) | No disponible | Media 70,29 en 9 benchmarks | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.6-35B-A3B (profesor) | 35B-A3B (no verificado) | No disponible | Media 71,78 en 9 benchmarks | No disponible | Hugging Face |
| Nested-MoE-Qwen3.6-35B-A3B (64 expertos) | 35B-A3B (no verificado) | No disponible | Media 59,42 en 9 benchmarks | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La precisión cae de forma apreciable en exportaciones pequeñas: con 16 expertos la media baja a 38,16 frente a 74,71 con 256.
- La model card recomienda probar la exportación elegida en las tareas propias antes de desplegar y comprobar la memoria de GPU.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- El entrenamiento se hizo sobre 16K pares imagen-pregunta durante una época, un volumen reducido que puede limitar la generalización fuera del dominio de destilación.
- No se especifican los idiomas soportados ni el uso de RLHF/DPO.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.
- Licencia Apache 2.0: uso comercial permitido; véase el archivo NOTICE para las modificaciones.
- El proceso de exportación requiere descargar primero los 65,41 GiB completos, lo que exige espacio en disco y ancho de banda considerables.

## Enlaces

- Hugging Face: https://huggingface.co/Transl/Nested-MoE-Qwen3.6-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Código: https://github.com/Transl9/Nested-MoE
- Checkpoints: https://github.com/Transl9/Nested-MoE#checkpoints
- Guía de despliegue: https://github.com/Transl9/Nested-MoE/blob/main/docs/INFERENCE.md
- Guía de despliegue en chino: https://github.com/Transl9/Nested-MoE/blob/main/docs/INFERENCE.zh-CN.md
- Método: https://github.com/Transl9/Nested-MoE/blob/main/docs/METHODS.md
- Entrenamiento: https://github.com/Transl9/Nested-MoE/blob/main/docs/TRAINING.md
- Memoria: https://github.com/Transl9/Nested-MoE/blob/main/docs/MEMORY.md
- Validación: https://github.com/Transl9/Nested-MoE/blob/main/docs/VALIDATION.md
- Resultados por presupuesto: https://github.com/Transl9/Nested-MoE/blob/main/results/budgets.csv
