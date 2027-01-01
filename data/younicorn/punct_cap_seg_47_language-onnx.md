# Younicorn/punct_cap_seg_47_language-ONNX

## Resumen

`Younicorn/punct_cap_seg_47_language-ONNX` es la distribucion en formato ONNX del modelo `1-800-BAD-CODE/punct_cap_seg_47_language`, un token-classification encoder multitarea especializado en tres tareas de restauracion de texto: puntuacion (insercion de signos), deteccion de limites de oracion y truecasing (recuperacion de mayusculas y minusculas). El modelo trabaja sobre texto sin puntuar ni capitalizar, tipico de transcripciones ASR, paginas OCR o textos extraidos de PDF, y devuelve la version restaurada.

El repositorio, publicado por el usuario Younicorn a partir del modelo base de 1-800-BAD-CODE, agrupa en un unico lugar hasta siete precisiones distintas del mismo grafo ONNX: `fp32`, `fp16`, `int16`, `q8`, `yd-q4xf16`, `yd-q4sf16` y `mxfp4`, con pesos externos (`*.onnx_data`) y soporte tanto en GPU como en CPU, WebGPU y WASM mediante ONNX Runtime. Su relevancia actual reside en la combinacion de cobertura linguistica amplia (47 idiomas), licencia Apache 2.0 y variantes cuantizadas de entre 37 MB y 86 MB que pueden ejecutarse en navegador o en hardware modesto.

La arquitectura concreta del modelo base (numero exacto de capas, atencion, etc.) no se detalla en la model card; los datos explicitos disponibles se limitan a la tarea (`token-classification`), la libreria (`onnx`), el tamano del repositorio (0,9 GB) y la tabla de precisiones con rendimiento medido en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de tipo token-classification; la model card no especifica transformer, encoder concreto ni detalles de capas) |
| Parametros totales | No disponible (no se indica el numero de parametros; el grafo `fp32` ocupa 233 MB, lo que sugiere un modelo compacto) |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `fp32`, `fp16`, `int16` (A16W8, activaciones int16 y pesos int8), `q8` (int8 dinamico), `yd-q4xf16` (Youni Dynamic, 5,3 bits de media), `yd-q4sf16` (Youni Dynamic, 4,5 bits de media), `mxfp4` (MXFP4, floats de 4 bits en bloques de 32) |
| Idiomas soportados | 47 idiomas: af, am, ar, bg, bn, de, el, en, es, et, fa, fi, fr, gu, hi, hr, hu, id, is, it, ja, kk, kn, ko, ky, lt, lv, mk, ml, mr, nl, or, pa, pl, ps, pt, ro, ru, rw, so, sr, sw, ta, te, tr, uk, zh |
| Licencia | Apache-2.0 (heredada del modelo base 1-800-BAD-CODE/punct_cap_seg_47_language) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`), rutas `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `1-800-BAD-CODE/punct_cap_seg_47_language` ni su proceso de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO). Lo que si se especifica es que se trata de un modelo de etiquetado de tokens que resuelve conjuntamente tres subtareas: puntuacion (punct), truecasing (cap) y segmentacion en oraciones (seg), de ahi el nombre `punct_cap_seg`.

La innovacion principal de este repositorio concreto no esta en el modelo base sino en la distribucion ONNX multi-precision, generada por Younicorn. Se publican variantes con distintos esquemas de cuantizacion y se mide la fidelidad de cada una respecto al grafo float32 mediante similitud coseno sobre entradas reales: `fp16` obtiene 1,000, `int16` 0,994, `yd-q4xf16` 0,990, `yd-q4sf16` 0,984, `q8` 0,983 y `mxfp4` 0,981. Ademas se documenta el esquema Youni Dynamic, con pesos de 5,3 y 4,5 bits de media y computo en float16.

## Capacidades

