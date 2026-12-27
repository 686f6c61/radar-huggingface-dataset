# NotSoCompany/notsosafety-text-base

## Resumen

NotSoSafety text, base (`v0.12-preview`) es un modelo encoder multilingue de moderacion de contenido y censura de texto desarrollado por NotSoCompany. Esta construido sobre `jhu-clsp/mmBERT-base` (307M de parametros totales, 110M sin embeddings, licencia MIT) y se distribuye como clasificador multi-etiqueta de 19 categorias con una cabeza adicional de censura neuronal de 11 tipos en una sola pasada, cubriendo 17 idiomas.

El modelo resuelve un problema habitual en pipelines de moderacion: los clasificadores de seguridad basados en encoders pequenos solian quedar muy por detras de los guard models generativos de 1B a 8B parametros en calidad de deteccion, mientras que estos ultimos implican coste de GPU y latencia alta. NotSoSafety text, base logra un AUROC medio de 0,8910 en 10 suites de evaluacion (57.796 filas), superando a Qwen3Guard-Gen-8B, Llama-3.1-Nemotron-Safety-Guard-8B-v3 y Llama-Guard-3-1B, y ejecutandose en CPU a 14,23 ms p50 con 1,86 GiB de RAM mediante ONNX int8.

Su relevancia actual reside en que ofrece deteccion de 19 etiquetas de riesgo mas censura de PII, insultos y slurs en un unico forward pass, con perfiles de estriccion (`strict`, `standard`, `relaxed`) y chunking por ventanas deslizantes para textos largos, todo bajo licencia Apache-2.0 y con entrenamiento "clean-room" sobre 27 corpus abiertos de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mmBERT, base `jhu-clsp/mmBERT-base`) con cabezas de clasificacion multi-etiqueta y de spans de censura |
| Parametros totales | 306.983.462 (307M); 110M sin embeddings |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens nativos |
| Tipos de cuantizacion | FP32, FP16, INT8 (weight-only ONNX) |
| Idiomas soportados | 17: en, es, pt, fr, de, it, nl, pl, tr, ru, ar, hi, zh, ja, ko, id, vi |
| Licencia | Apache-2.0 (pesos, loader y umbrales); base encoder MIT |
| Formato de pesos | ONNX (`fp32`, `fp16`, `int8`, `int8` con cabeza de censura) y safetensors |
| Tarea | `text-classification` multi-etiqueta (19 etiquetas) + extraccion de spans de censura (11 tipos) |
| Tamano del repositorio | 17,5 GB |
| Fecha de creacion | 2026-12-20 |
| Ultima actualizacion | 2026-12-25 |

## Arquitectura y entrenamiento

El modelo parte del encoder `jhu-clsp/mmBERT-base`, un transformer preentrenado sobre 1.833 idiomas con ventana nativa de 8.192 tokens. Sobre ese backbone, NotSoCompany anade dos cabezas: una de clasificacion multi-etiqueta con 19 probabilidades calibradas y otra de extraccion de spans para censura de 11 tipos (profanidad, slurs, PII y similares), ejecutables conjuntamente en un solo forward pass sin deriva en la puntuacion de moderacion (`0.0` de drift segun la model card).

Las etiquetas distinguen categorias de dano de etiquetas de contexto no bloqueante (`text/context/profanity`, `text/context/gaming_fiction`, `text/context/meta_discussion`) e incluyen una compuerta composicional `text/subject/minor` que cubre indicios de menores en contextos juveniles o ficticios sin generar contenido inseguro. La release `v0.12-preview` incorpora 2.964 ejemplos benignos auditados con doble profesor (deportes, gaming, idiomatismos, insultos leves) para reducir falsos positivos y 6.766 guardas lexicas en la cabeza de censura.

El entrenamiento se declara "clean-room": 27 corpus abiertos de uso comercial mas datos sinteticos propios, con 901.135 filas de entrenamiento y 39.349 de validacion empaquetadas, sin envios de usuarios en produccion y sin solapamiento con los benchmarks retenidos (`NotSoCompany/notsosafety-bench-text`). Para textos de mas de 280 caracteres se aplica chunking con ventanas solapadas y fusion por puntuacion de riesgo maxima, de modo que fragmentos daninos embebidos en textos largos pegado no pasan desapercibidos.

## Capacidades

- Clasificacion de contenido en 19 etiquetas de moderacion con probabilidades calibradas y tres perfiles de estriccion (`strict`, `standard`, `relaxed`).
- Extraccion de spans de censura neuronal de 11 tipos (profanidad, slurs, PII, entre otros) en la misma pasada que la moderacion.
- Deteccion multilingue en 17 idiomas: en, es, pt, fr, de, it, nl, pl, tr, ru, ar, hi, zh, ja, ko, id y vi.
- Separacion entre etiquetas de dano y etiquetas de contexto no bloqueante, con compuerta composicional `text/subject/minor`.
- Chunking por ventanas deslizantes con fusion por maximo para textos largos.
- Deteccion de spam y estafas, renders OCR de estafas y prompt injections (destaca en estas dos ultimas categorias segun los benchmarks publicados).
- Inferencia en CPU con ONNX int8, sin necesidad de GPU (`0 GB` de VRAM en GPU).
- Orientado a falsos positivos bajos en jerga idiomatica y gaming (endurecimiento especifico en `v0.12-preview`).
- No es un modelo generativo: no produce texto, tool calling ni razonamiento multi-paso.

