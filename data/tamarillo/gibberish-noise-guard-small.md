# Tamarillo/gibberish-noise-guard-small

## Resumen

Tamarillo/gibberish-noise-guard-small es un clasificador de texto multilingüe de 4 clases (clean, mild gibberish, noise y word salad) desarrollado por Tamarillo y pensado para detectar texto corrupto, ruido de teclado, spam y sufijos adversariales GCG en entradas y salidas de sistemas basados en LLM. Está construido sobre el backbone jhu-clsp/mmBERT-small (arquitectura ModernBERT multilingüe) con 140,6 millones de parámetros totales, de los cuales 42,3 millones corresponden al cuerpo no-embedding, y una ventana de entrenamiento de 2.048 tokens (8.192 nativos por RoPE).

Su relevancia radica en que se posiciona como reemplazo directo del detector por defecto de protectai/llm-guard (madhurjindal/autonlp-Gibberish-Detector-492513457), corrigiendo dos problemas conocidos de ese modelo: una tasa de falsos positivos del 72% en código y JSON, y del 97,8% en texto multilingüe limpio. Con licencia Apache-2.0 y soporte para 15 idiomas, cubre un hueco práctico en pipelines de validación de entradas y guardrails de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT multilingüe (mmBERT-small), encoder transformer con RoPE |
| Parametros totales | 140.643.076 |
| Parametros activos | 42,3 M (cuerpo no-embedding; no es MoE) |
| Longitud de contexto | 2.048 tokens entrenados; 8.192 nativos por RoPE |
| Tipos de cuantizacion | FP32 (PyTorch), FP16 ONNX (268,7 MB) |
| Idiomas soportados | en, ru, zh, es, fr, de, pl, ja, ko, pt, it, ar, tr, nl, th |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder ModernBERT multilingüe con vocabulario disperso de 256.000 tokens. La cabeza de clasificación produce 4 clases: `clean`, `mild gibberish`, `noise` y `word salad`. El entrenamiento utilizó datos derivados de lmarena-ai/arena-human-preference-140k, MatanBT/gcg-evaluated-data, google-research-datasets/mbpp, qwedsacf/competition_math y FiscalNote/billsum, lo que aporta mezcla de texto conversacional, código, matemáticas y documentos legales. Se aplicó label smoothing y calibración de probabilidades softmax para reducir falsos positivos en código y JSON.

La innovación destacable es el diseño "code-safe" y "GCG-aware": el modelo mantiene un 0,0% de FPR en código, matemáticas y tool calls JSON a umbral 0,50, y alcanza ROC-AUC de 1,0000 sobre sufijos adversariales GCG reales. También se distribuye en ONNX FP16 y con soporte para transformers.js, lo que permite ejecución en navegador y en CPU.

## Capacidades

- Clasificación de texto en 4 clases con probabilidades calibradas por clase.
- Detección de gibberish leve, ruido de teclado, word salad y sufijos adversariales GCG.
- Validación de entradas y salidas de LLM como guardrail (compatible con llm-guard).
- Soporte multilingüe en 15 idiomas, incluido ruso zero-shot.
- Preservación de código, JSON, matemáticas y tool calls sin falsos positivos.
- Ejecución en CPU (26,33 ms por 64 tokens en FP32) y en navegador vía ONNX/transformers.js.
- Integración con LiteLLM, Open WebUI y el SDK tamarillo-guardrails (Python ONNX, NeMo, MCP).
- No es un modelo generativo: no produce texto, solo puntuaciones de clasificación.

## Casos de uso

- Guardrail de entrada en chatbots: filtrar mensajes de usuario con ruido o spam antes de enviarlos al LLM, usando el umbral 0,50 para no penalizar texto limpio multilingüe.
- Validación de salidas de agentes: detectar respuestas corruptas o degeneradas en pipelines multi-paso, aprovechando el 0,0% de FPR en tool calls JSON.
- Defensa frente a ataques GCG: bloquear sufijos adversariales inyectados en prompts, con ROC-AUC de 1,0000 en el conjunto evaluado.
- Monitorización de observabilidad de agentes: clasificar trazas y logs para detectar ruido o texto corrupto en producción.
- Moderación de spam en foros multilingües: el modelo cubre 15 idiomas con 2,7% de FPR en texto limpio no inglés a umbral 0,50.
- Sustitución directa en llm-guard: reemplazar el scanner Gibberish por defecto cambiando el repo_id y ajustando el umbral de 0,97 a 0,50.
- Filtrado de datasets de entrenamiento: descartar muestras corruptas antes de fine-tuning, con soporte para código y matemáticas sin falsos positivos.

