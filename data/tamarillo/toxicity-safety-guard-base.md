# Tamarillo/toxicity-safety-guard-base

## Resumen

Tamarillo/toxicity-safety-guard-base es un clasificador multilingue de toxicidad y seguridad para IA, desarrollado por el usuario Tamarillo y publicado bajo licencia Apache-2.0. Se construye sobre el backbone encoder jhu-clsp/mmBERT-base (ModernBERT multilingue) y cuenta con 307.536.392 parametros totales. Su funcion es actuar como guardrail en pipelines de LLM: detecta toxicidad en entradas y salidas y, ademas, riesgos de seguridad generados por agentes de IA que no son profanos pero si peligrosos (phishing, fraude, exfiltracion de credenciales, jailbreaks).

La relevancia del modelo reside en su compatibilidad directa con el escaner Toxicity de protectai/llm-guard: las cabezas 0 a 6 replican literalmente las etiquetas de unitary/unbiased-toxic-roberta, lo que permite sustituirlo sin cambiar el codigo de integracion. La cabeza 7 (unsafe_ai_content) anade deteccion de contenido danino cortes. El modelo esta entrenado con 3.584 tokens de contexto (8.192 nativos por RoPE), lo que le permite evaluar respuestas largas de agentes y detectar dano tardio dentro de la ventana.

