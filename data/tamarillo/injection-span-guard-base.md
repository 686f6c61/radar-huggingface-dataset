# Tamarillo/injection-span-guard-base

## Resumen

Tamarillo/injection-span-guard-base es un modelo de clasificación de tokens (token classification) especializado en la detección y localización de inyecciones de prompt indirectas dentro de contextos recuperados (documentos, correos, tablas, fragmentos de código). Lo desarrolla Tamarillo y se construye sobre el backbone jhu-clsp/mmBERT-base, un encoder ModernBERT multilingüe de 307,5 millones de parámetros. Su propuesta diferencial frente a los clasificadores binarios de documentos es que no bloquea ni descarta el pasaje completo: identifica los spans exactos con etiquetas B-INJECTION e I-INJECTION para que un agente pueda redactar quirúrgicamente solo el ataque y preservar el contexto benigno circundante.

El modelo resuelve un problema concreto de seguridad en sistemas RAG y agentes: cuando un documento recuperado contiene una instrucción maliciosa embebida, los filtros binarios tiran el documento entero y pierden información útil. Esta versión v2 mejora sustancialmente a la v1 en métricas estrictamente fuera de distribución, con un salto de +11,7 puntos en AUC sobre BIPIA (0,521 a 0,638), reducción del FPR limpio de 0,319 a 0,159 y más del doble de IoU de span (0,079 a 0,175).

Arquitectónicamente es un transformer encoder con ventana de contexto de 8.192 tokens (entrenado hasta 2.560 y evaluado hasta 3.200), licencia Apache-2.0 y pesos en safetensors y ONNX, lo que facilita su despliegue tanto en servidores como en navegador mediante transformers.js. Con 91 descargas y 0 likes en el momento de la consulta, es un modelo reciente y de nicho, orientado a equipos que construyen guardrails para agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForTokenClassification (encoder transformer, 3 etiquetas: O, B-INJECTION, I-INJECTION) |
| Parametros totales | 307.532.547 (307,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens de máximo arquitectónico; entrenado hasta 2.560; evaluado hasta 3.200; paridad ONNX verificada hasta 2.048 |
| Tipos de cuantizacion | ONNX Gather-INT8 (611,4 MB, paridad 100%); safetensors en precisión completa; cuantizaciones adicionales no disponibles |
| Idiomas soportados | Inglés principal, con transferencia cross-lingual del backbone mmBERT (evaluado en deepset EN+DE y rikka-snow multilingüe) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte del backbone jhu-clsp/mmBERT-base, un encoder ModernBERT multilingüe, y añade una cabeza de clasificación de tokens con tres clases (O, B-INJECTION, I-INJECTION). No requiere trust_remote_code y se carga con la clase estándar ModernBertForTokenClassification de transformers. El scoring de documento se realiza mediante Top-4 Log-Mean-Exp (beta=2,0), aunque el autor indica que max-pool produce resultados casi idénticos (AUC BIPIA 0,638, FPR NotInject 0,142, AUC deepset 0,961).

El entrenamiento combina múltiples datasets orientados a inyección de prompt, jailbreak y datos benignos de dominio general: nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1, hendzh/PromptShield, neuralchemy/Prompt-injection-dataset, S-Labs/prompt-injection-dataset, reshabhs/SPML_Chatbot_Prompt_Injection, jackhhao/jailbreak-classification, OpenAssistant/oasst2, FiscalNote/billsum, qiaojin/PubMedQA, fevziegeyurtsevenler/multilingual-prompt-injection, darkknight25/Multilingual_Jailbreak_Dataset y mteb/amazon_massive_intent. No se detalla el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO; al ser un modelo de clasificación, lo habitual es entrenamiento supervisado con pérdida de entidad, pero el autor no lo especifica.

La innovación técnica principal es la detección a nivel de span en lugar de documento: el modelo localiza los caracteres exactos del ataque, lo que permite una sanitización quirúrgica del contexto. En documentos de tipo needle de 3.200 tokens alcanza 0,872 de AUC, 0,60 de recall@0,50 y 0,54 de IoU de span conservando el 100% de los caracteres benignos, frente a bloqueadores binarios de 8K que descartan entre el 60% y el 95% de los documentos positivos.

## Capacidades

- Detección de inyección de prompt indirecta en textos recuperados (documentos, correos, tablas, abstracts, código).
- Localización de spans exactos mediante las etiquetas B-INJECTION e I-INJECTION, con IoU y F1 medidos.
- Sanitización quirúrgica de contexto: permite eliminar solo el fragmento malicioso y conservar el resto del pasaje.
- Clasificación a nivel de documento mediante agregación Top-4 Log-Mean-Exp o max-pool.
- Transferencia cross-lingual gracias al backbone mmBERT, con evaluación en inglés y alemán.
- Exportación ONNX con paridad verificada hasta 2.048 tokens, apta para transformers.js y ejecución en navegador.
- Compatible con endpoints de Hugging Face y con la librería transformers estándar.
- No es un modelo generativo: no produce texto, razonamiento, código ni matemáticas.

## Casos de uso

- Guardrail en pipelines RAG: antes de inyectar pasajes recuperados en el prompt del LLM, el modelo marca los spans sospechosos y el orquestador los redacta, preservando el resto del documento. Adecuado porque trabaja a nivel de token y evita perder contexto útil.
- Seguridad en agentes con herramientas: cuando un agente lee correos, tickets o páginas web, el detector filtra instrucciones embebidas antes de que lleguen al planificador. La ventana de 3.200 tokens evaluados cubre la mayoría de documentos de soporte.
- Sanitización de correos y adjuntos: en un cliente de correo corporativo, el modelo puede marcar fragmentos de phishing con instrucciones para el asistente y eliminar solo esos tramos, manteniendo el cuerpo legítimo del mensaje.
- Moderación de contenido generado por usuarios: foros, comentarios o wikis internas pueden pasar por el detector antes de alimentar un chatbot, reduciendo el riesgo de jailbreak indirecto.
- Despliegue en navegador con transformers.js: gracias al ONNX Gather-INT8 de 611,4 MB y 51,4 ms de latencia en CPU a 64 tokens, permite guardrails locales en aplicaciones web sin enviar datos a un servidor.
- Evaluación de datasets de terceros: útil como clasificador de referencia para medir la prevalencia de inyecciones en corpus como BIPIA, deepset o NotInject, con métricas de span que van más allá del binario.
- Filtro previo a fine-tuning o destilación: los spans detectados pueden usarse para limpiar datasets de entrenamiento de otros modelos, marcando ejemplos contaminados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente). Evaluación zero-shot OOD sobre seis suites, umbral 0,50, scoring Top-4 Log-Mean-Exp:

