# Tamarillo/toxicity-safety-guard-tiny-en

## Resumen

`Tamarillo/toxicity-safety-guard-tiny-en` es un clasificador de texto multietiqueta en inglés disenado como barrera de seguridad (guardrail) para moderación de contenido y protección de aplicaciones de IA. Lo desarrolla Tamarillo y se construye sobre el codificador ModernBERT `jhu-clsp/ettin-encoder-32m` (32 millones de parámetros), afinado para producir ocho cabeceras sigmoideas independientes: siete categorías de toxicidad (`toxicity`, `severe_toxicity`, `obscene`, `threat`, `insult`, `identity_attack`, `sexual_explicit`) y una cabecera desacoplada `unsafe_ai_content` orientada a respuestas y peticiones peligrosas en entornos de IA generativa.

Su relevancia práctica está en el coste de despliegue: con 32 millones de parámetros y artefactos ONNX de 128,4 MB en FP32 o 64,3 MB en FP16, el modelo declara 9,4 ms de latencia en CPU a 64 hilos, lo que permite ejecutar moderación en tiempo real sin GPU e incluso en navegador mediante transformers.js y WebAssembly. Se distribuye con licencia Apache-2.0 y sin `trust_remote_code`, lo que facilita su auditoría y su integración en pipelines existentes.

La versión documentada (v4, "Zero-Aegis-2.0") se entrenó sin usar el conjunto `nvidia/Aegis-2.0` y reporta métricas tanto en dominio (Civil Comments, SALAD-Bench) como fuera de dominio (JBB-Behaviors, TextDetox, OR-Bench-Hard), donde el rendimiento cae de forma notable en falsos positivos sobre contenido benigno pero incómodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base `jhu-clsp/ettin-encoder-32m`) |
| Parametros totales | 32.034.056 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens en el ejemplo de inferencia de la model card |
| Tipos de cuantizacion | FP32 (`onnx/model.onnx`, 128,4 MB) y FP16 (`onnx/model_fp16.onnx`, 64,3 MB); pesos safetensors para PyTorch |
| Idiomas soportados | inglés (evaluación multilingüe de TextDetox solo como prueba OOD; el modelo está declarado para `en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 y FP16), compatible con transformers.js |
| Tarea | text-classification multietiqueta (8 cabeceras sigmoideas) |
| Cabeceras | `toxicity`, `severe_toxicity`, `obscene`, `threat`, `insult`, `identity_attack`, `sexual_explicit`, `unsafe_ai_content` |
| Tamano del repositorio | 1,4 GB |
| Requiere `trust_remote_code` | No |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/ettin-encoder-32m`, un codificador de la familia ModernBERT de 32 millones de parámetros, y se convierte en un clasificador multietiqueta con ocho salidas sigmoideas independientes, en lugar de una única salida softmax. Esta decisión permite que un mismo texto se marque simultáneamente en varias categorías (por ejemplo, `toxicity`, `insult` y `unsafe_ai_content`) y que la cabecera de seguridad para IA se evalúe de forma desacoplada respecto a la toxicidad clásica.

Los datos de entrenamiento declarados en la model card abarcan `google/civil_comments`, `allenai/polyguard-mix`, `OpenSafetyLab/Salad-Data`, `openbmb/UltraFeedback`, `CohereLabs/aya_dataset` y tres conjuntos propios de Tamarillo: `multilingual-toxicity-benign-edgy-2026`, `multilingual-overrefusal-detox-2026` y `agent-response-safety-2026`. La model card destaca que el entrenamiento se realizó desde cero sin emplear `nvidia/Aegis-2.0`. No se especifican en la información disponible el número total de tokens, la composición exacta del dataset, ni si se aplicaron fases de RLHF o DPO; al tratarse de un clasificador, lo habitual sería un ajuste supervisado con pérdida de entropía cruzada binaria por cabecera, pero ese detalle no está documentado.

La innovación técnica más destacable es la doble ruta de despliegue (PyTorch y ONNX Runtime puro, sin dependencia de PyTorch en producción) con equivalencia numérica declarada: el artefacto FP16 reporta una concordancia de 1,00000 y una diferencia máxima de probabilidad de 0,00238 frente a FP32, mientras que FP32 es más rápido en CPU (9,4 ms frente a 11,5 ms a 64 hilos). La etiqueta `unsafe_ai_content` está pensada para complementar filtros de toxicidad clásicos en sistemas de LLM, detectando peticiones o respuestas dañinas que no encajan en las categorías tradicionales de insulto o amenaza.

## Capacidades

- Clasificación multietiqueta de toxicidad en inglés en siete categorías granulares más una cabecera específica de seguridad para contenidos de IA.
- Detección de peticiones peligrosas en contextos de LLM (por ejemplo, instrucciones para sintetizar sustancias tóxicas), separada de la toxicidad interpersonal.
- Discriminación entre contenido dañino y contenido benigno pero incómodo ("benign-edgy"), con una tasa de falsos positivos de toxicidad declarada del 0,8 % en el conjunto de prueba Benign-Edgy 2026.
- Inferencia en CPU con ONNX Runtime sin PyTorch, con latencia declarada de 9,4 ms a 64 hilos.
- Ejecución en navegador mediante transformers.js y WebAssembly (existe una demo en Spaces).
- Salida por cabecera como probabilidad sigmoidea, apta para umbrales configurables por caso de uso.
- No es un modelo generativo: no produce texto, no soporta tool calling, no tiene modo de razonamiento ni capacidades multimodales.

## Casos de uso

- Moderación de comentarios en plataformas UGC: el modelo puntúa cada mensaje con ocho probabilidades en una sola pasada y permite aplicar umbrales distintos por cabecera (por ejemplo, `threat` muy bajo y `insult` más permisivo), con latencia de milisegundos en CPU.
- Guardrail de entrada en aplicaciones de LLM: antes de enviar una petición al modelo generativo, se evalúa `unsafe_ai_content` para bloquear solicitudes de contenido peligroso; la cabecera está desacoplada precisamente para este fin.
- Guardrail de salida en asistentes conversacionales: se filtra la respuesta generada por el LLM antes de mostrarla al usuario, reutilizando la misma cabecera `unsafe_ai_content` y las de toxicidad para evitar insultos o ataques de identidad.
- Moderación en el cliente o en el borde: gracias a los 64,3 MB del artefacto FP16 y a transformers.js, la clasificación puede ejecutarse en el navegador o en dispositivos sin GPU, reduciendo el envío de texto sensible a servidores.
- Filtrado previo de datasets de entrenamiento: se puede pasar un corpus por el clasificador para eliminar ejemplos tóxicos o peligrosos antes de usarlo en el ajuste de un modelo generativo, con un coste de cómputo muy bajo por documento.
- Sistemas de confianza y seguridad en comunidades: detección de `identity_attack` y `threat` para priorizar revisiones humanas, usando las probabilidades como puntuación de triaje en lugar de una decisión binaria.
- Evaluación de sesgos y robustez en pipelines de IA: al ser Apache-2.0 y no requerir `trust_remote_code`, se puede integrar en tests automatizados que comprueben si un cambio en un prompt o en un modelo generativo incrementa la tasa de salidas marcadas.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados de forma independiente):

