# Tamarillo/gibberish-noise-guard-small

## Resumen
`Tamarillo/gibberish-noise-guard-small` es un clasificador de texto (pipeline `text-classification`) desarrollado por Tamarillo, orientado a detectar texto sin sentido, corrupto o adversarial en entradas y salidas de sistemas con LLM. Está construido sobre el encoder multilingüe `jhu-clsp/mmBERT-small` (arquitectura ModernBERT) y clasifica cada texto en cuatro etiquetas: `clean`, `mild gibberish`, `noise` y `word salad`. Con 140,6 M de parámetros totales y 42,3 M de parámetros activos en el cuerpo no-embedding, está diseñado como sustituto directo (*drop-in*) del detector por defecto del escáner `Gibberish` de `protectai/llm-guard` (`madhurjindal/autonlp-Gibberish-Detector-492513457`).

Su relevancia actual radica en que combina una ventana de contexto de 2.048 tokens (RoPE nativo de 8.192), soporte para 15 idiomas (incluido español), y detección de ataques GCG (sufijos adversariales) con una tasa de falsos positivos del 0,0 % en código, matemáticas y JSON de llamadas a herramientas, frente al 72,0 % del detector de referencia. Según la model card, ocupa el primer puesto de 7 modelos evaluados en la media ROC-AUC OOD pública (`0,898`, +4,8 puntos sobre `madhurjindal` `0,850`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT / mmBERT, `jhu-clsp/mmBERT-small`) |
| Parametros totales | 140.643.076 (140,6 M) |
| Parametros activos | 42,3 M (cuerpo no-embedding; vocabulario disperso de 256K) |
| Longitud de contexto | Entrenado a 2.048 tokens; RoPE nativo de 8.192 tokens |
| Tipos de cuantizacion | ONNX FP16 (268,7 MB); FP32 PyTorch; cuantizaciones adicionales no disponibles |
| Idiomas soportados | en, ru, zh, es, fr, de, pl, ja, ko, pt, it, ar, tr, nl, th (15+) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (compatible con transformers.js) |

## Arquitectura y entrenamiento
El modelo es un encoder de la familia ModernBERT, concretamente el backbone multilingüe `jhu-clsp/mmBERT-small`, adaptado a clasificación de secuencias con 4 clases. La longitud de entrenamiento es de 2.048 tokens, con RoPE nativo que permite extender hasta 8.192 tokens. El vocabulario multilingüe disperso de 256K tokens explica la diferencia entre parámetros totales (140,6 M) y parámetros activos del cuerpo (42,3 M).

Los datasets declarados en la model card son `lmarena-ai/arena-human-preference-140k`, `MatanBT/gcg-evaluated-data`, `google-research-datasets/mbpp`, `qwedsacf/competition_math` y `FiscalNote/billsum`, lo que indica entrenamiento con datos de preferencias humanas, sufijos adversariales GCG, código, matemáticas y documentos largos. La model card menciona el uso de *label smoothing* y probabilidades softmax calibradas de 4 clases. No se detalla el número total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades
- Clasificación de texto en 4 clases: `clean`, `mild gibberish`, `noise` y `word salad`.
- Detección de ruido de teclado, texto corrupto y *word salad* multilingüe.
- Detección de sufijos adversariales GCG (ROC-AUC 1,0000 y TPR@5 %FPR 1,000 en sufijos GCG reales según la model card).
- Seguridad de código: 0,0 % de falsos positivos en código, matemáticas y JSON de llamadas a herramientas a umbral 0,50.
- Soporte multilingüe en 15 idiomas, con detección zero-shot de gibberish en ruso (AUC 0,943).
- Integración como escáner de entrada y salida en `protectai/llm-guard`.
- Compatible con `transformers.js` y despliegue ONNX en navegador (WASM).
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso
- Validación de entradas en pipelines de LLM: colocar el clasificador antes del modelo generativo para filtrar prompts corruptos o sin sentido y evitar consumo de tokens en peticiones basura.
- Protección frente a ataques GCG: detectar sufijos adversariales inyectados en prompts de usuario antes de que lleguen al modelo objetivo, con ROC-AUC 1,0000 reportado en sufijos GCG reales.
- Escáner de salida de LLM: integrarse como `Gibberish` output scanner en `llm-guard` para detectar respuestas degeneradas o alucinaciones con texto corrupto.
- Monitorización de agentes: clasificar trazas y mensajes intermedios de agentes para detectar bucles degenerados o *word salad* en cadenas multi-paso.
- Filtrado de spam y contenido basura en foros o formularios: clasificar texto de usuario en 15 idiomas con 2,7 % de FPR en texto limpio multilingüe a umbral 0,50.
- Validación de código generado: al tener 0,0 % de FPR en código, matemáticas y JSON de tool calls, puede aplicarse en pipelines de CI/CD para filtrar salidas de LLM antes de ejecutarlas o parsearlas.
- Despliegue en navegador o edge: mediante ONNX FP16 (268,7 MB) y `transformers.js`, validar formularios o chats en cliente sin backend.

