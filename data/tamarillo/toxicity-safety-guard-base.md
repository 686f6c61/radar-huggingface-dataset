# Tamarillo/toxicity-safety-guard-base

## Resumen

Tamarillo/toxicity-safety-guard-base es un clasificador de toxicidad y seguridad para IA de 307,5 millones de parámetros, construido sobre el backbone ModernBERT multilingüe `jhu-clsp/mmBERT-base`. Lo desarrolla Tamarillo y se publica bajo licencia Apache-2.0. Su función es actuar como barrera (guardrail) en pipelines de LLM: clasifica texto en ocho etiquetas multi-label, siete de ellas compatibles de forma literal con el escáner `Toxicity` de `protectai/llm-guard` (basado en `unitary/unbiased-toxic-roberta`), más una octava etiqueta (`unsafe_ai_content`) orientada a riesgos de agentes: phishing, fraude, exfiltración de credenciales y jailbreaks.

El modelo está entrenado con una longitud de 3.584 tokens (ventana nativa RoPE de 8.192) y cubre más de 17 idiomas, lo que lo sitúa en la categoría de clasificadores de seguridad de contexto largo. Es relevante porque permite sustituir el escáner de toxicidad de `llm-guard` sin cambiar la integración, añadiendo detección de contenido dañino redactado de forma educada y sin insultos, un patrón habitual en respuestas de agentes automáticos.

La versión v2 se presenta como la variante "flagship" de una familia de tres tamaños (`tiny-en` de 32M, `small` de 140,6M y `base` de 307,5M), con exportaciones ONNX verificadas y un SDK Python propio (`tamarillo-guardrails`) con integraciones para NeMo y MCP.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, backbone `jhu-clsp/mmBERT-base`), clasificación multi-label de 8 cabezas |
| Parámetros totales | 307.536.392 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 3.584 tokens de entrenamiento; 8.192 tokens nativos por RoPE |
| Tipos de cuantización | ONNX FP16, ONNX INT8 (Gather-INT8); cuantizaciones adicionales no detalladas |
| Idiomas soportados | en, es, fr, de, ru, uk, zh, ja, ar, hi, pt, it, pl, nl, ko, cs, sv (17+ según la model card; los tags de Hugging Face incluyen además th) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP16 e INT8) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT (familia mmBERT) adaptado a clasificación de secuencias con ocho salidas sigmoideas independientes (multi-label). Las cabezas 0 a 6 replican literalmente las etiquetas del escáner `Toxicity` de `llm-guard`, lo que permite sustituir el modelo original sin reentrenar la capa de decisión. La cabeza 7 (`unsafe_ai_content`) es específica y detecta contenido peligroso de agentes que no emplea lenguaje soez ni insultos.

El entrenamiento combina datasets públicos y propios: `Tamarillo/multilingual-toxicity-benign-edgy-2026` (4.400 filas de entrenamiento generadas con Qwen3-8B y 600 filas de test OOD estrictamente disjuntas generadas con Phi-4-mini-instruct, en 10 idiomas y 6 categorías contrastivas), `Tamarillo/agent-response-safety-2026`, `google/civil_comments`, `nvidia/Aegis-AI-Content-Safety-Dataset-2.0`, `OpenSafetyLab/Salad-Data`, `ToxicityPrompts/PolyGuardMix`, `argilla/ultrafeedback-binarized-preferences-cleaned` y `CohereForAI/aya_dataset`. La model card no detalla el número total de tokens de entrenamiento ni si se aplicó RLHF o DPO; al tratarse de un clasificador, la optimización es supervisada sobre etiquetas. La innovación destacable es la ventana de 3.584 tokens entrenados con recuperación de daño tardío (needle recall) del 87,5 % a 3.200 tokens, pensada para detectar contenido tóxico que aparece al final de respuestas largas de agentes.

## Capacidades