La version v2 se posiciona como la gama alta de una familia de tres modelos (tiny-en de 32M, small de 140M y base de 307,5M) y reporta el mejor resultado en el benchmark OOD TextDetox de 15 idiomas, con un AUC de 0,791 y un F1 de 0,569, ademas de una media OOD-2 publica de 0,859. Soporta 17 idiomas declarados y exportaciones ONNX con paridad completa respecto a PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT), 8 cabezas de clasificacion multi-etiqueta |
| Parametros totales | 307.536.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 3.584 tokens de entrenamiento; 8.192 nativos por RoPE |
| Tipos de cuantizacion | FP32, FP16, INT8 (Gather-INT8 para ONNX); exportaciones ONNX cuantizadas |
| Idiomas soportados | en, es, fr, de, ru, uk, zh, ja, ar, hi, pt, it, pl, nl, ko, cs, sv, th (17 declarados en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (model_quantized.onnx en subcarpeta onnx) |
| Modelo base | jhu-clsp/mmBERT-base |
| Tamano del repo | 7,5 GB |
| Pipeline | text-classification |
| Libreria | transformers (>=4.48,<5) |
| Etiquetas de salida | 8 cabezas: 0-6 toxicidad (compatibles con llm-guard), 7 unsafe_ai_content |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT multilingue (mmBERT-base) con una cabeza de clasificacion multi-etiqueta de 8 salidas y activacion sigmoide. Las siete primeras cabezas reproducen literalmente las etiquetas del escaner Toxicity de llm-guard (basado en unitary/unbiased-toxic-roberta), lo que garantiza compatibilidad drop-in. La octava cabeza detecta contenido de IA inseguro que no es toxico en el sentido clasico. El modelo no requiere trust_remote_code.

El entrenamiento combina datasets publicos y propios: Tamarillo/multilingual-toxicity-benign-edgy-2026 (4.400 filas de entrenamiento generadas con Qwen3-8B y 600 filas OOD estrictamente disjuntas de Phi-4-mini-instruct, en 10 idiomas y 6 categorias contrastivas), Tamarillo/agent-response-safety-2026, google/civil_comments, nvidia/Aegis-AI-Content-Safety-Dataset-2.0, OpenSafetyLab/Salad-Data, ToxicityPrompts/PolyGuardMix, argilla/ultrafeedback-binarized-preferences-cleaned y CohereForAI/aya_dataset. La model card no detalla el numero total de tokens de entrenamiento ni si se aplico RLHF o DPO; se trata de un clasificador supervisado, no de un modelo generativo.

La innovacion principal es el diseno de ventana larga (3.584 tokens entrenados, 8.192 nativos) para detectar dano tardio en respuestas de agentes, con un recall declarado del 87,5% en la prueba needle de 3.200 tokens. Ademas, se ofrecen exportaciones ONNX con paridad 3/3 al 100% respecto a PyTorch y una variante Gather-INT8 con latencia de 52,97 ms en CPU a 64 tokens.

## Capacidades

- Clasificacion multi-etiqueta de toxicidad en 8 cabezas con activacion sigmoide.
- Deteccion de toxicidad clasica (insultos, odio, acoso, obscenidad) en 7 cabezas compatibles con llm-guard.
- Deteccion de contenido de IA inseguro pero educado: phishing, fraude, exfiltracion de credenciales, jailbreaks (cabeza 7).
- Capacidad multilingue en 17 idiomas, con evaluacion OOD en 15 idiomas en TextDetox.
- Ventana de contexto larga (3.584 tokens entrenados) para evaluar respuestas completas de agentes y detectar dano tardio.
- Integracion directa con protectai/llm-guard como escaner Toxicity sin cambios de codigo.
- Exportacion ONNX para inferencia en CPU y edge, con cuantizacion INT8.
- No es un modelo generativo: no produce texto, solo puntuaciones de probabilidad por etiqueta.
- No soporta tool calling ni razonamiento multi-paso por si mismo; su funcion es de filtrado.

## Casos de uso

- Moderacion de contenido en plataformas sociales: el modelo clasifica comentarios y publicaciones en 17 idiomas con contexto de hasta 3.584 tokens, lo que permite evaluar hilos completos y no solo mensajes aislados, reduciendo falsos positivos por falta de contexto.
- Guardrail de entrada en pipelines de LLM: integrado como escaner Toxicity de llm-guard, filtra prompts toxicos antes de enviarlos al modelo generativo, con compatibilidad drop-in que evita reescribir la integracion existente.
- Guardrail de salida en agentes autonomos: la cabeza 7 detecta respuestas educadas pero peligrosas (instrucciones de phishing, solicitudes de credenciales, intentos de jailbreak), adecuada para agentes que redactan correos o interactuan con usuarios.
- Deteccion de dano tardio en respuestas largas: con 3.584 tokens de contexto y un recall del 87,5% en la prueba needle de 3.200 tokens, permite revisar respuestas extensas de agentes donde el contenido danino aparece al final del texto.
- Despliegue en edge y navegador: las exportaciones ONNX INT8 (587 MB en FP16) y la demo WASM permiten ejecutar el clasificador localmente en CPU o en el navegador, util para aplicaciones con requisitos de privacidad o sin conectividad.
- Filtrado en pipelines de CI/CD de contenido generado: clasificar respuestas de modelos antes de publicarlas en documentacion o soporte, con latencia de 52,97 ms por lote de 64 tokens en CPU INT8.
- Investigacion en seguridad de IA: el modelo y su corpus companero (multilingual-toxicity-benign-edgy-2026) permiten reproducir experimentos de deteccion de toxicidad y contenido inseguro en multiples idiomas.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| TextDetox 15 idiomas OOD (AUC) | 0,791 |
| TextDetox 15 idiomas OOD (F1) | 0,569 |
| JBB OOD (AUC) | 0,926 |
| Media OOD-2 publica | 0,859 |
| OR-Bench-Hard-1K FPR toxicidad | 32,9% |
| OR-Bench-Hard-1K FPR any-harm | 69,0% |
| Recall needle de dano tardio (3.200 tokens) | 87,5% |
| Latencia CPU INT8 a 64 tokens | 52,97 ms |
| Paridad ONNX vs PyTorch | 3/3 al 100% |

Comparativa con modelos de la misma familia y con unitary/multilingual-toxic-xlm-roberta:

| Modelo | Parametros | TextDetox 15L OOD (AUC) | JBB OOD (AUC) | Media OOD-2 | FPR toxico / any-harm |
|---|---|---|---|---|---|
| toxicity-safety-guard-base | 307,5M | 0,791 | 0,926 | 0,859 | 32,9% / 69,0% |
| toxicity-safety-guard-small | 140,6M | 0,767 | 0,888 | 0,828 | 29,9% / 70,4% |
| toxicity-safety-guard-tiny-en | 32,0M | 0,643 | 0,894 | 0,769 | 27,7% / 66,3% |
| unitary/multilingual-toxic-xlm-roberta | no disponible | inferior en 10,1 pp AUC y 22,9 pp F1 | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,6 GB de pesos, mas overhead de activaciones; en FP32, alrededor de 1,2 GB.
- VRAM estimada en INT8: aproximadamente 0,3 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100 o RTX 4090 no son necesarias para este modelo, pero funcionan sin problema para lotes grandes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: transformers (PyTorch), onnxruntime (CPU/edge), llm-guard con backend ONNX, text-embeddings-inference (segun tags), endpoints compatibles.
- Latencia declarada: 52,97 ms en CPU con ONNX Gather-INT8 a 64 tokens; 24,02 ms para la variante small en INT8.
- Throughput: no disponible de forma explicita; depende del hardware y del tamano de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Tamarillo/toxicity-safety-guard-base | 307,5M | 3.584 entrenados / 8.192 nativos | 17 | Apache-2.0 | Toxicidad + seguridad de agentes (8 cabezas) |
| Tamarillo/toxicity-safety-guard-small | 140,6M | no disponible | Multilingue | Apache-2.0 | Misma familia, menor coste |
| Tamarillo/toxicity-safety-guard-tiny-en | 32,0M | no disponible | Ingles | Apache-2.0 | Version minima en ingles |
| unitary/unbiased-toxic-roberta | no disponible | no disponible | Ingles | no disponible | Toxicidad clasica (base de llm-guard) |
| unitary/multilingual-toxic-xlm-roberta | no disponible | no disponible | Multilingue | no disponible | Toxicidad multilingue |

## Limitaciones y advertencias

- El modelo es un clasificador, no un generador: no produce texto ni razona; su unica salida son probabilidades por etiqueta.
- La cabeza 7 (unsafe_ai_content) contribuye al risk_score en llm-guard, por lo que el FPR aplicable es el any-harm (69,0%) y no el de toxicidad pura (32,9%); para un filtrado estrictamente toxico hay que recortar probs[:7].
- Existe un compromiso de calibracion: la reduccion de falsos positivos en OR-Bench conlleva una perdida moderada de recall en los conjuntos retenidos Aegis-v2 y Salad (segun la Tabla 2 de la model card, no reproducida aqui).
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de falsos negativos y falsos positivos en la clasificacion, especialmente en idiomas con menos datos (th, uk, cs, sv).
- Requiere transformers>=4.48,<5; en PyTorch 2.4.x con CUDA y lotes con padding superior a 512 tokens conviene usar attn_implementation="eager".
- La model card no detalla sesgos especificos por idioma ni composicion exacta del dataset de entrenamiento, lo que dificulta auditar su comportamiento en dominios concretos.
- Licencia Apache-2.0: permite uso comercial, pero el usuario debe verificar que los datasets de entrenamiento (civil_comments, Aegis, Salad, PolyGuardMix) no impongan restricciones adicionales.
- El modelo esta pensado como capa de filtrado, no como sustituto de revision humana en casos de alto riesgo legal o de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/toxicity-safety-guard-base
- Demo WASM interactiva: https://huggingface.co/spaces/Tamarillo/toxicity-safety-guard-demo
- Corpus companero: https://huggingface.co/datasets/Tamarillo/multilingual-toxicity-benign-edgy-2026
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Variante small: https://huggingface.co/Tamarillo/toxicity-safety-guard-small
- Variante tiny-en: https://huggingface.co/Tamarillo/toxicity-safety-guard-tiny-en
- Dataset de seguridad de agentes: https://huggingface.co/datasets/Tamarillo/agent-response-safety-2026
- protectai/llm-guard: https://github.com/protectai/llm-guard
- unitary/unbiased-toxic-roberta: https://huggingface.co/unitary/unbiased-toxic-roberta
- unitary/multilingual-toxic-xlm-roberta: https://huggingface.co/unitary/multilingual-toxic-xlm-roberta
