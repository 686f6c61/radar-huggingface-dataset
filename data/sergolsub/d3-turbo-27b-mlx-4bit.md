# sergolsub/d3-turbo-27B-MLX-4bit

## Resumen

d3-turbo-27B-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo vllm-sr/d3-turbo, publicada por el usuario sergolsub para su ejecución en Apple Silicon mediante la librería `mlx_lm`. El modelo base es un transformer de aproximadamente 26.000 millones de parámetros (26.085.330.160 exactos según los safetensors) que, por los ejemplos de uso de su model card, está especializado en tareas de decisión estructurada: clasificación binaria (tipo "noul"), elección entre categorías (tipo "choice"), puntuación ordinal (tipo "score") y localización de objetos mediante cajas (tipo "box").

La relevancia de esta ficha radica en que no es un modelo generativo de propósito general, sino un modelo con cabezas de decisión ("decision heads") que recibe un texto y un esquema de decisión, y devuelve una respuesta estructurada. La conversión a 4 bits reduce el peso en disco de 27,85 GB (versión 8 bits) a 14,87 GB, lo que permite cargarlo en un Mac mini M4 Pro con 48 GB de memoria unificada con un pico de 15,79 GB.

La licencia es Apache 2.0, heredada del modelo original, y la conversión no implica reentrenamiento ni cambios de arquitectura, solo dequantización y recuantización afín a 4 bits con el mismo tamaño de grupo que la versión de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5, según tags), con cabezas de decisión |
| Parametros totales | 26.085.330.160 (~26,1B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit afín (affine), mismo group size que la versión 8-bit; existe versión 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout MLX), 25 shards; incluye `d3_mlx.py`, `decision_config.json`, `joint_config.json` |

## Arquitectura y entrenamiento

El modelo base vllm-sr/d3-turbo pertenece a la familia qwen3_5 según los tags del repositorio, e incorpora un modo de decisión con cabezas específicas ("decision/joint-head inference glue" según la model card). La conversión MLX 4-bit se obtuvo a partir de la conversión 8-bit del mismo autor, aplicando dequantización y recuantización afín a 4 bits con el mismo tamaño de grupo. No se realizó reentrenamiento ni modificación de arquitectura.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La model card no documenta innovaciones técnicas como decodificación especulativa o atención lineal; la única innovación destacable es el propio mecanismo de decisión estructurada con esquemas tipados (noul, choice, score, box).

## Capacidades

- Decisión binaria (tipo "noul"): responde sí/no a una pregunta sobre un texto de entrada.
- Elección entre categorías (tipo "choice"): clasifica el texto en una de las categorías definidas con criterios descriptivos.
- Puntuación ordinal (tipo "score"): asigna una puntuación dentro de una lista de criterios ordenados (por ejemplo, severidad).
- Localización de objetos (tipo "box"): devuelve cajas delimitadoras sobre elementos descritos en el texto.
- Procesamiento de texto de entrada con contexto de conversación (los ejemplos muestran tickets de soporte, errores de sistema y descripciones de imágenes).
- Ejecución local en Apple Silicon mediante `mlx_lm`.
- No se documenta soporte de tool calling, agentes multi-paso, visión nativa ni modo thinking.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del ticket y un esquema "choice" con equipos (billing, shipping, etc.) y devuelve el equipo asignado, como muestra el ejemplo de la model card con el pedido #7821.
- Detección de solicitudes de reembolso: con un esquema "noul" se pregunta si el cliente quiere un reembolso y el modelo responde sí/no, útil para enrutar automáticamente casos de facturación.
- Priorización de incidencias: mediante un esquema "score" con criterios ordinales ("cosmetic", "annoying", "blocks") se asigna severidad a errores de sistema, como el ejemplo de cuota de disco excedida.
- Anotación de imágenes descritas textualmente: con un esquema "box" el modelo localiza objetos en descripciones (por ejemplo, una señal de stop tras un banco de madera), útil en pipelines de grounding visual.
- Clasificación de correos o mensajes entrantes en categorías operativas definidas por el equipo, sin necesidad de entrenar un clasificador específico.
- Ejecución local en portátiles o equipos de sobremesa Apple para prototipado rápido de sistemas de decisión, gracias a los 14,87 GB en disco y 15,79 GB de pico de memoria.
- Evaluación comparativa de calidad de cuantización: el repositorio incluye scripts (`output_kl.py`, `kl_weight_audit.py`) para medir la divergencia entre versiones bf16, 8-bit y 4-bit.

## Benchmarks y rendimiento

Resultados medidos por el autor en un Mac mini M4 Pro de 48 GB con MLX 4-bit:

| Metrica | 8-bit | 4-bit |
|---|---|---|
| Accuracy | 87,8% | 84,4% |
| noul | 95,0% | 85,0% |
| choice | 84,0% | 84,0% |
| score | 80,0% | 84,0% |
| PPL de calibración | 2,060 | 2,075 |
| Tamano en disco | 27,85 GB | 14,87 GB |
| Latencia mediana | 2461 ms | 2119 ms |

Divergencia KL de salida (8-bit → 4-bit): 100 filas, media 2,19e-02 nats, p95 9,20e-02, máximo 2,05e-01. No se registraron probabilidades del modelo original bf16, por lo que no hay KL frente a bf16. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~15,79 GB de pico residente en la configuración medida (Mac mini M4 Pro 48 GB).
- GPU recomendadas: Apple Silicon (M-series) con al menos 16 GB de memoria unificada; la medición de referencia usa M4 Pro de 48 GB.
- Cabe en GPU de consumo Apple; no se documenta soporte para GPU NVIDIA ni CUDA.
- Opciones de despliegue: `mlx_lm` (librería MLX); el repositorio incluye `d3_mlx.py` como cargador específico.
- Latencia: mediana de 2119 ms por decisión; throughput sostenido de 0,72 decisiones cortas por segundo; tiempo de carga de 7,54 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sergolsub/d3-turbo-27B-MLX-4bit | ~26,1B | no disponible | MLX 4-bit | Apache 2.0 | Hugging Face |
| sergolsub/d3-turbo-27B-MLX-8bit | ~26,1B | no disponible | MLX 8-bit | Apache 2.0 | Hugging Face |
| vllm-sr/d3-turbo (original) | ~26,1B | no disponible | bf16 | Apache 2.0 | Hugging Face |

No se dispone de información sobre modelos comparables de otras familias con capacidades equivalentes de decisión estructurada.

## Limitaciones y advertencias

- Modelo especializado en decisiones estructuradas; no está pensado como generador de texto libre ni como asistente conversacional general.
- La cuantización a 4 bits degrada la precisión frente a 8 bits: accuracy cae de 87,8% a 84,4% y "noul" de 95,0% a 85,0%.
- No se han registrado las probabilidades del modelo original bf16, por lo que no se puede auditar la divergencia real frente a la referencia completa.
- No hay información sobre sesgos, idiomas soportados ni comportamiento multilingüe.
- Riesgo de alucinación no evaluado en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero prevalece la licencia del repositorio upstream en caso de conflicto.
- Solo soportado en Apple Silicon vía MLX; no hay pesos GGUF ni soporte para vLLM, llama.cpp o TGI.
- El repositorio incluye checksums SHA-256 para verificar la integridad de las descargas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sergolsub/d3-turbo-27B-MLX-4bit
- Modelo base: https://huggingface.co/vllm-sr/d3-turbo
- Versión 8-bit: https://huggingface.co/sergolsub/d3-turbo-27B-MLX-8bit