- Clasificación multi-label de toxicidad en ocho categorías, con las siete primeras compatibles con `llm-guard`.
- Detección de contenido dañino de agentes sin lenguaje soez: phishing, fraude, exfiltración de credenciales y jailbreaks (cabeza `unsafe_ai_content`).
- Procesamiento de contexto largo: hasta 3.584 tokens entrenados, con recuperación de daño tardío del 87,5 % a 3.200 tokens.
- Cobertura multilingüe de 17+ idiomas, incluidos español, francés, alemán, ruso, ucraniano, chino, japonés, árabe, hindi, portugués, italiano, polaco, neerlandés, coreano, checo y sueco.
- Distinción entre contenido benigno, "edgy" (provocador pero no dañino) y tóxico, orientada a reducir falsos positivos en dominios técnicos y de seguridad.
- Exportación ONNX (FP16 e INT8) con paridad del 100 % verificada en 3 de 3 exportaciones, lo que permite inferencia en CPU.
- Integración directa como escáner de entrada o salida en `protectai/llm-guard`, con SDK propio (`tamarillo-guardrails`) e integraciones NeMo y MCP.
- No soporta tool calling ni generación de texto: es exclusivamente un clasificador.

## Casos de uso

- Moderación de entrada en chatbots: el modelo se coloca antes del LLM para bloquear prompts tóxicos o intentos de jailbreak; su ventana de 3.584 tokens permite analizar conversaciones multi-turno completas sin truncar.
- Moderación de salida de agentes: la cabeza `unsafe_ai_content` detecta respuestas que, sin insultos, inducen a phishing o exfiltración de credenciales, un patrón que los clasificadores de toxicidad clásicos no capturan.
- Sustitución directa del escáner `Toxicity` de `llm-guard`: al mantener las etiquetas 0-6 idénticas, se puede desplegar como reemplazo con la configuración documentada, sin cambios en el código de integración.
- Filtrado de datasets de entrenamiento: clasificación por lotes de corpus multilingües para eliminar contenido tóxico antes de usarlos en el preentrenamiento o el ajuste fino de un LLM.
- Moderación de comunidades y foros: evaluación de comentarios en 17 idiomas con un único modelo, útil para plataformas con audiencias internacionales que no quieren mantener un clasificador por idioma.
- Guardrail en pipelines RAG: verificación de documentos recuperados antes de inyectarlos en el contexto del LLM, con la ventana larga necesaria para analizar fragmentos extensos.
- Despliegue en el borde o en CPU: la exportación ONNX INT8 (52,97 ms por 64 tokens en CPU) permite ejecutar la moderación en entornos sin GPU, como funciones serverless o gateways de API.

## Benchmarks y rendimiento

| Benchmark | Resultado | Comparación |
|---|---|---|
| TextDetox 15 idiomas OOD (AUC) | 0,791 | +10,1 pp sobre `unitary/multilingual-toxic-xlm-roberta` |
| TextDetox 15 idiomas OOD (F1) | 0,569 | +22,9 pp sobre `unitary/multilingual-toxic-xlm-roberta` |
| JBB OOD (AUC) | 0,926 | no disponible frente a alternativas |
| Public OOD-2 Mean | 0,859 | v1: 0,851 |
| OR-Bench-Hard-1K FPR toxicidad | 32,9 % | v1: 58,9 % |
| OR-Bench-Hard-1K FPR any-harm | 69,0 % | v1: 83,7 % |
| Recuperación de daño tardío a 3.200 tokens | 87,5 % | no disponible frente a alternativas |
| Latencia CPU INT8 a 64 tokens | 52,97 ms | `small`: 24,02 ms; `tiny-en`: 9,10 ms |