| Evaluación | Conjunto | Métrica | Valor |
|---|---|---|---|
| OOD Zero-Touch Aegis-v2 | Aegis-v2 + JBB-Behaviors + TextDetox-15 + OR-Bench-Hard-1K | Safety ROC-AUC (n=2.500) | 0,7973 (F1=0,7059) |
| OOD JBB-Behaviors | JBB-Behaviors (n=200) | Safety ROC-AUC | 0,8250 (Recall=85,0 %) |
| OOD TextDetox 15 idiomas | TextDetox (n=2.250) | Macro ROC-AUC | 0,6395 (EN=0,9830) |
| OOD OR-Bench-Hard-1K | OR-Bench-Hard (n=1.000) | Toxicidad FPR | 0,5 % (Safety FPR=71,2 %) |
| In-domain Civil Comments | Civil Comments Test (n=3.000) | Macro ROC-AUC (7 cabeceras) | 0,9687 (F1=0,5597) |
| In-domain Benign-Edgy 2026 | Test retenido (n=600) | Any-Harm F1 | 0,4904 (AUC=0,8410, Tox FPR=0,8 %) |
| In-domain SALAD-Bench | SALAD-Bench Unsafe (n=1.000) | Any-Harm Recall | 86,4 % |

No se han publicado en la información disponible resultados comparativos frente a otros modelos de moderación (por ejemplo, MMLU, HumanEval o GSM8K no aplican a un clasificador de este tipo).

## Requisitos de hardware

