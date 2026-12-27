# Younicorn/opus-mt-id-en-ONNX

## Resumen

`Younicorn/opus-mt-id-en-ONNX` es una coleccion de grafos ONNX derivados del modelo de traduccion automatica `Helsinki-NLP/opus-mt-id-en` (familia OPUS-MT de Helsinki-NLP), publicada por el usuario Younicorn. El modelo realiza traduccion de indonesio (`id`) a ingles (`en`) y se distribuye en multiples precisiones numericas (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4) dentro de un mismo repositorio, con pesos externos adjuntos en ficheros `*.onnx_data`.

La relevancia del artefacto es de despliegue, no de investigacion: permite cargar directamente el traductor en cualquier programa con ONNX Runtime (Python, C++, C#, transformers.js), tanto en GPU CUDA y TensorRT como en CPU, NPU, WebNN y navegador mediante WebGPU o WASM. El autor publica metricas comparativas de tamano, fidelidad respecto al grafo float32 de referencia, velocidad y memoria medida en una RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29.

La arquitectura subyacente es la del modelo base: un transformer encoder-decoder de tipo Marian, del orden de decenas de millones de parametros (el grafo fp16 ocupa 202 MB), entrenado para traduccion bidireccional de pares de idiomas en el proyecto OPUS-MT. La longitud maxima de contexto, el numero exacto de parametros y los datos de entrenamiento no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Marian (derivado de Helsinki-NLP/opus-mt-id-en) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), int8 estatico (W8A8), q8 dinamico, yd-q4sf16 (4,5 bits de media, computo fp16), mxfp4 (4 bits en bloques de 32) |
| Idiomas soportados | indonesio (`id`), ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`), nomenclatura `onnx/{componente}_{precision}.onnx` |
| Libreria | `onnx` (ONNX Runtime 1.29 en las mediciones; 1.30 o superior para WebGPU) |
| Pipeline | translation |
| Tamano del repositorio | 2,2 GB |
| Modelo base | Helsinki-NLP/opus-mt-id-en |

## Arquitectura y entrenamiento

El modelo base es un sistema de traduccion neuronal de la familia OPUS-MT de Helsinki-NLP, con arquitectura Marian (transformer seq2seq con encoder y decoder y atencion cruzada). El repositorio no aporta detalles sobre dimensiones de capas, numero de cabezas, vocabulario ni prefijos de idioma. La conversión a ONNX separa los componentes en grafos independientes (`{componente}_{precision}.onnx`) con pesos externos, e incluye un decoder fusionado o su pareja dividida; el autor recomienda cargar una sola de las dos variantes.

No hay informacion sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO. El proceso de publicacion es exclusivamente de conversion y cuantizacion: los grafos float32 de referencia no se publican, pero sirven como patron de fidelidad. El autor indica que las variantes que perdian calidad o no aportaban mejora fueron descartadas y no aparecen listadas.

Innovaciones de despliegue destacables: la precision `yd-q4sf16` ("Youni Dynamic") usa 4,5 bits de media con computo en float16 (fidelidad 0,990 respecto a float32); `mxfp4` sigue el formato OCP Microscaling con bloques de 32 pesos y una escala compartida; `int16` combina activaciones de 16 bits con pesos de 8 bits (A16W8), orientado a NPU y WebNN.

Metricas del autor (RTX 4070 Ti con CUDA, i7-8700K en CPU, ONNX Runtime 1.29; fidelidad por similitud coseno frente al grafo float32):

| Precision | Tamano | Ejecuta en | Fidelidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 202 MB | GPU, CPU, WebGPU, WASM | 1,000 | 42,1 runs/s (GPU) | 1.245 MB |
| fp8 | 156 MB | TensorRT, CUDA | 0,998 | no medido | no medido |
| int16 | 409 MB | NPU, CPU, WebNN, WASM | 1,000 | no medido | no medido |
| int8 | 408 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,981 | 26,7 runs/s (CPU) | 688 MB |
| q8 | 102 MB | CPU, WASM | 0,991 | 20,3 runs/s | 307 MB |
| yd-q4sf16 | 152 MB | GPU, CPU, WASM | 0,990 | 40,3 runs/s (GPU) | 981 MB |
| mxfp4 | 138 MB | TensorRT, CPU | 0,979 | no medido | no medido |

## Capacidades

- Traduccion de texto de indonesio a ingles (`id` -> `en`) en pipeline de traduccion.
- Ejecucion en multiples backends y dispositivos: CUDA, TensorRT, CPU, NPU, WebNN, WASM y navegador.
- Despliegue en navegador: importar `onnxruntime-web/webgpu` (version 1.30 o superior) y crear la sesion con `executionProviders: ["webgpu"]`; WASM funciona desde cualquiera de los dos imports.
- Integracion nativa desde Python, C++, C# y transformers.js, al ser grafos ONNX con pesos externos.
- Seleccion de precision segun presupuesto de calidad, velocidad y memoria (desde 102 MB en `q8` hasta 409 MB en `int16`).
- No dispone de soporte de tool calling, modo de razonamiento, vision, audio ni capacidades de agente: el modelo base es un traductor seq2seq puro. No hay informacion sobre etiquetas think ni capacidades multilingues fuera del par `id`-`en`.

## Casos de uso

- Traduccion en tiempo real en aplicaciones web de mensajeria o foros: el grafo `q8` (102 MB, 20,3 runs/s en CPU) o `fp16` (202 MB, 42,1 runs/s en GPU) puede cargarse con transformers.js o onnxruntime-web para traducir mensajes de usuarios indonesios sin backend externo.
- Procesamiento por lotes en servidores sin GPU: la precision `int8` estatica o `q8` dinamica se ejecuta en CPU con ONNX Runtime y permite traducir grandes volumentos de documentos o registros en pipelines ETL.
- Despliegue en el borde (edge) y dispositivos con NPU: `int16` (A16W8, 409 MB) esta marcada por el autor para NPU, CPU, WebNN y WASM, lo que encaja en portatiles y dispositivos con aceleradores de IA.
- Traduccion integrada en aplicaciones de escritorio C++ o C#: los grafos ONNX con pesos externos se cargan con las API nativas de ONNX Runtime sin dependencias de Python.
- Servicio de traduccion de bajo consumo en contenedores ligeros: `yd-q4sf16` (152 MB, 40,3 runs/s en GPU, fidelidad 0,990) ofrece velocidad casi identica a `fp16` con un 25 % menos de memoria (981 MB frente a 1.245 MB).
- Evaluacion de fidelidad en despliegue: el autor publica la similitud coseno respecto al grafo float32, lo que permite al equipo elegir la precision mas agresiva que cumpla un umbral de calidad (por ejemplo, `q8` con 0,991 frente a `int8` con 0,981).
- Integracion con TensorRT para inferencia con FP8 o MXFP4 en GPUs que soporten esos formatos: `fp8` (W8A8, 156 MB) y `mxfp4` (138 MB) estan orientados a esas rutas, aunque el autor advierte que la calidad de `mxfp4` se midio decodificando los pesos a float16, no con kerneles FP4 nativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de traduccion (BLEU, chrF, MMLU, etc.) en la informacion disponible. Unicamente se ofrecen metricas de fidelidad de cuantizacion y rendimiento de ejecucion del autor:

| Metrica | Valor |
|---|---|
| Fidelidad `fp16` / `int16` (coseno vs float32) | 1,000 |
| Fidelidad `fp8` | 0,998 |
| Fidelidad `q8` | 0,991 |
| Fidelidad `yd-q4sf16` | 0,990 |
| Fidelidad `int8` | 0,981 |
| Fidelidad `mxfp4` (evaluada decodificando a float16) | 0,979 |
| Velocidad `fp16` en RTX 4070 Ti | 42,1 runs/s |
| Velocidad `yd-q4sf16` en RTX 4070 Ti | 40,3 runs/s |
| Velocidad `int8` en i7-8700K | 26,7 runs/s |
| Velocidad `q8` en i7-8700K | 20,3 runs/s |

## Requisitos de hardware

- VRAM o memoria del proceso, segun la tabla del autor: 307 MB (`q8`), 688 MB (`int8`), 981 MB (`yd-q4sf16`), 1.245 MB (`fp16`); `fp8`, `int16` y `mxfp4` no tienen medicion de memoria. El autor advierte que lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: el autor midio con una NVIDIA RTX 4070 Ti (12 GB); `fp8` requiere TensorRT o CUDA, y `mxfp4` esta pensado para GPUs que calculan FP4. No hay datos sobre A100, H100 ni otras arquitecturas.
- Cabe en GPU de consumo: si, cualquier GPU con al menos 2 GB libres permite `fp16` (1.245 MB de proceso) y `yd-q4sf16` (981 MB); la RTX 4070 Ti es el caso medido.
- Ejecucion en CPU: `int8`, `q8`, `int16` y `mxfp4` pueden correr en CPU; las mediciones se hicieron con un Intel i7-8700K.
- Opciones de despliegue: cualquier programa con ONNX Runtime (Python, C++, C#, transformers.js); TensorRT para `fp8` y `mxfp4`; onnxruntime-web 1.30 o superior para WebGPU; WASM para ejecucion en navegador.
- Latencia y throughput: 42,1 runs/s (fp16, GPU), 40,3 runs/s (yd-q4sf16, GPU), 26,7 runs/s (int8, CPU), 20,3 runs/s (q8, CPU). Un "run" se define como una llamada a todos los componentes sobre entradas grabadas; no hay datos de latencia por token.
- Aviso tecnico: en navegador, el import `onnxruntime-web` antiguo puede dar salidas incorrectas con algunos grafos `fp16`; usar `onnxruntime-web/webgpu` version 1.30 o superior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Younicorn/opus-mt-id-en-ONNX | no disponible (fp16: 202 MB) | no disponible | ONNX en 7 precisiones | Apache 2.0 | Hugging Face, 0 descargas, 0 likes | Multiples precisiones y metricas de despliegue |
| Helsinki-NLP/opus-mt-id-en | no disponible | no disponible | PyTorch (fine-tuning de Marian) | Apache 2.0 | Hugging Face | Modelo base; sin cuantizacion ONNX |
| Otros modelos de la familia OPUS-MT | no disponible | no disponible | PyTorch | Apache 2.0 | Hugging Face | Cobertura de pares de idiomas amplia; no se dispone de datos concretos en la informacion proporcionada |
| Otros modelos de traduccion id-en | no disponible | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- Solo traduce de indonesio a ingles: no es un modelo multilingue ni bidireccional.
- No hay benchmarks de calidad de traduccion publicados (BLEU, chrF) en la informacion disponible; solo metricas de fidelidad respecto al grafo float32.
- Riesgo de alucinacion y errores propios de un modelo seq2seq de traduccion, especialmente en entradas largas o ruidosas; no hay datos sobre manejo de frases fuera de dominio.
- Riesgo especifico de cuantizacion: `q8` pierde un 0,9 % de fidelidad coseno, `int8` un 1,9 % y `mxfp4` un 2,1 %; estas perdidas pueden traducirse en errores lexicos o gramaticales en produccion.
- `mxfp4` no se ha evaluado con kerneles FP4 nativos: el autor midio la calidad decodificando los pesos a float16, y no publica velocidad ni memoria porque ONNX Runtime 1.29 carece de kernel para ese formato en su maquina.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la fidelidad declarada sin reconstruirlos.
- En navegador, usar `onnxruntime-web/webgpu` 1.30 o superior; la importacion `onnxruntime-web` antigua puede producir salidas incorrectas en `fp16`.
- El repositorio tiene 2,2 GB por la acumulacion de precisiones; conviene descargar solo los ficheros de la precision necesaria (por ejemplo, el grafo fusionado o el par dividido, nunca ambos).
- Licencia Apache 2.0, igual que el modelo base: permite uso comercial, pero deben conservarse los avisos de licencia y atribucion.
- Segun los datos de la ficha de Hugging Face, el repositorio tiene 0 descargas y 0 likes, lo que indica que es un artefacto reciente y sin validacion comunitaria.
- No hay informacion sobre sesgos linguisticos, dominios cubiertos ni longitud maxima de secuencia; esto debe validarse antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/opus-mt-id-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-id-en
- Repositorio OPUS-MT de Helsinki-NLP: no disponible en la informacion proporcionada
- Paper o blog del autor de la cuantizacion: no disponible en la informacion proporcionada
- Demos o espacios: no disponible en la informacion proporcionada