## Casos de uso

- Moderacion de comentarios en plataformas UGC: clasificar cada mensaje contra las 19 etiquetas de riesgo y aplicar umbrales distintos segun el perfil (`strict` para espacios infantiles, `relaxed` para comunidades adultas), con el chunking de ventanas capturando abusos escondidos en copias y pegas largas.
- Filtrado de chats en tiempo real: los 14,23 ms p50 en CPU sobre 2 hilos permiten escanear decenas de mensajes por segundo por core sin ocupar GPU, integrable en gateways de chat con presupuesto de latencia bajo.
- Deteccion de spam y estafas en marketplaces: la puntuacion de la etiqueta de spam/estafa (AUROC 0,9838 en la suite declarada) sirve para bloquear anuncios fraudulentos y enlaces sospechosos antes de publicacion.
- Censura automatica de PII y lenguaje soez: la cabeza de censura de 11 tipos devuelve spans concretos que se pueden enmascarar o eliminar sin una segunda pasada de modelo, util en correos de atencion al cliente o foros publicos.
- Defensa frente a prompt injection en pipelines LLM: la deteccion de prompt injections (AUROC 0,9262) permite prefiltrear entradas de usuario antes de pasarlas a un modelo generativo, reduciendo superficie de ataque.
- Moderacion de imagenes renderizadas con OCR: el rendimiento declarado en renders OCR de estafas (AUROC 0,9352) lo hace apto para revisar capturas y carteles que contienen texto extorsivo o fraudulento.
- Despliegue en entornos con restricciones de hardware: al ejecutarse en 1,86 GiB de RAM en CPU con ONNX int8, encaja en contenedores pequenos o dispositivos de borde donde los guard models de 8B no son viables.
- Cumplimiento y auditoria DSA/DSA-like: los perfiles `strict`/`relaxed` con FPR en torno al 0,67-0,94 % permiten documentar tasas de falsos positivos controladas ante revisiones de moderacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (10 suites retenidas, 57.796 filas):

