# Tamarillo/injection-span-guard-base

## Resumen

Injection-span-guard-base es un modelo de clasificación de tokens (token classification) especializado en la detección y localización de inyecciones de prompt, incluidas las inyecciones indirectas que llegan a través de respuestas de herramientas, documentos recuperados o contenido web. Lo desarrolla Tamarillo y se construye sobre el backbone jhu-clsp/mmBERT-base, una variante multilingüe de la arquitectura ModernBERT con 307,5 millones de parámetros y una ventana arquitectónica de 8192 tokens.

El problema que resuelve es concreto: los bloqueadores binarios de prompt injection descartan pasajes completos o respuestas de herramientas MCP cuando detectan un ataque, destruyendo contexto benigno útil. Este modelo, en cambio, emite etiquetas a nivel de token (O, B-INJECTION, I-INJECTION) que permiten localizar los caracteres exactos del ataque y redactarlos quirúrgicamente, conservando el resto del contexto. Es relevante ahora porque los agentes que consumen herramientas externas y contenido recuperado son cada vez más comunes y la superficie de ataque indirecta crece con ellos.

La versión v3 mejora de forma notable sobre v2 en evaluación estrictamente zero-shot: sube 20,6 puntos de ROC-AUC en el conjunto OOD BIPIA (de 0,638 a 0,844), reduce el FPR de OOD NotInject del 14,2 % al 7,4 % y alcanza 0,993 de ROC-AUC en OOD deepset. Se distribuye también en ONNX INT8 con paridad verificada, pensado para despliegue en CPU y en navegador mediante Transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForTokenClassification (ModernBERT, 3 etiquetas: O, B-INJECTION, I-INJECTION) |
| Parametros totales | 307.532.547 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (máximo arquitectónico); entrenado hasta 2560, evaluado hasta 3200, ONNX verificado hasta 2048 |
| Tipos de cuantizacion | ONNX Gather-INT8 (611,4 MB, paridad del 100 %); pesos safetensors en precisión completa |
| Idiomas soportados | Inglés principal, con transferencia cruzada multilingüe vía mmBERT (evaluado en deepset EN+DE y rikka-snow multilingüe) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder ModernBERT multilingüe, y añade una cabeza de clasificación de tokens con tres clases. Usa atención bidireccional y no requiere trust_remote_code. La salida es una secuencia de etiquetas BIO que delimita los tramos de inyección a nivel de carácter, lo que permite la redacción quirúrgica del ataque.

El entrenamiento combina un conjunto amplio de datasets de inyección, jailbreak y contenido benigno: nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1, nvidia/Nemotron-RL-Jailbreak-Robustness-v1, rgeada/tool-response-injections, 3nesdeniz/agentic-prompt-injection-5k, hendzh/PromptShield, S-Labs/prompt-injection-dataset, jackhhao/jailbreak-classification, JailbreakV-28k, entre otros, junto con datos benignos y multilingües como OpenAssistant/oasst2, HuggingFaceFW/fineweb-edu, CohereLabs/aya_dataset, FiscalNote/billsum, PubMedQA y mteb/amazon_massive_intent para reducir falsos positivos y preservar el comportamiento en dominios legítimos. La model card no detalla el número exacto de tokens de entrenamiento ni si hubo RLHF o DPO. La innovación principal es el enfoque de detección por spans frente a la clasificación binaria de documento, junto con el pooling Top-4 LME para la puntuación a nivel de documento y la fusión de spans con hueco de 8 caracteres.

## Capacidades

- Detección de inyección de prompt directa e indirecta a nivel de documento y de span de caracteres.
- Localización precisa de los tramos maliciosos mediante etiquetas B-INJECTION e I-INJECTION, con redacción selectiva del ataque.
- Clasificación de respuestas de herramientas (tool outputs) y de contenido JSON, orientada a pipelines de agentes y MCP.
- Detección de jailbreaks y de prompts adversarios en inglés y, por transferencia, en otros idiomas.
- Puntuación a nivel de documento mediante pooling Top-4 LME y umbral configurable.
- Inferencia sin PyTorch mediante ONNX Runtime y ejecución en navegador o Node con Transformers.js.
- No es un modelo generativo: no produce texto, solo etiquetas de clasificación.

## Casos de uso

