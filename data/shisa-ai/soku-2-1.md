# shisa-ai/soku-2.1

## Resumen

Soku 2.1 (anteriormente Shisa DE-2.1) es un modelo de decisión de propósito general desarrollado por Shisa AI sobre el modelo base google/gemma-4-26B-A4B-it. No genera texto libre: recibe un estado y una lista de preguntas con nombre, y devuelve una respuesta tipada por pregunta (sí/no o una de hasta 256 opciones), cada una con su probabilidad, leída directamente de la distribución del siguiente token en la frontera de respuesta y restringida a los códigos de opción válidos.

Su relevancia radica en que convierte un LLM grande en un motor de clasificación y decisión determinista y de bajo coste de salida (max_tokens=1), con contrato de lectura y política de inferencia estables, y es un reemplazo directo de Shisa DE-2 sin cambios en el prompt ni en el readout. La actualización de pesos es la media de once ejecuciones LoRA de rango 16 fusionadas en las proyecciones de atención del modelo de lenguaje; el codificador de visión es el del modelo base y no se entrenó.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 mixture of experts: 30 capas, 128 expertos con 8 activos más 1 compartido, dimensión oculta 2.816, vocabulario de 262.144 tokens |
| Parametros totales | 25,2B (según la model card del modelo base) |
| Parametros activos | 3,8B por token (MoE) |
| Longitud de contexto | Hasta 262.144 tokens usados en evaluación |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Inglés (en) y japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (3 shards, 51.612.009.636 bytes / 48,1 GiB) |
| Parametros entrenados | 11,5M por ejecución (LoRA rango 16, alpha 32, sobre q_proj, k_proj, v_proj, o_proj); la media de once ejecuciones es una actualización de rango 176 fusionada |
| Precisión | bfloat16 |
| Tipo de modelo | Modelo de lenguaje causal; sin cabeza de tarea añadida al grafo |

## Arquitectura y entrenamiento

Soku 2.1 se construye sobre un transformer MoE de Gemma 4 con 30 capas, 128 expertos (8 activos más 1 compartido), dimensión oculta de 2.816 y vocabulario de 262.144 tokens. El ajuste consiste en la media de once ejecuciones LoRA de rango 16 (alpha 32) sobre las proyecciones de atención del modelo de lenguaje, entrenadas con semillas distintas y fusionadas en los pesos; el resultado equivale a una actualización de rango 176. Cada ejecución se entrenó con entropía cruzada softmax sobre la distribución restringida de opciones, el mismo readout usado en inferencia. El codificador de visión no se entrenó.

El entrenamiento usa 15.373 preguntas por época procedentes de 31 familias, redibujadas cada época; el orden de las opciones se re-renderiza cada época (fuente, invertido o barajado). Respecto a DE-2 se añadieron familias de disponibilidad de herramientas (cuando ninguna herramienta listada encaja), opciones "ninguna de las anteriores" y supervisión de menciones de evidencia, además de reforzar el entrenamiento con texto oculto mediante ejemplos de datos no confiables etiquetados por escáner. La técnica de model-souping fue la única de las probadas con impacto positivo medible.

## Capacidades

- Clasificación y decisión tipada: responde sí/no o selecciona una de hasta 256 opciones etiquetadas (A–Z, AA, AB, ...), cada una con probabilidad normalizada sobre los códigos válidos.
- Clasificación zero-shot y text-classification mediante el contrato de readout (logprobs en la posición de respuesta con max_tokens=1).
- Preguntas de tipo `noul` con par de opciones Yes/No.
- Soporte de estado multimodal (image-text-to-text) heredado del modelo base, aunque el codificador de visión no se entrenó.
- Supervisión específica de disponibilidad de herramientas y de opciones "ninguna de las anteriores".
- Supervisión de menciones de evidencia y de texto oculto en datos no confiables.
- Multilingüe limitado a inglés y japonés.
- No genera texto de respuesta: la distribución no restringida del siguiente token queda fuera del contrato.

## Casos de uso

- Enrutado de tickets de soporte: clasificar un ticket JSON en intenciones (por ejemplo, refund, cancel) leyendo la probabilidad de cada opción; el estado se pasa como evidencia y el criterio como pregunta, con salida determinista y coste de un solo token.
- Moderación y políticas: evaluar si un contenido cumple una política con preguntas sí/no (`noul`) y umbral de probabilidad calibrado mediante el SDK.
- Decisión de llamada a herramientas: determinar si alguna herramienta listada encaja con la petición o si debe responderse "ninguna de las anteriores", usando las familias de disponibilidad de herramientas añadidas en 2.1.
- Clasificación zero-shot de documentos largos: aprovechar la ventana de hasta 262.144 tokens para clasificar contratos o informes completos sin trocear.
- Verificación de evidencia: comprobar si una afirmación está respaldada por las menciones de evidencia presentes en el estado, gracias a la supervisión de evidence mentions.
- Detección de datos no confiables: señalar texto oculto o inyectado en entradas de usuario mediante los ejemplos etiquetados por escáner.
- Evaluación de sistemas de decisión: usar el Decision Index público (60,89) y el track cannot-answer de When2Call (90,0 %) como métricas de referencia en pipelines de evaluación propios.