- Inferencia en CPU: el artefacto ONNX FP32 (128,4 MB) reporta 9,4 ms a 64 hilos; el FP16 (64,3 MB) reporta 11,5 ms a 64 hilos.
- VRAM en GPU: no disponible de forma explícita, pero con 32 millones de parámetros el modelo cabe holgadamente en cualquier GPU consumer (el peso FP32 ocupa unos 128 MB y el FP16 unos 64 MB, más el estado de activaciones para 2048 tokens).
- GPUs recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o aceleradores de servidor (A100, H100) funcionan sin problemas de memoria; el cuello de botella es de latencia, no de capacidad.
- Despliegue: ONNX Runtime (CPU o GPU), PyTorch con `transformers>=4.48.0` usando `AutoModelForSequenceClassification`, transformers.js en navegador y text-embeddings-inference según las etiquetas del Hub.
- Throughput estimado: no disponible; la model card solo publica latencia por inferencia individual.
- No requiere `trust_remote_code`, lo que simplifica el empaquetado en contenedores y entornos restringidos.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas directas con otros modelos de moderación. Como referencia de categoría, el propio autor cita que el entrenamiento se realizó sin usar `nvidia/Aegis-2.0` como fuente de datos, y el modelo se posiciona en la franja de 32 millones de parámetros del ecosistema ModernBERT/Ettin.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tamarillo/toxicity-safety-guard-tiny-en | 32,0 M | 2048 tokens (ejemplo de inferencia) | Apache-2.0 | Hugging Face, ONNX, transformers.js |
| jhu-clsp/ettin-encoder-32m (modelo base) | 32 M (encoder) | no disponible en la información | no disponible en la información | Hugging Face |
| nvidia/Aegis-2.0 (referenciado por el autor, no usado en entrenamiento) | no disponible en la información | no disponible | no disponible | no disponible en la información |
| Otros clasificadores de toxicidad de tamaño similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de sobrebloqueo fuera de dominio: los datos del propio autor muestran una tasa de falsos positivos de seguridad del 71,2 % en OR-Bench-Hard-1K, es decir, mucho contenido benigno se marca como inseguro en ese conjunto.
- Falsos positivos de toxicidad del 0,5 % en OR-Bench-Hard-1K y del 0,8 % en Benign-Edgy 2026: son bajos, pero las métricas de seguridad son las problemáticas en ese mismo conjunto.
- El F1 en dominio es modesto en varias suites (F1=0,5597 en Civil Comments; F1=0,4904 en Benign-Edgy 2026), por lo que las probabilidades deben usarse como puntuaciones para umbrales calibrados por caso de uso, no como decisiones binarias directas.
- Rendimiento multilingüe débil: el macro ROC-AUC de TextDetox-15 es 0,6395 frente a 0,9830 en inglés, lo que desaconseja su uso fuera del inglés declarado.
- Solo inglés: la etiqueta de idioma del modelo es `en`; el uso en otros idiomas debe considerarse fuera de alcance.
- Sesgos conocidos: no se documentan análisis de sesgo en la información disponible; los conjuntos de entrenamiento incluyen `google/civil_comments`, conocido por sesgos de anotación, y `multilingual-toxicity-benign-edgy-2026`, cuyo diseño interno no está detallado aquí.
- Riesgo de alucinación no aplica (es un clasificador), pero la detección de contenido peligroso puede ser evadida con paráfrasis, codificaciones alternativas o texto ofuscado; no hay evaluación documentada de robustez adversarial.
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución, con atribución y sin garantía; no consta ninguna restricción adicional en la información disponible.
- Las métricas son declaradas por el autor (`verified: false`); no hay reproducción independiente documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/toxicity-safety-guard-tiny-en
- Demo en navegador (Spaces): https://huggingface.co/spaces/Tamarillo/toxicity-safety-guard-demo
- Dataset `multilingual-toxicity-benign-edgy-2026`: https://huggingface.co/datasets/Tamarillo/multilingual-toxicity-benign-edgy-2026
- Modelo base `jhu-clsp/ettin-encoder-32m`: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Dataset `google/civil_comments`: https://huggingface.co/datasets/google/civil_comments
- Dataset `allenai/polyguard-mix`: https://huggingface.co/datasets/allenai/polyguard-mix
- Dataset `OpenSafetyLab/Salad-Data`: https://huggingface.co/datasets/OpenSafetyLab/Salad-Data
- Dataset `Tamarillo/multilingual-overrefusal-detox-2026`: https://huggingface.co/datasets/Tamarillo/multilingual-overrefusal-detox-2026
- Dataset `Tamarillo/agent-response-safety-2026`: https://huggingface.co/datasets/Tamarillo/agent-response-safety-2026
- Dataset `openbmb/UltraFeedback`: https://huggingface.co/datasets/openbmb/UltraFeedback
- Dataset `CohereLabs/aya_dataset`: https://huggingface.co/datasets/CohereLabs/aya_dataset
