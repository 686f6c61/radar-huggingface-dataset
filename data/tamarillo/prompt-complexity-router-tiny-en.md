# Tamarillo/prompt-complexity-router-tiny-en

## Resumen

Tamarillo/prompt-complexity-router-tiny-en (v3) es un clasificador de texto de 32,0 M de parámetros desarrollado por Tamarillo, construido sobre el backbone ModernBERT `jhu-clsp/ettin-encoder-32m`. Su tarea no es generar texto, sino estimar la complejidad de un prompt en inglés y decidir si conviene enrutarlo a un modelo grande ("frontera") o a uno pequeño y barato ("rápido"). Resuelve un problema de coste en producción: en lugar de enviar todas las peticiones al modelo más caro, se clasifica cada prompt antes de la inferencia y se ahorra presupuesto sin degradar la calidad percibida.

Es relevante porque se presenta como sustituto directo (una línea de código) de `routellm/bert_gpt4_augmented` dentro de `lm-sys/RouteLLM`, y como alternativa estándar `AutoModelForSequenceClassification` a `nvidia/prompt-task-and-complexity-classifier`. Con 32 M de parámetros y contexto de entrenamiento de 2.048 tokens (8.192 nativos por RoPE), ofrece inferencia en CPU en torno a 9,18 ms a 64 tokens en INT8, lo que permite ejecutarlo como paso previo de enrutado en servidores sin GPU o incluso en navegador vía ONNX/WASM. La licencia es Apache-2.0 y el modelo es solo para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), backbone `jhu-clsp/ettin-encoder-32m` |
| Parametros totales | 32.032.131 (32,0 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens de entrenamiento; 8.192 nativos por RoPE |
| Tipos de cuantizacion | FP32, FP16, Gather-INT8 (ONNX); q8 ONNX |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP16 y Gather-INT8) |
| Pipeline | text-classification (3 clases) |
| Tamano del repo | 1,2 GB |
| Libreria | transformers (>=4.48,<5) |
| Modelo base | jhu-clsp/ettin-encoder-32m |
| Descargas / likes | 166 descargas, 0 likes |
| Fechas | creado 2026-11-25, actualizado 2026-12-15 |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 32 M de parámetros con cabeza de clasificación de secuencia de tres clases. Las etiquetas siguen la convención de `BERTRouter` de RouteLLM: la clase 0 indica "se necesita modelo fuerte", la 1 es empate o complejidad moderada y la 2 es "basta un modelo débil". El score de enrutado se obtiene como `softmax[0]` (equivalente a `1 - (softmax[1] + softmax[2])`), y también se puede derivar una puntuación continua de complejidad como `p[0] + 0,5 * p[1]`. No requiere `trust_remote_code`.

El entrenamiento se basa en destilación con dos profesores ("2-Teacher Ensemble Distilled") sobre un corpus propio, `Tamarillo/prompt-routing-complexity-2026` (3.639 prompts de entrenamiento generados con Qwen3-8B y 600 prompts de test OOD disjuntos generados con Phi-4-mini-instruct, en 8 idiomas y 5 estratos ortogonales a la longitud). Los datasets adicionales citados en la model card son `lmarena-ai/arena-human-preference-140k`, `lmarena-ai/arena-human-preference-55k`, `routellm/gpt4_judge_battles`, `withmartian/routerbench`, `qwedsacf/competition_math`, `google-research-datasets/mbpp` y `FiscalNote/billsum`. No se detalla en la información disponible el número total de tokens de entrenamiento ni la composición exacta de pesos por dataset.

## Capacidades

- Clasificación de complejidad de prompts en inglés en tres clases (fuerte / empate / débil) y score continuo en [0, 1].
- Enrutado de coste LLM: decide si un prompt debe ir a un modelo frontera o a uno rápido.
- Sustituto directo de `routellm/bert_gpt4_augmented` en `BERTRouter` de RouteLLM, respetando `tokenizer.model_max_length` = 2.048.
- Alternativa ligera a `nvidia/prompt-task-and-complexity-classifier` con API estándar de `transformers`.
- Observabilidad de agentes: clasificación de prompts individuales en pipelines multi-turno.
- Inferencia en navegador vía ONNX/WASM y `transformers.js` (FP16 y q8).
- No es un modelo generativo: no produce texto, código ni razonamiento; solo puntúa prompts.
- No soporta tool calling, visión, audio ni modo "thinking".

