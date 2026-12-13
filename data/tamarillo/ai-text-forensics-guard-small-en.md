# Tamarillo/ai-text-forensics-guard-small-en

## Resumen

Tamarillo/ai-text-forensics-guard-small-en es un clasificador binario de texto en ingles disenado para detectar si un texto ha sido generado por un modelo de lenguaje, incluyendo el caso adversarial de textos que han pasado por un "humanizador" de segundo paso. Lo desarrolla el autor independiente Tamarillo y se construye sobre answerdotai/ModernBERT-base, una arquitectura transformer encoder con atencion de contexto largo. La etiqueta de salida es 0 para humano y 1 para ai_generated.

El modelo aborda dos problemas practicos de los detectores de IA: los falsos positivos sobre hablantes no nativos de ingles (texto humano con estilo "escolar" que se confunde con IA) y la evasion mediante reescritura adversarial. La version v2 reduce el FPR sobre ensayos IELTS humanos del 18,6 % al 5,2 % y eleva la deteccion de IA humanizada con Phi-4-mini de 0,64 a 0,99 TPR@5%FPR, segun los datos declarados por el autor.

Con 149,6 millones de parametros, licencia Apache-2.0, exportaciones ONNX y soporte para transformers.js, esta pensado como componente de guardarraíl u observabilidad en pipelines de produccion, no como clasificador de proposito general. Su relevancia actual radica en que ofrece una alternativa ligera (2,9 veces menor que desklib/ai-text-detector-v1.01) con foco explicito en robustez frente a humanizadores y en la reduccion de sesgo contra no nativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT), `ModernBertForSequenceClassification` |
| Parametros totales | 149.606.402 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens entrenados; 8.192 nativos por RoPE |
| Tipos de cuantizacion | ONNX fp16 (`onnx/model_fp16.onnx`) y ONNX fp32 (`onnx/model.onnx`); pesos safetensors en transformers |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT con cabeza de clasificacion de secuencia estandar, sin `trust_remote_code`. Se entrena con truncamiento a 2.048 tokens, aunque la arquitectura soporta 8.192 tokens nativos mediante RoPE. La salida es una distribucion de dos clases (humano / IA) y el autor incluye un factor de calibracion de temperatura T=1.0093 en `calibration.json` para probabilidades calibradas opcionales; las probabilidades crudas a T=1.0 se describen como nativamente calibradas.

El entrenamiento combina varios corpus: el dataset propio Tamarillo/ai-text-forensics-2026, liamdugan/raid, yaful/MAGE y ChristophSchuhmann/essays-with-instructions (ensayos academicos humanos anteriores a 2022, Apache-2.0). La innovacion principal declarada es una perdida asimetrica de bajo FPR (`fp_weight=1.65`) para penalizar mas los falsos positivos sobre texto humano, junto con una consistencia KL simetrica entre pares limpio-vs-humanizado que permite detectar reescrituras adversariales de segundo paso. El autor afirma que no hay fuga de entrenamiento del corpus IELTS usado en la evaluacion.

## Capacidades

- Clasificacion binaria de procedencia de texto en ingles: humano (0) frente a generado por IA (1).
- Deteccion robusta frente a humanizadores adversariales de segundo paso (por ejemplo, reescritura con Phi-4-mini).
- Baja tasa de falsos positivos sobre texto humano de hablantes no nativos (ESL).
- Inferencia en CPU y edge mediante ONNX Runtime.
- Ejecucion en navegador via WebAssembly con transformers.js.
- Integracion con Text Embeddings Inference y endpoints compatibles.
- SDK Python `tamarillo-guardrails` con integraciones NeMo y MCP.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es exclusivamente un clasificador.

## Casos de uso

