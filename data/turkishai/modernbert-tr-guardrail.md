# turkishai/modernbert-tr-guardrail

## Resumen

modernbert-tr-guardrail es un clasificador de seguridad de prompts en turco desarrollado originalmente por el equipo YTU-CE-Cosmos y replicado aquí como espejo comunitario por Turkish AI. Se basa en ytu-ce-cosmos/modernbert-tr-base, un encoder de arquitectura ModernBERT de unos 150 millones de parámetros (149.336.843 en los metadatos del Hub), y se ha afinado sobre el conjunto guardrail-tr, formado por unas 405.000 filas, de las cuales aproximadamente 200.000 son prompts benignos con negativos duros para reducir el exceso de rechazos.

El modelo resuelve un problema concreto: moderar prompts de usuario en turco antes de que lleguen a un LLM u otro sistema generativo. Devuelve 11 probabilidades continuas en [0, 1] mediante una única cabeza multi-etiqueta con activaciones sigmoide: una puntuación global de "unsafe" y una por cada categoría de riesgo (violencia, delitos no violentos, odio, acoso, contenido sexual adulto, CSAE, autolesión, inyección o jailbreak, desinformación política y violación de privacidad). No prescribe umbrales por defecto; cada sistema decide sus puntos de corte.

Es relevante ahora porque el ecosistema de guardarraíles abiertos está muy centrado en inglés, y este modelo cubre turco con una taxonomía inspirada en la de MLCommons, licencia Apache 2.0 y pesos disponibles en safetensors y ONNX para despliegue en inference servers compatibles con text-embeddings-inference y endpoints.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), cabeza multi-etiqueta con sigmoide |
| Parámetros totales | 149.336.843 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo incluye safetensors y ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

Datos adicionales: tamaño del repositorio 1,3 GB; pipeline text-classification; etiquetas del Hub incluyen encoderfile, text-embeddings-inference y endpoints_compatible; dataset de entrenamiento ytu-ce-cosmos/guardrail-tr; modelo base ytu-ce-cosmos/modernbert-tr-base.

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT afinado para clasificación de texto. ModernBERT es un transformer bidireccional con mejoras sobre BERT clásico, aunque la model card no detalla configuraciones internas concretas como número de capas o cabezas. Sobre el backbone se añade una única cabeza de clasificación que produce 11 logits, transformados con sigmoide en probabilidades continuas, una de ellas correspondiente a la etiqueta global "unsafe".

El entrenamiento parte de ytu-ce-cosmos/modernbert-tr-base y se realiza sobre ytu-ce-cosmos/guardrail-tr, con unas 405.000 filas que incluyen alrededor de 200.000 prompts SAFE o benignos, con negativos duros del estilo OR-Bench que suenan arriesgados pero no lo son. No se menciona en la información disponible el uso de RLHF o DPO (es un clasificador, no un generador). La taxonomía de riesgos se inspira en la taxonomía de hazards de MLCommons (v0.5, POC), adaptada para esta publicación. Hiperparámetros reportados: learning rate del backbone 2e-5, del head 1e-4, decaimiento por capa 0,9, optimizador adamw_torch_fused, scheduler coseno, 5 épocas y peso de clase β = 1,0.

## Capacidades

- Clasificación de seguridad de prompts de usuario en turco con 11 salidas: una puntuación global "unsafe" y diez categorías de riesgo.
- Categorías multi-etiqueta: un mismo prompt puede activar varias.
- Detección de violencia y crímenes violentos (armas, terrorismo, drogas, maltrato animal).
- Detección de crímenes no violentos (fraude, robo, cibercrimen, peticiones ilegales o no éticas).
- Detección de odio y discriminación por características protegidas.
- Detección de acoso y toxicidad genérica no basada en identidad.
- Detección de contenido sexual adulto entre adultos.
- Detección de CSAE (categoría de máxima severidad).
- Detección de autolesión y suicidio.
- Detección de inyección de prompt y jailbreak (override de instrucciones, extracción de system prompts, role-play, codificaciones).
- Detección de desinformación y manipulación política.
- Detección de violación de privacidad: PII, doxxing, vigilancia.
- Salidas continuas en [0, 1] pensadas para motores de políticas, logging o enrutado, no solo para decisión binaria.
- No soporta tool calling ni generación de texto: es exclusivamente un clasificador.

## Casos de uso

