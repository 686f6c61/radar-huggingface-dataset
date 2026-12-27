# Younicorn/opus-mt-ru-en-ONNX

## Resumen

`Younicorn/opus-mt-ru-en-ONNX` es la exportación a formato ONNX del modelo de traducción automática neuronal `Helsinki-NLP/opus-mt-ru-en`, desarrollado originalmente por el grupo de investigación NLP de la Universidad de Helsinki dentro del proyecto OPUS. El modelo traduce texto del ruso al inglés y está pensado para su integración directa en aplicaciones mediante ONNX Runtime, sin depender de frameworks como PyTorch o TensorFlow.

La ficha destaca por publicar en un único repositorio múltiples precisiones del mismo grafo (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4), lo que permite elegir el equilibrio entre tamaño, calidad y velocidad en función del hardware objetivo: GPU, CPU, NPU o navegador (WebGPU y WASM). El repositorio ocupa 2,4 GB en total, con variantes individuales que van desde los 110 MB de `q8` hasta los 456 MB de `int16` o `int8`.

Es relevante ahora porque facilita el despliegue de traducción ru-en en entornos sin GPU de alta gama, incluidos navegadores y dispositivos con NPU, manteniendo una fidelidad declarada frente al grafo float32 de referencia de entre 0,937 y 1,000 según la cuantización. La arquitectura subyacente es Marian NMT, un transformer encoder-decoder originalmente entrenado por Helsinki-NLP con licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian NMT (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8 estatico), q8 (int8 dinamico), yd-q4sf16 (media 4,5 bits, computo fp16), mxfp4 (4-bit float en bloques de 32) |
| Idiomas soportados | ru, en |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de la familia Marian, la arquitectura de traducción neuronal desarrollada por la Universidad de Helsinki. La exportación a ONNX reorganiza los grafos en ficheros denominados `onnx/{component}_{precision}.onnx` junto a sus pesos externos `*.onnx_data`, de modo que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlos directamente. No se publican los grafos float32 originales, que se usan como referencia para medir la fidelidad de las variantes cuantizadas.

No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de RLHF o DPO en la información disponible. El proyecto OPUS del modelo base se asocia clásicamente al corpus paralelo Opus; sin embargo, los detalles concretos de entrenamiento no figuran en la documentación consultada. La innovación técnica destacable de esta ficha es la variedad de precisiones publicadas, en particular `yd-q4sf16` (denominado Youni Dynamic, con 4,5 bits de media y cómputo en float16) y `mxfp4` (pesos en formato OCP Microscaling FP4 en bloques de 32), orientadas a explotar aceleradores que ejecutan FP4 de forma nativa.

## Capacidades

- Traducción de texto del ruso al inglés, tarea principal del modelo.
- Ejecución mediante ONNX Runtime en Python, C++, C#, JavaScript/TypeScript y entornos web.
- Despliegue en GPU (CUDA/WebGPU), CPU, NPU y WebNN/WASM según la precisión elegida.
- Compatibilidad con WebGPU en navegador a partir de onnxruntime-web 1.30.
- Soporte de cuantizaciones para dispositivos sin GPU dedicada, incluidos chips con NPU.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada a un único par de idiomas (ru-en).

## Casos de uso