## Benchmarks y rendimiento

| Metrica | gibberish-noise-guard-small | madhurjindal (referencia) |
|---|---|---|
| Media ROC-AUC OOD pública (3 suites) | 0,898 | 0,850 |
| NLie2 mild gibberish AUC | 0,750 | no disponible |
| NLie2 TPR@5 %FPR | 0,397 | 0,177 (2,25× menor) |
| Zero-shot ruso AUC | 0,943 | 0,830 |
| Zero-shot ruso F1 | 0,830 | 0,416 |
| Zero-shot ruso FPR | 1,6 % | 98,4 % |
| FPR código/JSON @0,50 | 0,0 % | 72,0 % |
| FPR texto limpio multilingüe @0,50 | 2,7 % | 97,8 % |
| FPR texto limpio multilingüe @0,97 | 0,0 % | 22,8 % |
| ROC-AUC sufijos GCG reales | 1,0000 | no disponible |
| F1 3-clases ruso | 0,695 | no disponible |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, dado que el modelo es un clasificador y no un generador.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en FP16 (pesos ONNX FP16 de 268,7 MB); aproximadamente 0,6 GB en FP32 PyTorch.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o GPU de datacenter (A100, H100) para procesamiento por lotes de alto volumen.
- Cabe en CPU: latencia reportada de 26,33 ms en CPU FP32 para 64 tokens.
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: `transformers` (>=4.48,<5), `onnxruntime`, `transformers.js`, Text Embeddings Inference (`text-embeddings-inference` como tag), integración con `llm-guard`, `litellm` y `open-webui`.
- Nota de compatibilidad: en PyTorch 2.4.x con CUDA y lotes con padding de más de 512 tokens, la model card recomienda `attn_implementation="eager"`.

## Comparativa con modelos similares

| Modelo | Backbone | Params totales/activos | Idiomas | OOD-3 medio | FPR código @0,5 | FPR multilingüe @0,5 | Licencia |
|---|---|---|---|---|---|---|---|
| `gibberish-noise-guard-small` (este) | mmBERT-small | 140,6 M / 42,3 M | 15+ | 0,898 | 0,0 % | 2,7 % | Apache-2.0 |
| `gibberish-noise-guard-small-en` | ettin-encoder-68m | 68,4 M / 42,6 M | inglés + código | 0,881 | 0,0 % | 21,5 % | Apache-2.0 |
| `gibberish-noise-guard-tiny-en` | ettin-encoder-32m | 32,0 M / 12,7 M | inglés + código | 0,862 | 0,0 % | 9,5 % | Apache-2.0 |
| `madhurjindal/autonlp-Gibberish-Detector-492513457` | no disponible | no disponible | inglés | 0,850 | 72,0 % | 97,8 % | no disponible |

## Limitaciones y advertencias
- Es un clasificador de 4 clases, no un generador: no puede usarse para tareas de generación, razonamiento ni tool calling.
- La etiqueta `mild gibberish` tiene TPR@5 %FPR de 0,397, por lo que la detección de gibberish sutil es limitada y depende del umbral elegido.
- El umbral recomendado es 0,50, no el 0,97 por defecto de `llm-guard`; usar 0,97 reduce la recall sobre gibberish leve y sufijos GCG.
- Requiere `transformers>=4.48,<5`; entornos con versiones antiguas de `optimum` pueden fallar al cargar grafos ONNX de ModernBERT.
- En PyTorch 2.4.x con CUDA y lotes con padding superior a 512 tokens puede requerir `attn_implementation="eager"`.
- Los sesgos concretos del modelo no están documentados en la información disponible.
- Riesgo de alucinación no aplica directamente al ser un clasificador, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales conocidas, siempre que se respete la atribución.
- La cobertura multilingüe se ha evaluado principalmente en ruso e inglés; el rendimiento en los demás idiomas declarados no está cuantificado en la model card.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Tamarillo/gibberish-noise-guard-small
- Demo interactiva en navegador: https://huggingface.co/spaces/Tamarillo/gibberish-noise-guard-demo
- Suite de guardrails de agentes (10 modelos): https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
- Repositorio `protectai/llm-guard`: https://github.com/protectai/llm-guard
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Detector de referencia: https://huggingface.co/madhurjindal/autonlp-Gibberish-Detector-492513457