## Casos de uso

- Enrutado de coste en producción: antes de llamar a un LLM, el clasificador puntúa el prompt y envía a un modelo frontera solo los que superan el umbral (por ejemplo 0,32 en la calibración publicada, que corresponde a un presupuesto aproximado del 50 % de llamadas fuertes). Al ejecutarse en 9,18 ms en CPU, el coste de enrutar es despreciable frente al ahorro en inferencia.
- Sustitución directa en despliegues existentes de RouteLLM: al mantener la convención de tres clases y `model_max_length` = 2.048, se puede reemplazar `routellm/bert_gpt4_augmented` (278 M) por este modelo de 32 M sin reescribir el código del `BERTRouter`, reduciendo el tamaño del checkpoint y el tiempo de inferencia.
- Observabilidad de agentes: en un pipeline de agentes con muchas llamadas por tarea, clasificar cada prompt permite etiquetar qué pasos son triviales y cuáles requieren razonamiento, generando métricas de complejidad por sesión sin invocar un LLM adicional.
- Enrutado en el navegador: con ONNX FP16 (61,3 MB) o q8 (67,2 MB) y `transformers.js`, se puede clasificar el prompt en cliente antes de decidir si se llama a una API externa, útil en asistentes web con presupuesto limitado.
- Filtrado previo en batch offline: procesar grandes volúmenes de prompts históricos (logs de chat, tickets, consultas) para estimar la distribución de complejidad y planificar el reparto entre modelos caros y baratos.
- Control de presupuesto en gateways LLM: integrar el clasificador como paso de un gateway propio que aplique políticas por cliente (por ejemplo, forzar modelo rápido salvo que el score supere un umbral configurable).
- Evaluación de calidad de datasets de prompts: usar el score continuo de complejidad para estratificar o filtrar datasets de instrucciones antes de entrenar o evaluar otros modelos.

## Benchmarks y rendimiento

| Suite | tiny-en v3 (este modelo) | small v3 (140,6 M) | base v2 (307,5 M) |
|---|---|---|---|
| TwinRouterBench-2026 AUC | 0,868 | 0,863 | 0,914 |
| TwinRouterBench-2026 TPR@5%FPR | 0,036 | 0,283 | 0,365 |
| Length-Inverted OOD AUC | 0,879 | 0,861 | 0,874 |
| Length-Inverted OOD TPR@5%FPR | 0,747 | 0,738 | 0,768 |
| Multilingual OOD AUC | 0,666 | 0,968 | 0,980 |
| Public OOD-3 Mean AUC | 0,805 | 0,897 | 0,923 |
| EN-OOD2 Mean AUC | 0,874 | no disponible | no disponible |
| Prompt-Routing-2026 AUC | 0,990 | no disponible | no disponible |
| Arena-140K Non-EN AUC | 0,846 | no disponible | no disponible |

Otros datos de la model card: frente a `routellm` (278 M, 8,7× más grande) la mejora en EN-OOD2 es de +12,5 pp; frente a `nvidia` (184 M, 5,7× más grande), de +8,3 pp. En la suite `Long Multi-Turn 2K` el F1@0,50 bajó de 0,852 a 0,820 respecto a v2, mientras que el AUC sin umbral (0,886) y el TPR@5%FPR (0,767) se mantuvieron. En `Arena-55k` el APGR pasó de 0,442 a 0,438.

## Requisitos de hardware

