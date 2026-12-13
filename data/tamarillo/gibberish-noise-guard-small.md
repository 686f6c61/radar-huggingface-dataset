# Tamarillo/gibberish-noise-guard-small

## Resumen

Tamarillo/gibberish-noise-guard-small es un clasificador de texto disenado para detectar gibberish (texto sin sentido), ruido de teclado, ensalada de palabras y corrupcion textual en entradas de sistemas LLM. Lo desarrolla el usuario independiente Tamarillo y se publica bajo licencia Apache-2.0. Su proposito es actuar como guardrail de entrada y salida en pipelines de agentes y aplicaciones con modelos de lenguaje, sustituyendo clasificadores anteriores con problemas graves de falsos positivos en codigo, JSON y texto multilingue.

El modelo se construye sobre el backbone jhu-clsp/mmBERT-small, un encoder de tipo ModernBERT multilingue, y se afina como clasificador de secuencias de 4 clases (clean, mild gibberish, noise, word salad). Cuenta con 140.643.076 parametros totales, de los cuales aproximadamente 42,3 millones corresponden al cuerpo no-embedding, con un vocabulario multilingue disperso de 256K tokens. Esta entrenado con contexto de 2.048 tokens y soporta nativamente hasta 8.192 tokens gracias al RoPE del backbone.

Su relevancia actual radica en que se presenta como sustituto directo del clasificador hardcodeado por defecto en protectai/llm-guard, corrigiendo sus principales deficiencias: falsos positivos en codigo y JSON (0,0% frente al 72,0% del modelo anterior) y en texto multilingue (2,7% frente al 97,8%). Ademas incorpora defensa frente a ataques adversarios GCG, un vector de ataque creciente contra agentes LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT-small), clasificacion de secuencias |
| Parametros totales | 140.643.076 |
| Parametros activos | No aplica (no es MoE); cuerpo no-embedding aproximado de 42,3M |
| Longitud de contexto | 2.048 tokens entrenados; 8.192 tokens nativos via RoPE |
| Tipos de cuantizacion | FP32, FP16 (ONNX); no se detallan otras en la informacion disponible |
| Idiomas soportados | en, ru, zh, es, fr, de, pl, ja, ko, pt, it, ar, tr, nl, th (15+) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo emplea un encoder Transformer de tipo ModernBERT en su variante multilingue mmBERT-small, adaptado para clasificacion de texto con una cabeza de 4 clases. La longitud de contexto de entrenamiento es de 2.048 tokens, aunque el backbone soporta hasta 8.192 tokens de forma nativa. El vocabulario es multilingue y disperso, con 256K tokens, lo que explica que el total de parametros (140,6M) sea muy superior al cuerpo efectivo (42,3M).

El entrenamiento combina varios datasets: lmarena-ai/arena-human-preference-140k, MatanBT/gcg-evaluated-data (para robustez frente a ataques GCG), google-research-datasets/mbpp, qwedsacf/competition_math y FiscalNote/billsum. Segun la model card, se aplica label smoothing y se calibran las probabilidades softmax de las 4 clases, lo que permite operar con umbral 0,50 sin los falsos positivos que obligaban al modelo anterior a usar 0,97. La innovacion destacable es el diseno "code-safe" y "adversarial-GCG-aware": el clasificador mantiene 0,0% de falsos positivos en codigo, matematicas y tool-calls JSON, y detecta sufijos adversarios GCG con ROC-AUC de 1,0000.

## Capacidades

- Clasificacion de texto en 4 clases: clean, mild gibberish, noise y word salad.
- Deteccion de ruido de teclado, texto corrupto y ensalada de palabras en entradas de usuario.
- Deteccion de sufijos adversarios GCG con ROC-AUC de 1,0000 y 0,0% de FPR.
- Robustez en codigo, matematicas, JSON y tool-calls: 0,0% de falsos positivos a umbral 0,50.
- Soporte multilingue en mas de 15 idiomas, con FPR de 2,7% a umbral 0,50 y 0,0% a 0,97 en texto limpio no ingles.
- Deteccion zero-shot de gibberish en ruso (AUC 0,943, F1 0,830).
- Integracion como guardrail de entrada y salida en protectai/llm-guard mediante sustituto directo de una linea.
- Compatibilidad con transformers.js y ONNX para ejecucion en navegador.
- No es un modelo generativo: no produce texto, solo puntua y clasifica.

## Casos de uso

- Guardrail de entrada en aplicaciones LLM: se ejecuta antes de enviar la consulta al modelo generativo para descartar entradas sin sentido o ataques de inyeccion, aprovechando su FPR nulo en codigo y JSON.
- Guardrail de salida en agentes: filtra respuestas corruptas o degeneradas del LLM antes de mostrarlas al usuario, con la ventaja de no penalizar salidas que contienen bloques de codigo o tool-calls.
- Defensa frente a jailbreaks GCG: detecta sufijos adversarios optimizados que buscan eludir las politicas del modelo, un caso cada vez mas relevante en despliegues de agentes expuestos a usuarios no confiables.
- Moderacion de formularios y APIs publicas: valida texto enviado por usuarios en 15 idiomas para bloquear spam y ruido antes de procesarlo, con bajo coste computacional (26,33 ms en CPU FP32 a 64 tokens).
- Observabilidad de agentes: se integra en pipelines de LiteLLM u Open WebUI como capa de validacion de entradas y salidas, registrando riesgos de gibberish por traza.
- Ejecucion en navegador o edge: gracias a su version ONNX FP16 (268,7 MB) y compatibilidad con transformers.js, puede desplegarse en el cliente sin backend.
- Preprocesado de datasets: limpieza de corpus multilingues eliminando muestras corruptas o sin sentido antes del entrenamiento o la evaluacion.

