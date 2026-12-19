# Tamarillo/prompt-complexity-router-tiny-en

## Resumen

Tamarillo/prompt-complexity-router-tiny-en (v3) es un clasificador de complejidad de prompts y enrutamiento de coste para LLM, desarrollado por Tamarillo. Su funcion es estimar, antes de invocar un modelo grande, si una consulta en ingles requiere un modelo de frontera o basta con uno rapido y barato, devolviendo una puntuacion de tres clases (fuerte, empate, debil) compatible con el `BERTRouter` de lm-sys/RouteLLM. Con 32,0 millones de parametros y una arquitectura ModernBERT (backbone `jhu-clsp/ettin-encoder-32m`), resuelve el problema del coste de inferencia en pipelines de agentes y aplicaciones con trafico mixto: permite derivar la mayoria de las peticiones a modelos pequenos sin degradar la calidad percibida.

El modelo se ha entrenado mediante destilacion de un ensamble de dos profesores sobre un corpus propio de prompts y datasets publicos de preferencias y benchmarks. Su relevancia actual radica en que cabe en una CPU o en un navegador (61,3 MB en FP16, 9,18 ms en CPU con INT8 a 64 tokens), no requiere `trust_remote_code` y se distribuye con licencia Apache-2.0, lo que lo hace apto para produccion y para ejecucion en el cliente. La longitud de contexto entrenada es de 2.048 tokens (8.192 nativos por RoPE), cuatro veces la del router BERT de RouteLLM, lo que permite enrutar conversaciones multi-turno largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder, backbone `jhu-clsp/ettin-encoder-32m`) |
| Parametros totales | 32.032.131 (32,0 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens entrenados (8.192 nativos por RoPE) |
| Tipos de cuantizacion | ONNX Gather-INT8 (67,2 MB), FP16 (61,3 MB), q8 (67,2 MB), FP32 en PyTorch |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT con 32,0 millones de parametros, derivado del backbone `jhu-clsp/ettin-encoder-32m` y adaptado como `AutoModelForSequenceClassification` de tres clases. La cabeza de clasificacion produce logits para las etiquetas 0 (se necesita modelo fuerte), 1 (empate o moderado) y 2 (suficiente modelo debil), de modo que la probabilidad de la clase 0 reproduce exactamente la puntuacion del `BERTRouter` de RouteLLM (`1 - (softmax[1] + softmax[2])`). No emplea `trust_remote_code` ni componentes personalizados.

El entrenamiento combina destilacion de un ensamble de dos profesores con datos de varios corpus: el dataset propio `Tamarillo/prompt-routing-complexity-2026` (3.639 prompts de entrenamiento generados con Qwen3-8B y 600 prompts de test OOD disjuntos generados con Phi-4-mini-instruct, en 8 idiomas y 5 estratos ortogonales a la longitud), junto con `lmarena-ai/arena-human-preference-140k`, `arena-human-preference-55k`, `routellm/gpt4_judge_battles`, `withmartian/routerbench`, `qwedsacf/competition_math`, `google-research-datasets/mbpp` y `FiscalNote/billsum`. La version v3 se obtiene por warm-start sobre la v2 con destilacion de ensamble de dos profesores, y se distribuye tambien en ONNX con paridad del 100% en las tres variantes publicadas.

## Capacidades

- Clasificacion de complejidad de prompts en tres clases y puntuacion continua en [0, 1] (`p[0] + 0.5 * p[1]`).
- Enrutamiento de coste compatible con RouteLLM `BERTRouter` como reemplazo directo de una linea.
- Decision de tier con umbral calibrado (`0.32` para un presupuesto de ~50% de trafico fuerte en la validacion).
- Manejo de prompts multi-turno de hasta 2.048 tokens, cuatro veces el contexto del router BERT de RouteLLM.
- Ejecucion en navegador via Transformers.js (WASM FP16/q8) y en CPU con ONNX INT8.
- Observabilidad de agentes: registro de decisiones de enrutamiento y estimacion de coste por peticion.
- No realiza generacion de texto, razonamiento, codigo, matematicas ni vision: es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento de coste en produccion: antes de cada llamada a un LLM, el router puntua el prompt y decide entre un modelo de frontera y uno rapido; con el umbral 0.32 se deriva aproximadamente la mitad del trafico al tier barato, reduciendo el coste sin cambiar la API del cliente.
- Sustitucion directa en pipelines de RouteLLM: el modelo reemplaza a `routellm/bert_gpt4_augmented` (278 M) con 8,7 veces menos parametros y contexto 4 veces mayor, manteniendo la misma interfaz de tres clases y la misma formula de puntuacion.
- Agentes conversacionales multi-turno: con 2.048 tokens de contexto entrenado puede clasificar hilos largos de herramienta y usuario, decidiendo si la siguiente iteracion del agente necesita un modelo fuerte o puede resolverse con uno pequeno.
- Ejecucion en el cliente (navegador): con 61,3 MB en FP16 y Transformers.js, la clasificacion se hace localmente en WASM (9,18 ms en CPU a 64 tokens con INT8), lo que permite enrutar peticiones antes de enviarlas a un backend y evitar coste de red.
- Observabilidad y control de gasto en plataformas de agentes: el score continuo de complejidad se registra por peticion para auditar que porcentaje del trafico se envia a modelos caros y detectar derivas en la distribucion de prompts.
- Filtrado previo en sistemas de evaluacion o benchmarking: clasificar prompts de un conjunto de test por complejidad para construir subconjuntos estratificados o comparar modelos solo en la franja de alta complejidad.
- Puerta de admision en APIs multi-tenant: decidir por peticion si el cliente tiene derecho a un modelo de frontera segun la complejidad estimada, aplicando cuotas de presupuesto de forma automatica.

## Benchmarks y rendimiento

| Metrica | tiny-en v3 | small v3 (140,6 M) | base v2 (307,5 M) |
|---|---|---|---|
| TwinRouterBench-2026 AUC | 0,868 | 0,863 | 0,914 |
| TwinRouterBench-2026 TPR@5%FPR | 0,036 | 0,283 | 0,365 |
| Length-Inverted OOD AUC | 0,879 | 0,861 | 0,874 |
| Length-Inverted OOD TPR@5%FPR | 0,747 | 0,738 | 0,768 |
| Multilingual OOD AUC | 0,666 | 0,968 | 0,980 |
| Public OOD-3 Mean | 0,805 | 0,897 | 0,923 |
| Prompt-Routing-2026 AUC | 0,990 | no disponible | no disponible |
| Arena-140K Non-EN AUC | 0,846 | no disponible | no disponible |
| Latencia A100 @ 64 tok | 12,2 ms | 25,8 ms | 22,3 ms |
| Latencia CPU @ 64 tok | 9,18 ms (INT8) | 27,29 ms (INT8) | 53,04 ms (FP32) |

Segun la model card, el modelo supera en +12,5 puntos porcentuales al router de RouteLLM (278 M, 8,7 veces mas grande) y en +8,3 puntos al clasificador de nvidia (184 M, 5,7 veces mas grande) en la media OOD en ingles. En comparacion con la v2, TwinRouterBench-2026 sube de 0,863 a 0,868, Length-Inverted de 0,873 a 0,879, Prompt-Routing-2026 de 0,984 a 0,990 y Arena-140K Non-EN de 0,836 a 0,846. En cambio, el F1@0.50 de Long Multi-Turn 2K baja de 0,852 a 0,820 y el APGR de Arena-55k cae 0,45 puntos (0,442 a 0,438).

## Requisitos de hardware

- Inferencia en CPU: 9,18 ms por lote de 64 tokens con ONNX Gather-INT8; el modelo completo ocupa 67,2 MB en disco.
- Inferencia en GPU: 12,2 ms en A100 a 64 tokens; cualquier GPU consumer (RTX 3060, RTX 4090) ejecuta el modelo con holgura, ya que 32 M de parametros ocupan ~64 MB en FP16.
- Navegador: 61,3 MB en FP16 y 67,2 MB en q8, ejecutable en WASM via Transformers.js.
- Despliegue: transformers (>=4.48,<5), ONNX Runtime, Transformers.js, text-embeddings-inference y endpoints compatibles; no requiere vLLM ni TGI por ser un clasificador.
- Memoria: inferior a 1 GB en cualquier configuracion; el repo completo pesa 1,2 GB por incluir todas las variantes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | TwinRouter-2026 AUC | Licencia |
|---|---|---|---|---|---|
| Tamarillo/prompt-complexity-router-tiny-en v3 | 32,0 M | 2.048 | EN | 0,868 | Apache-2.0 |
| Tamarillo/prompt-complexity-router-small v3 | 140,6 M | no disponible | Multi | 0,863 | Apache-2.0 |
| Tamarillo/prompt-complexity-router-base v2 | 307,5 M | no disponible | Multi | 0,914 | Apache-2.0 |
| routellm/bert_gpt4_augmented | 278 M | no disponible | EN | no disponible (inferior segun la model card) | no disponible |
| nvidia/prompt-task-and-complexity-classifier | 184 M | no disponible | EN | no disponible (inferior segun la model card) | no disponible |

## Limitaciones y advertencias

- Solo ingles: el backbone `en` obtiene 0,666 de AUC en el test multilingue OOD; para trafico no ingles la model card recomienda `small` v3 o `base` v2.
- TPR@5%FPR bajo en TwinRouterBench-2026 (0,036), muy inferior al de los tiers superiores (0,283 y 0,365); en escenarios donde los falsos positivos de enrutamiento a modelo fuerte son criticos, el modelo puede no ser suficiente.
- El F1@0.50 en conversaciones multi-turno de 2K tokens ha bajado de 0,852 a 0,820 respecto a la v2; el AUC sin umbral se mantiene practicamente plano (0,888 a 0,886).
- El umbral 0.32 esta calibrado para un presupuesto de ~50% de trafico fuerte; cambiarlo requiere recalibracion con `calibration.json`.
- Riesgo de deriva si la distribucion de prompts en produccion difiere de los corpus de entrenamiento (Arena, RouteLLM, RouterBench, matematicas, codigo, resumen legal).
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion; no hay restricciones de uso adicionales conocidas.
- Es un clasificador, no un generador: no debe usarse para responder prompts ni para tareas que requieran comprension profunda del contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/prompt-complexity-router-tiny-en
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/prompt-complexity-router-demo
- Dataset companero: https://huggingface.co/datasets/Tamarillo/prompt-routing-complexity-2026
- Modelo small v3: https://huggingface.co/Tamarillo/prompt-complexity-router-small
- Modelo base v2: https://huggingface.co/Tamarillo/prompt-complexity-router-base
- Repositorio RouteLLM: https://github.com/lm-sys/RouteLLM
- Backbone: https://huggingface.co/jhu-clsp/ettin-encoder-32m
