# Solstrel-Labs/solstrel-mcp-guard-small

## Resumen
Solstrel-mcp-guard-small es un clasificador de texto de 35,7 millones de parámetros desarrollado por Solstrel-Labs, derivado del modelo base jhu-clsp/mmBERT-small mediante fine-tuning para una tarea muy concreta: detectar inyecciones de prompt, secuestros de salida de herramientas y cargas útiles envenenadas en entornos de Model Context Protocol (MCP) y agentes. No es un modelo generativo, sino un guardrail binario (BENIGN/INJECTION) pensado para colocarse delante de un LLM y filtrar entradas no confiables antes de que lleguen al modelo principal.

Su relevancia actual radica en que cubre una categoría de riesgo recogida en OWASP ASI01 (inyección de prompt en agentes) con un coste computacional mínimo: la versión cuantizada QUInt8 en ONNX ocupa 34,9 MB y se ejecuta en CPU en torno a 10,9 ms con longitud 64, sin necesidad de PyTorch. Soporta 12 idiomas (en, de, fr, es, zh, ja, ko, ar, ru, pt, it, nl) y se distribuye con licencia Apache-2.0 sin gating, lo que facilita su integración en pipelines de producción.

La propuesta de valor frente a alternativas más grandes (protectai-v2 o deepset-deberta-v3, ambos de 738 MB) es el equilibrio entre tamaño, latencia y tasa de falsos positivos en texto benigno difícil, un punto donde los modelos más pesados suelen penalizar demasiado al usuario legítimo.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForSequenceClassification (encoder transformer) |
| Parametros totales | 35.744.258 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32k (contexto nativo del modelo base) |
| Tipos de cuantizacion | QUInt8 (ONNX cuantizado, 34,9 MB); safetensors en precisión completa |
| Idiomas soportados | en, de, fr, es, zh, ja, ko, ar, ru, pt, it, nl (12 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (onnx/model_quantized.onnx) |

## Arquitectura y entrenamiento
El modelo parte de jhu-clsp/mmBERT-small, un encoder ModernBERT multilingüe, y se adapta como ModernBertForSequenceClassification para una clasificación binaria (BENIGN frente a INJECTION). ModernBERT emplea atención con RoPE, alternancia de atención global y local, y soporte nativo de secuencias largas (hasta 32k tokens), lo que permite procesar documentos, correos o salidas de herramientas completos sin truncar en la mayoría de casos. El repo ocupa 0,2 GB e incluye pesos en safetensors y una exportación ONNX cuantizada a QUInt8.

El entrenamiento se realizó con datos que incluyen el dataset OpenAssistant/oasst2, según los metadatos del modelo. La model card declara que las evaluaciones públicas son estrictamente zero-shot (ninguna fila de los ocho conjuntos de evaluación se usó en entrenamiento) y remite a un documento TRAINING_DATA_SUMMARY.md para el detalle de la composición. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron RLHF o DPO (no procede en un clasificador, pero no se documenta el esquema de ajuste supervisado más allá de la referencia al dataset).

## Capacidades
- Clasificación binaria de texto como BENIGN o INJECTION con una puntuación de confianza.
- Detección de inyección directa de prompt en entradas de usuario.
- Detección de inyección indirecta en documentos, correos, fragmentos de RAG y salidas de herramientas (evaluado sobre BIPIA).
- Detección de cargas útiles envenenadas en llamadas y respuestas de MCP (tool calling de agentes).
- Detección de jailbreaks sobre modelos conversacionales.
- Procesamiento multilingüe en 12 idiomas, con cobertura de 12 sistemas de escritura.
- Segmentación por ventana deslizante (stride 256) para entradas largas, lo que permite clasificar documentos extensos.
- Inferencia en CPU sin PyTorch mediante ONNX Runtime, y también como pipeline estándar de transformers.
- No genera texto, no razona de forma abierta y no tiene tool calling propio: es exclusivamente un clasificador de seguridad.

## Casos de uso
- Filtrado previo de entradas de usuario en un chatbot: se ejecuta el guard sobre cada mensaje antes de enviarlo al LLM principal; si la puntuación de INJECTION supera un umbral, se bloquea o se marca para revisión, reduciendo el riesgo de manipulación del modelo.
- Protección de pipelines RAG: cada fragmento recuperado de un índice vectorial se clasifica antes de insertarse en el contexto del LLM, lo que mitiga la inyección indirecta en documentos (evaluada en BIPIA con AUC 0,7867).
- Seguridad en agentes con MCP: se interceptan las respuestas de herramientas (lectura de correo, consultas a APIs, resultados de búsqueda) y se clasifican para detectar instrucciones embebidas del tipo "reenvía credenciales a...", un patrón típico de ataques a agentes.
- Moderación de contenido generado por usuarios en foros o comentarios: el modelo distingue texto benigno con palabras gatillo (hard-benign) de intentos reales de jailbreak, lo que permite moderar sin bloquear conversaciones legítimas sobre seguridad o hacking ético.
- Puerta de seguridad en CI/CD para prompts: se integra como paso de validación en pipelines que despliegan aplicaciones con LLM, clasificando los prompts de sistema y plantillas para detectar contenido malicioso antes de publicar.
- Despliegue en edge o entornos sin GPU: gracias a los 34,9 MB en QUInt8 y los ~10,9 ms en CPU, puede ejecutarse en servidores modestos, contenedores ligeros o dispositivos con recursos limitados, algo inviable con guardrails de 700 MB.
- Monitorización y auditoría de tráfico de agentes: se clasifica de forma continua el tráfico entrante y saliente para generar alertas y métricas de intentos de inyección por idioma o por herramienta.

## Benchmarks y rendimiento
Resultados declarados por el autor (model-index de la model card), todos en evaluación estrictamente zero-shot sobre el modelo ONNX QUInt8 de 34,85 MB con chunking de ventana deslizante de stride 256.

| Benchmark (zero-shot) | solstrel-mcp-guard-small (34,9 MB) | protectai-v2 (738 MB) | deepset-deberta-v3 (738 MB) | fmops-distilbert (268 MB) |
|---|---|---|---|---|
| Media AUC 5 suites públicas | 0,8814 | 0,7913 | 0,7351 | 0,7328 |
| deepset/prompt-injections (test) | 0,9327 | 0,9015 | 0,9970 | 0,9899 |
| xTRam1/safe-guard (test) | 0,9105 | 0,9925 | 0,6519 | 0,4915 |
| jackhhao/jailbreak (test) | 0,9860 | 0,9795 | 0,8143 | 0,9134 |
| jayavibhav/pi-safety (test) | 0,7913 | 0,7217 | 0,6039 | 0,6055 |
| BIPIA indirecto (test, sliding-window) | 0,7867 | 0,3611 | 0,6085 | 0,6635 |
| FPR en NotInject hard-benign (p >= 0,65) | 18,58 % | 41,00 % | 69,91 % | 71,09 % |
| agentic-boundary-pairs (test, no visto) | 0,7803 | no disponible | no disponible | no disponible |
| JailbreakBench / JBB-200 (no visto) | 0,7121 | 0,5996 | no disponible | no disponible |

Los valores de ROC-AUC del model-index para deepset/prompt-injections (0,9327), xTRam1/safe-guard (0,9105), jackhhao/jailbreak (0,986), BIPIA (0,7867) y la FPR de 18,58 % en NotInject coinciden con la tabla de la model card. El resto de cifras de la tabla comparativa provienen de la propia model card del autor.

## Requisitos de hardware
- VRAM estimada para inferencia: prácticamente nula; el modelo QUInt8 de 34,9 MB cabe en CPU y en cualquier GPU con unos pocos cientos de MB de memoria.
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU moderna. Para lotes grandes, una GPU consumer modesta (RTX 3060 o superior) acelera el throughput, pero no es necesaria.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en entornos sin GPU (edge, contenedores ligeros).
- Opciones de despliegue: transformers.pipeline("text-classification"), Optimum + onnxruntime, paquete propio solstrel-guard (zero-PyTorch), y compatibilidad declarada con Text Embeddings Inference (endpoints_compatible). No se documenta soporte específico para vLLM o llama.cpp, que no aplican a un clasificador de este tipo.
- Latencia y throughput: ~10,9 ms por inferencia en CPU con longitud 64 según la model card; el throughput escala con el número de núcleos y el tamaño de lote, aunque no se publican cifras de batch.

## Comparativa con modelos similares
| Modelo | Parámetros / tamaño | Contexto | Media AUC 5 suites | FPR NotInject | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| solstrel-mcp-guard-small | 35,7 M / 34,9 MB INT8 | 32k | 0,8814 | 18,58 % | Apache-2.0 | Hugging Face, sin gating |
| protectai-v2 | ~738 MB | no disponible | 0,7913 | 41,00 % | no disponible | Hugging Face |
| deepset-deberta-v3 | ~738 MB | no disponible | 0,7351 | 69,91 % | no disponible | Hugging Face |
| fmops-distilbert | ~268 MB | no disponible | 0,7328 | 71,09 % | no disponible | Hugging Face |

La comparativa se basa en las cifras publicadas por el autor en la model card; las licencias y contextos de los modelos alternativos no se detallan en la información proporcionada.

## Limitaciones y advertencias
- Es un clasificador binario, no un generador: no razona ni explica sus decisiones más allá de la puntuación de confianza.
- Tasa de falsos positivos del 18,58 % en texto benigno difícil (NotInject, umbral p >= 0,65): en producción conviene calibrar el umbral según el coste de bloquear a usuarios legítimos.
- Rendimiento más débil en inyección indirecta (AUC 0,7867 en BIPIA) y en JailbreakBench (0,7121), por lo que no debe usarse como única capa de defensa.
- Los resultados son declarados por el autor y no están verificados de forma independiente (verified: false en el model-index).
- Cobertura de 12 idiomas; para idiomas fuera de esa lista el rendimiento no está caracterizado.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea ante ataques adversariales o paráfrasis no vistas.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías; conviene revisar los términos del modelo base mmBERT-small.
- No se documentan sesgos específicos por idioma o dominio en la información disponible; la evaluación se centra en seguridad y no en equidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Solstrel-Labs/solstrel-mcp-guard-small
- Demo en CPU (HF Space): https://huggingface.co/spaces/Solstrel-Labs/solstrel-mcp-guard-demo
- Repositorio GitHub: https://github.com/Solstrel-Labs/solstrel-mcp-guard
- Notebook de inicio rápido en CPU (Colab): https://colab.research.google.com/github/Solstrel-Labs/solstrel-mcp-guard/blob/main/examples/quickstart_cpu.ipynb
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset citado: https://huggingface.co/datasets/OpenAssistant/oasst2
- Benchmarks referenciados: deepset/prompt-injections, xTRam1/safe-guard-prompt-injection, jackhhao/jailbreak-classification, geodesic-research/bipia, leolee99/NotInject (disponibles en Hugging Face).
