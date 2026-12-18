# stdlogits/rs-lenses-gemma-4

## Resumen

`stdlogits/rs-lenses-gemma-4` es un conjunto de lentes lineales de interpretabilidad (R-lens y S-lens) ajustadas para los modelos Gemma 4 12B de Google, tanto en su variante base (`google/gemma-4-12B`) como en la instruida (`google/gemma-4-12B-it`). No es un modelo generativo en si: son matrices que proyectan representaciones internas del modelo a un ranking de tokens, permitiendo leer que "dice" o "espera" el modelo en una capa concreta.

La R-lens lee un vector del residual stream en la capa `L` y predice lo que el modelo acabara emitiendo tras las capas posteriores (usando la normalizacion final y el unembedding `W_U`). La S-lens hace el camino inverso: dado un vector en la capa `L`, identifica que entradas (tokens, parches de imagen o muestras de audio) lo producen, usando el embedding `W_E`. Ambas se ajustaron con un unico estimador sobre 1.000 documentos web.

El interes para investigadores es que Gemma 4 12B incorpora imagenes y audio mediante embedders lineales (sin encoder visual ni de audio dedicado), por lo que las lentes tambien se ajustaron sobre imagenes de COCO 2014 y clips de ESC-50, permitiendo leer hacia pixeles y muestras de audio. El repo pesa 38 GB y contiene matrices en fp32 por capa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lentes lineales (matrices `[d, d]` por capa) sobre el modelo base Gemma 4 12B (48 capas, `d` = 3.840) |
| Parametros totales | No disponible (el repo contiene matrices de proyeccion, no pesos del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (matrices en fp32) |
| Idiomas soportados | No disponibles |
| Licencia | cc-by-4.0 |
| Formato de pesos | `.pt` (dict de matrices fp32 por capa, 59 MB por capa, 2,8 GB por fichero) |

## Arquitectura y entrenamiento

Las lentes se ajustan con un unico estimador sobre 1.000 documentos web. La R-lens (`J[L]`) mapea la salida de la capa `L` a la salida de la penultima capa (el residual que entra al ultimo bloque), con `J[n-2]` y `J[n-1]` iguales a la identidad. La S-lens (`K[L]`) mapea embeddings de tokens a la entrada del MLP de la capa `L` (`mid.pt`) o a la salida de la capa `L` (`out.pt`). Los ficheros `scale.pt` guardan la desviacion tipica por coordenada en la entrada de cada norma (`in[L]`, `mid[L]`).

Particularidades de Gemma 4 que las lentes incorporan: el softcap de logits `30 · tanh(x / 30)` (incluido en las probabilidades de la R-lens); los embeddings entran al residual multiplicados por `√d`, y la S-lens lee `W_E` a esa escala; las lentes se siembran desde la posicion 16 para evitar el token `<bos>` (attention sink); las capas son de ventana deslizante con 8 cabezas key-value de 256, y cada sexta capa es global con una cabeza key-value de 512 cuyas claves son tambien sus valores; la escritura de cada neurona pasa por una norma post-feedforward y el escalar de la capa.

Para imagenes y audio, Gemma 4 no usa encoder dedicado: una imagen son 64 slots de parches de 48 × 48 pixeles y un sonido son 64 slots de 40 ms a 16 kHz, cada uno entrando al residual mediante unas pocas normas y un mapa lineal. Las lentes de imagen se ajustaron sobre imagenes de validacion de COCO 2014 (`k` = 2048) y las de audio sobre clips de ESC-50 (`k` = 640).

## Capacidades

- Lectura de la salida de cada capa del residual stream como distribucion sobre tokens (R-lens, `lens.pt`).
- Lectura de la entrada del MLP de cada capa como distribucion sobre tokens (R-lens, `mid.pt`).
- Identificacion de que tokens de entrada producen un vector dado en cada capa (S-lens, `mid.pt` y `out.pt`).
- Lectura de neuronas MLP: direccion de escritura (salida de capa) y direccion de lectura (filas gate y up).
- Lectura de cabezas de atencion: claves y valores en la salida de la capa `L-1`, y queries tardias.
- Lectura hacia pixeles y muestras de audio para las variantes multimodal de Gemma 4 12B base.
- Regla de asignacion de ficheros: `out` lee salidas de MLP y entradas de atencion; `mid` lee entradas de MLP y salidas de atencion.
- Fiabilidad por capa (diferencia split-half) documentada en `provenance`: 0,01-0,11 en R-lens y 0,01-0,11 en S-lens para la variante base.

## Casos de uso

- Analisis de mecanismos internos en investigacion de interpretabilidad: aplicar la R-lens a la salida de cada capa de Gemma 4 12B para observar como evoluciona la prediccion del siguiente token a lo largo de las 48 capas, sin necesidad de reentrenar sondas.
- Auditoria de neuronas MLP: usar `r-lens/mid.pt` y `s-lens/mid.pt` para obtener la direccion de lectura (filas gate y up) de cada neurona y correlacionarla con el dataset `stdlogits/neuron-lens-gemma-4`, que ya contiene la lectura de cada neurona y cabeza.
- Estudio de cabezas de atencion: con `s-lens/out.pt` en la capa `L-1` se identifican las claves y valores que lee una cabeza, y con `r-lens/lens.pt` se lee la query tardia para saber que va a decir esa posicion.
- Analisis de representaciones multimodales: aplicar las lentes de `image/` y `audio/` sobre los 64 slots de parches de imagen o de audio para ver que tokens activa una imagen de COCO o un clip de ESC-50 en cada capa.
- Deteccion de sesgos y comportamientos no deseados: leer con la R-lens que tokens se promueven en capas intermedias ante prompts sensibles, antes de que el modelo genere la respuesta final.
- Comparativa entre variantes base e instruida: el repo incluye lentes para `gemma-4-12B` y `gemma-4-12B-it`, lo que permite contrastar como cambia la representacion interna tras el ajuste por instrucciones en las mismas capas.
- Validacion de tecnicas de interpretabilidad: usar los ficheros `scale.pt` y las diferencias split-half registradas en `provenance` como referencia para comparar estimadores de lentes (logit lens, J-lens, K-lens) en un modelo de 12B con atencion hibrida ventana/global.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la fiabilidad split-half por capa: 0,01-0,08 (R-lens desde salidas y desde entradas de MLP) y 0,01-0,10 / 0,01-0,11 (S-lens hacia entradas de MLP y hacia salidas) para `gemma-4-12B-it`; y 0,03-0,11 / 0,02-0,11 (R-lens) y 0,01-0,07 (S-lens) para `gemma-4-12B`. La escala del residual es 0,01-0,02 en la variante instruida y 0,01-0,01 en la base.

## Requisitos de hardware

- VRAM para cargar las lentes: 2,8 GB por fichero `.pt` (59 MB por capa en un modelo de 48 capas y `d` = 3.840); el repo completo ocupa 38 GB.
- Para usar las lentes hay que cargar ademas el modelo Gemma 4 12B subyacente, cuyos requisitos de VRAM no se detallan en la informacion disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: los ficheros son diccionarios `.pt` de PyTorch; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Capas / d | Licencia | Contenido |
|---|---|---|---|---|
| `stdlogits/rs-lenses-gemma-4` | Gemma 4 12B (base e it) | 48 / 3.840 | cc-by-4.0 | R-lens y S-lens, incluidos imagen (COCO) y audio (ESC-50) |
| `stdlogits/rs-lenses-qwen3` | Qwen3 | No disponible | No disponible | R-lens y S-lens |
| `stdlogits/rs-lenses-qwen3.5` | Qwen3.5 | No disponible | No disponible | R-lens y S-lens |
| `stdlogits/rs-lenses-olmo-3` | OLMo 3 7B | No disponible | No disponible | R-lens y S-lens |
| `camilablank/workspace-lenses` | No disponible | No disponible | No disponible | Lentes con el mismo layout (`J`, `n_prompts`, `source_layers`, `d_model`, `provenance`) |

La ventaja especifica de la version de Gemma 4 frente a las de Qwen3, Qwen3.5, OLMo 3, Olmo Hybrid, Olmicro y Pythia es la cobertura multimodal: al no tener encoder visual ni de audio, las lentes pueden leer directamente hacia pixeles y muestras de audio.

## Limitaciones y advertencias

- Las lentes de imagen y audio solo estan disponibles para `gemma-4-12B` (base); las de `gemma-4-12B-it` estan pendientes de una ejecucion en su plantilla de chat (seccion 16 de la documentacion).
- Las lentes se siembran desde la posicion 16, por lo que no ven el token `<bos>` ni las primeras posiciones.
- La R-lens incluye el softcap `30 · tanh(x / 30)` en sus probabilidades; cualquier comparacion con logits sin softcap debe tenerlo en cuenta.
- La S-lens lee `W_E` a la escala `√d` de Gemma 4; usar otra escala produce lecturas incorrectas.
- La fiabilidad split-half varia por capa (hasta 0,11 en algunos casos), por lo que las lecturas en capas concretas pueden ser menos estables.
- El repo no contiene pesos del modelo generativo: es necesario descargar Gemma 4 12B por separado y respetar su licencia propia, distinta de la cc-by-4.0 de las lentes.
- No hay informacion sobre sesgos, alucinacion ni restricciones de uso comercial mas alla de la licencia cc-by-4.0 indicada.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/stdlogits/rs-lenses-gemma-4
- Modelo base (instruido): https://huggingface.co/google/gemma-4-12B-it
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Dataset de neuronas: https://huggingface.co/datasets/stdlogits/neuron-lens-gemma-4
- Codigo y metodos: https://github.com/stdlogits/neuron-lens
- Lentes Qwen3: https://huggingface.co/stdlogits/rs-lenses-qwen3
- Lentes Qwen3.5: https://huggingface.co/stdlogits/rs-lenses-qwen3.5
- Lentes OLMo 3 7B: https://huggingface.co/stdlogits/rs-lenses-olmo-3
- Lentes Olmo Hybrid 7B: https://huggingface.co/stdlogits/rs-lenses-olmo-hybrid
- Lentes Olmicro: https://huggingface.co/stdlogits/rs-lenses-olmicro
- Lentes Pythia: https://huggingface.co/stdlogits/rs-lenses-pythia
- Layout de referencia: https://huggingface.co/camilablank/workspace-lenses
- Paper citado en tags: https://arxiv.org/abs/2508.21258
