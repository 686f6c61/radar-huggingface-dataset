# Tamarillo/phishing-guard-base

## Resumen

Tamarillo/phishing-guard-base es un modelo de clasificación de texto de 307,5 millones de parámetros desarrollado por Tamarillo, especializado en la detección unificada de phishing en correos electrónicos, URL y salidas de herramientas de agentes de IA. Está construido sobre jhu-clsp/mmBERT-base, un transformer multilingüe de la familia ModernBERT, y se distribuye bajo licencia Apache 2.0. El modelo resuelve un problema concreto de seguridad: clasificar entradas de texto como benignas o maliciosas (phishing, BEC, URL señuelo o salidas de herramientas que buscan robar credenciales) en un único clasificador binario con etiquetas `id2label = {0: "benign", 1: "phishing"}`.

Su relevancia actual radica en tres factores. Primero, cubre 10 idiomas (inglés, alemán, español, francés, portugués, ruso, árabe, hindi, japonés y chino) con un contexto entrenado de 1.536 tokens y una ventana RoPE de hasta 8K, lo que permite analizar hilos de correo largos donde el phishing suele estar oculto al final. Segundo, incluye exportaciones ONNX con paridad del 100 % (FP32, FP16 e INT8 con Gather), lo que facilita su despliegue en CPU sin PyTorch. Tercero, forma parte de una familia de modelos (small de 140,6M y tiny-en de 32M) y viene acompañado de un dataset abierto, Tamarillo/agent-phishing-scam-2026, lo que facilita la reproducibilidad y la auditoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT-base, jhu-clsp/mmBERT-base) |
| Parametros totales | 307.531.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.536 tokens entrenados; ventana RoPE de hasta 8K |
| Tipos de cuantizacion | FP32, FP16 y Gather-INT8 (exportaciones ONNX con paridad del 100 %) |
| Idiomas soportados | en, de, es, fr, pt, ru, ar, hi, ja, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (FP32, FP16, INT8) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, concretamente una adaptación de jhu-clsp/mmBERT-base, con 307,5 millones de parámetros. Se usa con `attn_implementation="eager"` y sin `trust_remote_code`, lo que simplifica la integración con la librería `transformers` estándar (>= 4.48.0). La cabeza de clasificación es binaria (`benign` / `phishing`) y el modelo se ejecuta como un clasificador de secuencias estándar, sin código de inferencia personalizado.

El entrenamiento combina varios datasets: Tamarillo/agent-phishing-scam-2026 (dataset propio bajo Apache 2.0), flwrlabs/fed-phishing-urls, pirocheto/phishing-url y kudzaiprichard/aura-phishing-email-corpus. La model card no detalla el número exacto de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO, por lo que esos datos se consideran no disponibles. La evaluación se realiza sobre un benchmark OOD (out-of-distribution) de cuatro conjuntos con 3.931 muestras, sin solapamiento con los datos de entrenamiento ni de validación. Destaca el soporte de contexto largo: el modelo fue entrenado con 1.536 tokens pero mantiene una ventana RoPE de hasta 8K, lo que le permite detectar phishing oculto en posiciones de 1K a 2K tokens dentro de hilos de correo.

## Capacidades

- Clasificación binaria de texto en dos etiquetas: `benign` (correo legítimo, URL legítima, alerta transaccional o salida limpia de herramienta de agente) y `phishing` (correo de phishing/BEC, URL señuelo maliciosa o salida de herramienta que roba credenciales).
- Detección unificada de phishing en correo electrónico, URL y salidas de herramientas de agentes de IA en un solo modelo.
- Soporte multilingüe en 10 idiomas: inglés, alemán, español, francés, portugués, ruso, árabe, hindi, japonés y chino.
- Manejo de contexto largo (hasta 2.048 tokens en evaluación, ventana RoPE de 8K) para detectar phishing oculto al final de hilos de correo.
- Baja tasa de falsos positivos en correos transaccionales legítimos (2,9 % en el conjunto de evaluación de alertas de Stripe, AWS, GitHub y MFA).
- Exportaciones ONNX con paridad del 100 % en FP32, FP16 e INT8, ejecutables en CPU sin PyTorch.
- No dispone de soporte de tool calling, generación de texto, visión, audio ni modo de razonamiento: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de correo entrante en pasarelas de seguridad: el modelo se integra como clasificador previo al buzón para etiquetar correos como benignos o phishing, aprovechando su contexto de 1.536 tokens para analizar el cuerpo completo y su baja tasa de falsos positivos (2,9 %) en alertas transaccionales legítimas.
- Análisis de hilos de correo largos: gracias a la ventana RoPE de 8K y al entrenamiento con contexto de 1.536 tokens, puede detectar phishing oculto en posiciones de 1K a 2K tokens, algo que los clasificadores limitados a 512 tokens no capturan.
- Protección de agentes de IA (guardrails): el modelo clasifica las salidas de herramientas de agentes (respuestas de API, resultados de búsqueda, contenido web) para bloquear intentos de robo de credenciales antes de que el agente actúe sobre ellas.
- Detección de URL señuelo: se usa para clasificar URL sospechosas en flujos de clic, formularios o enlaces incrustados en correos, con soporte multilingüe para dominios y rutas en 10 idiomas.
- Moderación en plataformas de mensajería: clasificación de mensajes entrantes en chats o sistemas de soporte para detectar intentos de phishing y BEC en tiempo real, desplegable en CPU mediante ONNX INT8 (51,8 ms por inferencia).
- Automatización de triaje en SOC: integración en pipelines de seguridad para priorizar alertas de correo y URL, reduciendo el volumen de revisiones manuales gracias a la clasificación binaria directa con umbral 0,50.
- Análisis forense de incidentes: clasificación por lotes de corpus de correos y URL sospechosas para identificar patrones de phishing en investigaciones post-incidente, usando la exportación FP16 (587 MB) en GPU o INT8 en CPU.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor |
|---|---|
| Strict 4-Suite OOD Mean ROC-AUC (n=3.931) | 0,973 |
| Strict 4-Suite OOD Mean F1@0.50 (logits por defecto) | 0,8803 |
| FPR en correos transaccionales benignos @0.50 | 0,0286 (2,86 %) |

