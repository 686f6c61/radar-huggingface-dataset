# NotSoCompany/notsosafety-video-small

## Resumen

NotSoSafety video small es una cabeza de clasificacion temporal multi-etiqueta para moderacion de contenido en video y medios animados, desarrollada por NotSoCompany. Se construye sobre los embeddings por fotograma del modelo de vision `NotSoCompany/notsosafety-vision-small` (a su vez basado en `google/siglip2-base-patch16-256`) y anade una cabeza de Multiple-Instance Learning (MIL) temporal entrenada con invarianza a bucles de 2x y a fotogramas estaticos.

El modelo produce 31 salidas calibradas: 30 cabezas `vision/*` (seguridad visual, gravedad y contexto) mas una cabeza temporal `vision/hazard/flashing_epilepsy`, que se complementa con comprobaciones deterministas de fotosensibilidad segun ITU-R BT.1702 / Harding. Su relevancia actual reside en que anadir moderacion temporal sobre video apenas incrementa el coste: el combinado suma 94,4 M de parametros, de los cuales la cabeza MIL temporal aporta solo 1,5 M (2,9 MiB en fp16, 5,7 MiB en fp32) sobre un backbone de vision de 92,9 M.

La arquitectura reutiliza las puntuaciones por fotograma del modelo de vision, por lo que el coste adicional es minimo frente a ejecutar un modelo de video dedicado. Se publica bajo licencia Apache-2.0 con pesos en safetensors y exportaciones ONNX, y el repositorio ocupa 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza temporal Multiple-Instance Learning (MIL) sobre embeddings por fotograma de SigLIP2 (`google/siglip2-base-patch16-256` via `notsosafety-vision-small`) |
| Parametros totales | 94,4 M combinados (1,5 M cabeza MIL temporal + 92,9 M vision small); 1.467.542 params en los pesos del repositorio Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 y fp32 (exportaciones ONNX); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors` + `config.json`), ONNX (`fp16` y `fp32`) + `onnx/notsosafety-video-mil.json`, y `òn`? |

## Arquitectura y entrenamiento

El modelo es una cabeza de agregacion temporal Multiple-Instance Learning (MIL) acoplada a los embeddings por fotograma de `notsosafety-vision-small` (`v1.0.0`, `s1-v5.3.1`), que a su vez se apoya en el backbone `google/siglip2-base-patch16-256`. La cabeza temporal toma los embeddings de fotograma junto con sus marcas de tiempo y devuelve 31 salidas multi-etiqueta; el export ONNX (`onnx/notsosafety-video-mil.fp16.onnx` y `fp32`) expone exactamente esa interfaz de embeddings mas timestamps, con paridad PyTorch vs ONNX registrada en `onnx_parity.json`.

El entrenamiento, descrito como "clean-room", se realizo exclusivamente sobre corpus de video con licencia abierta y secuencias sinteticas multi-fotograma documentadas en `CREDITS.jsonl` (JSONL plano sin comprimir), sin envios de usuarios en produccion ni solapamiento con los conjuntos de evaluacion retenidos. En `v1.0.0` se entreno con invarianza a bucles de 2x (`0.0` de deriva en fotograma unico estatico) y se verifico en una bateria de paridad con cinco contenedores (MP4, WebM, GIF, APNG y WebP animado): `0.00744` p50 y `0.06045` p95 en bucles de 2x sobre 1.740 re-codificaciones. No se documenta el numero exacto de tokens, ni el uso de RLHF o DPO.

## Capacidades

- Clasificacion temporal multi-etiqueta de video con 31 salidas calibradas (30 `vision/*` de seguridad visual, gravedad y contexto, mas `vision/hazard/flashing_epilepsy`).
- Deteccion de riesgos de fotosensibilidad por parpadeo, combinada con comprobaciones deterministas ITU-R BT.1702 / Harding.
- Invarianza a fotogramas estaticos y a bucles de video repetidos (2x), con paridad entre contenedores MP4, WebM, GIF, APNG y WebP animado.
- Reutilizacion de los embeddings y puntuaciones por fotograma del modelo de vision `notsosafety-vision-small`, de modo que el coste incremental es de 2,9 MiB en fp16.
- Inferencia en PyTorch y en ONNX (fp16 y fp32).
- No se documentan capacidades de generacion de texto, tool calling, agentes ni multilingues.

## Casos de uso

- Moderacion de plataformas de video subido: la cabeza temporal agrega las puntuaciones por fotograma de `notsosafety-vision-small` a lo largo de la duracion del clip, de modo que una etiqueta de riesgo aparente en un fotograma aislado se pondera con el contexto temporal y reduce falsos positivos por un unico frame.
- Filtrado de contenido en redes sociales y foros con animaciones: la invarianza a loops de 2x y la paridad entre MP4, WebM, GIF, APNG y WebP animado permiten aplicar el mismo umbral a clips cortos en bucle y a GIFs re-codificados sin reentrenar ni recalibrar.
- Control previo a difusion de videos con parpadeo intenso: la salida `vision/hazard/flashing_epilepsy`, junto con los chequeos deterministas BT.1702 / Harding, sirve para marcar o bloquear anuncios y piezas con patrones de destello potencialmente peligrosos.
- Revisión de contenido en pipelines de transcodificacion: al consumir embeddings de fotograma ya calculados, se puede ejecutar la cabeza MIL en el mismo paso que la re-codificacion de contenedores, anadiendo solo 2,9 MiB en fp16 por instancia.
- Deteccion de actividades delictivas en CCTV y video de vigilancia: los resultados publicados en UCF-Crime (60,5% R@3%) indican utilidad como primera pasada de triaje antes de revision humana.
- Clasificacion de clips de violencia en datasets de investigacion: R@3% de 56,5% con 0,930 AUROC en RWF-2000 permite usarlo como linea base reproducible en estudios de moderacion.
- Despliegue en edge o entornos CPU mediante ONNX fp16/fp32: la cabeza de 1,5 M parametros puede ir separada del backbone de vision y ejecutarse en lotes sobre embeddings precalculados.

## Benchmarks y rendimiento

Resultados retenidos publicados en la model card (4.076 videos, 5 suites):

| Suite | R@3% | AUROC |
|---|---|---|
| NotSoSafety Bench Vision Videos v1.1 | 84,7% | 0,974 |
| RLVS | 77,8% | 0,968 |
| UCF-Crime | 60,5% | No disponible |
| RWF-2000 | 56,5% | 0,930 |

Paridad entre contenedores (1.740 re-codificaciones MP4, WebM, GIF, APNG y WebP):

| Metrica | Valor |
|---|---|
| Drift p50 | 0,00744 |
| Drift p95 en bucle 2x | 0,06045 |
| Deriva en fotograma unico estatico | 0,0 |

No se han publicado benchmarks comparativos con otros modelos de moderacion de video en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la cabeza temporal aislada consume 2,9 MiB en fp16 y 5,7 MiB en fp32; el combinado con `notsosafety-vision-small` (94,4 M parametros) se situa en torno a 190 MB en fp16 y unos 380 MB en fp32 en pesos, sin contar activaciones de vision por fotograma.
- GPU recomendadas: no se especifican; por tamano es viable en GPUs consumer (RTX 3060, RTX 4090) y en CPUs con ONNX.
- Cabe en GPU consumer: si, cualquier GPU con mas de 1 GB de VRAM libre, dado que la cabeza MIL es minima y el backbone de vision es base/patch16-256.
- Opciones de despliegue: PyTorch (`model.safetensors` + `config.json`) y ONNX Runtime (`onnx/notsosafety-video-mil.fp16.onnx` y `fp32.onnx`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas de modelos generativos de texto, no aplicables a esta cabeza de clasificacion).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada (no se listan alternativas de moderacion de video basadas en SigLIP2 ni resultados de terceros en la model card). No obstante, cabe senalar que la cabeza MIL temporal se disena de forma acoplada a `NotSoCompany/notsosafety-vision-small` y no es directamente sustituible por otro backbone sin reentrenamiento.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NotSoSafety video small | 1,5 M cabeza sobre 92,9 M vision | No disponible | 84,7% R@3% (NotSoSafety Bench Vision Videos v1.1) | Apache-2.0 | Hugging Face (NotSoCompany) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos: no se documentan analisis de sesgo por edad, genero u origen en la model card; la moderacion de contenido puede heredar sesgos del backbone SigLIP2 y de los corpus de entrenamiento.
- Alucinacion: al ser un clasificador multi-etiqueta y no un generador, no produce texto, pero si puede activar etiquetas falsas en clips ambiguos; los valores R@3% de 56,5% en RWF-2000 y 60,5% en UCF-Crime indican que en datos de dominio distinto la recuperacion es limitada.
- Dependencia del backbone: la cabeza MIL no es autonoma; requiere los embeddings y puntuaciones por fotograma de `notsosafety-vision-small` (`v1.0.0`, `s1-v5.3.1`), que debe desplegarse junto a ella.
- Contenedores y re-codificaciones: la paridad verificada cubre MP4, WebM, GIF, APNG y WebP animado; codecs o re-codificaciones fuera de esas combinaciones no tienen garantia de la misma deriva (p95 de 0,06045 en bucles de 2x).
- Idiomas: no disponibles; la model card no documenta cobertura linguistica, y al trabajar esencialmente sobre senal visual la relevancia es menor, pero el modelo no aporta analisis de audio.
- Licencia: pesos Apache-2.0; es necesario revisar `NOTICE` y `CREDITS.jsonl` para las atribuciones del backbone y de los conjuntos de datos empleados.
- Contacto para opt-out y retiradas: `optout@notsocompany.com`.
- Uso en produccion: el repositorio figura con 0 descargas y 0 likes en el momento de la consulta; conviene validar los umbrales en el dominio propio antes de desplegar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/NotSoCompany/notsosafety-video-small
- Modelo de vision asociado: https://huggingface.co/NotSoCompany/notsosafety-vision-small
- Backbone base: https://huggingface.co/google/siglip2-base-patch16-256
