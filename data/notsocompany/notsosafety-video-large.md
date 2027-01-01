# NotSoCompany/notsosafety-video-large

## Resumen

NotSoSafety video large (`v1.0.0`) es una cabeza de clasificacion temporal multi-etiqueta para moderacion de contenido en video y medios animados, desarrollada por NotSoCompany. Se construye sobre los embeddings por fotograma del modelo de vision `NotSoCompany/notsosafety-vision-large` (`s1-v5.3.1`), a su vez basado en el backbone `google/siglip2-so400m-patch14-384`, y anade una cabeza MIL (Multiple-Instance Learning) temporal de 3,2 M de parametros. El modelo resuelve la deteccion de 31 etiquetas de seguridad visual en secuencias de video, incluyendo riesgo de epilepsia fotosensible, reutilizando los embeddings de vision para que el coste adicional de moderacion de video sea minimo (6,4 MiB en fp16, 12,6 MiB en fp32).

Es relevante porque aborda un problema practico de moderacion a escala: en lugar de ejecutar un modelo pesado por cada video completo, reutiliza el scoring por fotograma ya calculado y solo anade una agregacion temporal ligera. Incorpora invariancia a bucles 2x y a fotogramas estaticos, y se ha verificado la paridad entre contenedores (MP4, WebM, GIF, APNG, WebP) con metricas publicadas de derive y paridad. La licencia Apache-2.0 y la disponibilidad en formato ONNX y safetensors lo hacen desplegable en pipelines de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza temporal MIL (Multiple-Instance Learning) sobre embeddings de vision de `siglip2-so400m-patch14-384` |
| Parametros totales | 431,5 M combinados (3,2 M cabeza temporal MIL + 428 M del backbone Vision Large); 3.282.582 en metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificacion por secuencia de fotogramas, no de contexto textual) |
| Tipos de cuantizacion | ONNX fp16 y fp32 (exportaciones proporcionadas); no disponible para otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de clasificacion visual, sin salida textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch), ONNX (fp16 y fp32), config.json y JSON de metadatos |

## Arquitectura y entrenamiento

El modelo se compone de dos partes: un backbone de vision `google/siglip2-so400m-patch14-384` (428 M de parametros) que produce embeddings por fotograma, y una cabeza temporal MIL de 3,2 M de parametros que agrega esos embeddings junto con las marcas de tiempo de cada fotograma. La cabeza expone 31 salidas calibradas: 30 cabezas `vision/*` de seguridad visual, media y contexto, mas una cabeza temporal `vision/hazard/flashing_epilepsy`, que convive con comprobaciones deterministas de fotosensibilidad segun ITU-R BT.1702 y Harding. No es un MoE ni un modelo de lenguaje; no se describe el uso de RLHF o DPO.

El entrenamiento se realizo en regimen clean-room, exclusivamente con corpus de video abiertos con licencia y secuencias sinteticas multi-fotograma documentadas en `CREDITS.jsonl`, sin envios de usuarios en produccion y sin solapamiento con los conjuntos de evaluacion reservados. Se incluyo invariancia a bucles 2x (derive `0.0` en fotogramas estaticos) y se verifico paridad entre cinco contenedores (MP4, WebM, GIF, APNG, WebP): `0,00865 p50 / 0,0645 p95` sobre 1.740 reencodes. El repo incluye `onnx_parity.json` con la paridad PyTorch frente a ONNX.

## Capacidades

- Clasificacion multi-etiqueta de seguridad en video y medios animados con 31 salidas calibradas.
- Deteccion de contenido de moderacion visual (30 cabezas `vision/*`) y agrupacion temporal de eventos mediante MIL.
- Deteccion de riesgo de epilepsia fotosensible (`vision/hazard/flashing_epilepsy`) combinada con comprobaciones deterministas ITU-R BT.1702 / Harding.
- Invariancia a bucles 2x y a fotogramas estaticos, y paridad entre contenedores MP4, WebM, GIF, APNG y WebP.
- Reutilizacion de embeddings de vision por fotograma, con coste adicional minimo (6,4 MiB fp16 / 12,6 MiB fp32).
- Modo rapido de 8 fotogramas con latencia de 333 ms.
- No dispone de tool calling, generacion de texto, razonamiento, codigo ni capacidades multilingues, por ser un modelo de clasificacion visual.

## Casos de uso