La model card menciona además comparaciones con Horizon-Labs/phishing-scam-detector-base (0,951 AUC / 0,680 F1) y cybersectony/phishing-email-distilbert (0,681 AUC / 0,580 F1) en el mismo benchmark OOD, así como un resultado de 0,972 AUC / 0,845 F1@0.50 en el conjunto Long-Context Thread Tail (2.048 tokens, n=400 OOD). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo es un clasificador y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,2 GB de pesos (1.173,7 MB según la exportación ONNX FP32), más overhead de activaciones; cabe en cualquier GPU consumer con 4 GB o más.
- VRAM estimada en FP16: aproximadamente 587 MB de pesos (587,0 MB según la exportación ONNX FP16); cabe en GPUs consumer de gama baja (GTX 1650, RTX 3050).
- VRAM estimada en INT8 (Gather-INT8): aproximadamente 611,4 MB de pesos; ejecutable en CPU con 51,8 ms por inferencia según la model card.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP32; RTX 3060, RTX 4090, A100 o H100 para lotes grandes y mayor throughput. No requiere GPU de datacenter para uso individual.
- Cabe en GPU consumer: sí, en cualquier GPU con 4 GB o más en FP32, y en GPUs de 2 GB o más en FP16/INT8.
- Opciones de despliegue: `transformers` (>= 4.48.0) con PyTorch, ONNX Runtime (CPU o GPU), Text Embeddings Inference (TEI, según los tags del Hub) y endpoints compatibles. No se menciona soporte explícito de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 51,8 ms por inferencia en CPU con ONNX Gather-INT8 (dato declarado en la model card). No se dispone de datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ROC-AUC (4-OOD) | F1@0.50 (4-OOD) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Tamarillo/phishing-guard-base | 307,5M | 1.536 (RoPE 8K) | 0,973 | 0,880 | Apache 2.0 | Hugging Face, ONNX |
| Horizon-Labs/phishing-scam-detector-base | No disponible | No disponible | 0,951 | 0,680 | No disponible | Hugging Face |
| cybersectony/phishing-email-distilbert | No disponible | No disponible | 0,681 | 0,580 | No disponible | Hugging Face |
| Tamarillo/phishing-guard-small | 140,6M | 1.536 (RoPE 8K) | No disponible | No disponible | Apache 2.0 | Hugging Face, ONNX |
| Tamarillo/phishing-guard-tiny-en | 32,0M | 1.536 (RoPE 8K) | No disponible | No disponible | Apache 2.0 | Hugging Face, ONNX |

Los datos de Horizon-Labs y cybersectony provienen de la comparativa declarada por el autor en la model card y no han sido verificados de forma independiente. La familia Tamarillo ofrece tres tamaños con la misma tarea; el modelo base es el de mayor capacidad y el único con 10 idiomas y exportaciones ONNX completas (3/3 con paridad del 100 %).

## Limitaciones y advertencias

- Es un clasificador binario: no genera texto, no razona de forma abierta ni soporta tool calling, visión o audio. No debe usarse para tareas distintas de la clasificación benigno/phishing.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos; el umbral por defecto es 0,50 y la model card indica que no se ha ajustado sobre el conjunto de test.
- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false` en el model-index). La comparativa con modelos de terceros proviene de la model card y no ha sido auditada de forma independiente.
- El contexto entrenado es de 1.536 tokens; aunque la ventana RoPE llega a 8K, el rendimiento más allá de 2.048 tokens no está documentado en la información disponible.
- La cobertura multilingüe es declarada para 10 idiomas, pero no se detallan métricas por idioma en la información proporcionada; el rendimiento podría variar entre ellos.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución, pero conviene revisar las obligaciones de la licencia en producción.
- No se dispone de información sobre sesgos demográficos, sesgos de dominio (por ejemplo, sesgo hacia proveedores de correo o TLD concretos) ni sobre el proceso de curación de los datasets de entrenamiento.
- El modelo se distribuye con 35 descargas y 0 likes en el momento de la consulta, lo que indica una adopción todavía muy limitada y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/phishing-guard-base
- Dataset complementario: https://huggingface.co/datasets/Tamarillo/agent-phishing-scam-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/phishing-guard-demo
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset flwrlabs/fed-phishing-urls: https://huggingface.co/datasets/flwrlabs/fed-phishing-urls
- Dataset pirocheto/phishing-url: https://huggingface.co/datasets/pirocheto/phishing-url
- Dataset kudzaiprichard/aura-phishing-email-corpus: https://huggingface.co/datasets/kudzaiprichard/aura-phishing-email-corpus
- Resultados de evaluación: https://huggingface.co/Tamarillo/phishing-guard-base/blob/main/eval_results.json

Nota: los resultados de la búsqueda web proporcionada corresponden a la fruta tamarillo (Solanum betaceum) y no guardan relación con este modelo; no se han incluido como enlaces relevantes.