- Moderacion y guardarraíles en plataformas de contenido: el modelo se situa como filtro previo que marca envios sospechosos de ser generados por IA antes de revision humana, aprovechando su bajo FPR sobre texto humano para no penalizar a usuarios legitimos.
- Deteccion de fraude academico: integrado en un pipeline de correccion, clasifica ensayos y activa revision manual solo cuando P(ai) supera un umbral; su auditoria especifica sobre ensayos IELTS lo hace adecuado para poblaciones con muchos no nativos.
- Observabilidad de pipelines LLM: como componente de monitorizacion, detecta si las respuestas de un sistema se han pasado por un humanizador externo, gracias a la consistencia entrenada frente a reescrituras adversariales.
- Verificacion de autoría en medios: clasificacion de articulos y notas de prensa para senalar contenido sintetico antes de publicacion, con contexto de hasta 2.048 tokens por documento.
- Filtrado de datos de entrenamiento: limpieza de corpus para eliminar muestras generadas por IA usando ONNX en CPU a gran escala, sin necesidad de GPU.
- Cumplimiento normativo y trazabilidad: registro de la probabilidad de origen IA de cada documento en sistemas de auditoria, con salida calibrada y etiquetas estables.
- Despliegue en navegador o edge: clasificacion local en la propia pagina web mediante transformers.js para privacidad del contenido, sin enviar texto a un servidor.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Evaluacion (OOD) | Metrica | Valor |
|---|---|---|
| IA humanizada (Phi-4-mini) vs. ensayos humanos ESL IELTS | ROC-AUC | 0.9931 |
| IA humanizada (Phi-4-mini) vs. ensayos humanos ESL IELTS | TPR@5%FPR | 0.9933 |
| IA humanizada (Phi-4-mini) vs. ensayos humanos ESL IELTS | Macro-F1 | 0.9369 |
| Auditoria de falsos positivos sobre humanos ESL (chillies/ielts-writing-task2-essays) | FPR@0.50 | 0.0525 |
| Forense sobre DeepSeek-R1-Distill-Llama-8B (limpio y adversarial) | ROC-AUC | 0.9979 |
| Forense sobre DeepSeek-R1-Distill-Llama-8B (limpio y adversarial) | TPR@5%FPR | 0.9940 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,6 GB en fp16 y 1,2 GB en fp32 para los pesos; el pico real depende del tamano de lote y de los 2.048 tokens de contexto.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100 y H100 solo tienen sentido para lotes grandes. Una RTX 4090 o incluso una GTX 1650 son suficientes.
- Cabe en GPU de consumo y en CPU: el modelo es apto para inferencia en CPU y en navegador mediante ONNX/WASM.
- Opciones de despliegue: transformers (con `attn_implementation="eager"` para paridad numerica con ONNX, o SDPA/FlashAttention para mayor throughput), ONNX Runtime, transformers.js, Text Embeddings Inference y endpoints compatibles.
- Latencia y throughput: no se han publicado cifras concretas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 (humanizado vs. ESL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/ai-text-forensics-guard-small-en | 149,6 M | 2.048 (entrenado) / 8.192 (nativo) | 0.937 | Apache-2.0 | Hugging Face, ONNX |
| desklib/ai-text-detector-v1.01 | 434,0 M | no disponible | 0.587 | no disponible | Hugging Face |
| fakespot (detector de IA) | no disponible | no disponible | 0.759 | no disponible | Hugging Face |
| RADAR-Vicuna-7B | 7 B | no disponible | 0.682 | no disponible | Hugging Face |

Datos de comparacion tomados de la model card del autor; no verificados de forma independiente.

## Limitaciones y advertencias

- Solo soporta ingles; su rendimiento en otros idiomas no esta documentado.
- Es un clasificador binario, no un generador: no razona, no sigue instrucciones ni usa herramientas.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- Riesgo de alucinacion no aplica como tal, pero si de clasificacion erronea: un FPR del 5,25 % sobre ensayos humanos ESL implica que aproximadamente uno de cada veinte textos legitimos se marcaria como IA con umbral 0,50.
- La deteccion de IA no es prueba definitiva de autoría; debe usarse como senal, no como veredicto, especialmente en contextos disciplinarios o legales.
- El modelo se entreno con truncamiento a 2.048 tokens; textos mas largos se truncan y la parte final no influye en la clasificacion salvo que se gestione manualmente.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de origen (raid, MAGE) si se redistribuye el modelo.
- El repositorio pesa 3,0 GB, principalmente por las exportaciones ONNX y safetensors duplicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-text-forensics-guard-small-en
- Dataset de entrenamiento: https://huggingface.co/datasets/Tamarillo/ai-text-forensics-2026
- Demo interactiva en navegador: https://huggingface.co/spaces/Tamarillo/ai-text-forensics-guard-demo
- Suite forense multimodal: https://huggingface.co/spaces/Tamarillo/multimodal-forensics-suite
- SDK Python y integraciones: https://github.com/duoi-bt/tamarillo-guardrails
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset RAID: https://huggingface.co/datasets/liamdugan/raid
- Dataset MAGE: https://huggingface.co/datasets/yaful/MAGE
- Dataset essays-with-instructions: https://huggingface.co/datasets/ChristophSchuhmann/essays-with-instructions
- Dataset IELTS de auditoria: https://huggingface.co/datasets/chillies/ielts-writing-task2-essays