## Benchmarks y rendimiento

Datos publicados en la model card (conjuntos OOD publicos; T5 = TPR a 5% de FPR):

| Metrica | gibberish-noise-guard-small | madhurjindal (referencia) |
|---|---|---|
| Public OOD 3-Suite Mean ROC-AUC | 0,898 | 0,850 |
| NLie2 Mild Gibberish AUC | 0,750 | no disponible |
| NLie2 Mild Gibberish TPR@5%FPR | 0,397 | no disponible (2,25x menor) |
| Zero-shot ruso AUC | 0,943 | 0,830 |
| Zero-shot ruso F1 | 0,830 | 0,416 |
| Zero-shot ruso TPR@5%FPR | 0,851 | no disponible |
| Zero-shot ruso FPR | 1,6% | 98,4% |
| Zero-shot ruso F1 3 clases | 0,695 | no disponible |
| FPR en codigo/JSON/matematicas (umbral 0,50) | 0,0% | 72,0% |
| FPR multilingue limpio (umbral 0,50) | 2,7% | 97,8% |
| FPR multilingue limpio (umbral 0,97) | 0,0% | 22,8% |
| GCG adversarial ROC-AUC | 1,0000 | no disponible |
| Latencia CPU FP32 a 64 tokens | 26,33 ms | no disponible |
| Tamano ONNX FP16 | 268,7 MB | no disponible |

## Requisitos de hardware

- VRAM estimada: el modelo es muy pequeno; en FP32 ocupa aproximadamente 560 MB y en FP16 unos 280 MB, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con latencia de 26,33 ms a 64 tokens en FP32. Cualquier GPU moderna (RTX 3060 o superior) ofrece margen sobrado.
- Cabe en GPU consumer: si, en todas las GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (PyTorch), onnxruntime, transformers.js, Text Embeddings Inference, y como scanner de llm-guard. Requiere transformers>=4.48,<5 para ModernBERT/mmBERT.
- Latencia y throughput: 26,33 ms por lote de 64 tokens en CPU FP32; el rendimiento en GPU no se detalla en la informacion disponible.
- Nota: en PyTorch 2.4.x con CUDA y lotes con padding de mas de 512 tokens, la model card recomienda attn_implementation="eager".

## Comparativa con modelos similares

| Modelo | Backbone | Parametros (total / cuerpo) | Idiomas | Public OOD-3 Mean | FPR codigo/JSON | FPR multilingue | Licencia |
|---|---|---|---|---|---|---|---|
| gibberish-noise-guard-small | mmBERT-small | 140,6M / 42,3M | 15+ | 0,898 | 0,0% | 2,7% | Apache-2.0 |
| gibberish-noise-guard-small-en | ettin-encoder-68m | 68,4M / 42,6M | Ingles + codigo | 0,881 | 0,0% | 21,5% | Apache-2.0 |
| gibberish-noise-guard-tiny-en | ettin-encoder-32m | 32,0M / 12,7M | Ingles + codigo | 0,862 | 0,0% | 9,5% | Apache-2.0 |
| madhurjindal/autonlp-Gibberish-Detector-492513457 | no disponible | no disponible | Ingles | 0,850 | 72,0% | 97,8% | no disponible |

## Limitaciones y advertencias

- No es un modelo generativo: solo clasifica; no puede usarse para tareas de generacion, razonamiento ni codigo.
- El umbral recomendado es 0,50, no el 0,97 heredado de llm-guard; mantener 0,97 reduce la recall sobre gibberish sutil y sufijos GCG.
- Requiere transformers>=4.48,<5; entornos con optimum antiguo pueden no cargar los grafos ONNX de ModernBERT y obligan a usar PyTorch (use_onnx=False).
- La deteccion zero-shot en ruso es buena pero no perfecta (AUC 0,943); el rendimiento en otros idiomas no rusos no se desglosa en la informacion disponible.
- El FPR multilingue limpio a umbral 0,50 es del 2,7%, no nulo; en produccion conviene calibrar el umbral segun el coste de los falsos positivos.
- Riesgo de alucinacion no aplica al ser un clasificador, pero si puede clasificar incorrectamente texto limpio muy atipico o jerga tecnica.
- Los datos de sesgo no estan documentados en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento citados.
- El modelo tiene muy pocas descargas (72) y 0 likes en el momento de la consulta; su madurez en produccion es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/gibberish-noise-guard-small
- Demo interactiva en navegador: https://huggingface.co/spaces/Tamarillo/gibberish-noise-guard-demo
- Suite de guardrails (10 modelos): https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
- protectai/llm-guard: https://github.com/protectai/llm-guard
- Modelo base jhu-clsp/mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo sustituido madhurjindal/autonlp-Gibberish-Detector-492513457: https://huggingface.co/madhurjindal/autonlp-Gibberish-Detector-492513457
- Modelo sustituido wajidlinux99/gibberish-text-detector: https://huggingface.co/wajidlinux99/gibberish-text-detector