## Benchmarks y rendimiento

| Metrica | gibberish-noise-guard-small | madhurjindal (referencia) |
|---|---|---|
| Public OOD 3-Suite Mean ROC-AUC | 0,898 | 0,850 |
| NLie2 Mild Gibberish AUC | 0,750 | no disponible (2,25x menor TPR@5%FPR) |
| NLie2 TPR@5%FPR | 0,397 | no disponible |
| Zero-Shot RU AUC | 0,943 | 0,830 |
| Zero-Shot RU F1 | 0,830 | 0,416 |
| Zero-Shot RU TPR@5%FPR | 0,851 | no disponible |
| Zero-Shot RU FPR | 1,6% | 98,4% |
| Code/JSON FPR@0,50 | 0,0% | 72,0% |
| Multilingual Clean FPR@0,50 | 2,7% | 97,8% |
| Multilingual Clean FPR@0,97 | 0,0% | 22,8% |
| GCG adversarial ROC-AUC | 1,0000 | no disponible |
| GCG TPR@5%FPR | 1,000 | no disponible |

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en FP32 (140,6 M parámetros); aproximadamente 270 MB en ONNX FP16.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) es sobrada; también A100/H100 para despliegues de alto throughput.
- Cabe en CPU: 26,33 ms por 64 tokens en FP32, lo que permite ejecución en servidores sin GPU.
- Opciones de despliegue: transformers (PyTorch), onnxruntime, transformers.js (navegador), text-embeddings-inference, endpoints compatibles, SDK tamarillo-guardrails.
- Latencia: 26,33 ms por 64 tokens en CPU FP32; throughput no disponible para GPU.
- Nota de compatibilidad: requiere transformers>=4.48,<5 para ModernBERT; en PyTorch 2.4.x + CUDA con lotes de más de 512 tokens usar attn_implementation="eager".

## Comparativa con modelos similares

| Modelo | Backbone | Parametros (Total / Cuerpo) | Idiomas | OOD-3 Mean | Code/JSON FPR@0,5 | Multi Clean FPR@0,5 | Licencia |
|---|---|---|---|---|---|---|---|
| gibberish-noise-guard-small | mmBERT-small | 140,6M / 42,3M | 15+ | 0,898 | 0,0% | 2,7% | Apache-2.0 |
| gibberish-noise-guard-small-en | ettin-encoder-68m | 68,4M / 42,6M | Inglés + código | 0,881 | 0,0% | 21,5% | Apache-2.0 |
| gibberish-noise-guard-tiny-en | ettin-encoder-32m | 32,0M / 12,7M | Inglés + código | 0,862 | 0,0% | 9,5% | Apache-2.0 |
| madhurjindal/autonlp-Gibberish-Detector-492513457 | no disponible | no disponible | no disponible | 0,850 | 72,0% | 97,8% | no disponible |

## Limitaciones y advertencias

- Es un clasificador, no un generador: no produce texto ni razonamiento.
- El umbral recomendado es 0,50, no el 0,97 heredado de llm-guard; usar 0,97 reduce la recall en gibberish leve y sufijos GCG.
- Requiere transformers>=4.48,<5; entornos con versiones antiguas de optimum pueden fallar al cargar ONNX de ModernBERT.
- En PyTorch 2.4.x con CUDA y lotes de más de 512 tokens hay que forzar attn_implementation="eager".
- La ventana de entrenamiento es de 2.048 tokens; textos más largos requieren truncado o segmentación.
- El FPR multilingüe en texto limpio es del 2,7% a umbral 0,50, no nulo; en dominios muy específicos conviene validar con datos propios.
- No se han publicado datos de sesgo demográfico ni evaluación en dominios legales o médicos.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento si se redistribuye el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/gibberish-noise-guard-small
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/gibberish-noise-guard-demo
- Suite de guardrails de agentes: https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX y integraciones: https://github.com/duoi-bt/tamarillo-guardrails
- llm-guard (scanner Gibberish): https://github.com/protectai/llm-guard
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