- Restauracion de puntuacion (punct) sobre texto sin signos: insercion de puntos, comas y otros signos segun el modelo base.
- Truecasing: recuperacion de mayusculas y minusculas (inicio de oracion, nombres propios) a partir de texto en minusculas o mal capitalizado.
- Deteccion de limites de oracion (sentence-boundary-detection) tras OCR o transcripcion ASR.
- Token-classification con salida por token, apta para procesamiento en lote.
- Cobertura multilingue de 47 idiomas, incluyendo espanol, ingles, frances, aleman, arabe, chino, hindi y otros.
- Ejecucion multiplataforma: ONNX Runtime en Python, C++, C#, GPU con CUDA, CPU, WebGPU y WASM en navegador (se requiere onnxruntime-web 1.30 o posterior para WebGPU).
- Despliegue con precisiones muy ligeras (desde 37 MB en `yd-q4sf16`) aptas para entornos con memoria reducida.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento: el modelo es especificamente de etiquetado de tokens.

## Casos de uso

- Post-procesado de transcripciones ASR: las transcripciones de Whisper o similares suelen carecer de puntuacion y mayusculas; el modelo anade ambos y segmenta en oraciones, con `q8` o `yd-q4xf16` para servicios de alta concurrencia.
- Restauracion de texto OCR: tras extraer texto de PDFs escaneados o imagenes, el modelo recompone limites de oracion y capitalizacion antes de indexar el contenido o alimentar un buscador.
- Normalizacion de texto para entrenamiento de otros modelos: corpus en minusculas y sin puntuar pueden restaurarse de forma masiva antes de construir datasets de preentrenamiento o fine-tuning.
- Filtrado y limpieza de datos en pipelines de ingesta: la tarea de token-classification permite aplicar el modelo a lotes grandes con `fp16` a ~2550 textos/s en GPU RTX 4070 Ti, reduciendo costes de normalizacion.
- Procesamiento en navegador sin servidor: con `onnxruntime-web/webgpu` o WASM y las variantes `yd-q4xf16`/`q8`, se puede ofrecer edicion de texto con puntuacion y capitalizacion en el cliente, evitando enviar datos a un backend.
- Sustitucion de los modelos de puntuacion y truecasing separados en un pipeline NLP: al resolver las tres tareas en un solo grafo, se reduce el numero de inferencias y la latencia total.
- Deteccion de limites de oracion para sistemas de traduccion o resumen: segmentar en oraciones antes de alimentar otro modelo evita truncados y mejora la coherencia.
- Despliegue en entornos embebidos o con NPU: la variante `int16` esta indicada para NPU, CPU, WebNN y WASM y puede integrarse en dispositivos con recursos limitados.

## Benchmarks y rendimiento

La model card reporta resultados de calidad (F1 de puntuacion en Fleurs) y de rendimiento por precision, medidos en una RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y un i7-8700K para CPU. No se publican resultados de MMLU, HumanEval, GSM8K ni de otras tareas generales.

| Precision | Tamano | Plataformas | fleurs-en punct_f1 | fleurs-fr punct_f1 | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|---|
| `fp32` | 233 MB | GPU, CPU, WebGPU, WASM | 74,90 % | 75,30 % | referencia | 1995,6 textos/s (GPU) | 373 MB |
| `fp16` | 117 MB | GPU, CPU, WebGPU, WASM | 74,90 % | 75,30 % | 1,000 | 2550,2 textos/s (GPU) | 325 MB |
| `int16` | 157 MB | NPU, CPU, WebNN, WASM | 74,68 % | 75,35 % | 0,994 | no disponible | no disponible |
| `q8` | 59 MB | CPU, WASM | 74,30 % | 74,95 % | 0,983 | 108,5 textos/s (CPU) | 77 MB |
| `yd-q4xf16` | 43 MB | GPU, CPU, WebGPU, WASM | 75,33 % | 75,12 % | 0,990 | 2427,6 textos/s (GPU) | 247 MB |
| `yd-q4sf16` | 37 MB | GPU, CPU, WebGPU, WASM | 74,84 % | 73,58 % | 0,984 | 2419,8 textos/s (GPU) | 241 MB |
| `mxfp4` | 86 MB | TensorRT, CPU | 75,44 % | 75,48 % | 0,981 | no disponible | no disponible |

Notas: la fidelidad es la similitud coseno de las salidas frente al grafo float32; la memoria es el consumo del proceso en carga ligera. La calidad de `mxfp4` se midio decodificando sus pesos a float16, ya que ONNX Runtime 1.29 no dispone de kernel nativo de FP4 en el equipo de pruebas.