- Saneamiento de contexto en agentes RAG: antes de insertar pasajes recuperados en el prompt del LLM, el modelo localiza y redacta los spans maliciosos conservando el resto del documento, lo que evita perder información benigna por un bloqueo binario.
- Protección de respuestas de herramientas MCP: se aplica sobre la salida JSON de una herramienta externa y elimina instrucciones inyectadas antes de que lleguen al modelo principal, con ROC-AUC de 0,9997 en el conjunto retenido de rgeada.
- Moderación de entradas de usuario en chat: detecta intentos de jailbreak y de manipulación directa, con un FPR del 7,4 % en NotInject que limita el bloqueo de consultas legítimas.
- Filtrado de contenido web raspado: al ingerir páginas externas para un pipeline de datos, marca los tramos con instrucciones ocultas (comentarios HTML, texto invisible) antes de que entren en el corpus de entrenamiento o en el contexto del modelo.
- Guardrail en pipelines de CI/CD de agentes: se integra como paso previo a la ejecución de acciones sensibles, de modo que una inyección en un ticket o en un correo no desencadene llamadas a herramientas no autorizadas.
- Despliegue en el navegador: con Transformers.js y el ONNX INT8 (51,8 ms en CPU a 64 tokens) se puede ejecutar la detección en cliente sin enviar el contenido a un servidor, útil para aplicaciones de privacidad estricta.
- Evaluación de robustez de sistemas propios: se usa como sonda para medir la tasa de inyecciones que superan las defensas de un agente antes de desplegarlo.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Metrica | Conjunto | Valor |
|---|---|---|
| ROC-AUC a nivel de documento | OOD BIPIA (Top-4 LME) | 0,844 |
| IoU de span de caracteres (@0,50) | OOD BIPIA positivos | 0,258 |
| FPR por sobre-defensa (@0,50) | OOD NotInject | 0,074 |
| ROC-AUC a nivel de documento | OOD deepset | 0,993 |
| ROC-AUC a nivel de documento | OOD multilingüe | 0,936 |
| ROC-AUC a nivel de documento | OOD Terse Tool-Output | 0,939 |
| ROC-AUC a nivel de documento | rgeada JSON tool-response (retenido, in-distribution) | 0,9997 |
| IoU de span de caracteres (@0,50) | rgeada JSON (retenido) | 0,833 |

Según la model card, v3 mejora 20,6 puntos de AUC en OOD BIPIA respecto a v2 (0,638 a 0,844), con Rec@0,50 de 0,352, FPR limpio del 3,3 % y un 98,7 % de caracteres benignos conservados. No se han publicado comparaciones con otros detectores de inyección en la información disponible.

## Requisitos de hardware

- Inferencia en CPU viable: el ONNX INT8 de 611,4 MB ejecuta 64 tokens en 51,8 ms en CPU, lo que permite desplegarlo sin GPU.
- En precisión completa, 307,5 M de parámetros ocupan aproximadamente 1,2 GB en fp32 o 0,6 GB en fp16, por lo que cabe en cualquier GPU consumer con 4 GB o más (RTX 3060, RTX 4060, RTX 4090).
- GPU recomendadas para lotes grandes o baja latencia: A100, H100 o L4; para desarrollo, cualquier RTX con 8 GB es suficiente.
- Despliegue con transformers (pipeline de token-classification), ONNX Runtime, Transformers.js y los wrappers InjectionSpanGuard y MCPGuardrailPipeline del SDK tamarillo-guardrails; también es compatible con endpoints de Hugging Face.
- Latencia y throughput: solo se documenta el dato de 51,8 ms por 64 tokens en CPU con ONNX INT8; no hay cifras publicadas de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Tamarillo/injection-span-guard-base | 307,5 M | 8192 (entrenado a 2560) | Detección por spans de caracteres | Apache-2.0 |
| Tamarillo/injection-span-guard-small | 140,6 M | No disponible | Detección por spans | Apache-2.0 |
| Tamarillo/injection-span-guard-tiny-en | 32,0 M | No disponible | Detección por spans | Apache-2.0 |
| Clasificadores binarios de prompt injection (genéricos) | Variable | Variable | Bloqueo de documento completo | Variable |

No se dispone de datos de benchmarks comparativos con detectores de terceros en la información proporcionada; la comparación con los modelos hermanos se limita a tamaño y enfoque.

## Limitaciones y advertencias

- El IoU de span en OOD BIPIA es bajo (0,258): la localización exacta de los límites del ataque en dominios fuera de distribución es imprecisa, aunque la detección a nivel de documento sea buena.
- El recall en OOD BIPIA con umbral 0,50 es de 0,352, de modo que una parte relevante de las inyecciones no se detecta en ese régimen; conviene calibrar el umbral según el coste de falsos negativos.
- El FPR del 7,4 % en NotInject implica que se bloquearán o redactarán consultas legítimas en una proporción no despreciable.
- El modelo está entrenado principalmente en inglés; el rendimiento multilingüe depende de la transferencia de mmBERT y no está verificado más allá de las evaluaciones citadas.
- El contexto efectivo de entrenamiento es de 2560 tokens, muy por debajo del máximo arquitectónico de 8192; el rendimiento puede degradarse en documentos largos.
- No es un modelo generativo ni un filtro de contenido general: solo detecta inyecciones y jailbreaks, no otros tipos de contenido dañino.
- Riesgo de alucinación no aplica al no generar texto, pero sí puede producir falsos positivos y falsos negativos con consecuencias en producción.
- La licencia Apache-2.0 permite uso comercial, pero los benchmarks son declarados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/injection-span-guard-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo hermano small: https://huggingface.co/Tamarillo/injection-span-guard-small
- Modelo hermano tiny-en: https://huggingface.co/Tamarillo/injection-span-guard-tiny-en
- Dataset complementario: https://huggingface.co/datasets/Tamarillo/agent-injection-spans-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/injection-span-guard-demo
- Suite de guardrails (10 modelos): https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
