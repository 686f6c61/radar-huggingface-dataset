# Tamarillo/gibberish-noise-guard-small-en

## Resumen

Tamarillo/gibberish-noise-guard-small-en es un clasificador de texto en inglés disenado para detectar gibberish, ruido de teclado, word salad y corrupción de texto en entradas y salidas de sistemas LLM. Lo desarrolla el usuario Tamarillo y se construye sobre el encoder Ettin de 68M de parámetros (jhu-clsp/ettin-encoder-68m), una variante de ModernBERT. Su función principal es actuar como guardarraíl de validación de entrada y salida en pipelines de agentes, sustituyendo al detector de gibberish por defecto de protectai/llm-guard con una correspondencia 1:1 de parámetros y etiquetas.

El modelo aborda un problema concreto: los detectores previos (como madhurjindal/autonlp-Gibberish-Detector-492513457) producen una tasa muy alta de falsos positivos sobre código, JSON y llamadas a herramientas, lo que obliga a subir el umbral a 0,97 y degrada la detección de gibberish sutil. Esta versión declara reducir ese FPR en código/JSON del 72,0 % al 0,0 % manteniendo una detección competitiva, y añade robustez frente a sufijos adversariales GCG.

Se distribuye con licencia Apache-2.0, en formatos safetensors y ONNX, con entrenamiento a 2.048 tokens y contexto nativo de 8.192 por RoPE. Está pensado para despliegue ligero en CPU y para integraciones en llm-guard, LiteLLM, Open WebUI y transformers.js.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / Ettin), clasificación de secuencias |
| Parámetros totales | 68.409.348 (42,6M en el cuerpo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens en entrenamiento; 8.192 nativo por RoPE |
| Tipos de cuantización | FP32 (261,4 MB) y FP16 ONNX (130,9 MB); no se detallan otras |
| Idiomas soportados | Inglés (con cobertura de código) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT (backbone Ettin de 68M) con cabeza de clasificación de 4 clases: `clean`, `mild gibberish`, `noise` y `word salad`. Usa RoPE con ventana nativa de 8.192 tokens, aunque se entrena a 2.048, cuatro veces más contexto que el DistilBERT de referencia. La salida es una softmax calibrada de 4 clases, y el riesgo de gibberish se calcula como 1 menos la probabilidad de la clase `clean`.

Los datos de entrenamiento declarados combinan lmarena-ai/arena-human-preference-140k, MatanBT/gcg-evaluated-data, google-research-datasets/mbpp, qwedsacf/competition_math y FiscalNote/billsum, lo que aporta texto natural, código, matemáticas, resúmenes y ejemplos adversariales GCG. Se emplea label smoothing para calibrar las probabilidades. No se especifican en la información disponible el número total de tokens, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de texto en 4 clases con probabilidades calibradas para umbral ajustable.
- Detección de gibberish leve, ruido de teclado, word salad y texto corrupto.
- Robustez frente a sufijos adversariales GCG (declara ROC-AUC 1,0000 y TPR@1 %FPR de 1,000 en ese conjunto).
- Bajo FPR en código, JSON y llamadas a herramientas (0,0 % en el conjunto de evaluación declarado).
- Compatibilidad 1:1 con el escáner Gibberish de llm-guard (mismo mapeo de etiquetas).
- Exportación ONNX para inferencia en CPU y en navegador vía transformers.js.
- Capacidad multilingüe limitada: solo inglés declarado; hay una variante small (mmBERT) para 15+ idiomas.
- No soporta tool calling, agentes ni generación de texto: es exclusivamente un clasificador.

## Casos de uso

- Guardarraíl de entrada en llm-guard: se sustituye el modelo por defecto del escáner Gibberish con umbral 0,50 para filtrar prompts corruptos antes de enviarlos al LLM, manteniendo el mismo mapeo de etiquetas.
- Validación de salidas de agentes: se clasifican las respuestas del modelo para detectar degeneración, repetición o word salad antes de mostrarlas al usuario, con latencia de 25,62 ms en CPU a 64 tokens.
- Protección de pipelines de código: al no marcar como gibberish fragmentos de código, JSON o SQL, se puede aplicar como filtro en herramientas de generación de código sin bloquear salidas válidas.
- Defensa frente a prompt injection adversarial: los sufijos GCG se detectan con alta sensibilidad, lo que permite descartar entradas manipuladas en sistemas expuestos.
- Moderación de spam y ruido en formularios: clasificación de entradas de usuario en aplicaciones web para descartar texto sin sentido antes de procesarlo.
- Observabilidad de agentes: integración vía el SDK Python ONNX `tamarillo-guardrails` con LiteLLM, Open WebUI y MCP para monitorizar la calidad del texto en producción.
- Despliegue en el navegador: uso con transformers.js y ONNX FP16 (130,9 MB) para validación local en el cliente sin enviar datos al servidor.

## Benchmarks y rendimiento

| Métrica | Resultado declarado |
|---|---|
| ROC-AUC medio en 3 suites OOD públicas | 0,881 (+3,1 pp frente a madhurjindal, 0,850) |
| ROC-AUC en sufijos GCG adversariales | 1,0000 |
| TPR@1 %FPR en GCG | 1,000 |
| F1 en GCG (FPR 0,0 %) | 0,986 |
| AUC en NLie2 mild gibberish | 0,741 |
| TPR@5 %FPR en NLie2 | 0,343 |
| ROC-AUC zero-shot en ruso | 0,903 |
| FPR en código/JSON a umbral 0,5 | 0,0 % (0/600) |
| FPR en multi-clean a umbral 0,5 | 21,5 % |
| Latencia CPU ONNX FP32 a 64 tokens | 25,62 ms |

No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- Inferencia en CPU viable: 25,62 ms por lote de 64 tokens en ONNX FP32.
- Huella de memoria: 261,4 MB en FP32 y 130,9 MB en FP16 ONNX.
- Cabe en cualquier GPU de consumo, incluidas GTX 1650, RTX 3060 o superiores; también en dispositivos de borde.
- Despliegue con transformers (PyTorch), onnxruntime, Text Embeddings Inference, transformers.js y el SDK tamarillo-guardrails.
- Para lotes con padding de más de 512 tokens en PyTorch 2.4.x con CUDA, se recomienda `attn_implementation="eager"`.
- Throughput estimado: no disponible de forma agregada; la latencia por lote de 64 tokens en CPU es de 25,62 ms.

## Comparativa con modelos similares

| Modelo | Backbone | Parámetros | Idiomas | OOD-3 medio | FPR código/JSON | Latencia CPU 64 tok | Licencia |
|---|---|---|---|---|---|---|---|
| gibberish-noise-guard-small-en | Ettin-68m | 68,4M | Inglés + código | 0,881 | 0,0 % | 25,62 ms | Apache-2.0 |
| gibberish-noise-guard-tiny-en | Ettin-32m | 32,0M | Inglés + código | 0,862 | 0,0 % | 9,15 ms | Apache-2.0 |
| gibberish-noise-guard-small | mmBERT-small | 140,6M | 15+ idiomas | 0,898 | 0,0 % | 26,33 ms | Apache-2.0 |
| madhurjindal/autonlp-Gibberish-Detector-492513457 | DistilBERT | 67,0M | Inglés | 0,850 | 72,0 % | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés; el rendimiento en otros idiomas no está garantizado, aunque la variante small multilingüe cubre 15+ idiomas.
- El FPR en texto limpio multilingüe es del 21,5 % a umbral 0,5, lo que puede generar falsos positivos en entradas no inglesas.
- La detección de gibberish leve es limitada: TPR@5 %FPR de 0,343 en NLie2.
- Riesgo de alucinación no aplica (no es generativo), pero la clasificación puede fallar en texto ambiguo o muy corto.
- El umbral recomendado es 0,50, no el 0,97 heredado de llm-guard; usar 0,97 reduce drásticamente la sensibilidad.
- Requiere transformers >=4.48 y <5; entornos con optimum antiguo pueden no cargar los grafos ONNX de ModernBERT.
- Licencia Apache-2.0 permite uso comercial, pero no se detallan garantías ni cláusulas adicionales.
- No se han publicado análisis de sesgos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/gibberish-noise-guard-small-en
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/gibberish-noise-guard-demo
- Suite de guardarraíles (10 modelos): https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones: https://github.com/duoi-bt/tamarillo-guardrails
- llm-guard: https://github.com/protectai/llm-guard
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
