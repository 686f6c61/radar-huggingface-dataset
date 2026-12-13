# rob-x-ai/kai-decider-35b-qwen4-MLX-8bit

## Resumen

Kai-decider-35b-qwen4 MLX 8-bit es una conversión cuantizada del modelo de decisión `kroonen-ai/kai-decider-35b-qwen4`, publicada por el usuario rob-x-ai. No es un modelo generativo al uso: lee un estado y una serie de preguntas tipadas (`choice`, `noul`, `score`) y devuelve una probabilidad para cada opción, extraída de la distribución del siguiente token sobre las etiquetas de las opciones. Está pensado para tareas de clasificación y decisión estructurada, no para diálogo libre.

La conversión se ha realizado con mlx-lm en el commit `7b35ab5`, correspondiente a un pull request aún no fusionado que añade soporte para Qwen4 MoE. Los pesos se han cuantizado a 8 bits en formato afín con tamaño de grupo 64, dando un repositorio de 59,0 GB. Según los safetensors, el modelo declara 55.518.000.128 parámetros totales, aunque la nomenclatura "35b" del nombre sugiere que se refiere a los parámetros activos de una arquitectura MoE.

El modelo es relevante por su enfoque poco habitual (un "decision model" con pipeline de `text-classification`) y por estar adaptado al ecosistema MLX de Apple Silicon, aunque la validación reportada se hizo sobre CUDA. La licencia es propietaria (`muse-spark-open`) y el único idioma declarado es el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (según tag `qwen4_moe` y PR de mlx-lm) |
| Parametros totales | 55.518.000.128 |
| Parametros activos | no disponible (el nombre indica "35b") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit afín, group size 64 (MLX); existe versión 4-bit MLX y GGUF |
| Idiomas soportados | en |
| Licencia | muse-spark-open (propietaria, `license: other`) |
| Formato de pesos | safetensors (MLX), GGUF disponible en otro repo |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen4, según la etiqueta `qwen4_moe` y la dependencia del pull request #2140 de mlx-lm que añade soporte para dicha arquitectura. El modelo se ha especializado como "decision model": en lugar de generar texto, calcula logits sobre los tokens que representan las etiquetas de las opciones y los transforma en probabilidades calibradas mediante temperaturas por tipo de pregunta (`choice` 0,973, `noul` 1, `score` 0,91), definidas en el `decision.json` del repositorio.

No se dispone de información detallada sobre el número de tokens de entrenamiento ni sobre la composición del dataset en la información proporcionada. La model card indica que los detalles de datos de entrenamiento, exposición a benchmarks y licencia son los mismos que los del modelo base `kroonen-ai/kai-decider-35b-qwen4`. Sí se documenta un proceso de descontaminación de benchmarks: antes del entrenamiento se comprobó cada fila contra todos los ítems de los benchmarks públicos (Typed Decisions, OpenDecisions, JevBench, DecisionPivot, BEV y el suite Decision Index 0.3), mediante hash exacto, MinHash de 5-gramas de caracteres con umbral 0,7 y coincidencia de secuencias de 13 palabras; se descartaron 45.385 filas. Persiste solapamiento a nivel de fuente con otros datasets públicos.

## Capacidades

- Clasificación y decisión estructurada: responde preguntas de tipo `choice` (probabilidad por criterio), `noul` (probabilidad de verdadero) y `score` (probabilidad por nivel y valor esperado).
- Lectura de estados estructurados, incluidos objetos JSON anidados.
- Salida probabilística calibrada por tipo de pregunta, apta para umbrales y ranking de opciones.
- No es un modelo de generación libre de texto: no se documenta capacidad de diálogo, código, matemáticas ni razonamiento multi-paso generativo.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes.
- Multilingüe: no; solo inglés.
- No se documenta visión, audio ni modo "thinking".

## Casos de uso

- Triaje de facturas y cuentas por cobrar: el modelo recibe un estado JSON con datos de la factura (proveedor, importe, estado de pago, vencimiento) y devuelve la probabilidad de cada estado (`paid`, `overdue`, `draft`), además de la probabilidad de alertar a finanzas y un nivel de urgencia con valor esperado. Es adecuado porque su salida es directamente una distribución calibrada sobre criterios definidos por el usuario.
- Enrutamiento de tickets de soporte: dado un estado con el texto y metadatos del ticket, se definen opciones de cola o departamento y el modelo devuelve la probabilidad de cada una para decidir el enrutamiento con umbral configurable.
- Moderación y políticas: preguntas de tipo `noul` ("¿debería bloquearse?") permiten obtener una probabilidad de verdadero que se compara con un umbral de política, en lugar de depender de una generación de texto ambigua.
- Scoring de leads o solicitudes: preguntas de tipo `score` con niveles ordenados ("puede esperar", "esta semana", "hoy", "ahora") devuelven una distribución y un valor esperado útil para priorizar colas de trabajo.
- Validación de estados en pipelines de datos: comprobar si un registro cumple condiciones declaradas como criterios y usar la probabilidad resultante como señal de confianza para derivar a revisión humana.
- Decisión sobre datos tabulares o JSON en flujos internos: al aceptar estados estructurados y preguntas tipadas, encaja en procesos batch donde cada registro se evalúa contra un conjunto fijo de preguntas y se almacenan las probabilidades para auditoría.

