# Tamarillo/prompt-complexity-router-tiny-en

## Resumen

Tamarillo/prompt-complexity-router-tiny-en es un modelo encoder de clasificación de texto de 32,0 millones de parámetros desarrollado por Tamarillo, diseñado como router para decidir si un prompt en inglés debe enviarse a un LLM barato y rápido o a un modelo de razonamiento de frontera. Se basa en el backbone jhu-clsp/ettin-encoder-32m (familia ModernBERT) y se distribuye como modelo de clasificación (pipeline `text-classification`) compatible con RouteLLM, la librería de enrutamiento de lm-sys.

Su relevancia radica en el coste computacional: el autor reporta 9,18 ms de latencia en CPU sobre un prompt de 64 tokens con el ONNX INT8 (67,2 MB) o 61,3 MB en FP16, con una ventana de contexto de 2.048 tokens. Esto permite ejecutar el enrutador de forma local, incluso en el navegador mediante Transformers.js y WASM, sin GPU y con una sola dependencia en Python (`tamarillo-guardrails[onnx]`), lo que lo hace útil para pasarelas de modelos, observabilidad de agentes y optimización de coste en producción.

El modelo se publica bajo licencia Apache 2.0, soporta únicamente inglés y su checkpoint fue creado en noviembre de 2026 y actualizado en diciembre de 2026. Adicionalmente, el autor ofrece variantes `small` (140,6 M de parámetros, 16 idiomas) y `base` (307,5 M de parámetros, 16 idiomas) para escenarios multilingües o de mayor precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder (`jhu-clsp/ettin-encoder-32m` como backbone), clasificación de secuencias |
| Parametros totales | 32.032.131 (32,0 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | FP16 (ONNX 61,3 MB), INT8 (ONNX 67,2 MB, cuantización Gather-INT8), pesos safetensors en el repo |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP16 e INT8), compatible con Transformers.js |
| Pipeline | text-classification |
| Tamaño del repositorio | 1,2 GB |
| Modelo base | jhu-clsp/ettin-encoder-32m (también referenciado como base_model:quantized) |
| Librería | transformers (>=4.48, <5), con backend ONNX y Transformers.js |
| Infraestructura compatible | text-embeddings-inference, endpoints compatibles |

## Arquitectura y entrenamiento

El modelo emplea un backbone ModernBERT encoder de 32 millones de parámetros (ettin-encoder-32m) adaptado a clasificación de secuencias para producir puntuaciones de complejidad de prompt. La salida son logits que, tras softmax, se interpretan como una probabilidad de que el prompt requiera un modelo fuerte (nivel "strong model needed"). El paquete `tamarillo-guardrails` expone un método `route_model` que mapea esa probabilidad a tres niveles (easy, medium, hard), y existe un umbral de calibración (`calibration.json`, con referencia de validación de alrededor del 50 % de presupuesto strong en un umbral de win rate de 0,32) para usarlo como `BERTRouter` de RouteLLM en una sola línea.

El autor documenta que el entrenamiento combina datos propios de enrutamiento por complejidad (`Tamarillo/prompt-routing-complexity-2026`) con datasets de preferencias humanas y batallas de jueces LLM (arena-human-preference-140k y 55k, routellm/gpt4_judge_battles, routerbench) y con tareas de dominio como competición de matemáticas (`qwedsacf/competition_math`), código (`google-research-datasets/mbpp`) y resumen jurídico (`FiscalNote/billsum`). El autor etiqueta el proceso como destilación y cuantización del backbone, si bien no se detallan en la ficha pública el número exacto de tokens de entrenamiento, la composición porcentual del dataset ni si se empleó RLHF o DPO (no disponible).

Las innovaciones reseñables son la ejecución en CPU con latencia de 9,18 ms a 64 tokens, la disponibilidad de ONNX FP16/INT8 listo para WASM en navegador y el hecho de ser un drop-in exacto de RouteLLM sin requerir PyTorch (backend ONNX). La precisión reportada por el autor es 0,874 en el conjunto EN-OOD2 y 0,805 en la media de la suite OOD-3, sobre las que no se detalla el nombre de la métrica exacta ni el protocolo (no disponible).

## Capacidades