- Moderacion de video en plataformas de contenido: el modelo se aplica sobre los embeddings por fotograma ya calculados por el sistema de vision y agrega la senal temporal en una cabeza de 3,2 M de parametros, con un coste extra de 6,4 MiB en fp16, lo que permite moderar grandes volumenes sin disparar el coste de inferencia.
- Deteccion de contenido peligroso en clips de usuario: las 30 cabezas `vision/*` permiten generar etiquetas de seguridad multi-clase y multi-etiqueta por clip, utiles para triage y revision humana priorizada.
- Filtrado de la funcion de epilepsia fotosensible: la cabeza `vision/hazard/flashing_epilepsy` junto con las comprobaciones deterministas ITU-R BT.1702 / Harding permite marcar contenido con riesgo de flashes y aplicar avisos o bloqueos.
- Moderacion de GIF y medios animados en mensajeria y foros: la paridad verificada entre MP4, WebM, GIF, APNG y WebP permite usar el mismo modelo sobre distintos formatos con resultados consistentes (`0,00865 p50 / 0,0645 p95`).
- Pipelines de confianza y seguridad en productos UGC: el entrenamiento clean-room y la ausencia de datos de produccion facilitan la justificacion auditora del modelo en revisiones de compliance, con atribuciones en `NOTICE` y `CREDITS.jsonl`.
- Triage rapido en tiempo real: el modo de 8 fotogramas a 333 ms permite prefiltrar flujos de video antes de pasar a revisiones mas profundas, reduciendo el coste de la etapa de scoring por fotograma.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| NotSoSafety Bench Vision Videos v1.1 | R@3% / AUROC | 88,2% / 0,986 |
| RLVS | R@3% / AUROC | 88,2% / 0,985 |
| UCF-Crime | R@3% | 68,4% |
| RWF-2000 | R@3% / AUROC | 58,0% / 0,948 |
| RWF-2000 (modo rapido 8 fotogramas, 333 ms) | R@3% / AUROC | 61,5% / 0,952 |
| Paridad entre contenedores (1.740 reencodes) | p50 / p95 | 0,00865 / 0,0645 |
| Derive en fotogramas estaticos | derive | 0,0 |

Evaluacion sobre 4.076 videos en 5 suites reservadas. No se han publicado comparativas directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el backbone Vision Large (428 M) mas la cabeza MIL (3,2 M) suman 431,5 M de parametros; en fp16 el peso completo ronda 0,86 GB, y la cabeza sola anade 6,4 MiB (fp16) o 12,6 MiB (fp32). No se han publicado cifras exactas de VRAM de inferencia.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, caben con holgura en GPU consumer (RTX 3060 12 GB, RTX 4090 24 GB) y en A100/H100 para lotes grandes.
- Cabe en GPU consumer: si, segun el tamano del modelo, aunque no se especifican requisitos oficiales.
- Despliegue: exportaciones ONNX (fp16 y fp32) listas para runtime ONNX; pesos PyTorch en safetensors; no se confirmo soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de clasificacion).
- Latencia y throughput: modo rapido de 8 fotogramas con 333 ms documentado; no se publicaron cifras de throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/secuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NotSoSafety video large | 431,5 M (3,2 M cabeza) | Clasificacion de seguridad en video, 31 etiquetas | Secuencia de fotogramas via MIL | Apache-2.0 | Hugging Face, safetensors y ONNX |
| google/siglip2-so400m-patch14-384 | 428 M | Clasificacion de imagen (backbone base) | Por imagen | Apache-2.0 (modelo base) | Hugging Face |
| NotSoCompany/notsosafety-vision-large | no disponible | Clasificacion de seguridad en imagen | Por imagen | no disponible | Hugging Face |

No se han identificado otros modelos comparables de moderacion de video con 31 etiquetas en la informacion disponible.

## Limitaciones y advertencias

- Sesgos: no se documentan analisis de sesgo en la model card; el entrenamiento con corpus abiertos y sinteticos puede no cubrir la distribucion de contenido real de produccion.
- Riesgo de alucinacion: no aplica como generacion de texto, pero las salidas son probabilidades multi-etiqueta; se requiere umbralizacion y validacion propia.
- Limitaciones de idioma: no disponible; el modelo trabaja sobre video/imagenes, no texto.
- Rendimiento en dominios fuera de distribucion: los resultados empeoran en UCF-Crime (68,4% R@3%) y RWF-2000 (58,0% R@3%) respecto a las suites propias (88,2%), lo que indica brecha en video de vigilancia y accion.
- Uso comercial: permitido bajo Apache-2.0, pero deben revisarse `NOTICE` y `CREDITS.jsonl` por las atribuciones del backbone base y de los datasets.
- Dependencia del pipeline de vision: la cabeza MIL reutiliza los embeddings de `notsosafety-vision-large`; cambios en el backbone o en la extraccion de fotogramas invalidan los umbrales calibrados.
- Opt-out y retirada de contenido: contacto en `optout@notsocompany.com`.
- No cuenta con descargas ni likes en el Hub en la fecha de consulta (2027-01-01), lo que supone ausencia de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/NotSoCompany/notsosafety-video-large
- Modelo de vision asociado: https://huggingface.co/NotSoCompany/notsosafety-vision-large
- Backbone base: https://huggingface.co/google/siglip2-so400m-patch14-384
- Contacto opt-out: optout@notsocompany.com
