# pratikgx/bison-1-MLX-4bit

## Resumen

bison-1 MLX 4-bit es una conversión cuantizada a 4 bits del modelo de decisión bison-1 de Baseten (baselabs), empaquetada para ejecutarse en Apple Silicon mediante la librería MLX. No es un modelo conversacional: en lugar de generar texto, puntúa opciones en un único prefill. Recibe un `state` (descripción textual de la situación) y preguntas tipadas (`noul`, `choice` o `score`), y devuelve probabilidades calibradas sobre las alternativas. El modelo base es un transformer denso de 31B parámetros construido sobre Gemma 4 (google/gemma-4-31B-it), con 30.697.345.340 parámetros reales según los safetensors.

La relevancia de esta ficha es doble. Por un lado, demuestra que un modelo de decisión de 31B puede ejecutarse localmente en un equipo de consumo de gama alta (un Mac mini M5 Pro con 64 GB de memoria unificada), reduciendo el peso de 60,88 GB en BF16 a 16,08 GB en 4 bits. Por otro, documenta con mediciones concretas el acuerdo con la API alojada de Baseten (29 de 30 decisiones idénticas en una muestra fija) y el rendimiento en JevBench (221/231). Es un caso de port comunitario, no oficial, realizado con un agente de programación.

La licencia sigue al checkpoint original: MIT y Apache 2.0. El idioma declarado es inglés. La arquitectura subyacente mantiene las particularidades de Gemma 4 que el autor replica en MLX: máscara bidireccional por bloques en las capas de atención completa y capas causales de ventana deslizante, más una cabeza de lectura slot_lm de 256 slots.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Gemma 4 (atención completa con máscara bidireccional por bloques y capas causales de ventana deslizante) |
| Parametros totales | 30.697.345.340 (31B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | MLX affine 4-bit, group size 64 (normas sin cuantizar; embeddings y pesos Linear cuantizados) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT y Apache 2.0 (mit-and-apache-2.0) |
| Formato de pesos | Safetensors (MLX), 16,08 GB en disco frente a 60,88 GB en BF16 |

## Arquitectura y entrenamiento

El modelo base bison-1 es un transformer denso de 31B parámetros derivado de Gemma 4 (google/gemma-4-31B-it). Su particularidad no está en la arquitectura del backbone sino en la ruta de decisión "System One": el modelo no genera texto libre, sino que puntúa las etiquetas de las opciones en un único prefill. Para ello utiliza los prompts qev-labels-v2, una cabeza de lectura slot_lm con 256 slots y los overrides de atención publicados por Baseten (máscara bidireccional por bloques en las capas de atención completa y capas causales de ventana deslizante). El modo de pensamiento debe estar desactivado durante la inferencia.

La conversión a 4 bits se realizó tensor a tensor con `mx.quantize` (afine, group 64), siguiendo las reglas de mlx-lm para Gemma 4: las normas permanecen sin cuantizar y los embeddings y pesos Linear se cuantizan cuando la última dimensión es divisible por 64. El conversor también eleva `per_layer_config` a `global_head_dim=512` y `num_global_key_value_heads=4`, que es lo que mlx-lm lee para las capas de atención completa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Clasificación y decisión sobre opciones: responde preguntas de tipo `choice` devolviendo una distribución de probabilidad sobre las alternativas definidas por el usuario.
- Puntuación de opciones: preguntas de tipo `score` para valorar alternativas en una escala.
- Preguntas de tipo `noul` (sin etiquetas predefinidas), según la convención qev-labels-v2.
- Calibración de probabilidades: el autor reporta una diferencia media absoluta de 0,0176 frente a la API alojada de Baseten.
- Razonamiento de un solo paso ("System One"): no hay cadena de pensamiento ni generación multi-turno.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido conversacional.
- Capacidades multilingües limitadas al inglés.
- Sin capacidades de visión, audio ni modo thinking activable.

## Casos de uso

- Enrutamiento de tickets de soporte: dado un texto de estado con la consulta del cliente, el modelo elige entre categorías como seguimiento de pedido, cancelación o facturación, devolviendo probabilidades que permiten fijar umbrales de derivación a humanos.
- Clasificación de intención en asistentes: puntuar qué quiere el usuario en un único prefill reduce la latencia frente a un modelo generativo, adecuado para preprocesado en pipelines de atención al cliente.
- Moderación y triaje de contenido: asignar probabilidad a categorías predefinidas (aceptable, revisar, bloquear) sobre textos cortos con criterios explícitos.
- Decisión en sistemas de recomendación: puntuar candidatos con un `state` que describe el contexto del usuario y `criteria` que describen cada opción.
- Evaluación automática de respuestas: usar el modo `score` para valorar la calidad de una respuesta generada por otro modelo según rúbricas definidas.
- Clasificación de documentos en local: procesar lotes de textos en un Mac con Apple Silicon sin enviar datos a una API externa, gracias a los 16,08 GB del checkpoint cuantizado.
- Investigación sobre calibración: comparar las probabilidades locales con las de la API alojada para estudiar deriva de cuantización en modelos de decisión.

## Benchmarks y rendimiento

| Benchmark / métrica | Resultado local (MLX 4-bit, M5 Pro 64 GB) | API alojada Baseten |
|---|---|---|
| JevBench, 231 items | 221/231 | 218/231 |
| JevBench easy | 48/48 | 48/48 |
| JevBench original | 72/72 | 72/72 |
| JevBench hard | 101/111 | 98/111 |
| Latencia mediana a 513 tokens (1 warmup + 20 medidas) | 1,544 s por decisión (p95 1,591 s; 0,648 decisiones/s) | No disponible |
| Acuerdo con API alojada (muestra fija de 30 items) | 29/30; diferencia media absoluta de probabilidad 0,0176; máxima 0,248 | Referencia |
| Latencia mediana por item en JevBench | 0,824 s | No disponible |

Nota del autor: las mediciones no son en idle aislado (había otra carga en ejecución) y la comparación con la API alojada es de acuerdo entre runtimes, no de paridad BF16 local. El único desacuerdo fue `hard-opus-b-multi_hop-05`, donde el modelo local predijo 2, la API predijo 3 y la etiqueta gold era 2.

## Requisitos de hardware

- VRAM/memoria unificada: 16,08 GB de pesos en 4 bits; el autor lo ejecuta en un Mac mini M5 Pro con 64 GB de memoria unificada, por lo que el modelo cabe holgadamente en esa configuración.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (M-series Pro/Max/Ultra); no está pensado para CUDA.
- ¿Cabe en GPU de consumo? En el ecosistema Apple, sí en equipos con 32 GB o más de memoria unificada, aunque el autor solo documenta la ejecución en 64 GB. En GPU NVIDIA de consumo no hay soporte nativo de este port MLX.
- Opciones de despliegue: `mlx-lm` 0.32.2 o superior con el directorio `engine/` en `PYTHONPATH`; runtime medido con mlx 0.32.4. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1,544 s por decisión a 513 tokens (p95 1,591 s; 0,648 decisiones/s) en el equipo del autor; 0,824 s de mediana por item en JevBench.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bison-1 MLX 4-bit (este) | 31B denso | No disponible | Decisión por scoring | MIT y Apache 2.0 | Hugging Face, MLX |
| baselabs/bison-1 (BF16) | 31B denso | No disponible | Decisión por scoring | MIT y Apache 2.0 | Hugging Face, API Baseten |
| Gemma 4 31B-it | 31B denso | No disponible | Chat generativo | No disponible en la información | Hugging Face |
| Modelos de clasificación tipo encoder | No disponible | No disponible | Clasificación | No disponible | No disponible |

La comparación con modelos de clasificación de menor tamaño no está documentada en la información proporcionada; el autor solo contrasta con la API alojada del mismo modelo.

## Limitaciones y advertencias

- No es un modelo conversacional: no genera texto; usar un bucle `generate` genérico produce resultados incorrectos. Debe puntuarse en las letras de slot en un único prefill y con el modo de pensamiento desactivado.
- Solo inglés declarado; el rendimiento en otros idiomas no está documentado.
- El port y la cuantización son comunitarios (realizados con un agente de programación), no oficiales de Baseten; pueden existir discrepancias frente al checkpoint BF16.
- La comparación con la API alojada es de acuerdo entre runtimes, no de paridad con el BF16 local; no se ha medido la paridad BF16 frente a 4 bits.
- Las mediciones de latencia se tomaron con otra carga en ejecución y no en idle aislado.
- Riesgo de calibración degradada en dominios alejados de los datos de entrenamiento del modelo base; no se dispone de información sobre sesgos específicos.
- Licencia MIT y Apache 2.0: permite uso comercial, pero conviene revisar `LICENSE` y `NOTICE` del repositorio para las condiciones exactas de atribución.
- Dependencia de versiones concretas de mlx y mlx-lm (0.32.4 y 0.32.2 en las mediciones); versiones distintas pueden alterar los resultados.
- No hay soporte documentado para CUDA, vLLM, llama.cpp, Ollama ni TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pratikgx/bison-1-MLX-4bit
- Modelo base: https://huggingface.co/baselabs/bison-1
- Gemma 4 31B-it: https://huggingface.co/google/gemma-4-31B-it
- Dataset de benchmarks del autor: https://huggingface.co/datasets/pratikgx/bison-1-m5-pro-mac-mini-bench
- Notas de campo (write-up): https://github.com/pratikgx/local-ai-field-notes/blob/main/notes/2026-11-21-baseten-bison-1-mlx.md
- Repositorio de notas: https://github.com/pratikgx/local-ai-field-notes
- MLX: https://github.com/ml-explore/mlx
- Baseten: https://www.baseten.co
- baselabs en Hugging Face: https://huggingface.co/baselabs
