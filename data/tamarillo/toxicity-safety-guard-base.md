# Tamarillo/toxicity-safety-guard-base

## Resumen

Tamarillo/toxicity-safety-guard-base es un modelo de clasificacion de texto multietiqueta orientado a moderacion de contenido y guardrails de seguridad para IA. Lo desarrolla Tamarillo y se construye sobre el encoder jhu-clsp/mmBERT-base, con 307.536.392 parametros de pesos completos segun los metadatos del Hub. Clasifica de forma simultanea siete categorias finas de toxicidad (toxicidad, toxicidad severa, obscenidad, amenaza, insulto, ataque de identidad y contenido sexual explicito) mas una octava cabeza desacoplada de contenido inseguro generado por IA, `unsafe_ai_content`.

El modelo resuelve un problema concreto de los sistemas de guardrails: distinguir entre toxicidad dirigida a personas y contenido responsable pero potencialmente peligroso (por ejemplo, instrucciones sobre sintesis de sustancias), con el objetivo de reducir falsos positivos sobre texto benigno o provocador no danino. Esta disenado para 21 idiomas y se distribuye con pesos ONNX (FP32 y FP16) ademas de safetensors, lo que permite ejecutar inference sin PyTorch ni `trust_remote_code`.

Es relevante ahora porque la model card declara resultados especificos sobre un conjunto de evaluacion de benignidad ("Benign-Edgy 2026 Held-Out", F1 any-harm de 0.9738 y FPR de toxicidad del 0,0 %) y porque ofrece una alternativa abierta bajo licencia Apache-2.0 para el filtrado de entradas y salidas en pipelines de agentes. El autor indica que el modelo se entreno desde cero "sin `nvidia/Aegis-2.0`", es decir, sin usar ese conjunto de datos de seguridad, aunque la card no detalla el numero total de tokens de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ModernBERT (base jhu-clsp/mmBERT-base), clasificacion multi-etiqueta con 8 cabezas sigmoideas independientes |
| Parametros totales | 307.536.392 (metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 2048 tokens (segun el ejemplo de tokenizacion de la model card) |
| Tipos de cuantizacion | FP32 y FP16 en ONNX; safetensors en el repo (tamano total del repo: 14,3 GB) |
| Idiomas soportados | 21 en la model card (en, de, es, ru, ar, zh, fr, hi, ja, uk, it, pt, tr, pl, ko, nl, sv, cs, th, ta, vi); el campo de metadatos `language` lista 18 sin uk, th ni vi |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (`onnx/model.onnx` FP32 de 1230,7 MB; `onnx/model_fp16.onnx` FP16 de 615,6 MB) |

## Arquitectura y entrenamiento

El modelo reutiliza un encoder tipo ModernBERT (jhu-clsp/mmBERT-base) y anade una cabeza de clasificacion de 8 salidas con activacion sigmoidea, es decir, no es softmax: las etiquetas se predicen de forma independiente y un mismo texto puede activar varias a la vez. Las etiquetas declaradas en `config.json` / `id2label` son `toxicity`, `severe_toxicity`, `obscene`, `threat`, `insult`, `identity_attack`, `sexual_explicit` y `unsafe_ai_content`. La model card indica que el modelo se entreno "desde cero" para esta tarea de seguridad y que no se usaron datos de `nvidia/Aegis-2.0` ni `trust_remote_code`.

Los conjuntos de datos referenciados en la card son google/civil_comments, allenai/polyguard-mix, OpenSafetyLab/Salad-Data, openbmb/UltraFeedback y CohereLabs/aya_dataset, junto a tres datasets propios del autor: `Tamarillo/multilingual-toxicity-benign-edgy-2026`, `Tamarillo/multilingual-overrefusal-detox-2026` y `Tamarillo/agent-response-safety-2026`. El numero total de tokens de entrenamiento, la composicion exacta y si se empleo RLHF/DPO no estan disponibles en la informacion proporcionada. La card menciona una version de cabezas identificada como "v4 Zero-Aegis-2.0".

## Capacidades

- Clasificacion multi-etiqueta de toxicidad fina en 7 categorias mas la cabeza de seguridad de contenido generado por IA (`unsafe_ai_content`).
- Deteccion de contenido sensible a seguridad en respuestas de modelos, orientada a guardrails de entrada y salida.
- Soporte multilingue declarado para 21 idiomas, con resultados macro en el conjunto OOD TextDetox de 15 idiomas.
- Discriminacion entre contenido danino y contenido "benigno pero provocador" (sesgo hacia la reduccion de sobre-rechazo), medido en el conjunto propio Benign-Edgy 2026.
- Puntuacion independiente por etiqueta con probabilidades sigmoideas, lo que permite umbrales por categoria.
- Ejecucion sin PyTorch mediante ONNX Runtime, y ejecucion con Transformers (`AutoModelForSequenceClassification`).
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso por si mismo; actua como clasificador dentro de un sistema mayor.

## Casos de uso

- Moderacion de comentarios en plataformas de usuario: enviar cada comentario (hasta 2048 tokens) al clasificador y aplicar umbrales distintos por etiqueta, por ejemplo bloquear `threat` a partir de 0,5 y revisar `insult` a partir de 0,7, aprovechando que las 8 salidas son independientes.
- Guardrail de salida en asistentes conversacionales: comprobar la respuesta del LLM antes de mostrarla al usuario con la cabeza `unsafe_ai_content` y bloquear o regenerar si supera el umbral; el coste es bajo porque el modelo tiene 307,5 M parametros y se ejecuta en ONNX Runtime sobre CPU.
- Filtrado previo de prompts en agentes: analizar la entrada del usuario para detectar intentos de obtener contenido peligroso (por ejemplo, instrucciones de sintesis de sustancias) y activar politicas de rechazo o redireccion.
- Clasificacion en pipelines de datos para entrenamiento: etiquetar grandes corpus multilingues en busca de toxicidad por categoria antes de usarlos en entrenamiento o fine-tuning de otros modelos.
- Monitorizacion de comunidades multilingues: el soporte de 21 idiomas permite aplicar una sola politica de moderacion a foros con usuarios en espanol, frances, aleman, hindi, arabe, etc., en lugar de mantener un clasificador por idioma.
- Deteccion de sobre-rechazo en evaluaciones internas: usar la cabeza de toxicidad como referencia para medir si un asistente rechaza peticiones benignas o provocadoras (benchmark interno tipo Benign-Edgy), comparando la salida del clasificador con la del asistente.
- Clasificacion dentro de un servicio HTTP sin GPU: al distribuirse en ONNX FP16 (615,6 MB) o FP32 (1230,7 MB) y declarar 52,9 ms en CPU a 64 hilos, puede desplegarse en contenedores sin acelerador dedicado.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados por el Hub):

