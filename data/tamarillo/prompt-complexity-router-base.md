# Tamarillo/prompt-complexity-router-base

## Resumen

Tamarillo/prompt-complexity-router-base es un clasificador de complejidad de prompts basado en la arquitectura ModernBERT (concretamente en el backbone multilingüe jhu-clsp/mmBERT-base), desarrollado por Tamarillo. Su funcion es puntuar la complejidad de una consulta o prompt para decidir si debe enrutarse a un modelo "fuerte" (frontier) o a uno "rapido" (fast), funcionando como router de costes en sistemas LLM. Con 307,5 millones de parametros, entrenado sobre 2.048 tokens de contexto (con RoPE nativo de 8.192), y soporte para mas de 15 idiomas, se presenta como sustituto directo de BERTRouter de lm-sys/RouteLLM y alternativa a nvidia/prompt-task-and-complexity-classifier.

El modelo resuelve el problema de optimizacion de costes en pipelines multi-modelo: en lugar de enviar todas las consultas al modelo mas grande, clasifica cada prompt en tres clases (necesita modelo fuerte, empate/moderado, basta modelo debil) y permite un enrutado dinamico. La relevancia actual radica en su licencia Apache-2.0, su capacidad multilingue y sus exportaciones ONNX con paridad del 100%, que facilitan el despliegue en produccion sin dependencias de codigo remoto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT / mmBERT (encoder transformer) |
| Parametros totales | 307.532.547 (~307,5M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens entrenados (8.192 nativos via RoPE) |
| Tipos de cuantizacion | FP32, FP16, Gather-INT8 (exportaciones ONNX) |
| Idiomas soportados | en, zh, es, fr, de, ru, pl, ja, ko, pt, it, ar, tr, nl, th, hi |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo emplea un backbone encoder de tipo ModernBERT (mmBERT-base), una arquitectura transformer bidireccional optimizada para clasificacion de secuencias. La cabeza de clasificacion produce tres logits correspondientes a las clases "necesita modelo fuerte" (label 0), "empate/moderado" (label 1) y "basta modelo debil" (label 2), replicando exactamente la interfaz de BERTRouter de RouteLLM. El tokenizer establece model_max_length en 2.048, lo que permite contextos de enrutado cuatro veces mas largos que la configuracion tipica de 512 tokens.

El entrenamiento se realizo sobre el corpus Tamarillo/prompt-routing-complexity-2026 (3.639 prompts de entrenamiento generados con Qwen3-8B y 600 prompts de test OOD disjuntos generados con Phi-4-mini-instruct, en 8 idiomas y 5 estratos ortogonales a la longitud). Se complemento con datasets como lmarena-ai/arena-human-preference-140k y 55k, routellm/gpt4_judge_battles, qwedsacf/competition_math, google-research-datasets/mbpp y FiscalNote/billsum. No se especifica en la informacion disponible si hubo RLHF o DPO; se trata de un clasificador supervisado, no de un modelo generativo.

## Capacidades

- Clasificacion de complejidad de prompts en tres clases (fuerte, moderado, debil).
- Puntuacion continua de complejidad en el rango [0, 1] mediante combinacion ponderada de probabilidades.
- Enrutado de costes compatible con la interfaz BERTRouter de lm-sys/RouteLLM (sustituto directo en una linea).
- Capacidad multilingue en 16 idiomas (incluye espanol, chino, frances, aleman, ruso, japones, coreano, arabe, hindi, tailandes, entre otros).
- Robustez frente a variaciones de longitud del prompt (evaluacion Length-Inverted OOD).
- Exportaciones ONNX con paridad del 100% (FP32, FP16 y Gather-INT8) para inferencia en CPU y GPU.
- No es un modelo generativo: no produce texto, solo una etiqueta y probabilidades.

## Casos de uso

- Enrutado de costes en produccion: integrar el modelo como router previo a un pipeline con dos LLM (uno frontier y otro rapido); las consultas simples se envian al modelo barato y las complejas al caro, reduciendo el gasto sin degradar la calidad percibida.
- Sustitucion directa de BERTRouter en RouteLLM: al respetar la interfaz de tres clases y el orden de etiquetas, se puede reemplazar el checkpoint sin modificar el codigo del router.
- Observabilidad de agentes: clasificar los prompts que recibe un agente para medir la distribucion de complejidad por sesion, detectar picos de consultas costosas y ajustar presupuestos.
- Guardrails y moderacion de carga: detectar prompts que exceden un umbral de complejidad antes de enviarlos a modelos caros, aplicando politicas de degradacion o cola.
- Sistemas multilingues: enrutar consultas en 16 idiomas con un unico clasificador, evitando mantener routers separados por idioma.
- Despliegue en edge o CPU: usar la exportacion Gather-INT8 (611,4 MB) para clasificar prompts en entornos sin GPU con latencia de decenas de milisegundos.
- Evaluacion comparativa de modelos: usar la puntuacion de complejidad como covariable en estudios de preferencia (arena) para analizar el rendimiento por nivel de dificultad.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Public OOD 2-Suite Mean ROC-AUC | 0,927 |
| Length-Inverted OOD (n=1.200) AUC | 0,874 |
| Length-Inverted OOD TPR@5%FPR | 0,768 |
| Multilingual OOD (n=400) AUC | 0,980 |
| Multilingual OOD TPR@5%FPR | 0,905 |
| Latencia A100 @ 64 tokens | 26,4 ms |
| Latencia CPU @ 64 tokens (FP32) | 53,04 ms |
| Tamano ONNX FP16 | 587,0 MB |
| Tamano ONNX Gather-INT8 | 611,4 MB |

Segun la model card, el modelo supera a routellm en +15,6 pp y a nvidia en +19,7 pp en la metrica Public OOD 2-Suite Mean ROC-AUC. No se dispone de resultados detallados por benchmark estandar (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en FP32, 0,6 GB en FP16 y 0,6 GB en Gather-INT8 (solo pesos; el pico depende del tamano de batch y la longitud de secuencia).
- GPU recomendadas: A100 o H100 para lotes grandes y baja latencia (26,4 ms a 64 tokens); cualquier GPU consumer con al menos 4 GB de VRAM es suficiente para inferencia en FP16.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, con margen amplio.
- Opciones de despliegue: transformers (>=4.48,<5), ONNX Runtime, Text Embeddings Inference (TEI), vLLM no aplica (no es generativo), llama.cpp no aplica.
- Latencia y throughput: 26,4 ms en A100 a 64 tokens; 53,04 ms en CPU con FP32 a 64 tokens; 8,73 ms en CPU con INT8 para la variante tiny-en (referencia de la familia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | OOD-2 Mean AUC |
|---|---|---|---|---|---|
| Tamarillo/prompt-complexity-router-base | 307,5M | 2.048 | 16 | Apache-2.0 | 0,927 |
| Tamarillo/prompt-complexity-router-small | 140,6M | 2.048 | Multilingue | Apache-2.0 | 0,914 |
| Tamarillo/prompt-complexity-router-tiny-en | 32,0M | 2.048 | Ingles | Apache-2.0 | 0,770 |
| routellm/bert_gpt4_augmented (BERTRouter) | no disponible | 512 (tipico) | Ingles | no disponible | ~0,771 (inferido de +15,6 pp) |
| nvidia/prompt-task-and-complexity-classifier | no disponible | no disponible | no disponible | no disponible | ~0,730 (inferido de +19,7 pp) |

## Limitaciones y advertencias

- Es un clasificador, no un generador: no produce respuestas, solo etiquetas de complejidad.
- El umbral de decision (por ejemplo, 0,29 para la clase FRONTIER) es una recomendacion de la model card y debe calibrarse segun el coste y la calidad exigidos en cada despliegue.
- El contexto de entrenamiento es de 2.048 tokens; aunque RoPE nativo soporta 8.192, el rendimiento mas alla de 2.048 no esta validado en la informacion disponible.
- Los benchmarks OOD se basan en conjuntos sinteticos generados con Qwen3-8B y Phi-4-mini-instruct; el rendimiento en trafico real de produccion puede diferir.
- Requiere transformers >=4.48 y <5 por la arquitectura ModernBERT/mmBERT; versiones antiguas de routellm pueden fijar transformers incompatible.
- En PyTorch 2.4.x con CUDA y lotes con padding >512 tokens, se recomienda attn_implementation="eager".
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento (arena, routellm, mbpp, billsum) por si imponen restricciones adicionales.
- No se han publicado datos sobre sesgos demograficos o linguisticos especificos; el modelo hereda los sesgos de los corpus de preferencia y de los generadores sinteticos utilizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/prompt-complexity-router-base
- Demo interactiva: https://huggingface.co/spaces/Tamarillo/prompt-complexity-router-demo
- Suite de guardrails: https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX y integraciones: https://github.com/duoi-bt/tamarillo-guardrails
- Corpus de entrenamiento: https://huggingface.co/datasets/Tamarillo/prompt-routing-complexity-2026
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- RouteLLM: https://github.com/lm-sys/RouteLLM
- Variante small: https://huggingface.co/Tamarillo/prompt-complexity-router-small
- Variante tiny-en: https://huggingface.co/Tamarillo/prompt-complexity-router-tiny-en
