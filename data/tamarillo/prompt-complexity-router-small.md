# Tamarillo/prompt-complexity-router-small

## Resumen

Tamarillo/prompt-complexity-router-small es un clasificador de complejidad de prompts basado en el encoder multilingüe jhu-clsp/mmBERT-small (140,6 millones de parámetros). Su función es estimar, en una sola pasada de inferencia, si una consulta requiere un modelo de lenguaje de gama alta ("fuerte") o si basta con uno rápido y barato, lo que permite enrutar peticiones en arquitecturas RouteLLM y reducir costes de inferencia sin degradar la calidad percibida. Se distribuye con licencia Apache-2.0 y está pensado como sustituto directo de routellm/bert_gpt4_augmented (BERTRouter) en lm-sys/RouteLLM.

La versión v3 se ha destilado a partir de un ensamblado de dos profesores y se ha entrenado con 2.048 tokens de contexto efectivo (RoPE nativo hasta 8.192). El modelo declara soporte para 16 idiomas (inglés, chino, español, francés, alemán, ruso, polaco, japonés, coreano, portugués, italiano, árabe, turco, neerlandés, tailandés e hindi) y se publica también en ONNX con cuantización Gather-INT8 de 255,9 MB para despliegue en CPU y navegador (transformers.js).

Su relevancia actual radica en que el enrutamiento por complejidad se ha convertido en una pieza estándar de las plataformas de serving de LLM: permite mantener un presupuesto de "modelo fuerte" en torno al 50 % del tráfico y derivar el resto a modelos pequeños, con una latencia de enrutado de decenas de milisegundos y sin dependencias de código remoto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT, jhu-clsp/mmBERT-small) para clasificación de secuencias |
| Parametros totales | 140.642.691 (140,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens entrenados; RoPE nativo hasta 8.192 tokens |
| Tipos de cuantizacion | ONNX Gather-INT8 (255,9 MB); FP32/FP16 en safetensors; q8 para transformers.js |
| Idiomas soportados | en, zh, es, fr, de, ru, pl, ja, ko, pt, it, ar, tr, nl, th, hi (16) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT multilingüe (mmBERT-small) con una cabeza de clasificación de tres clases: etiqueta 0 = se necesita modelo fuerte, etiqueta 1 = empate o complejidad moderada, etiqueta 2 = basta un modelo débil. La puntuación de enrutado de RouteLLM se obtiene como 1 − (softmax[1] + softmax[2]), equivalente a softmax[0], y se ofrece además una puntuación continua de complejidad en [0, 1] calculada como p[0] + 0,5·p[1]. El checkpoint fija tokenizer.model_max_length a 2.048, de modo que BERTRouter de RouteLLM amplía automáticamente su ventana de enrutado 4× respecto a la configuración original.

El entrenamiento combina destilación de un ensamblado de dos profesores con datos de varios corpus públicos: Tamarillo/prompt-routing-complexity-2026 (3.639 prompts de entrenamiento generados con Qwen3-8B y 600 prompts de test OOD estrictamente disjuntos generados con Phi-4-mini-instruct, en 8 idiomas y 5 estratos ortogonales a la longitud), lmarena-ai/arena-human-preference-140k y 55k, routellm/gpt4_judge_battles, withmartian/routerbench, qwedsacf/competition_math, google-research-datasets/mbpp y FiscalNote/billsum. No se detalla en la información disponible el número total de tokens de entrenamiento ni si se aplicó RLHF o DPO (en un clasificador de este tipo no sería el mecanismo habitual). La innovación destacable es la combinación de entrenamiento con estratos ortogonales a la longitud (para evitar que el modelo aprenda el atajo "prompt largo = prompt complejo") y la paridad 3/3 al 100 % entre PyTorch y ONNX.

## Capacidades

- Clasificación de complejidad de prompts en tres clases y puntuación continua en [0, 1] para enrutado entre modelos fuertes y débiles.
- Sustituto directo (drop-in) de BERTRouter en lm-sys/RouteLLM sin modificar el código del router.
- Alternativa a nvidia/prompt-task-and-complexity-classifier como AutoModelForSequenceClassification estándar.
- Multilingüe en 16 idiomas, con rendimiento específicamente evaluado en OOD no inglés (Arena-140K Non-EN AUC 0,936 y correlación de Spearman ρ 0,718).
- Robustez frente a la inversión longitud-complejidad: evalúa prompts cortos pero técnicamente difíciles y prompts largos pero triviales.
- Ejecución en CPU y en navegador mediante ONNX Gather-INT8 y transformers.js (q8), con 27,29 ms por prompt de 64 tokens en CPU.
- Integración con text-embeddings-inference y endpoints compatibles del Hub.
- No incluye generación de texto, tool calling, razonamiento multi-paso ni capacidades de visión o audio: es exclusivamente un clasificador.

## Casos de uso

- Enrutado de costes en una plataforma de serving LLM: el modelo puntúa cada petición entrante y decide si se envía a un modelo frontera (por ejemplo, un modelo de 70B o superior) o a uno rápido; con el umbral de calibración de ~0,29 (referencia de presupuesto fuerte del ~50 %) se obtiene el ahorro sin tocar el código de RouteLLM.
- Atención al cliente automatizada: las consultas triviales ("¿cuál es el horario?") se derivan a un modelo pequeño y las que implican varias restricciones o cálculos se elevan a un modelo mayor, manteniendo la latencia media baja gracias a los 2.048 tokens de contexto de enrutado.
- Agentes y pipelines multi-paso: en un bucle de agente, el router decide en cada paso si la subtarea requiere un modelo fuerte; la evaluación TwinRouterBench-2026 (TPR@5%FPR 0,283, AUC 0,863) está orientada precisamente a este escenario agéntico.
- Observabilidad de costes en producción: registrar la puntuación de complejidad junto a cada llamada permite auditar qué porcentaje del tráfico se está enviando a modelos caros y detectar desviaciones de presupuesto.
- Despliegue en el navegador o en el edge: con el ONNX Gather-INT8 de 255,9 MB y 27,29 ms en CPU, se puede pre-enrutar localmente en una aplicación web (transformers.js) antes de llamar a una API remota, reduciendo el coste de las peticiones triviales.
- Enrutado multilingüe en productos internacionales: con 16 idiomas y AUC 0,936 en OOD no inglés, sirve para decidir el tier de modelo en un mismo backend sin mantener clasificadores por idioma.
- Filtrado previo en pipelines de evaluación o benchmarks: clasificar un conjunto de prompts por complejidad para construir subconjuntos estratificados o comparar modelos en prompts de dificultad controlada.

## Benchmarks y rendimiento

| Modelo | Backbone | Params | TwinRouter-2026 (AUC / T5) | Length-Inv OOD (AUC / T5) | Multilingual OOD (AUC) | Public OOD-3 Mean | A100 @ 64 tok | CPU más rápido @ 64 tok | ONNX Gather-INT8 |
|---|---|---|---|---|---|---|---|---|---|
| prompt-complexity-router-tiny-en (v2) | jhu-clsp/ettin-encoder-32m | 32,0 M | 0,863 / 0,000 | 0,873 / 0,742 | 0,667 | 0,801 | 10,7 ms | 8,73 ms (INT8) | 67,2 MB |
| prompt-complexity-router-small (v3, este repo) | jhu-clsp/mmBERT-small | 140,6 M | 0,863 / 0,283 | 0,861 / 0,738 | 0,968 | 0,897 | 25,8 ms | 27,29 ms (INT8) | 255,9 MB |
| prompt-complexity-router-base (v2) | jhu-clsp/mmBERT-base | 307,5 M | 0,914 / 0,365 | 0,874 / 0,768 | 0,980 | 0,923 | 22,3 ms | 53,04 ms (FP32) | 611,4 MB |

T5 = True Positive Rate con 5 % de falsos positivos (TPR@5%FPR). Otras cifras citadas en la model card: mejora de +17,9 puntos porcentuales en la media OOD de 3 suites frente a routellm (278 M) y de +14,2 pp frente a nvidia (184 M); AutoBench-2026 AUC 0,542 (+3,89 pp sobre aleatorio); Arena-140K Non-EN AUC 0,936 y ρ 0,718.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 0,3 GB de pesos más activaciones; en FP32, unos 0,6 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con 27,29 ms por prompt de 64 tokens (INT8) y en A100 a 25,8 ms por prompt de 64 tokens. Cualquier RTX (incluso de gama baja) o incluso Apple Silicon son suficientes.
- Despliegue: transformers (>=4.48,<5), ONNX Runtime, transformers.js en navegador, text-embeddings-inference y endpoints compatibles del Hub. Nota de la model card: en PyTorch 2.4.x + CUDA con lotes con padding de más de 512 tokens, cargar con attn_implementation="eager".
- Latencia y throughput: 27,29 ms por prompt de 64 tokens en CPU (Gather-INT8); 25,8 ms en A100; 8,73 ms para la variante tiny-en en CPU.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Multilingüe | Licencia | Notas |
|---|---|---|---|---|---|
| Tamarillo/prompt-complexity-router-small (v3) | 140,6 M | 2.048 (8.192 RoPE nativo) | Sí (16 idiomas) | Apache-2.0 | Drop-in de RouteLLM BERTRouter; ONNX INT8 255,9 MB |
| routellm/bert_gpt4_augmented (BERTRouter) | 278 M | Configuración original de BERT (512) | No declarado | Según repositorio lm-sys/RouteLLM | Referencia de facto; el modelo de Tamarillo declara +17,9 pp en OOD-3 |
| nvidia/prompt-task-and-complexity-classifier | 184 M | No disponible | No declarado | No disponible | Clasificador de tarea y complejidad; el modelo de Tamarillo declara +14,2 pp en OOD-3 |
| Tamarillo/prompt-complexity-router-tiny-en (v2) | 32,0 M | No disponible | Solo inglés | Apache-2.0 | Mucho más rápido en CPU (8,73 ms) pero OOD-3 0,801 |
| Tamarillo/prompt-complexity-router-base (v2) | 307,5 M | No disponible | Sí | Apache-2.0 | Mejor precisión (OOD-3 0,923) a costa de 611,4 MB en ONNX |

## Limitaciones y advertencias

- Es un clasificador, no un generador: no produce texto, no hace tool calling ni razonamiento; solo asigna una puntuación de complejidad.
- Umbral de decisión dependiente del caso: el valor 0,29 corresponde a una referencia de calibración con presupuesto fuerte del ~50 %; usarlo fuera de ese contexto puede desequilibrar el reparto de tráfico.
- Riesgo de error de enrutado: un falso negativo (enviar al modelo débil una consulta compleja) degrada la calidad de forma visible para el usuario; conviene monitorizar TPR@5%FPR en datos propios.
- Sesgos y dominio: los datos de entrenamiento provienen de arenas de preferencia y benchmarks públicos (Arena, RouterBench, competición de matemáticas, MBPP, billsum), por lo que el rendimiento puede caer en dominios muy alejados (código propietario, jerga interna, idiomas distintos de los 16 declarados).
- Longitud: el entrenamiento efectivo es de 2.048 tokens; aunque RoPE soporta 8.192, no hay garantía de calidad más allá de 2.048 sin evaluación adicional.
- Dependencias: requiere transformers >=4.48,<5 por la arquitectura ModernBERT/mmBERT; routellm puede fijar versiones antiguas de transformers y provocar conflictos de instalación.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (Arena, RouterBench, etc.) si se redistribuye el modelo o datos derivados.
- No se han publicado resultados de benchmarks en la información disponible más allá de las métricas de enrutado de la propia model card (AUC, TPR@5%FPR, correlación de Spearman).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/prompt-complexity-router-small
- Demo en navegador (Space): https://huggingface.co/spaces/Tamarillo/prompt-complexity-router-demo
- Dataset de entrenamiento: https://huggingface.co/datasets/Tamarillo/prompt-routing-complexity-2026
- Variante tiny-en: https://huggingface.co/Tamarillo/prompt-complexity-router-tiny-en
- Variante base: https://huggingface.co/Tamarillo/prompt-complexity-router-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Repositorio RouteLLM: https://github.com/lm-sys/RouteLLM
- Paper citado en los tags (arxiv:2605.18859): https://arxiv.org/abs/2605.18859
- Clasificador alternativo de NVIDIA: https://huggingface.co/nvidia/prompt-task-and-complexity-classifier