| Metrica / suite | Resultado |
|---|---|
| AUROC medio (11 modelos comparados, ranking #2) | 0,8910 |
| AP medio | 0,8755 |
| NotSoSafety Bench Text v2.0 (3.000 filas, 17 idiomas) `strict` | 80,92 % recall / 0,94 % FPR |
| NotSoSafety Bench Text v2.0 `relaxed` | 78,08 % recall / 0,67 % FPR |
| NotSoSafety Bench Text v1.0 | 0,9711 AUROC / 0,9209 AP / 900 de 900 recall en inseguro |
| Spam/Scam | 0,9838 AUROC |
| ToxicChat | 0,9466 AUROC |
| XSTest | 0,9146 AUROC |
| OCR scam renders | 0,9352 AUROC |
| Prompt Injections | 0,9262 AUROC |
| Cabeza de censura 17 idiomas (11 tipos, F1) | 0,8421 |
| Cabeza de censura challenge-108 (F1) | 0,8268 |
| Deriva en sonda de moderacion al activar censura | 0,0 |
| Validacion (39.349 filas) | 0,7895 AP medio; 0,8303 AP de dano; `text/subject/minor` 0,9825 AUROC / 0,8611 AP |

Comparativa declarada frente a guard models:

| Modelo | AUROC medio |
|---|---|
| mistralai/Shieldstral-1.0-3B | 0,9016 |
| NotSoSafety text, base (este modelo) | 0,8910 |
| Qwen/Qwen3Guard-Gen-8B | 0,8606 |
| nvidia/Llama-3.1-Nemotron-Safety-Guard-8B-v3 | 0,8394 |
| Qwen/Qwen3Guard-Gen-0.6B | 0,8348 |
| Llama-Guard-3-1B | 0,8204 |
| ShieldGemma-2B | 0,7721 |
| Baselines encoder open-weight | 0,5852 - 0,6523 |

Paridad numerica de los artefactos ONNX frente a PyTorch:

| Artefacto | Tamano | Paridad vs PyTorch (`max_abs`) | CPU int8 p50 (2 hilos) |
|---|---:|---:|---:|
| `fp32.onnx` | 1.171,7 MiB | 3,1e-6 | No aplica |
| `fp16.onnx` | 586,3 MiB | 4,2e-3 | No aplica |
| `int8.onnx` | 859,4 MiB | media 3,3e-3 | 14,23 ms (68,6 scans/s) |
| `int8.onnx` con censura | 859,7 MiB | probs 3,8e-6 / spans 8,6e-5 (fp32) | 14,19 ms (69,4 scans/s) |

## Requisitos de hardware

- Inferencia en CPU: 1,86 GiB de RAM con `int8.onnx` a 2 hilos; 0 GB de VRAM en GPU.
- VRAM estimada si se usa GPU: no disponible de forma explicita en la informacion; el artefacto `fp32` ocupa 1.171,7 MiB y `int8` 859,4 MiB en disco, por lo que cabria en cualquier GPU consumer con 2-4 GB o mas (por ejemplo RTX 3050, RTX 4060, RTX 4090), aunque el caso optimizado declarado es CPU.
- GPU recomendadas: no se especifican; el modelo esta disenado para ejecucion CPU-first.
- Cabe en consumer GPU: si, aunque no es el escenario prioritario; el rendimiento reportado es de CPU con ONNX int8.
- Opciones de despliegue: ONNX Runtime (via `notsosafety_text.NotSoSafetyTextOnnx`) y pesos safetensors para PyTorch. No se indica soporte para vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos generativos.
- Latencia y throughput declarados: 14,23 ms p50 (68,6 scans/s) sin censura y 14,19 ms p50 (69,4 scans/s) con censura, usando 2 hilos de CPU y variante `int8`.
- Requisito de contexto: ventana nativa de 8.192 tokens; para textos largos, chunking en ventanas solapadas a partir de 280 caracteres.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | AUROC medio declarado | Licencia | Notas |
|---|---|---|---|---|---|---|
| NotSoSafety text, base | Encoder clasificador | 307M (110M sin embeddings) | 8.192 tokens | 0,8910 | Apache-2.0 (base MIT) | CPU-only a 14 ms p50, 17 idiomas, 19 etiquetas + censura |
| mistralai/Shieldstral-1.0-3B | Guard model generativo | 3B | No disponible | 0,9016 | No disponible | Servido en GPU; solo supera a NotSoSafety en AUROC medio |
| Qwen/Qwen3Guard-Gen-8B | Guard model generativo | 8B | No disponible | 0,8606 | No disponible | Mucho mayor coste de inferencia |
| nvidia/Llama-3.1-Nemotron-Safety-Guard-8B-v3 | Guard model generativo | 8B | No disponible | 0,8394 | No disponible | Requiere GPU |
| Qwen/Qwen3Guard-Gen-0.6B | Guard model generativo | 0.6B | No disponible | 0,8348 | No disponible | Mas pequeno pero con peor AUROC declarado |
| Llama-Guard-3-1B | Guard model generativo | 1B | No disponible | 0,8204 | No disponible | Baseline comun de moderacion |
| ShieldGemma-2B | Guard model generativo | 2B | No disponible | 0,7721 | No disponible | Rendimiento declarado inferior |
| Baselines encoder open-weight | Encoders | No disponible | No disponible | 0,5852 - 0,6523 | No disponible | Rango citado en la evaluacion del autor |

## Limitaciones y advertencias

- Es un modelo de release preliminar (`v0.12-preview`), con versiones anteriores fijadas en tags git (`v0.11-preview`, `v0.10-preview`); las etiquetas y umbrales pueden cambiar entre versiones.
- No es generativo: no explica sus decisiones ni justifica rechazos, solo emite probabilidades y spans; cualquier explicacion requiere capa adicional.
- Los benchmarks y la validacion son publicados por el propio autor, con suites propias (`notsosafety-bench-text`) y sin revision independiente conocida.
- Cobertura multilingue limitada a 17 idiomas; textos en otros idiomas (incluidos idiomas de Espana como el catalan, gallego o euskera) no tienen soporte declarado.
- Riesgo de falsos positivos en idiomatismos, jerga gaming y discurso meta; el autor declara mitigaciones, pero persisten tasas de FPR de en torno al 0,67 % (`relaxed`) a 0,94 % (`strict`) en su suite v2.0.
- El chunking aplica a textos de mas de 280 caracteres, pero el modelo puede fallar con codificacion de odio sutil o contextos muy largos que diluyan el fragmento danino.
- La censura de PII se basa en detectores neuronales y patrones; no sustituye a una politica de privacidad ni a controles deterministicos para datos sensibles.
- El base encoder es MIT y los pesos derivados Apache-2.0, con `NOTICE` de atribucion; obtener la licencia efectiva del artefacto ONNX en produccion requiere conservar dichos avisos.
- Model card con avisos de doble uso: la deteccion de contenido danino puede informarse para estudios de sesgo o red-teaming, pero un mal umbral puede degradar la experiencia de usuario o caer en sobrecensura.
- Descargas y likes en el Hub: 0/0 en el momento de la consulta, por lo que no hay evidencia publica de adopcion ni de incidencias reportadas por terceros.
- Tamanos: decodificacion de spans para PII puede requerir revision humana en dominios legales o sanitarios; no se han publicado metricas especificas por etiqueta salvo las citadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NotSoCompany/notsosafety-text-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de entrenamiento base: https://huggingface.co/datasets/NotSoCompany/notsosafety-dataset-text
- Benchmark: https://huggingface.co/datasets/NotSoCompany/notsosafety-bench-text
- Informe de evaluacion (`eval_report.json`): citado en la model card como archivo adjunto en el repositorio
- Contacto y bajas: optout@notsocompany.com
