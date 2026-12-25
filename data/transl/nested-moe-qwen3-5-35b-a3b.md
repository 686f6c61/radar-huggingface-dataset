# Transl/Nested-MoE-Qwen3.5-35B-A3B

## Resumen

Nested-MoE-Qwen3.5-35B-A3B es un fine-tuning por destilación del modelo multimodal Qwen3.5-35B-A3B, desarrollado por el autor Transl, que introduce un método de poda estructurada de expertos en el que un mismo modelo puede exportarse con entre 16 y 256 expertos por capa sin reentrenar. El resultado es una familia de modelos derivada de un único checkpoint, lo que permite ajustar el consumo de memoria al presupuesto de hardware disponible.

El modelo se destiló sobre 16.000 pares imagen-pregunta durante aproximadamente una época (125 pasos). Manteniendo 128 de los 256 expertos, el tamaño de los pesos baja de 65,39 GiB a 35,37 GiB y la puntuación media en nueve benchmarks se sitúa en 70,97, el 97,1 % de la media del modelo profesor congelado (73,11). Cada token activa siempre 8 expertos, independientemente del número exportado.

Es relevante porque aborda un problema práctico de los MoE grandes: obtener variantes de menor huella de memoria sin volver a entrenar cada tamaño, algo útil para desplegar en GPUs con 24 GiB o similares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts anidado (nested MoE), multimodal, sobre Qwen3.5-35B-A3B |
| Parametros totales | No disponible de forma verificada; el nombre indica 35B y el recuento de parámetros del repo no está verificado (no inferir de ahí) |
| Parametros activos | 8 expertos por token (A3B en el nombre sugiere ~3B activos, dato no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos exportables en safetensors según presupuesto de expertos) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-35B-A3B, un transformer MoE multimodal con enrutamiento por token, y aplica una técnica de "MoE anidado": en cada capa se ordenan los expertos y se destilan conjuntamente dos tamaños muestreados por paso durante 125 pasos sobre 16.000 pares imagen-pregunta (aproximadamente una época). Las exportaciones más pequeñas conservan los primeros expertos del ranking de cada capa, de modo que todos los tamaños comparten una jerarquía consistente.

La innovación clave es que permite exportar cualquier número entero de expertos entre 16 y 256 por capa sin reentrenar, manteniendo la activación de 8 expertos por token. No se documenta en la información disponible si hubo RLHF o DPO adicionales más allá de la destilación; el pipeline es de image-text-to-text, con soporte multilingüe presumible por el modelo base pero no detallado.

## Capacidades

- Generación de texto y razonamiento conversacional sobre entradas de imagen y texto (image-text-to-text).
- Comprensión visual: el modelo puede analizar imágenes (gráficos, gráficas, diagramas) y responder preguntas sobre ellas, como se muestra en el ejemplo de seleccionar la barra más alta de un gráfico.
- Exportación ajustable en tamaño: de 16 a 256 expertos por capa, con activación fija de 8 expertos.
- Uso multimodal heredado del modelo base Qwen3.5-35B-A3B.
- No se documenta explícitamente tool calling, agentes, vision, audio ni thinking mode en la información disponible (salvo visión por el pipeline).

## Casos de uso

- Análisis de gráficos e informes: dado un gráfico o figura, el modelo responde preguntas sobre valores o elementos, útil en aplicaciones de business intelligence con presupuestos de memoria limitados.
- Despliegue en servidores con 24 GiB de VRAM: exportando con 64 expertos por capa (20,36 GiB de pesos), se puede servir un modelo multimodal sin necesitar GPUs de gran capacidad.
- Prototipado en CPU: las exportaciones pequeñas (32 o 48 expertos) permiten ejecutar inferencia en CPU para validación y pruebas, como ilustra el quick start del autor.
- Ajuste a presupuesto en producción: seleccionar el tamaño de exportación según costo/latencia (por ejemplo, 96 expertos) para equilibrar precisión (media 68,09) y memoria (27,87 GiB).
- Investigación en MoE y destilación: servir como referencia reproducible para estudiar poda y destilación conjunta de expertos en modelos multimodales.
- Asistente de accesibilidad visual: describir o responder preguntas sobre imágenes en aplicaciones donde no hay GPU de alto rango disponible, recurriendo a una exportación de menor tamaño.

