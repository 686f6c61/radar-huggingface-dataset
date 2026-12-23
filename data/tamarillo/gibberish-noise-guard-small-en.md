# Tamarillo/gibberish-noise-guard-small-en

## Resumen

Tamarillo/gibberish-noise-guard-small-en es un clasificador de texto en ingles disenado para detectar gibberish, ruido y "word salad" en entradas y salidas de sistemas LLM. Lo desarrolla Tamarillo y se basa en el encoder jhu-clsp/ettin-encoder-68m (arquitectura ModernBERT), con 68,4 millones de parametros totales y 42,6 millones en el cuerpo. Su proposito es sustituir directamente al detector madhurjindal/autonlp-Gibberish-Detector-492513457 que usa por defecto protectai/llm-guard, manteniendo el mismo mapeo de cuatro clases pero con mejoras sustanciales en falsos positivos sobre codigo, JSON y matematicas.

La relevancia actual del modelo radica en que aborda dos problemas crecientes en pipelines de agentes: por un lado, la validacion de entradas y salidas para evitar prompt injection y ruido; por otro, la defensa frente a sufijos adversarios GCG, que son cadenas de tokens optimizadas para degradar el comportamiento de un LLM. El modelo se entrena con 2.048 tokens de contexto (frente a los 512 del detector DistilBERT al que reemplaza) y ofrece pesos en safetensors y ONNX, con soporte para transformers.js y text-embeddings-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder Ettin, jhu-clsp/ettin-encoder-68m) |
| Parametros totales | 68.409.348 (68,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens entrenados; 8.192 tokens nativos por RoPE |
| Tipos de cuantizacion | FP32 (261,4 MB) y FP16 (130,9 MB) en ONNX; safetensors en PyTorch |
| Idiomas soportados | Ingles (en) y codigo |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT, construido sobre el backbone jhu-clsp/ettin-encoder-68m, con una cabeza de clasificacion de cuatro clases: clean, mild gibberish, noise y word salad. La arquitectura emplea RoPE (rotary positional embeddings) con ventana nativa de 8.192 tokens, aunque el entrenamiento se realizo con 2.048 tokens de longitud. El modelo se distribuye tambien en formato ONNX para inferencia en CPU y en el navegador via transformers.js.

Los datasets declarados en la model card son lmarena-ai/arena-human-preference-140k, MatanBT/gcg-evaluated-data, google-research-datasets/mbpp, qwedsacf/competition_math y FiscalNote/billsum. El autor menciona el uso de label smoothing y probabilidades softmax calibradas de cuatro clases, lo que explica que el umbral operativo recomendado sea 0,50 en lugar del 0,97 heredado de llm-guard. No se especifica el numero exacto de tokens de entrenamiento ni si hubo fases de RLHF o DPO; al tratarse de un clasificador, lo habitual seria un ajuste supervisado con cross-entropy, pero este dato no aparece en la informacion disponible.

## Capacidades

- Clasificacion de texto en cuatro clases: clean, mild gibberish, noise y word salad.
- Deteccion de ruido de teclado, spam y texto corrupto en entradas y salidas de LLM.
- Deteccion de sufijos adversarios GCG con ROC-AUC de 1,0000 y TPR@1%FPR de 1,000.
- Proteccion de codigo, JSON y expresiones matematicas con 0,0% de falsos positivos a umbral 0,50 (0 de 600 casos).
- Soporte de contexto largo de 2.048 tokens, cuatro veces superior al detector DistilBERT de referencia.
- Integracion directa con protectai/llm-guard como reemplazo de una linea en los escaneres Gibberish de entrada y salida.
- Compatibilidad con transformers.js, ONNX Runtime y text-embeddings-inference.
- Capacidad de evaluacion zero-shot en ruso con AUC de 0,903, aunque el modelo esta declarado solo para ingles.

## Casos de uso

- Validacion de entradas en chatbots y agentes: el modelo se coloca antes del LLM para descartar consultas con ruido o gibberish, evitando gasto innecesario de tokens y posibles ataques de prompt injection. Su contexto de 2.048 tokens permite analizar prompts completos con historial.
- Defensa frente a sufijos GCG: en pipelines de produccion con modelos expuestos a usuarios, el clasificador detecta cadenas adversarias optimizadas para degradar la salida del LLM, con ROC-AUC de 1,0000 en el conjunto GCG evaluado.
- Observabilidad de agentes: integrado en LiteLLM u Open WebUI, permite etiquetar trazas de agente y detectar cuando una herramienta devuelve texto corrupto o alucinado, alimentando paneles de calidad.
- Filtrado de salidas de codigo en asistentes de programacion: al tener 0,0% de falsos positivos sobre codigo, JSON y matematicas, puede aplicarse a respuestas de modelos de codigo sin bloquear fragmentos validos como definiciones de funciones o consultas SQL.
- Moderacion de contenido generado por usuarios: en foros, formularios o APIs publicas, el modelo clasifica texto basura o spam antes de persistirlo, reduciendo coste de almacenamiento y ruido en bases de datos.
- Preprocesado de datasets para entrenamiento: al clasificar grandes volumenes de texto en CPU con 25,62 ms por lote de 64 tokens, sirve para limpiar corpus antes de fine-tuning o para filtrar respuestas sinteticas de baja calidad.
- Integracion en gateways LLM: como reemplazo directo del escaner Gibberish de llm-guard, se despliega en el mismo punto de la cadena de proxies (LiteLLM, Open WebUI) sin cambiar el esquema de etiquetas ni el codigo de integracion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| NLie2 mild gibberish (AUC / TPR@5%FPR) | 0,741 / 0,343 |
| Zero-shot ruso (AUC) | 0,903 |
| Public OOD 3-Suite Mean ROC-AUC | 0,881 |
| Code/JSON FPR@0,5 | 0,0% (0 / 600) |
| Multi Clean FPR@0,5 | 21,5% |
| GCG adversarial (ROC-AUC / TPR@1%FPR / F1) | 1,0000 / 1,000 / 0,986 |
| Latencia CPU ONNX @ 64 tokens | 25,62 ms |
| Tamano ONNX FP32 / FP16 | 261,4 MB / 130,9 MB |

Comparativa dentro de la familia Tamarillo:

| Modelo | Backbone | Parametros | NLie2 AUC | Zero-Shot RU | OOD-3 Mean | Code FPR | Multi Clean FPR | CPU @ 64 tok |
|---|---|---|---|---|---|---|---|---|
| gibberish-noise-guard-tiny-en | ettin-encoder-32m | 32,0 M | 0,737 | 0,851 | 0,862 | 0,0% | 9,5% | 9,15 ms |
| gibberish-noise-guard-small-en (este) | ettin-encoder-68m | 68,4 M | 0,741 | 0,903 | 0,881 | 0,0% | 21,5% | 25,62 ms |
| gibberish-noise-guard-small | mmBERT-small | 140,6 M | 0,750 | 0,943 | 0,898 | 0,0% | 2,7% | 26,33 ms |

Frente al detector de referencia madhurjindal/autonlp-Gibberish-Detector-492513457 (DistilBERT, 67,0 M), la model card reporta una mejora de 3,1 puntos en OOD-3 Mean (0,881 frente a 0,850) y una reduccion del FPR en codigo/JSON del 72,0% al 0,0%.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (261,4 MB de pesos ONNX mas activaciones para 2.048 tokens); en FP16 alrededor de 131 MB de pesos.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU con ONNX Runtime a 25,62 ms por lote de 64 tokens. En GPU, cualquier tarjeta consumer moderna (RTX 3060, RTX 4090) o profesional (A100, H100) ofrece margen sobrado.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU con al menos 1 GB de memoria disponible.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, text-embeddings-inference, transformers.js en navegador, y como escaner dentro de protectai/llm-guard.
- Latencia y throughput: 25,62 ms por lote de 64 tokens en CPU con ONNX FP32; no se reportan cifras de throughput en GPU.
- Nota de compatibilidad: ModernBERT/Ettin requiere transformers>=4.48,<5; en PyTorch 2.4.x con CUDA y lotes con padding superior a 512 tokens conviene pasar attn_implementation="eager".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | OOD-3 Mean | Code/JSON FPR |
|---|---|---|---|---|---|---|
| gibberish-noise-guard-small-en | 68,4 M | 2.048 | Ingles + codigo | Apache-2.0 | 0,881 | 0,0% |
| madhurjindal/autonlp-Gibberish-Detector-492513457 | 67,0 M (DistilBERT) | 512 | Ingles | no disponible | 0,850 | 72,0% |
| gibberish-noise-guard-tiny-en | 32,0 M | 2.048 | Ingles + codigo | Apache-2.0 | 0,862 | 0,0% |
| gibberish-noise-guard-small | 140,6 M | 2.048 | Multilingue (15+) | Apache-2.0 | 0,898 | 0,0% |

La eleccion entre variantes depende del presupuesto de latencia y del idioma: tiny-en es 2,8 veces mas rapido en CPU pero pierde 1,9 puntos de OOD-3; small (mmBERT) mejora ligeramente el rendimiento pero cuadruplica el tamano y reduce el FPR en texto limpio multilingue al 2,7%.

## Limitaciones y advertencias

- El modelo solo esta declarado para ingles; el rendimiento zero-shot en otros idiomas (0,903 AUC en ruso) no implica soporte oficial ni calidad garantizada.
- El FPR en texto limpio multilingue es del 21,5% a umbral 0,50, muy superior al 2,7% de la variante small (mmBERT); si el trafico es multilingue conviene usar esa variante o subir el umbral.
- El umbral recomendado de 0,50 difiere del 0,97 por defecto en llm-guard; mantener el 0,97 reduce drasticamente la recall sobre gibberish leve y sufijos GCG.
- La deteccion de gibberish leve (NLie2) es moderada: AUC de 0,741 y TPR@5%FPR de 0,343, insuficiente para escenarios donde se exige alta sensibilidad.
- Al ser un clasificador, puede producir falsos positivos sobre texto creativo, jerga tecnica o dominios muy especializados no representados en los datasets de entrenamiento.
- La licencia Apache-2.0 permite uso comercial sin restricciones, pero no se ofrece ninguna garantia de idoneidad para entornos regulados.
- La model card no documenta sesgos demograficos ni evaluaciones de robustez frente a ataques de evasion distintos de GCG.
- Requiere transformers>=4.48,<5; entornos con versiones anteriores de optimum pueden fallar al cargar los grafos ONNX de ModernBERT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/gibberish-noise-guard-small-en
- Demo interactiva en navegador: https://huggingface.co/spaces/Tamarillo/gibberish-noise-guard-demo
- Agent Guardrails Suite (10 modelos): https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
- protectai/llm-guard: https://github.com/protectai/llm-guard
- Modelo base jhu-clsp/ettin-encoder-68m: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Detector de referencia madhurjindal/autonlp-Gibberish-Detector-492513457: https://huggingface.co/madhurjindal/autonlp-Gibberish-Detector-492513457