## Requisitos de hardware

- VRAM/ memoria para inferencia: entre 37 MB (`yd-q4sf16`) y 233 MB (`fp32`) de pesos; consumo total del proceso de 77 MB (`q8`) hasta 373 MB (`fp32`) en carga ligera.
- GPU recomendadas: cualquiera compatible con CUDA dado el reducido tamano; los datos publicados corresponden a una NVIDIA RTX 4070 Ti (12 GB). Para `mxfp4` se recomienda hardware con computo FP4 (TensorRT).
- Cabe holgadamente en GPU consumer: si, incluidas GPUs de gama media y baja, porque el modelo completo en `fp32` ocupa 233 MB.
- CPU y navegador: soportado en CPU (`q8`, `fp32`, `fp16`), WASM y WebGPU; para WebGPU se requiere onnxruntime-web 1.30 o posterior.
- Opciones de despliegue: ONNX Runtime en Python, C++ y C#; `onnxruntime-web` con `executionProviders: ["webgpu"]` o WASM; TensorRT para la variante `mxfp4`.
- Latencia/throughput: 1995,6 textos/s en `fp32` GPU, 2550,2 textos/s en `fp16` GPU, 2427,6 textos/s en `yd-q4xf16` GPU, 2419,8 textos/s en `yd-q4sf16` GPU y 108,5 textos/s en `q8` CPU (medidos en RTX 4070 Ti e i7-8700K con ONNX Runtime 1.29); no se reportan latencias por texto individuales.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de terceros en la informacion disponible. La unica comparacion interna es entre las distintas precisiones del propio repositorio, detallada en la seccion de benchmarks. Como referencia de la categoria, el modelo base `1-800-BAD-CODE/punct_cap_seg_47_language` es el punto de partida pero no se aportan datos comparativos frente a otras alternativas de puntuacion y truecasing multilingue.

| Modelo | Parametros | Contexto | fleurs-en punct_f1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/punct_cap_seg_47_language-ONNX` | no disponible | no disponible | 74,90 % (`fp32`, `fp16`) | Apache-2.0 | Repositorio ONNX en Hugging Face (7 precisiones) |
| `1-800-BAD-CODE/punct_cap_seg_47_language` | no disponible | no disponible | no disponible | Apache-2.0 | Repositorio base en Hugging Face |
| Otras alternativas de puntuacion/truecasing multilingue | no disponible | no disponible | no disponible | no disponible | No evaluadas en la informacion disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al operar sobre 47 idiomas con datos presumiblemente desequilibrados, el rendimiento puede variar entre idiomas y la model card solo reporta F1 de puntuacion para ingles y frances.
- Riesgo de alucinacion: no aplica en el sentido generativo (es token-classification), pero pueden insertarse signos de puntuacion o mayusculas erroneas; conviene revisar en dominios muy especificos.
- Limitaciones de idioma: los 47 idiomas figuran en la etiqueta `language`, pero la evaluacion publicada solo cubre `fleurs-en` y `fleurs-fr`, sin resultados para el resto.
- Compatibilidad WebGPU: se necesita onnxruntime-web 1.30 o posterior; con la importacion simple `onnxruntime-web` las capas de 8 bits (`yd-q4xf16`, `yd-q4sf16`) no cargan y algunos grafos `fp16` producen salidas incorrectas.
- `mxfp4`: no hay kernel de computo FP4 en ONNX Runtime 1.29, por lo que la calidad se midio con pesos decodificados a float16 y no se dispone de velocidad ni memoria; requiere hardware/backend con soporte FP4 real (por ejemplo TensorRT).
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar el repositorio base para condiciones adicionales si existieran.
- Memoria del proceso: los datos de memoria corresponden a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime aumentan el consumo.
- Tamanos de precision: se eliminaron variantes que perdian calidad o no aportaban; conviene validar cada precision en el caso de uso concreto antes de fijarla en produccion.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/punct_cap_seg_47_language-ONNX
- Modelo base: https://huggingface.co/1-800-BAD-CODE/punct_cap_seg_47_language