- VRAM estimada: el modelo cabe holgadamente en cualquier GPU; en FP32 ocupa unos 128 MB de pesos, en FP16 unos 64 MB, y en INT8 alrededor de 32 MB. Con activaciones y overhead de runtime, menos de 1 GB en todos los casos.
- GPU recomendadas: no necesita GPU. Cualquier GPU consumer (RTX 3060, RTX 4090) lo ejecuta con latencia dominada por el overhead de arranque; en A100 el tiempo medido es de 12,2 ms a 64 tokens.
- CPU: 9,18 ms a 64 tokens con ONNX Gather-INT8; es la opción recomendada para enrutado de bajo coste.
- Navegador: ONNX FP16 de 61,3 MB y q8 de 67,2 MB, ejecutables con `transformers.js` y WASM.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime, `transformers.js`, y `text-embeddings-inference` según los tags del Hub. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a un clasificador de este tipo.
- Throughput: no disponible en la información proporcionada; solo se publican latencias puntuales a 64 tokens en A100 y CPU.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Idiomas | TwinRouter-2026 AUC | Multilingual OOD AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Tamarillo/prompt-complexity-router-tiny-en v3 | ettin-encoder-32m | 32,0 M | EN | 0,868 | 0,666 | Apache-2.0 | Hugging Face |
| Tamarillo/prompt-complexity-router-small v3 | mmBERT-small | 140,6 M | Multi | 0,863 | 0,968 | Apache-2.0 | Hugging Face |
| Tamarillo/prompt-complexity-router-base v2 | mmBERT-base | 307,5 M | Multi | 0,914 | 0,980 | Apache-2.0 | Hugging Face |
| routellm/bert_gpt4_augmented | BERT | 278 M | EN | no disponible | no disponible | no disponible en la información | Hugging Face / RouteLLM |
| nvidia/prompt-task-and-complexity-classifier | no disponible | 184 M | no disponible | no disponible | no disponible | no disponible en la información | Hugging Face |

La comparativa interna de la familia muestra el compromiso: `tiny-en` es el más rápido y compacto, pero pierde en multilingüe (0,666 frente a 0,968 de `small`). Frente a los modelos de referencia de RouteLLM y NVIDIA, la model card reporta ventajas de +12,5 pp y +8,3 pp en EN-OOD2 respectivamente, con un tamaño 8,7× y 5,7× menor.

## Limitaciones y advertencias

- Solo inglés: el rendimiento multilingüe cae a 0,666 AUC en `ood_multilingual_mgsm_aya`; para tráfico no inglés la propia model card recomienda `small` v3 o `base` v2.
- TPR@5%FPR bajo en TwinRouterBench-2026 (0,036): el modelo es conservador al detectar prompts realmente complejos con falsos positivos muy bajos, por lo que puede enrutar de más a modelos rápidos.
- Regresión en `Long Multi-Turn 2K`: el F1 con umbral 0,50 bajó de 0,852 a 0,820 respecto a v2; conviene recalibrar el umbral si el caso de uso es multi-turno largo.
- Ligera caída en `Arena-55k` APGR (0,442 a 0,438) respecto a v2.
- Es un clasificador, no un generador: no debe usarse para responder prompts, solo para puntuarlos.
- El umbral de enrutado (0,32 en la calibración publicada) está ajustado a un presupuesto concreto; en producción hay que recalibrarlo con datos propios.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales conocidas, pero el modelo base `jhu-clsp/ettin-encoder-32m` debe verificarse por si añade condiciones propias.
- Riesgo de sesgo y alucinación: al ser un clasificador, el riesgo de alucinación se traslada a la decisión de enrutado (falsos negativos que envían prompts complejos a modelos débiles); no se documentan análisis de sesgo en la información disponible.
- El repo ocupa 1,2 GB por incluir múltiples formatos (safetensors, ONNX FP16 y q8); en despliegues conviene descargar solo el artefacto necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/prompt-complexity-router-tiny-en
- Demo interactiva en navegador: https://huggingface.co/spaces/Tamarillo/prompt-complexity-router-demo
- Dataset de entrenamiento y test: https://huggingface.co/datasets/Tamarillo/prompt-routing-complexity-2026
- Modelo hermano multilingüe: https://huggingface.co/Tamarillo/prompt-complexity-router-small
- Modelo hermano base: https://huggingface.co/Tamarillo/prompt-complexity-router-base
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Repositorio RouteLLM: https://github.com/lm-sys/RouteLLM
- Modelo de referencia RouteLLM: https://huggingface.co/routellm/bert_gpt4_augmented
- Clasificador de NVIDIA: https://huggingface.co/nvidia/prompt-task-and-complexity-classifier
