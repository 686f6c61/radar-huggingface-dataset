# sergolsub/d3-ultra-27B-MLX-8bit

## Resumen
d3-ultra-27B-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX del modelo vllm-sr/d3-ultra, publicada por el usuario sergolsub. No es un modelo entrenado desde cero, sino una conversión de pesos BF16 a 8 bits para su uso con `mlx_lm` en Apple Silicon, sin reentrenamiento ni cambios de arquitectura. El repositorio contiene los pesos en formato safetensors con layout MLX, junto con el código de carga (`d3_mlx.py`) y ficheros de configuración para cabezas de decisión.

El modelo subyacente, d3-ultra, declara la arquitectura `qwen3_5` en los tags de Hugging Face y requiere `custom_code` para su carga. Los pesos totales ascienden a 26.085.330.160 parámetros (aproximadamente 26,1 mil millones), lo que sitúa al modelo en la categoría de 27B. La model card describe un modo de inferencia orientado a "decisiones" estructuradas (tipos `noul`, `choice`, `score`, `box`) en lugar de generación de texto libre convencional.

La relevancia de esta ficha radica en que documenta una conversión práctica para hardware Apple: reduce el peso en disco de 52,17 GB (BF16) a 28,15 GB (8 bits) manteniendo métricas de calidad idénticas a las del original según la evaluación del autor, con una latencia mediana de 4.740 ms frente a 189.774 ms del BF16 en un Mac mini M4 Pro de 48 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `qwen3_5` (según tags), requiere `custom_code`; detalles internos no disponibles |
| Parámetros totales | 26.085.330.160 (≈26,1 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits (MLX); existe variante 4 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout MLX), 11 shards; incluye `d3_mlx.py`, `decision_config.json`, `joint_config.json` |

## Arquitectura y entrenamiento
El repositorio no documenta la arquitectura interna más allá del tag `qwen3_5` y la necesidad de `custom_code` para cargar el modelo. La model card indica explícitamente que la conversión se realizó "stream-converted from the upstream BF16 shards (nested text_config)", es decir, que los pesos provienen de shards BF16 con una configuración de texto anidada, y que no hubo reentrenamiento ni modificación arquitectónica: solo cuantización a 8 bits para MLX.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. La model card del repositorio cuantizado tampoco detalla innovaciones técnicas del modelo original. Lo que sí se documenta es la infraestructura de inferencia: un módulo `d3_mlx.py` (46.883 bytes) que implementa la carga y una interfaz `decide()` orientada a tareas de decisión estructurada, con ficheros `decision_config.json` y `joint_config.json` para las cabezas de decisión y conjuntas.

## Capacidades
- Inferencia de decisiones estructuradas mediante la API `decide()`, con tipos de salida `noul` (sí/no), `choice` (selección entre criterios), `score` (puntuación ordinal) y `box` (localización de objetos en imágenes, según el ejemplo de la model card).
- Procesamiento de texto de entrada con instrucciones y criterios definidos por el usuario.
- Capacidad de localización visual (`box`) según el ejemplo incluido, aunque no se detalla si el modelo base es multimodal nativo.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles.
- No se documenta generación de texto libre convencional; la interfaz pública es de decisión.

## Casos de uso
- Clasificación de tickets de soporte: el modelo puede asignar un ticket a un equipo (`choice`) con criterios como facturación o envíos, usando una sola llamada `decide()` por ticket, lo que encaja con la latencia medida de ~4,7 s por decisión.
- Detección de intención de reembolso: con el tipo `noul` y una instrucción como "¿el cliente quiere un reembolso?", el modelo devuelve una decisión binaria adecuada para triaje automático en atención al cliente.
- Priorización de incidencias: el tipo `score` con criterios ordinales ("cosmético", "molesto", "bloqueante") permite clasificar la severidad de errores en sistemas de monitorización o colas de soporte técnico.
- Localización de objetos en imágenes: el tipo `box` permite devolver coordenadas de un objeto descrito (por ejemplo, una señal de stop), útil en pipelines de inspección visual o anotación asistida.
- Enrutamiento de consultas en un chatbot: combinar `choice` y `noul` para decidir si una consulta requiere intervención humana o puede resolverse automáticamente, con criterios configurables por el operador.
- Procesamiento local en Mac: al ejecutarse con MLX en Apple Silicon con 17,44 GB de memoria residente pico, es viable desplegar el modelo en un Mac mini M4 Pro para tareas de decisión en local sin depender de la nube.