## Benchmarks y rendimiento

Las puntuaciones del autor corresponden al promedio no ponderado de nueve benchmarks en escala 0-100, según el tamaño de exportación:

| Expertos por capa | Pesos (GiB) | Puntuación media |
|---:|---:|---:|
| 16 | 9.11 | 41.72 |
| 32 | 12.86 | 52.66 |
| 48 | 16.61 | 56.30 |
| 64 | 20.36 | 60.60 |
| 96 | 27.87 | 68.09 |
| 128 | 35.37 | 70.97 |
| 192 | 50.38 | 73.43 |
| 256 | 65.39 | 73.97 |

El checkpoint destilado (256 expertos) alcanza una media de 73,97, frente a 73,11 del profesor congelado; con 128 expertos mantiene 70,97 (97,1 % del profesor). No se detallan los nombres individuales de los nueve benchmarks ni resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM para pesos: de 9,11 GiB (16 expertos) a 65,39 GiB (256 expertos), según exportación.
- Con 24 GiB reservados para pesos, la exportación recomendada es de 64 expertos (20,36 GiB, media 60,60).
- Descarga inicial: 65,41 GiB (descarga por shards; reservar 20,36 GiB en disco para pesos exportados y hasta 1,78 GiB para un shard temporal).
- GPU recomendadas: no documentadas explícitamente; por tamaño, exportaciones de 64-128 expertos caben en GPUs consumer de 24 GiB (p. ej. RTX 4090) o en A100/H100 con holgura; no se especifican modelos concretos.
- Opciones de despliegue: la herramienta propia del proyecto `nmoe` (planificación, descarga, verificación y ejecución) con soporte de CPU y GPU; integración vía `transformers`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros / activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nested-MoE-Qwen3.5-35B-A3B (128 exp.) | 35B / 8 expertos por token | no disponible | media 70,97 (9 benchmarks) | Apache 2.0 | Hugging Face (52 descargas) |
| Nested-MoE-Qwen3.5-35B-A3B (256 exp., destilado) | 35B / 8 expertos por token | no disponible | media 73,97 | Apache 2.0 | Hugging Face |
| Qwen3.5-35B-A3B (profesor) | 35B / 8 expertos por token | no disponible | 73,11 (profesor congelado) | no disponible aquí (modelo base) | Hugging Face |
| Otros MoE multimodales de ~35B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las exportaciones pequeñas pierden precisión: de 70,97 (128 expertos) a 60,60 (64) y 41,72 (16); el autor recomienda validar en las tareas propias.
- El recuento de parámetros del repo no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- No se documentan sesgos, riesgos de alucinación ni idiomas soportados; debe asumirse el comportamiento del modelo base Qwen3.5-35B-A3B.
- La longitud de contexto no está disponible.
- Licencia Apache 2.0: uso comercial permitido, pero consultar NOTICE por modificaciones respecto al modelo base.
- El método depende de la herramienta `nmoe` y del repositorio del autor; la compatibilidad con stacks estándar de serving no está documentada.
- El ejemplo de inferencia en CPU requiere RAM adicional para la caché KV y el runtime, no cuantificada.
- Solo 52 descargas y 0 likes: comunidad mínima, soporte limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Transl/Nested-MoE-Qwen3.5-35B-A3B
- Paper (arXiv): https://arxiv.org/abs/2612.37744
- Código: https://github.com/Transl9/Nested-MoE
- Checkpoints: https://github.com/Transl9/Nested-MoE#checkpoints
- Guía de despliegue: https://github.com/Transl9/Nested-MoE/blob/main/docs/INFERENCE.md
- Guía de despliegue en chino: https://github.com/Transl9/Nested-MoE/blob/main/docs/INFERENCE.zh-CN.md
- Método: https://github.com/Transl9/Nested-MoE/blob/main/docs/METHODS.md
- Entrenamiento: https://github.com/Transl9/Nested-MoE/blob/main/docs/TRAINING.md
- Memoria: https://github.com/Transl9/Nested-MoE/blob/main/docs/MEMORY.md
- Validación: https://github.com/Transl9/Nested-MoE/blob/main/docs/VALIDATION.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