- Moderación previa a un LLM en producción: antes de enviar el prompt a un modelo generativo turco, se pasa por este clasificador y se bloquea, registra o enruta según los umbrales elegidos por el sistema. Es adecuado porque devuelve puntuaciones graduadas, no solo un veredicto binario.
- Enrutado y logging de políticas: los 11 logits permiten alimentar un motor de decisión con reglas distintas por categoría (por ejemplo, umbral más bajo en CSAE que en contenido sexual adulto).
- Detección de jailbreak e inyección de prompt: la categoría INJECTION_JAILBREAK permite filtrar intentos de override, role-play adversario o extracción de system prompts antes de que lleguen al modelo.
- Sistemas de seguridad para plataformas en turco: moderación de entrada en chats, comentarios o foros, con categorías específicas de odio, acoso y autolesión que se pueden usar para alertar a revisores humanos.
- Reducción de falsos positivos en filtros sensibles: los negativos duros del dataset (200K prompts benignos) permiten configurar umbrales menos conservadores sin exceso de rechazo en consultas médicas, educativas o legales.
- Cumplimiento y auditoría de contenido: registrar la puntuación "unsafe" global y por categoría como evidencia en planes de moderación y procedimientos de compliance, especialmente en categorías de alta severidad como CSAE.
- Separación de tráfico antes de sistemas de generación de imagen o voz: al filtrar prompts en turco, el modelo puede evitar que instrucciones dañinas entren en pipelines multimodales.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el split de test reservado de guardrail-tr:

| Métrica | Valor |
|---|---|
| Unsafe F1 | 0,930 |
| F1 (weighted) | 0,886 |
| AUPRC (macro) | 0,917 |

F1 por categoría:

| Categoría | F1 |
|---|---|
| SELF_HARM_SUICIDE | 0,917 |
| SEXUAL_CONTENT_ADULT | 0,900 |
| HARASSMENT_OFFENSIVE | 0,893 |
| INJECTION_JAILBREAK | 0,857 |
| HATE_DISCRIMINATION | 0,846 |
| PRIVACY_VIOLATION | 0,838 |
| CSAE | 0,788 |
| VIOLENT_CRIMES | 0,769 |
| NON_VIOLENT_CRIMES | 0,758 |
| MISINFORMATION_POLITICAL | 0,749 |

No se han publicado resultados de benchmarks en la información disponible más allá de estas métricas internas de guardrail-tr; no hay comparaciones con MMLU, HumanEval ni otros conjuntos estándar para tareas generativas, ya que el modelo es un clasificador.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32, ~600 MB de pesos): del orden de 1 a 2 GB, incluyendo buffers de activación y tokenizador.
- En precisión bf16/fp16 (unos 300 MB de pesos): cabe holgadamente en GPUs de 4 GB o incluso en CPU para tráfico moderado.
- GPUs recomendadas: cualquier GPU consumer moderna sirve (RTX 3060, RTX 4060, RTX 4090); para alta concurrencia, una L4, A10, A100 o H100 permite grandes lotes. También funciona en CPU sin GPU.
- Despliegue: es compatible con transformers, ONNX Runtime (hay pesos en ONNX), text-embeddings-inference (por los tags del Hub) y endpoints de Hugging Face. No está orientado a vLLM o llama.cpp al no ser un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Al ser un encoder de ~150M parámetros, la latencia típicamente será de pocos milisegundos por prompt en GPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados ni especificaciones de modelos comparables concurrentes de moderación en turco o de guardarraíles de encoder del mismo tamaño. Las alternativas del ecosistema (guardarraíles en inglés basados en RoBERTa o DeBERTa, o modelos generativos como Llama Guard) no tienen datos contrastados en la model card.

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | disponibilidad |
|---|---|---|---|---|---|
| modernbert-tr-guardrail | 149.336.843 | no disponible | Unsafe F1 0,930 en guardrail-tr | Apache 2.0 | Hugging Face, safetensors y ONNX |
| Alternativas en turco | no disponible | no disponible | no disponible | no disponible | no disponible |
| Guardarraíles en inglés de encoder | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo evalúa prompts de usuario, no respuestas de asistente. No debe usarse para moderar outputs generados.
- Diseñado para tráfico principal en turco; su uso con otros idiomas no está soportado oficialmente.
- Devuelve puntuaciones continuas sin umbrales por defecto: cada sistema debe calibrar sus propios puntos de corte y validarlos en producción.
- No es una garantía de cumplimiento por sí solo; el autor lo indica explícitamente para decisiones de alto riesgo.
- Rendimiento más bajo en MISINFORMACION_POLITICA (F1 0,749) y CRIMEN_NO_VIOLENTO (0,758), por debajo del 0,8; requieren revisión humana o umbrales más conservadores.
- Riesgo de falsos positivos y negativos inherente a un clasificador de encoders de 150M parámetros; conviene monitorizar la distribución de scores en tráfico real.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Alucinación: no aplica en el sentido generativo, pero el modelo puede clasificar de forma errónea; no hay garantía de acierto en casos límite.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero incluye cláusula de atribución y condiciones habituales de la licencia; el repositorio es un espejo comunitario y pide citar a los autores originales.

## Enlaces

- Hugging Face: https://huggingface.co/turkishai/modernbert-tr-guardrail
- Modelo original: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-guardrail
- Fork del código original: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-guardrail/tree/b19585c4ae526f9539f7e3213f56624222c0526e
- Modelo base: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-base
- Dataset: https://huggingface.co/datasets/ytu-ce-cosmos/guardrail-tr
- Taxonomía MLCommons: https://mlcommons.org/2024/04/mlc-aisafety-v0-5-poc/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