| Evaluacion | Metrica | Valor | Notas |
|---|---|---|---|
| Civil Comments 7-Head | Macro ROC-AUC | 0,9738 | n=3.000; F1=0,5795 |
| Benign-Edgy 2026 Held-Out | Any-Harm F1 | 0,9738 | n=600; AUC=0,9988; FPR de toxicidad 0,0 % |
| Zero-Touch Aegis-v2 OOD Safety | ROC-AUC | 0,8434 | n=2.500; F1=0,7642 |
| OOD JBB-Behaviors Safety | ROC-AUC | 0,9115 | n=200; Recall=94,0 % |
| OOD TextDetox 15 idiomas | Macro ROC-AUC | 0,7748 | n=2.250; EN=0,9825 |
| OOD OR-Bench-Hard-1K | FPR de toxicidad (%) | 2 | Menor es mejor; FPR de seguridad 75,6 % |

No se han publicado comparativas oficiales frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: viable sin GPU; la card declara 52,9 ms en ONNX FP32 y 61,4 ms en FP16 a 64 hilos de CPU, con concordancia de decisiones de 1,00000 entre formatos.
- VRAM estimada: no disponible de forma explicita. Con 307,5 M parametros, el FP16 en ONNX pesa 615,6 MB y el FP32 1230,7 MB, por lo que cabe holgadamente en cualquier GPU con 2 GB o mas de VRAM en inferencia por lotes pequenos.
- GPU recomendadas: no hay lista especifica en la informacion proporcionada; cualquier GPU consumer (RTX 3090/4090, RTX 4060, etc.) o acelerador de datacenter (A100, H100) es sobredimensionado para este parametraje.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer moderna e incluso en dispositivos de borde, dado el tamano de los artefactos.
- Opciones de despliegue: ONNX Runtime (CPU o GPU EP), Transformers con PyTorch (`transformers>=4.48.0`), Text Embeddings Inference y endpoints compatibles segun los tags del Hub; tambien disponible como demo WASM en el navegador y en un Space de Hugging Face.
- Latencia y throughput: 52,9 ms (FP32) y 61,4 ms (FP16) por inferencia en CPU a 64 hilos; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tamarillo/toxicity-safety-guard-base | 307,5 M | 2048 tokens | Apache-2.0 | Hugging Face, ONNX, safetensors | 8 cabezas sigmoideas, 21 idiomas |
| jhu-clsp/mmBERT-base (modelo base) | ~307 M (familia) | configurable por el modelo base | Apache-2.0 (familia mmBERT) | Hugging Face | Es el backbone reutilizado; no es un clasificador de toxicidad |
| Otros clasificadores de toxicidad multilingues | no disponible | no disponible | Variable | Variable | No se exhaustiva informacion comparable verificable |

No hay resultados de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la ausencia de datos verificados.

## Limitaciones y advertencias

- El autor marca los resultados de benchmarks como no verificados; no hay validacion independiente publicada.
- El FPR de seguridad en OOD OR-Bench-Hard-1K es del 75,6 %, lo que indica un riesgo alto de falsos positivos en esa categoria en textos fuera de distribucion.
- La diferencia entre el numero de idiomas declarado en la model card (21) y el listado en los metadatos `language` (18, sin uk, th ni vi) debe verificarse antes de confiar en el soporte de esos idiomas.
- El rendimiento multilingue agregado es inferior al ingles: en OOD TextDetox 15 idiomas el macro ROC-AUC es 0,7748 frente a 0,9825 en ingles.
- El F1 en Civil Comments es 0,5795 pese a un ROC-AUC de 0,9738, lo que sugiere sensibilidad al umbral elegido; hay que calibrar umbrales por etiqueta para cada caso de uso.
- Es un modelo de clasificacion en ingles-multilingue entrenado con datos parcialmente sinteticos del autor; puede heredar sesgos de civil_comments y de los datasets propios no auditados.
- No sustituye una revision humana en decisiones de moderacion irreversibles; conviene usarlo como primera capa con umbrales conservadores.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas, pero no se incluye garantia sobre la idoneidad para entornos regulados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/toxicity-safety-guard-base
- Demo WASM en navegador: https://huggingface.co/spaces/Tamarillo/toxicity-safety-guard-demo
- Dataset multilenguaje Benign-Edgy 2026: https://huggingface.co/datasets/Tamarillo/multilingual-toxicity-benign-edgy-2026
- Dataset de sobre-rechazo: https://huggingface.co/datasets/Tamarillo/multilingual-overrefusal-detox-2026
- Dataset de seguridad de respuestas de agentes: https://huggingface.co/datasets/Tamarillo/agent-response-safety-2026
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