## Benchmarks y rendimiento

| Metrica | Soku 2.1 | DE-2 |
|---|---|---|
| Decision Index 0.3 (índice público) | 60,89 | 58,89 (58,96 en otra ejecución de los mismos pesos; las ejecuciones difieren ~0,15) |
| When2Call, track cannot-answer | 90,0 % | 59,5 % |

Nota de precisión: en GPUs Hopper (H100, H200, H20), vLLM 0.30.0 sin configuración especial ejecuta las cabezas de atención de 512 de este modelo base por una ruta FlashAttention 4 que reduce la precisión; medido en DE-2, 48,59 frente a 52,58 en una ejecución del Decision Index con los mismos pesos. Se recomienda `attention_config={"backend": "TRITON_ATTN"}` en Hopper; Triton y FlashInfer probados en SM90, SM120 no mostraron problemas de precisión.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 48,1 GiB de pesos (51.612.009.636 bytes en 3 shards), más overhead de KV cache; no se proporcionan cifras de cuantización.
- GPU recomendadas: Hopper (H100, H200, H20) con backend TRITON_ATTN; también probado en SM90 y SM120 con Triton y FlashInfer.
- No cabe en GPU de consumo en bfloat16 por el tamaño de pesos; no hay datos publicados sobre cuantizaciones que permitan reducirla.
- Opciones de despliegue: vLLM con `vllm serve shisa-ai/soku-2.1` sin opciones especiales; SGLang y llama.cpp mencionados como compatibles sin modificaciones; SDK Shisa DE (shisa-de >= 0.6.0) para aplicar el contrato de readout, la política adaptativa y la calibración.
- Latencia y throughput: no disponibles; el diseño de un solo token por pregunta (max_tokens=1) minimiza la generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Soku 2.1 | 25,2B totales / 3,8B activos | 262.144 tokens | Decisión tipada sobre Gemma 4 MoE, LoRA fusionada | Apache-2.0 | Hugging Face (shisa-ai/soku-2.1) |
| Shisa DE-2 | 25,2B totales / 3,8B activos (mismo base) | 262.144 tokens | Decisión tipada, una ejecución LoRA (seed 13) | Apache-2.0 | Hugging Face (shisa-ai/shisa-de-2) |
| google/gemma-4-26B-A4B-it | 25,2B totales / 3,8B activos | 262.144 tokens | LLM multimodal generativo base | No disponible en la información | Hugging Face (google/gemma-4-26B-A4B-it) |

Soku 2.1 es reemplazo directo de DE-2: mismo layout de prompt, mismo contrato de readout y misma política de inferencia, solo cambian los pesos. Frente al modelo base, Soku 2.1 restringe la salida a opciones tipadas y no genera texto libre.

## Limitaciones y advertencias

- Solo entiende inglés y japonés; no hay soporte declarado para otros idiomas.
- No genera texto: cualquier uso que requiera explicaciones o razonamiento en lenguaje natural queda fuera del contrato de readout.
- La distribución no restringida del siguiente token no forma parte del contrato; usar el argmax o la probabilidad Yes sin restringir a códigos de opción invalida el resultado.
- El codificador de visión no se entrenó; el soporte multimodal depende del modelo base y no hay evaluación publicada de su rendimiento en visión.
- En GPUs Hopper con vLLM 0.30.0 hay pérdida de precisión si no se configura TRITON_ATTN (48,59 frente a 52,58 en DE-2).
- Versiones de shisa-de anteriores a 0.6.0 leen Soku 2.1 correctamente pero devuelven probabilidades sin calibrar.
- Riesgo de alucinación no aplica en el sentido habitual al no generar texto, pero la fiabilidad depende de la calibración de probabilidades y de la calidad de las opciones ofrecidas.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Gemma 4 puede tener condiciones propias no detalladas en la información disponible.
- El recuento de parámetros es el de la model card del modelo base y no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/shisa-ai/soku-2.1
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Shisa DE-2: https://huggingface.co/shisa-ai/shisa-de-2
- SDK Shisa DE: https://github.com/shisa-ai/shisa-de
- Técnicas de entrenamiento RSI-Jev: https://github.com/Shanghua-Gao/RSI-Jev/blob/main/versions/v6.1-vl-27b.md#2-how-the-model-is-built-and-trained
- PR de FlashAttention en vLLM: https://github.com/vllm-project/flash-attention/pull/203