## Benchmarks y rendimiento
La model card incluye una evaluación propia del autor (no benchmarks estándar como MMLU o HumanEval) comparando la versión 8 bits con el BF16 original y la versión 4 bits, medida en un Mac mini M4 Pro de 48 GB:

| Versión | Accuracy | noul | choice | score | PPL | KL de salida vs original | Disco | Latencia mediana |
|---|---|---|---|---|---|---|---|---|
| original (BF16) | 87,8 % | 87,5 % | 96,0 % | 80,0 % | 2,534 | referencia | 52,17 GB | 189.774 ms |
| 8 bits (este repo) | 87,8 % | 87,5 % | 96,0 % | 80,0 % | 2,548 | 4,68e-04 | 28,15 GB | 4.740 ms |
| 4 bits | 84,4 % | 90,0 % | 88,0 % | 72,0 % | 2,618 | 2,83e-02 | 15,34 GB | 2.277 ms |

Además, la model card reporta el KL por fila de las probabilidades de decisión: original → 8 bits con media 4,68e-04, p95 2,16e-03 y máximo 5,74e-03 sobre 100 filas. El autor indica que no se realizó auditoría KL a nivel de peso por tensor para este repositorio.

## Requisitos de hardware
- Memoria residente pico medida: 17,44 GB en Mac mini M4 Pro de 48 GB con MLX 8 bits.
- Tiempo de carga medido: 15,44 s.
- Tamaño en disco: 28,15 GB (11 shards safetensors).
- Hardware objetivo: Apple Silicon con MLX (`mlx_lm`); no se documenta soporte para GPU NVIDIA ni CUDA.
- Despliegue: el repositorio incluye `d3_mlx.py` como cargador propio; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Latencia medida: mediana de 4.740 ms por decisión y 0,49 decisiones cortas por segundo sostenidas en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| d3-ultra-27B-MLX-8bit (este) | 26,1 B | no disponible | Apache 2.0 | safetensors MLX 8 bits | 28,15 GB, 4.740 ms mediana en M4 Pro |
| vllm-sr/d3-ultra (original BF16) | no disponible | no disponible | Apache 2.0 | safetensors BF16 | 52,17 GB, 189.774 ms mediana en M4 Pro |
| sergolsub/d3-ultra-27B-MLX-4bit | no disponible | no disponible | Apache 2.0 | safetensors MLX 4 bits | 15,34 GB, 2.277 ms mediana; accuracy 84,4 % |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias
- La model card no documenta sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas del modelo base.
- La interfaz pública es de decisión estructurada, no de generación de texto libre; usos conversacionales no están documentados.
- El modelo requiere `custom_code` y un cargador propio (`d3_mlx.py`); no es compatible con pipelines estándar de transformers sin ese código.
- Solo se documenta ejecución en Apple Silicon con MLX; no hay evidencia de funcionamiento en CUDA.
- La licencia Apache 2.0 se hereda del repositorio upstream; la model card indica que, en caso de conflicto, prevalece la licencia del repositorio original.
- Los benchmarks reportados son una evaluación propia del autor de la conversión, no resultados de benchmarks estándar de la comunidad, por lo que no son directamente comparables con MMLU, HumanEval u otros.
- No se realizó auditoría KL a nivel de peso por tensor en este repositorio.
- El repositorio tiene 95 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación externa.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/sergolsub/d3-ultra-27B-MLX-8bit
- Modelo base: https://huggingface.co/vllm-sr/d3-ultra
- Variante 4 bits: https://huggingface.co/sergolsub/d3-ultra-27B-MLX-4bit
