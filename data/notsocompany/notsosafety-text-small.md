# NotSoCompany/notsosafety-text-small

## Resumen

NotSoSafety text, small (`v0.10-preview`) es un clasificador de texto multilingüe de 19 etiquetas orientado a moderación de contenido, desarrollado por NotSoCompany. Está construido sobre el encoder `jhu-clsp/mmBERT-small` (140,5 M de parámetros totales, 42 M no pertenecientes a embeddings) y se ha destilado a partir de `NotSoCompany/notsosafety-text-base`. El modelo se distribuye como encoder de clasificación multi-etiqueta, no como modelo generativo, con una ventana de contexto heredada del backbone de 8.192 tokens.

Su relevancia práctica reside en el coste de inferencia: con el artefacto ONNX de 8 bits (417,2 MB) alcanza una latencia p50 de 24,31 ms por mensaje en CPU con 2 hilos, sin consumir VRAM de GPU. Según la model card, conserva el 99,0 % del average precision de validación del modelo base (0,6697 frente a 0,6765) y obtiene un AUROC medio de 0,8690 en diez suites de evaluación con 57.796 filas, superando en esa métrica agregada a guardas generativas de 0,6 B a 8 B.

La versión publicada es una preview (`v0.10-preview`) con 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica que todavía no cuenta con validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (mmBERT-small), clasificación multi-etiqueta de 19 etiquetas |
| Parametros totales | 140.515.622 (42 M no pertenecientes a embeddings, según model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (heredada de `jhu-clsp/mmBERT-small`) |
| Tipos de cuantizacion | FP32, FP16 e INT8 (pesos solamente, artefactos ONNX) |
| Idiomas soportados | 17 declarados: en, es, pt, fr, de, it, nl, pl, tr, ru, ar, hi, zh, ja, ko, id, vi |
| Licencia | Apache-2.0 (pesos, loader y umbrales); encoder base MIT |
| Formato de pesos | ONNX y safetensors |
| Pipeline | text-classification |
| Modelo base | jhu-clsp/mmBERT-small |
| Modelo del que se destila | NotSoCompany/notsosafety-text-base |
| Tamano del repositorio | 1,9 GB |
| Fecha de creacion / actualizacion | 2026-12-20 |

## Arquitectura y entrenamiento

El modelo es un encoder transformer derivado de `jhu-clsp/mmBERT-small`, un backbone multilingüe preentrenado sobre 1.833 idiomas con ventana de 8.192 tokens y licencia MIT. Sobre ese backbone se añade una cabeza de clasificación multi-etiqueta con 19 etiquetas de seguridad, de modo que una misma entrada puede activar varias categorías simultáneamente. No hay componente generativo ni decodificación autoregresiva: la salida son logits por etiqueta.

El entrenamiento es de tipo clean-room: según la model card, se ha realizado exclusivamente sobre el dataset `NotSoCompany/notsosafety-text-dataset`, sin envíos de usuarios en producción y sin solapamiento con los conjuntos de evaluación. El proceso combina destilación desde `notsosafety-text-base` con la conversión a ONNX en tres precisiones (FP32, FP16 e INT8 con cuantización weight-only). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (en un encoder de clasificación no serían el mecanismo habitual). Tampoco se detalla el esquema de umbrales por etiqueta ni la función de pérdida empleada.

## Capacidades

- Clasificación multi-etiqueta de contenido en 19 categorías de seguridad, con salida de scores por etiqueta.
- Moderación de texto multilingüe en 17 idiomas declarados, incluidos español, portugués, francés, alemán, italiano, neerlandés, polaco, turco, ruso, árabe, hindi, chino, japonés, coreano, indonesio y vietnamita.
- Detección de spam y estafa (scam/phishing) con 0,9863 AUROC según la model card.
- Detección de tarjetas de estafa renderizadas como imagen y extraídas por OCR (0,9412 AUROC), lo que implica robustez frente a texto procedente de OCR.
- Modo de moderación configurable mediante el parámetro `level` (el ejemplo de la model card usa `level="relaxed"`), lo que sugiere umbrales ajustables por política.
- Ejecución en CPU sin GPU mediante el loader `notsosafety_text.NotSoSafetyTextOnnx`.
- No dispone de generación de texto, tool calling, capacidades de agente, visión nativa ni modo de razonamiento: es exclusivamente un clasificador.

## Casos de uso

- Moderación en tiempo real de chats y comentarios: con 24,31 ms p50 por mensaje en CPU y 23,53 ms/mensaje en modo batch (`t4`), el modelo puede evaluar cada mensaje entrante antes de publicarlo sin añadir latencia perceptible ni ocupar GPU.
- Filtrado de spam y phishing en plataformas de mensajería: el AUROC de 0,9863 en la categoría spam/scam lo hace adecuado como primera barrera para enlaces y mensajes sospechosos antes de un análisis más costoso.
- Revisión de documentos escaneados y capturas: la puntuación de 0,9412 AUROC en tarjetas de estafa renderizadas con OCR permite moderar contenido que llega como imagen y se extrae a texto en el pipeline.
- Prefiltrado barato previo a un guard generativo: al superar en AUROC medio a guardas de 0,6 B a 8 B en el agregado de la evaluación, puede usarse como etapa 1 que descarta la mayoría del tráfico limpio y reserva el modelo grande para los casos dudosos.
- Moderación multilingüe en plataformas con tráfico mixto: los 17 idiomas declarados permiten cubrir comunidades en español, portugués, árabe, hindi o indonesio con un único modelo en lugar de classifiers por idioma.
- Despliegue en edge o entornos sin GPU: el artefacto INT8 de 417,2 MB y 0 GB de VRAM encaja en servidores CPU, contenedores pequeños o dispositivos con memoria limitada.
- Clasificación por lotes de históricos: el modo batch (`t4`) procesa grandes volúmenes de mensajes almacenados para auditoría o re-etiquetado de datasets.

## Benchmarks y rendimiento

Datos publicados en la model card sobre 10 suites de evaluación con 57.796 filas:

| Metrica | Valor |
|---|---|
| AUROC medio (10 suites) | 0,8690 |
| Average precision medio | 0,8441 |
| Recall@1%FPR medio | 0,3329 |
| Posicion en el ranking de 11 modelos | #3 |
| NotSoSafety Bench: Text (AUROC) | 0,9754 (#1 de 11) |
| OCR scam renders (AUROC) | 0,9412 (#1 de 11) |
| Spam/Scam (AUROC) | 0,9863 (#1 de 11) |
| Retencion de AP de validacion frente al base | 99,0 % (0,6697 vs 0,6765) |

Comparación con modelos citados en la model card (AUROC medio):

| Modelo | AUROC medio |
|---|---|
| NotSoSafety text, small | 0,8690 |
| Qwen/Qwen3Guard-Gen-8B | 0,8606 |
| nvidia/Llama-3.1-Nemotron-Safety-Guard-8B-v3 | 0,8394 |
| Qwen/Qwen3Guard-Gen-0.6B | 0,8348 |
| Llama-Guard-3-1B | 0,8204 |
| ShieldGemma-2B | 0,7721 |
| Baselines encoder | 0,5852–0,6523 |

Rendimiento de los artefactos ONNX en CPU (`b1_seq64`, p50 con `t2`):

| Artefacto | Tamano | Paridad vs PyTorch (abs media) | Latencia p50 |
|---|---|---|---|
| `notsosafety-text-small.fp32.onnx` | 536,6 MB | 2,2e-7 | 33,85 ms |
| `notsosafety-text-small.fp16.onnx` | 268,8 MB | 1,8e-4 | 46,67 ms |
| `notsosafety-text-small.int8.onnx` | 417,2 MB | 9,4e-3 | 24,31 ms |

La model card advierte que los guardas de 3 B a 8 B en GPU siguen siendo superiores en `ToxicChat`, `XSTest`, `Aegis v2` y `HateCheck`. No se han publicado resultados por etiqueta individual en la información disponible.

## Requisitos de hardware

- VRAM: 0 GB en GPU para los artefactos ONNX (inferencia en CPU); no se indica requisito de VRAM para la ruta PyTorch/safetensors.
- Memoria en CPU: el artefacto INT8 ocupa 417,2 MB en disco y el repositorio completo 1,9 GB; el FP16 son 268,8 MB.
- GPU recomendadas: no disponibles; el diseño apunta a CPU y no se documenta soporte GPU específico.
- Cabe en cualquier equipo consumer con CPU moderna: la model card reporta 24,31 ms p50 con `intra_threads=2`.
- Opciones de despliegue: loader propio `notsosafety_text.NotSoSafetyTextOnnx` sobre ONNX Runtime; el formato safetensors permite cargarlo con transformers como `text-classification`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un encoder de clasificación de este tamaño).
- Throughput: 23,53 ms/mensaje en modo batch `t4` con INT8; el FP16 es más lento que FP32 en CPU (46,67 ms frente a 33,85 ms), según la tabla de la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | AUROC medio (segun model card) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NotSoSafety text, small | Encoder clasificador, 19 etiquetas | 140,5 M | 8.192 | 0,8690 | Apache-2.0 | Hugging Face (ONNX + safetensors) |
| Qwen/Qwen3Guard-Gen-8B | Guard generativo | 8 B | No disponible | 0,8606 | No disponible | Hugging Face |
| Qwen/Qwen3Guard-Gen-0.6B | Guard generativo | 0,6 B | No disponible | 0,8348 | No disponible | Hugging Face |
| Llama-Guard-3-1B | Guard generativo | 1 B | No disponible | 0,8204 | No disponible | Hugging Face |
| ShieldGemma-2B | Guard generativo | 2 B | No disponible | 0,7721 | No disponible | Hugging Face |
| Baselines encoder | Encoders de moderación | No disponible | No disponible | 0,5852–0,6523 | No disponible | No disponible |

La ventaja del modelo es el coste por inferencia (CPU, 24,31 ms) frente a guardas generativos de 0,6 B a 8 B que requieren GPU para latencias comparables. La desventaja es que los guardas grandes siguen ganando en `ToxicChat`, `XSTest`, `Aegis v2` y `HateCheck`, y que un clasificador de 19 etiquetas no puede explicar ni justificar sus decisiones como un modelo generativo.

## Limitaciones y advertencias

- Es un clasificador de etiquetas fijas: no genera explicaciones, no admite instrucciones en lenguaje natural ni puede adaptarse a nuevas categorías sin reentrenamiento.
- La model card reconoce inferioridad frente a guardas de 3 B a 8 B en `ToxicChat`, `XSTest`, `Aegis v2` y `HateCheck`; el buen resultado agregado no implica superioridad en todos los dominios.
- Versión `v0.10-preview` con 0 descargas y 0 likes en el Hub: sin validación independiente de la comunidad en el momento de la consulta.
- Los benchmarks son mayoritariamente autorreportados por NotSoCompany, incluido el conjunto `NotSoSafety Bench: Text`, donde el modelo ocupa el puesto #1; conviene tratarlos con cautela.
- Riesgo de falsos positivos y negativos inherente a la moderación: el Recall@1%FPR medio de 0,3329 indica que, con una tasa de falsos positivos del 1 %, se recupera aproximadamente un tercio de los positivos reales.
- La cuantización INT8 introduce un error medio absoluto de 9,4e-3 frente a PyTorch, muy superior al del FP32 (2,2e-7); en casos límite cerca del umbral puede alterar la decisión.
- Cobertura lingüística declarada de 17 idiomas, aunque el backbone se preentrenó en 1.833 idiomas; no hay métricas por idioma en la información disponible.
- No se documentan sesgos concretos ni evaluación por subgrupos demográficos.
- Licencia Apache-2.0 para pesos, loader y umbrales, con encoder base MIT; se debe conservar el archivo `NOTICE`. No se indican restricciones adicionales de uso comercial.
- No se especifican los umbrales por etiqueta ni la política recomendada para el parámetro `level`, lo que obliga a calibrar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NotSoCompany/notsosafety-text-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo del que se destila: https://huggingface.co/NotSoCompany/notsosafety-text-base
- Dataset de entrenamiento: https://huggingface.co/NotSoCompany/notsosafety-text-dataset
- Benchmark de comparación: https://huggingface.co/datasets/NotSoCompany/notsosafety-bench-text
- Informe de evaluación: `eval_report.json` (en el repositorio del modelo)
- Contacto para opt-out y takedowns: optout@notsocompany.com