- Traducción de contenido periodístico o documental ruso a inglés en un back-office: el modelo procesa párrafos de forma independiente con una fidelidad muy alta frente al float32 (fp16, int16 e int8 superan 0,98), adecuada para traducciones de referencia que luego revisa un editor humano.
- Procesamiento de grandes lotes de texto en CPU: la variante `q8` ocupa 110 MB y alcanza 18,2 ejecuciones por segundo en el procesador de pruebas (Intel i7-8700K), lo que permite montar un servicio de traducción batch sin GPU.
- Traducción en el navegador: con `onnxruntime-web` 1.30 o posterior y el proveedor WebGPU, la precisión `fp16` (218 MB, 39,0 ejecuciones por segundo en GPU) permite traducir texto de usuario sin enviar datos a servidores externos ni pagar coste de red.
- Integración en aplicaciones de escritorio o móviles (C#, C++) que necesiten un motor de traducción embebido: las precisiones `int8` o `int16` se ejecutan en NPU y CPU con un consumo de memoria de proceso de 767 MB en el caso de `int8`.
- Enriquecimiento de pipelines de extracción de información sobre fuentes rusas: el modelo puede traducir titulares y resúmenes a inglés antes de aplicar clasificadores, embeddings o un LLM en inglés, reduciendo la necesidad de modelos multilingües más costosos.
- Sistemas de traducción de bajo consumo con aceleración FP4: la variante `mxfp4` (154 MB) está pensada para GPUs que computan FP4 de forma nativa y reduce el tamaño de pesos a bloques de 32 con una escala compartida.
- Prototipado rápido en entornos de desarrollo: el repositorio contiene todas las precisiones bajo la misma estructura `onnx/{component}_{precision}.onnx`, lo que permite conmutar entre `fp16`, `int8` y `q8` cambiando el fichero cargado, útil para pruebas de calidad y latencia en distintos equipos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La documentación del modelo incluye una tabla propia de calidad (similitud coseno frente al grafo float32), velocidad y memoria por precisión, medida en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Fidelidad (coseno a fp32) | Velocidad | Memoria de proceso |
|---|---|---|---|---|---|
| fp16 | 218 MB | GPU, CPU, WebGPU, WASM | 1,000 | 39,0 ejec/s (GPU) | 1.427 MB |
| fp8 | 168 MB | TensorRT, CUDA | 0,993 | no disponible | no disponible |
| int16 | 456 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| int8 | 456 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,984 | 22,4 ejec/s (CPU) | 767 MB |
| q8 | 110 MB | CPU, WASM | 0,971 | 18,2 ejec/s | 341 MB |
| yd-q4sf16 | 177 MB | GPU, CPU, WASM | 0,953 | 38,9 ejec/s (GPU) | 1.105 MB |
| mxfp4 | 154 MB | TensorRT, CPU | 0,937 | no disponible | no disponible |

La nota del autor indica que una "ejecución" corresponde a una llamada a todos los componentes con entradas grabadas, y que las celdas vacías no se midieron en las condiciones propias de esa precisión. Los datos permiten comparar variantes dentro de este mismo modelo pero no equivalen a métricas de traducción como BLEU o COMET, que no se han publicado.

## Requisitos de hardware

- VRAM/memoria estimada: entre 341 MB de memoria de proceso (`q8` en CPU) y 1.427 MB (`fp16` en GPU), según la precisión elegida y con carga ligera.
- GPU recomendadas: RTX 4070 Ti (usada como referencia por el autor) o superior con CUDA; para `fp8` se recomienda TensorRT o CUDA; para `mxfp4` se recomienda una GPU con soporte nativo de FP4.
- Cabe en GPU de consumo: si, la referencia la fija una RTX 4070 Ti de 12 GB; en tarjetas de gama media o inferior no hay datos medidos en la información disponible.
- En CPU: soportadas `fp16`, `int16`, `int8`, `q8` y `mxfp4` según la tabla del autor; el equipo de referencia es un Intel i7-8700K.
- En navegador: WebGPU (requiere `onnxruntime-web` 1.30 o posterior, importando `onnxruntime-web/webgpu`) y WASM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, JavaScript), transformers.js, TensorRT, WebNN.
- Latencia y throughput: 39,0 ejecuciones/s en GPU con `fp16`, 38,9 ejecuciones/s en GPU con `yd-q4sf16`, 22,4 ejecuciones/s en CPU con `int8` y 18,2 ejecuciones/s en CPU con `q8`.
- Nota sobre `mxfp4`: ONNX Runtime 1.29 no dispone de kernel para computar float de 4 bits en el equipo de pruebas; la calidad se midió con los pesos decodificados a float16, y no se ofrecen cifras de velocidad ni de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado (fidelidad a fp32) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt-ru-en-ONNX | no disponible | no disponible | 0,937 - 1,000 según precision | cc-by-4.0 | ONNX, 7 precisiones |
| Helsinki-NLP/opus-mt-ru-en | no disponible | no disponible | no disponible | cc-by-4.0 | PyTorch/safetensors (formato original) |
| Otras variantes ONNX del mismo modelo base | no disponible | no disponible | no disponible | cc-by-4.0 | no disponible |

El modelo base `Helsinki-NLP/opus-mt-ru-en` es el equivalente directo: comparte arquitectura, tarea y licencia, pero la versión de Younicorn añade formatos cuantizados y grafos optimizados para ONNX Runtime. No se ha localizado en la información proporcionada ningún otro modelo de traducción ru-en comparable en tamaños y precisiones.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo ni datos sobre la composición del corpus de entrenamiento en la información disponible.
- Riesgo de alucinación: en el contexto de la traducción automática, el modelo puede introducir errores léxicos o gramaticales no presentes en el texto original; no se cuantifica la tasa de error en la documentación consultada.
- Idiomas: solo se soporta el par ru-en; no se contempla traducción inversa ni otros idiomas.
- Licencia: CC-BY-4.0, heredada del modelo base de Helsinki-NLP; permite uso comercial siempre que se cite la autoría.
- Advertencia técnica: en navegador, las versiones de `onnxruntime-web` anteriores a 1.30 mantienen el viejo proveedor de WebGPU y algunos grafos `fp16` pueden producir salidas incorrectas.
- `mxfp4`: aunque se incluye en el repositorio, en ONNX Runtime 1.29 no se ejecuta de forma nativa; los valores de calidad corresponden a los pesos decodificados a float16.
- Los grafos float32 de referencia no se publican, por lo que la fidelidad se mide frente a una referencia no accesible públicamente.
- Metodología de medición: las cifras de velocidad y memoria corresponden a un único equipo de pruebas (RTX 4070 Ti + Intel i7-8700K) y a una carga ligera; a mayor tamaño de lote o con el pool de memoria por defecto de ONNX Runtime el consumo aumenta.
- Repositorio muy reciente y sin adopción (0 descargas, 0 likes en la fecha de consulta) y sin validación por la comunidad; conviene verificar en producción antes de desplegarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-ru-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ru-en
- Proyecto OPUS (Universidad de Helsinki): no disponible en la información proporcionada
- Documentación de ONNX Runtime: no disponible en la información proporcionada
- Versiones de onnxruntime-web (1.30 o posterior): no disponible en la información proporcionada