- Clasificación binaria/multinivel de complejidad de prompts en inglés orientada a enrutamiento entre modelos LLM.
- Estimación de probabilidad de que el prompt requiera un modelo de razonamiento fuerte (softmax sobre logits).
- Mapeo configurable a tres tiers (easy / medium / hard) mediante `route_model`, pensado para pasarelas de inferencia.
- Integración con RouteLLM como `BERTRouter` (una sola línea, sin cambios en el pipeline del usuario).
- Integración con `tamarillo-guardrails` con backend ONNX, sin dependencia de PyTorch.
- Ejecución en navegador mediante Transformers.js y WASM con pesos FP16.
- Salida verificable en entornos con Hugging Face Text Embeddings Inference y endpoints compatibles.
- No realiza generación de texto, tool calling, visión, audio ni razonamiento multi-paso: es exclusivamente un clasificador.
- Soporte únicamente en inglés; el autor distribuye variantes multilingües en los modelos `small` y `base`.

## Casos de uso

- Pasarela de LLM con enrutamiento por coste: `route_model` asigna "easy" a gpt-4o-mini, "medium" a gpt-4o y "hard" a o3-mini; con 9,18 ms en CPU a 64 tokens el router no añade latencia perceptible a la petición.
- Reducción de coste en un chat de atención al cliente: filtrar las consultas triviales ("¿cuál es la capital de Portugal?") hacia modelos pequeños evita pagar un modelo de frontera en decenas de miles de peticiones diarias.
- Enrutamiento en el borde (edge) y en navegador: gracias al ONNX FP16 de 61,3 MB y Transformers.js, se puede preclasificar la dificultad de la tarea en el cliente antes de elegir backend remoto, reduciendo llamadas innecesarias a la API.
- Observabilidad de agentes: el modelo puede etiquetar cada paso de un pipeline de agentes como simple o complejo y alimentar métricas sobre la distribución de dificultad, útil para dimensionar el presupuesto de razonamiento por sesión.
- Protección de datos en dominios sensibles: al ejecutar el router localmente, no es necesario enviar el prompt a un servicio externo para decidir a dónde va; se combina con una factoría que redirija a modelos en VPC o on-prem.
- Orquestación de pipelines de prompt: los prompts marcados como "hard" pueden priorizarse con más reintentos, mayor `max_tokens` o paso previo a un modelo de razonamiento, mientras que los "easy" se procesan en bucle paralelo barato.
- Eval offline de prompts: clasificar lotes históricos permite reconstruir cuántas consultas podrían haberse servido con un modelo más pequeño sin degradar la calidad, mediante la calibración frente a datos de preferencia.
- Enrutamiento en gateways existentes con RouteLLM o Inferencia compatible con TGI: es un drop-in sin rediseño del sistema de routing, útil para equipos que ya operan RouteLLM.

## Benchmarks y rendimiento

El autor publica únicamente métricas internas de enrutamiento y latencia. No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Metrica | Valor (modelo tiny-en v3) |
|---|---|
| Precision EN-OOD2 (↑) | 0,874 |
| Media OOD-3 (↑) | 0,805 |
| Latencia CPU a 64 tokens | 9,18 ms (ONNX INT8) |
| Servidor de referencia | no disponible (sin datos de throughput) |
| Parametros | 32,0 M |
| Tamaño ONNX FP16 / INT8 | 61,3 MB / 67,2 MB |

Las variantes hermanas reportan cifras superiores: `small` (140,6 M, 16 idiomas) 0,897 en OOD-3, y `base` (307,5 M) 0,923 en OOD-3 con 0,914 en TwinRouter. La web del autor también documenta ejemplos cualitativos (por ejemplo, "What is the capital of Portugal?" -> gpt-4o-mini; un prompt de lock-free ring buffer en Rust -> o3-mini), sin valores numéricos adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el backbone de 32 M de parámetros cabe holgadamente en CPU y el modelo completo ocupa menos de 100 MB en FP16/INT8.
- GPU recomendadas: cualquier GPU consumer o de servidor sirve (RTX 4090, RTX 3090, A10, L4); el modelo es tan pequeño que la GPU no es el cuello de botella. En A100 u H100 el beneficio es la concurrencia, no la VRAM.
- Cabe en consumer GPU y en CPU: sí, en cualquier portátil moderno; el autor reporta 9,18 ms por prompt de 64 tokens en CPU.
- Opciones de despliegue: vLLM no aplica (es clasificador, no generativo); se recomienda ONNX Runtime vía `tamarillo-guardrails[onnx]`, Transformers.js para navegador, Hugging Face Text Embeddings Inference y endpoints compatibles, o `AutoModelForSequenceClassification` de `transformers>=4.48,<5` con PyTorch.
- Latencia y throughput estimados: 9,18 ms por prompt de 64 tokens en CPU con ONNX INT8; el rendimiento concurrente no está documentado (no disponible). En el modelo hermano `small`, el autor reporta 27,29 ms en CPU y en `base` 53,04 ms en FP32 en CPU.

