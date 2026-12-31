# netprojects/Hy-MT3-30B-A3B-LayerFit-MLX-4bit

## Resumen

Hy-MT3-30B-A3B-LayerFit-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo de traduccion `tencent/Hy-MT3-30B-A3B` de Tencent, preparada por NetProjects para ejecucion en Apple Silicon. El modelo base es un mixture of experts (MoE) orientado a traduccion multilingue (alrededor de 100 idiomas) con unos 3.000 millones de parametros activos por token. Esta build aplica LayerFit, una busqueda por capas que asigna un presupuesto de bits no uniforme entre expertos, atencion, embeddings y cabeza de salida para acercarse mas al modelo en bf16 que una cuantizacion 4-bit estandar del mismo tamano.

El paquete ocupa 16,9 GB en disco y esta pensado para Mac con al menos 24 GB de memoria unificada. Se distribuye con la implementacion MLX de la arquitectura `hy_v3` incluida en el repositorio (`hy_v3.py`), ya que mlx-lm no la soporta de serie, y requiere `--trust-remote-code`. La licencia es Apache-2.0, heredada del modelo original de Tencent.

Su relevancia practica es que permite ejecutar localmente en hardware Apple un traductor MoE de gama alta con calidad cercana a bf16, sin depender de GPUs NVIDIA ni de APIs en la nube. El autor reporta una concordancia top-1 con bf16 del 91,6 % y una reduccion del 38 % en error KL frente a su build 4-bit estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `hy_v3` (mixture of experts, implementacion MLX propia en `hy_v3.py`) |
| Parametros totales | no disponible (el nombre indica 30B-A3B; recuento sin verificar) |
| Parametros activos | aproximadamente 3B por token (segun la model card) |
| Longitud de contexto | no disponible (la model card recomienda hasta 4.096 tokens nuevos de generacion) |
| Tipos de cuantizacion | 4-bit mixta por capas (LayerFit); existen builds 3-bit, 6-bit y 8-bit del mismo autor |
| Idiomas soportados | alrededor de 100 idiomas (segun la model card del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 16,9 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (`hy_v3`), con aproximadamente 3.000 millones de parametros activos por token sobre un total nominal de 30B. La model card de esta build no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion corresponde a la model card original de Tencent, que no se incluye aqui.

La innovacion principal de esta build es LayerFit: en lugar de aplicar la misma precision a todas las capas, se mide la sensibilidad de cada componente (expertos, experto compartido, atencion de cada capa, embeddings y cabeza de salida) a la cuantizacion y se reparte el presupuesto de bits donde mayor impacto tiene. El router se mantiene en float32 sin cuantizar. La receta exacta se publica en `layerfit-recipe.json` dentro del repositorio. Segun el autor, frente a un 4-bit estandar del mismo tamano, LayerFit mejora la concordancia top-1 con bf16 del 90,4 % al 91,6 % y reduce el error KL de 0,1270 a 0,0787.

## Capacidades

- Traduccion multilingue: alrededor de 100 idiomas segun la model card del modelo base; los prompts de evaluacion del autor cubren griego, chino, japones, aleman, frances, espanol, arabe y ruso, y traduccion de griego y chino al ingles.
- Generacion de texto condicionada por prompt, con plantillas de prompt de Tencent (consultar la model card original).
- Salida controlada: la model card muestra prompts que instruyen al modelo a devolver solo la traduccion sin explicaciones adicionales.
- Ejecucion local en Apple Silicon mediante MLX, con pesos en safetensors y codigo de arquitectura incluido en el repositorio.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion de documentacion tecnica en local: el modelo puede traducir manuales y guias entre los idiomas cubiertos ejecutandose integramente en un Mac con 24 GB de memoria, sin enviar contenido confidencial a servicios externos.
- Localizacion de interfaces y cadenas de producto: con prompts que fuerzan salida limpia sin explicaciones, encaja en pipelines que traducen ficheros de recursos por lotes hacia griego, chino, japones, aleman, frances, espanol, arabe o ruso.
- Traduccion de correo y comunicaciones internas: al ejecutarse offline en Apple Silicon, es adecuado para entornos con requisitos de privacidad donde no se permite usar APIs en la nube.
- Prototipado de sistemas de traduccion para investigacion: la disponibilidad de builds de 3, 4, 6 y 8 bits del mismo modelo permite estudiar el compromiso entre tamano, memoria y calidad sin cambiar de modelo base.
- Traduccion en flujos editoriales: la recomendacion de hasta 4.096 tokens nuevos por generacion permite traducir articulos y capitulos completos en una sola pasada con prompts bien delimitados.
- Evaluacion comparativa de cuantizaciones: el repositorio publica la receta LayerFit y metricas de concordancia con bf16, lo que facilita reproducir el analisis de degradacion por cuantizacion en otros modelos MoE.

## Benchmarks y rendimiento

Datos publicados por el autor de la build (harness propio, pesos frente a su conversion bf16 de `tencent/Hy-MT3-30B-A3B`, pasajes en varios idiomas):

| Metrica | 4-bit estandar | LayerFit 4-bit |
|---|---|---|
| Concordancia top-1 con bf16 | 90,4 % | 91,6 % |
| Error KL | 0,1270 | 0,0787 (38 % menor) |
| Prompts de traduccion superados | no disponible | 10/10 |
| Concordancia de siguiente token en 204 posiciones | 97,1 % | 98,0 % |

Medido en un MacBook Pro M5 Max el 27 de noviembre de 2026 con mlx-lm 0.32. No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU/COMET) para esta build ni para el modelo base.

