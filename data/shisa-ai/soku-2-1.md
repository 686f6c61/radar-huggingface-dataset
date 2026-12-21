# shisa-ai/soku-2.1

## Resumen

Soku 2.1 (anteriormente Shisa DE-2.1) es un modelo de decisión de propósito general desarrollado por Shisa AI. No genera texto libre: recibe un estado (evidencia) y una lista de preguntas con opciones etiquetadas, y devuelve una respuesta tipada por pregunta (sí/no o una de hasta 256 opciones), cada una con su probabilidad. La respuesta se lee directamente de la distribución del siguiente token en la frontera de respuesta, restringida a los códigos de opción válidos.

El modelo parte de `google/gemma-4-26B-A4B-it`, un transformer de mezcla de expertos (MoE) con 25,2B parámetros totales y 3,8B activos, ventana de contexto de 262.144 tokens y vocabulario de 262.144 tokens. Sobre esa base se aplicó un ajuste LoRA de rango 16 (alpha 32) en las proyecciones de atención del modelo de lenguaje, promediando once ejecuciones con semillas distintas y fusionando el resultado en los pesos. El codificador de visión no se entrenó.

Es relevante porque propone un contrato de inferencia distinto al de un LLM conversacional: en lugar de generar razonamiento y texto, expone decisiones calibradas y tipadas, lo que facilita integrarlo como motor de clasificación, enrutado o control en pipelines de agentes. Mejora a su predecesor DE-2 en el Decision Index público (60,89 frente a 58,89) y en la pista cannot-answer de When2Call (90,0% frente a 59,5%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 MoE: 30 capas, 128 expertos con 8 activos más 1 compartido, tamaño oculto 2.816, vocabulario de 262.144 tokens |
| Parametros totales | 25,2B (según la model card del modelo base) |
| Parametros activos | 3,8B por token |
| Longitud de contexto | 262.144 tokens (máximo usado en evaluación) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Inglés (en) y japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (3 shards, 51.612.009.636 bytes / 48,1 GiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-4-26B-A4B-it`: un transformer causal de mezcla de expertos con 30 capas, 128 expertos (8 activos más 1 compartido), dimensión oculta de 2.816 y vocabulario de 262.144 tokens. No se añade ninguna cabeza de tarea al grafo; el modelo sigue siendo un modelo de lenguaje causal y la "decisión" se obtiene restringiendo los logits del siguiente token a los códigos de opción válidos.

El ajuste se realizó con LoRA de rango 16 y alpha 32 sobre `q_proj`, `k_proj`, `v_proj` y `o_proj` del modelo de lenguaje (11,5M parámetros entrenados por ejecución). Se entrenaron once ejecuciones con semillas distintas y se promediaron sus actualizaciones, lo que equivale a una actualización de rango 176 fusionada en los pesos. Cada ejecución se entrenó con entropía cruzada softmax sobre la distribución restringida de opciones, el mismo readout usado en inferencia. Como mejoras respecto a DE-2, el orden de las opciones se re-renderiza cada época (fuente, invertido o aleatorio) y se redibujan 15.373 preguntas por época de 31 familias (frente a 14.637 de 28 familias en DE-2). Se añadieron familias nuevas: disponibilidad de herramientas (cuando ninguna herramienta listada encaja), opciones "ninguna de las anteriores" y menciones de evidencia. También se reforzó el entrenamiento de texto oculto con ejemplos de datos no confiables etiquetados por escáner. Según el autor, de las técnicas probadas solo el promediado de modelos (model souping) tuvo un impacto positivo medible.

## Capacidades

- Clasificación y decisión tipada: responde preguntas de sí/no o selecciona una opción entre hasta 256, con probabilidad asociada.
- Clasificación zero-shot: las preguntas y opciones se definen en tiempo de inferencia.
- Soporte multimodal de entrada: el codificador de visión proviene del modelo base (aunque no fue entrenado en el ajuste).
- Ventana de contexto de 262.144 tokens, útil para decisiones sobre estados o evidencias extensas.
- Lectura determinista mediante el contrato de readout: `logprobs` en la posición de respuesta con `max_tokens=1`, restringiendo los logits a los códigos de opción.
- Compatible con motores de inferencia estándar (vLLM, SGLang, llama.cpp) sin modificaciones.
- Preguntas de tipo `noul` con par de opciones Sí/No.
- Capacidades multilingües limitadas a inglés y japonés.
- No genera texto libre ni razonamiento explicativo; la distribución no restringida no forma parte del contrato.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso más allá de su uso como motor de decisión dentro de un agente externo.

## Casos de uso

- Enrutado de intenciones en atención al cliente: el modelo recibe el texto del ticket como evidencia y una pregunta con opciones (por ejemplo, "refund", "cancel"), devolviendo la intención con probabilidad; el ejemplo de la model card usa exactamente ese patrón.
- Control de agentes y selección de herramientas: dado un estado y una lista de herramientas disponibles, el modelo decide si alguna encaja y cuál, con supervisión específica de "ninguna herramienta listada encaja".
- Filtrado de seguridad y detección de texto no confiable: el entrenamiento incluye ejemplos de datos no confiables etiquetados por escáner, lo que permite usarlo como clasificador de contenido oculto o inyectado.
- Evaluación de evidencia y atribución: la familia de "menciones de evidencia" permite preguntar si un documento respalda una afirmación, con opciones Sí/No o multiclase.
- Decisión sobre contextos largos: con 262.144 tokens de contexto puede clasificar documentos completos o historiales extensos sin trocear manualmente.
- Clasificación zero-shot en producción: al no requerir entrenamiento para nuevas etiquetas, sirve para taxonomías que cambian con frecuencia, definiendo las opciones en cada petición.
- Motor de decisión en pipelines de evaluación: la lectura por `logprobs` restringidos da probabilidades calibradas, útiles para umbrales y políticas adaptativas gestionadas por el SDK.

## Benchmarks y rendimiento

| Benchmark | Soku 2.1 | DE-2 |
|---|---|---|
| Decision Index 0.3 (índice público) | 60,89 | 58,89 (58,96 en otra ejecución de los mismos pesos) |
| When2Call, pista cannot-answer | 90,0% | 59,5% |

Nota del autor: dos ejecuciones de los mismos pesos de DE-2 difieren en torno a 0,15 puntos en el Decision Index. En la prueba de backend de atención sobre DE-2, el índice fue de 48,59 con la ruta FlashAttention 4 frente a 52,58 con Triton en SM90.

## Requisitos de hardware

- Tamaño en disco: 48,1 GiB en bfloat16 (3 shards safetensors); el repositorio ocupa 51,6 GB.
- VRAM estimada para inferencia en bfloat16: no disponible de forma explícita; por el tamaño de pesos, requiere del orden de 50 GB o más, lo que exige GPUs de clase H100/H200 o múltiples aceleradores.
- Cuantizaciones: no se publican versiones GGUF ni cuantizadas; no disponible.
- GPU recomendadas: H100, H200 y H20 (Hopper) con backend `TRITON_ATTN`; también probado en SM120 sin problemas de precisión con Triton y FlashInfer.
- Advertencia de backend: en vLLM 0.30.0, en GPUs Hopper, el backend por defecto usa una ruta FlashAttention 4 que reduce la precisión con las cabezas de atención de 512 de este modelo base; hay que pasar `attention_config={"backend": "TRITON_ATTN"}`.
- Despliegue: `vllm serve shisa-ai/soku-2.1` sin opciones especiales; también compatible con SGLang y llama.cpp según la model card. El SDK de Soku aplica el contrato de readout, la política adaptativa y la calibración.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Soku 2.1 | 25,2B totales / 3,8B activos (MoE) | 262.144 tokens | Modelo de decisión tipada sobre Gemma 4 | Apache-2.0 | Hugging Face, vLLM, SGLang, llama.cpp |
| Shisa DE-2 | Mismo base (Gemma 4 26B A4B) | 262.144 tokens | Modelo de decisión; una sola ejecución de entrenamiento | No disponible en la información | Hugging Face (shisa-ai/shisa-de-2) |
| google/gemma-4-26B-A4B-it | 25,2B totales / 3,8B activos (MoE) | 262.144 tokens | LLM multimodal instructivo general | No disponible en la información | Hugging Face |

No se dispone de datos comparativos de benchmarks frente a otras alternativas fuera de la comparación interna con DE-2.

## Limitaciones y advertencias

- No genera texto ni razonamiento: cualquier uso que requiera explicaciones debe construirse alrededor de las probabilidades devueltas.
- La distribución no restringida del siguiente token queda fuera del contrato; usarla directamente no está respaldado.
- Idiomas limitados a inglés y japonés; el rendimiento fuera de esos idiomas no está documentado.
- El codificador de visión no fue entrenado en el ajuste, por lo que las capacidades visuales dependen íntegramente del modelo base.
- En vLLM 0.30.0 sobre GPUs Hopper hay que forzar `TRITON_ATTN`; el backend por defecto degrada la precisión de forma medible.
- Las preguntas de texto enviadas por el endpoint de chat requieren contenido en formato cadena; el SDK lee las preguntas de texto por `/v1/completions`.
- Riesgo de alucinación: no aplica en el sentido habitual (no hay generación libre), pero las probabilidades pueden estar mal calibradas en dominios alejados de los datos de entrenamiento.
- Sesgos: no se documentan sesgos específicos en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma 4, que no se detallan en la información proporcionada.
- El recuento de parámetros figura como no verificado en la ficha de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shisa-ai/soku-2.1
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Predecesor Shisa DE-2: https://huggingface.co/shisa-ai/shisa-de-2
- SDK de Soku: https://github.com/shisa-ai/soku
- Técnicas de entrenamiento de RSI-Jev: https://github.com/Shanghua-Gao/RSI-Jev/blob/main/versions/v6.1-vl-27b.md#2-how-the-model-is-built-and-trained
- PR de FlashAttention en vLLM sobre precisión: https://github.com/vllm-project/flash-attention/pull/203