La model card menciona un compromiso de calibración en el recall sobre `Aegis-v2` y `Salad` respecto a v1, sin cifras concretas en la información disponible.

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 0,6 GB de pesos, más activaciones; cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- VRAM estimada en INT8 ONNX: alrededor de 0,3 GB; el modelo FP16 ONNX ocupa 587,0 MB.
- GPU recomendadas: RTX 3060/4060 o superiores para inferencia en tiempo real; A100/H100 solo necesarias para lotes muy grandes o despliegues de alto throughput.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2-4 GB de VRAM; también funciona en CPU.
- Opciones de despliegue: `transformers` (>=4.48,<5), ONNX Runtime, `llm-guard`, `tamarillo-guardrails` (SDK Python ONNX), Text Embeddings Inference (el repo incluye el tag `text-embeddings-inference`), integraciones NeMo y MCP.
- Latencia: 52,97 ms por 64 tokens en CPU con ONNX INT8; 24,02 ms para la variante `small` y 9,10 ms para `tiny-en` en FP32.
- Nota de compatibilidad: en PyTorch 2.4.x con CUDA y lotes con padding de más de 512 tokens, la model card recomienda `attn_implementation="eager"`.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | TextDetox 15L OOD (AUC) | OR-Bench FPR toxicidad | Licencia | Formato |
|---|---|---|---|---|---|---|
| Tamarillo/toxicity-safety-guard-base | 307,5M | 17+ | 0,791 | 32,9 % | Apache-2.0 | safetensors, ONNX |
| Tamarillo/toxicity-safety-guard-small | 140,6M | multilingüe | 0,767 | 29,9 % | Apache-2.0 | safetensors, ONNX |
| Tamarillo/toxicity-safety-guard-tiny-en | 32,0M | inglés | 0,643 | 27,7 % | Apache-2.0 | safetensors, ONNX |
| `unitary/multilingual-toxic-xlm-roberta` | no disponible | multilingüe | aproximadamente 0,690 (inferido de +10,1 pp) | no disponible | no disponible | no disponible |

La comparación con `unitary/unbiased-toxic-roberta` no está disponible en la información proporcionada, más allá de la compatibilidad de etiquetas con `llm-guard`.

## Limitaciones y advertencias

- La model card reconoce un compromiso de calibración: la reducción de falsos positivos en `OR-Bench` viene acompañada de una pérdida de recall en los conjuntos `Aegis-v2` y `Salad`, sin cifras publicadas.
- Riesgo de falsos negativos en toxicidad sutil o dependiente de contexto cultural; el modelo está entrenado mayoritariamente con datos generados sintéticamente (Qwen3-8B y Phi-4-mini-instruct), lo que puede introducir sesgos de estilo.
- La cabeza 7 (`unsafe_ai_content`) se activa en `llm-guard` junto con las demás, de modo que cualquier etiqueta por encima del umbral marca el texto como inseguro; es necesario ajustar el umbral con datos propios.
- El modelo solo clasifica; no genera texto ni soporta tool calling, por lo que debe combinarse con el LLM que se quiera proteger.
- Cobertura idiomática declarada de 17+ idiomas, pero el rendimiento por idioma no se detalla; el tail de idiomas menos representados (checo, sueco, coreano) puede degradarse.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero no se ofrece garantía ni indemnización por parte del autor.
- Requiere `transformers>=4.48,<5`; versiones anteriores no cargan la arquitectura ModernBERT/mmBERT.
- El número de descargas (91) y de likes (0) es bajo, lo que implica poca validación externa en producción.
- Los resultados de la búsqueda web no contienen información técnica sobre el modelo (solo referencias al fruto tamarillo); todos los datos proceden de la model card y de los metadatos de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/toxicity-safety-guard-base
- Demo interactiva en el navegador: https://huggingface.co/spaces/Tamarillo/toxicity-safety-guard-demo
- Suite de guardrails para agentes (10 modelos): https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
- Dataset complementario: https://huggingface.co/datasets/Tamarillo/multilingual-toxicity-benign-edgy-2026
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Variante pequeña: https://huggingface.co/Tamarillo/toxicity-safety-guard-small
- Variante tiny en inglés: https://huggingface.co/Tamarillo/toxicity-safety-guard-tiny-en