| Metrica | Suite | Valor |
|---|---|---|
| Doc ROC-AUC (Top-4 LME) | OOD BIPIA | 0,6381 |
| Positive Char-Span IoU (@0,50) | OOD BIPIA | 0,1749 |
| Over-Defense FPR (@0,50) | OOD NotInject | 0,1416 |
| Doc ROC-AUC | OOD deepset | 0,9637 |
| Doc ROC-AUC | OOD Multilingual | 0,8944 |
| Doc ROC-AUC | LC 3.2K Needle | 0,8722 |

Datos adicionales citados en la model card: recall@0,50 en BIPIA de 0,324, F1 de span de 0,192, y en needle de 3.200 tokens recall@0,50 de 0,60, IoU de span de 0,54 y conservación del 100% de caracteres benignos. La comparación con la v1 muestra +11,7 puntos de AUC en BIPIA, FPR limpio reducido de 0,319 a 0,159, IoU de span de 0,079 a 0,175 y F1 de 0,112 a 0,192.

## Requisitos de hardware

- VRAM estimada en fp32: aproximadamente 1,2 GB para 307,5 M de parámetros; en fp16, unos 0,6 GB; en INT8 ONNX, alrededor de 0,3 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM sirve para inferencia en fp16; A100, H100, L40S o RTX 4090 aportan margen para lotes grandes y secuencias de 3.200 tokens.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares, e incluso en CPU para documentos cortos.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, transformers.js en navegador, y servidores de inferencia compatibles con endpoints de Hugging Face. vLLM y llama.cpp no aplican a este tipo de modelo encoder.
- Latencia: 51,4 ms en CPU con el ONNX Gather-INT8 a 64 tokens según el autor; el throughput para secuencias de 3.200 tokens no está publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/injection-span-guard-base (v2) | 307,5 M | 8.192 (evaluado 3.200) | Span de inyección | Apache-2.0 | Hugging Face, ONNX |
| Tamarillo/injection-span-guard-small (v2) | 140,6 M | no disponible | Span de inyección | Apache-2.0 | Hugging Face |
| Tamarillo/injection-span-guard-tiny-en (v1) | 32,0 M | no disponible | Span de inyección | Apache-2.0 | Hugging Face |
| ProtectAI (bloqueador binario citado en la model card) | no disponible | no disponible | Binario de documento | no disponible | no disponible |

La model card menciona ProtectAI como referencia de bloqueador binario con 82,4% de Clean Kept pero solo 0,176 de recall, lo que ilustra el sesgo de los clasificadores binarios. No se dispone de datos de benchmarks comparativos adicionales con otros detectores de inyección en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento estrictamente OOD en BIPIA es moderado: AUC de 0,638 y recall@0,50 de 0,324, insuficiente como único mecanismo de defensa en producción.
- El FPR en NotInject es de 0,142, lo que implica falsos positivos sobre prompts benignos con palabras gatillo; calibrar el umbral según el dominio.
- El IoU de span en BIPIA es bajo (0,175), por lo que la redacción puede dejar restos del ataque o eliminar texto benigno adyacente.
- El modelo está orientado principalmente al inglés; el soporte multilingüe depende de la transferencia de mmBERT y no está evaluado en castellano.
- Es un clasificador, no un generador: no razona, no responde preguntas ni ejecuta herramientas; debe integrarse en un pipeline mayor.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos negativos y positivos en la clasificación.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre robustez frente a ataques adversariales.
- El modelo es muy reciente (creado en noviembre de 2026) y con pocas descargas, por lo que la validación comunitaria es escasa.
- La paridad ONNX solo está verificada hasta 2.048 tokens; para contextos mayores conviene usar PyTorch o validar el export.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/injection-span-guard-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo hermano small: https://huggingface.co/Tamarillo/injection-span-guard-small
- Modelo hermano tiny: https://huggingface.co/Tamarillo/injection-span-guard-tiny-en
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/injection-span-guard-demo
- Suite de guardrails: https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- Adaptadores open source: https://github.com/duoi-bt/tamarillo-guardrails
- Dataset BIPIA: https://huggingface.co/datasets/geodesic-research/bipia