## Comparativa con modelos similares

| Aspecto | prompt-complexity-router-tiny-en (v3) | prompt-complexity-router-small (v3) | prompt-complexity-router-base (v2) |
|---|---|---|---|
| Backbone | jhu-clsp/ettin-encoder-32m | jhu-clsp/mmBERT-small | jhu-clsp/mmBERT-base |
| Parametros | 32,0 M | 140,6 M | 307,5 M |
| Idiomas | inglés | 16 idiomas | 16 idiomas |
| ONNX compacto | 61,3 MB FP16 / 67,2 MB INT8 | 255,9 MB INT8 | 611,4 MB INT8 |
| Latencia CPU (64 tok) | 9,18 ms | 27,29 ms | 53,04 ms (FP32) |
| Precision OOD-3 (↑) | 0,805 (0,874 en EN-OOD2) | 0,897 | 0,923 (TwinRouter 0,914) |
| Uso recomendado | edge y WASM en inglés | gateway CPU multilingüe | máxima precisión en GPU |
| Licencia | Apache-2.0 | Apache-2.0 (según modelo base) | Apache-2.0 (según modelo base) |

Frente a otros modelos de enrutamiento publicados (RouteLLM BERT routers, RouterBench, TwinRouter) no hay tabla comparativa directa en la información disponible; el propio autor cita 0,914 en TwinRouter para la variante `base` como referencia. Como clasificador de texto genérico, las alternativas son los encoders ModernBERT y DeBERTa de tamaño similar, pero no son routers específicamente y no ofrecen la interfaz RouteLLM ni la calibración de coste.

## Limitaciones y advertencias

- Idioma único: solo inglés; los prompts en castellano, catalán o gallego no están soportados oficialmente y la salida puede ser errónea o poco fiable. Para multilingüe hay que usar `prompt-complexity-router-small`.
- Riesgo de clasificación errónea: la salida es una probabilidad; un umbral mal calibrado puede enviar tareas complejas a modelos baratos (degradación de calidad) o tareas simples a modelos caros (sobrecoste). El umbral de 0,32 sugerido en la ficha es una referencia, no una garantía.
- Ventana de 2.048 tokens: los prompts truncados por encima de ese límite pueden perder la señal de complejidad. Aplica padding y truncation correctamente en producción.
- Alucinación conceptual: aunque no genera texto, sus etiquetas pueden estar mal asignadas en prompts ambiguos, con jerga de nicho o con estructura conversacional multi-turno, donde la complejidad depende del contexto previo.
- Sesgos de entrenamiento: los datasets de preferencias provienen en gran medida de arena de LLM y de batallas de jueces; pueden introducir sesgos de dominio (sesgo hacia prompts de código, matemáticas y negocios) y de estilo de pregunta.
- Licencia Apache-2.0: permite uso comercial y modificación, con las obligaciones estándar (incluir aviso de licencia y cambios). Conviene revisar también las licencias de los modelos que se enrutan.
- No realiza generación, tool calling ni razonamiento; no debe usarse como clasificador de calidad de respuesta, solo de complejidad del prompt.
- El autor no documenta el número de tokens de entrenamiento ni la composición exacta del dataset; la métrica OOD-3 no está reproducida en la ficha pública, por lo que la comparativa con otros routers debe tomarse con cautela.
- Los pesos `safetensors` del repo completo suman 1,2 GB, pero la carga en producción debe priorizar los ficheros ONNX (61,3 MB FP16 o 67,2 MB INT8) para aprovechar la latencia reportada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/prompt-complexity-router-tiny-en
- Demo en navegador (WASM): https://huggingface.co/spaces/Tamarillo/prompt-complexity-router-demo
- SDK de Python: https://pypi.org/project/tamarillo-guardrails/
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
- Variante small: https://huggingface.co/Tamarillo/prompt-complexity-router-small
- Variante base: https://huggingface.co/Tamarillo/prompt-complexity-router-base
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Dataset propio: https://huggingface.co/datasets/Tamarillo/prompt-routing-complexity-2026
- Datasets de referencia: https://huggingface.co/datasets/lmarena-ai/arena-human-preference-140k, https://huggingface.co/datasets/lmarena-ai/arena-human-preference-55k, https://huggingface.co/datasets/routellm/gpt4_judge_battles, https://huggingface.co/datasets/withmartian/routerbench
- Librería de enrutamiento RouteLLM: https://github.com/lm-sys/RouteLLM
- Transformers.js: https://www.npmjs.com/package/@huggingface/transformers