## Benchmarks y rendimiento

La model card reporta comparaciones de la conversión MLX 8-bit frente al modelo bf16 original evaluado en transformers, con las mismas preguntas:

| Benchmark | Coincidencia en opción top | Brecha media de probabilidad | Precisión MLX 8-bit | Precisión bf16 |
|---|---|---|---|---|
| OpenDecisions (40) | 100% | 0,012 | no disponible | no disponible |
| JevBench (40) | 100% | 0,010 | no disponible | no disponible |
| Typed Decisions (200) | 88,0% | 0,079 (máx. 0,52) | 0,620 | 0,665 |

Además, la model card del modelo base indica una puntuación de decisión de 82,09 en el conjunto de test reservado, frente a 75,19 de su modelo base. No se han publicado en la información disponible resultados desglosados por familia ni de benchmarks públicos adicionales para esta conversión concreta.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 59,0 GB en 8 bits, por lo que la inferencia requiere al menos unos 60 GB de memoria disponible para los pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: la validación se realizó en una RTX PRO 6000 (CUDA, MLX 0.32.5). Por tamaño, encaja en A100 80 GB, H100 80 GB y GPUs profesionales con 64-80 GB.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs de 32-48 GB en esta cuantización de 8 bits. La versión MLX 4-bit del mismo autor reduce el requisito, pero su tamaño exacto no está disponible en la información proporcionada.
- Despliegue: mlx-lm (con el commit `7b35ab5` y el PR #2140), sobre backend MLX CUDA o Apple Silicon. Existe una conversión GGUF para Ollama y llama.cpp en `rob-x-ai/kai-decider-35b-qwen4-GGUF`.
- Latencia y throughput: no disponibles. La model card no reporta métricas de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| kai-decider-35b-qwen4 MLX 8-bit (este) | 55,5 B totales | no disponible | safetensors MLX | muse-spark-open | Decisión/clasificación |
| kroonen-ai/kai-decider-35b-qwen4 | no disponible | no disponible | safetensors bf16 | muse-spark-open | Decisión/clasificación (original) |
| rob-x-ai/kai-decider-35b-qwen4-MLX-4bit | no disponible | no disponible | safetensors MLX | muse-spark-open | Decisión/clasificación (4-bit) |
| rob-x-ai/kai-decider-35b-qwen4-GGUF | no disponible | no disponible | GGUF | muse-spark-open | Decisión/clasificación (GGUF) |

No se dispone de información sobre modelos comparables de otros autores en la misma categoría de "decision models" con preguntas tipadas, por lo que la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- Licencia propietaria `muse-spark-open`: es necesario revisar el archivo `LICENSE-MUSE-SPARK-OPEN.md` antes de cualquier uso comercial; no es una licencia open source estándar.
- Solo inglés: no se declara soporte de otros idiomas, incluido el castellano.
- No es un modelo generativo: no debe usarse para diálogo, redacción, código o razonamiento libre; su uso previsto es la clasificación y decisión estructurada.
- Riesgo de calibración: la brecha media de probabilidad en Typed Decisions es de 0,079 con un máximo de 0,52, y la precisión cae de 0,665 a 0,620 respecto al bf16; conviene validar umbrales sobre datos propios.
- Dependencia de software inestable: requiere un commit concreto de mlx-lm y un pull request no fusionado; la API puede cambiar y romper la integración.
- Validación limitada: la comprobación se hizo en CUDA con una sola GPU y conjuntos pequeños (40 y 200 preguntas), no en Apple Silicon, que es el objetivo declarado de la conversión.
- Solapamiento de fuentes en entrenamiento: aunque se eliminaron 45.385 filas duplicadas de benchmarks, persiste solapamiento a nivel de dataset con fuentes públicas, lo que puede inflar resultados en dominios relacionados.
- Contexto no documentado: se desconoce la longitud máxima de contexto, lo que limita la planificación para estados muy grandes.
- Sesgos: no se documentan análisis de sesgo en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rob-x-ai/kai-decider-35b-qwen4-MLX-8bit
- Modelo base: https://huggingface.co/kroonen-ai/kai-decider-35b-qwen4
- Conversión GGUF: https://huggingface.co/rob-x-ai/kai-decider-35b-qwen4-GGUF
- Conversión MLX 4-bit: https://huggingface.co/rob-x-ai/kai-decider-35b-qwen4-MLX-4bit
- Licencia: https://huggingface.co/rob-x-ai/kai-decider-35b-qwen4-MLX-8bit/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Pull request de mlx-lm con soporte Qwen4 MoE: https://github.com/ml-explore/mlx-lm/pull/2140