## Requisitos de hardware

- Memoria: 24 GB de memoria unificada recomendados por el autor para esta build de 16,9 GB en disco (la build 3-bit, de 13,2 GB, sugiere 18 GB).
- Hardware objetivo: Apple Silicon (Mac). No esta pensada para GPUs NVIDIA; para ese caso habria que usar el modelo base o cuantizaciones GGUF/AWQ de terceros, no disponibles en esta informacion.
- Cabe en equipos consumer Apple: si, en Mac con 24 GB o mas de memoria unificada (por ejemplo, MacBook Pro M5 Max citado por el autor).
- Despliegue: mlx-lm >= 0.32.2 con `--trust-remote-code`; el repositorio incluye `hy_v3.py` porque la arquitectura no esta en mlx-lm.
- Latencia y throughput: no disponibles. La model card solo indica que las mediciones se hicieron en un MacBook Pro M5 Max con mlx-lm 0.32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy-MT3-30B-A3B-LayerFit-MLX-4bit (esta build) | MoE, ~3B activos (total nominal 30B) | no disponible | Apache-2.0 | Hugging Face, MLX |
| tencent/Hy-MT3-30B-A3B (base) | MoE, ~3B activos (total nominal 30B) | no disponible | Apache-2.0 | Hugging Face |
| netprojects/Hy-MT3-30B-A3B-MLX-4bit (4-bit estandar) | MoE, ~3B activos | no disponible | Apache-2.0 | Hugging Face, MLX |
| netprojects/Hy-MT3-30B-A3B-LayerFit-MLX-3bit | MoE, ~3B activos | no disponible | Apache-2.0 | Hugging Face, MLX, 13,2 GB |

No se dispone de datos en la informacion proporcionada para comparar con otros modelos de traduccion de otros autores (por ejemplo, NLLB o modelos dedicados de traduccion); se indica como no disponible.

## Limitaciones y advertencias

- El recuento de parametros del repositorio no esta verificado; el tamano nominal de 30B y los ~3B activos provienen del nombre y de la model card, no de una comprobacion independiente.
- La cuantizacion introduce degradacion frente a bf16: el propio autor reporta un 91,6 % de concordancia top-1, es decir, cerca de un 8,4 % de discrepancias en la metrica evaluada.
- Requiere `--trust-remote-code` y ejecuta codigo Python incluido en el repositorio (`hy_v3.py`); conviene revisarlo antes de usarlo en entornos sensibles.
- La arquitectura `hy_v3` no esta soportada por mlx-lm de serie, lo que limita las herramientas de despliegue disponibles a las compatibles con MLX.
- Solo es ejecutable en Apple Silicon; no hay pesos GGUF ni formatos para GPU NVIDIA en esta informacion.
- La model card no detalla sesgos, comportamiento en idiomas de bajos recursos ni tasas de alucinacion; no hay datos disponibles al respecto.
- La licencia Apache-2.0 permite uso comercial, pero el archivo `LICENSE.txt` es el de Tencent sin modificar y el proyecto no esta afiliado a Tencent; conviene revisar el `NOTICE` de la conversion.
- El contexto maximo no esta documentado; la recomendacion de hasta 4.096 tokens nuevos se refiere a la generacion, no a la ventana total.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Build 4-bit estandar: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-4bit
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-LayerFit-MLX-3bit
- Build 6-bit: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-8bit
- Coleccion de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Sitio del autor: https://netprojects.com
