# Younicorn/mT5_multilingual_XLSum-ONNX

## Resumen

`Younicorn/mT5_multilingual_XLSum-ONNX` es una conversión a ONNX Runtime del modelo de sumarización multilingüe `csebuetnlp/mT5_multilingual_XLSum`, publicado por el usuario Younicorn. El modelo base es un fine-tuning de mT5 (transformer encoder-decoder) desarrollado por el equipo de csebuetnlp (BUET NLP) sobre el corpus XLSum, orientado a generar resúmenes de noticias en 45 idiomas, entre ellos el español.

La aportación del repo no es un modelo nuevo, sino un paquete de grafos ONNX cuantizados de precisión múltiple (fp16, fp8, int16, q4f16, mxfp4 y una cuantización dinámica propia denominada `yd-q4sf16`) pensado para poder ejecutar la sumarización tanto en GPUs de consumo, CPUs, NPUs como en navegador mediante WebGPU y WASM con `onnxruntime-web`.

Es relevante ahora porque reduce la barrera de despliegue del modelo: la versión fp16 ocupa 1.701 MB y la cuantizada `yd-q4sf16` 874 MB, con fidelidad de 0,994 respecto al grafo float32 original y velocidades de 0,71-0,72 artículos por segundo en una RTX 4070 Ti. El tamaño del repositorio (17,4 GB) refleja que contiene todas las variantes y pesos externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5, fine-tuning sobre corpus XLSum) |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base mT5_multilingual_XLSum es de la familia mT5) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q4f16 (4-bit + compute fp16), mxfp4 (MXFP4 bloques de 32), yd-q4sf16 (Youni Dynamic, 4,5 bits promedio, compute fp16) |
| Idiomas soportados | 45 idiomas declarados: am, ar, az, bn, my, zh, en, fr, gu, ha, hi, ig, id, ja, rn, ko, ky, mr, ne, om, ps, fa, pcm, pt, pa, ru, gd, sr, si, so, es, sw, ta, te, th, ti, tr, uk, ur, uz, vi, cy, yo |
| Licencia | `other` / "base-model-licence"; remite a la licencia de `csebuetnlp/mT5_multilingual_XLSum` |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Otra metadata relevante:

| Parametro | Valor |
|---|---|
| Libreria | onnx |
| Pipeline | summarization |
| Modelo base | `csebuetnlp/mT5_multilingual_XLSum` |
| Tamano del repositorio | 17,4 GB |
| Descargas | 127 |
| Likes | 0 |
| Fecha de creacion | 2026-12-12 |
| Ultima actualizacion | 2026-12-31 |

## Arquitectura y entrenamiento

El modelo base es mT5_multilingual_XLSum: un transformer encoder-decoder de la familia mT5, entrenado por csebuetnlp sobre el corpus XLSum (dataset de noticias con resúmenes profesionales en 45 idiomas). La información proporcionada no detalla el número de parámetros exactos, el número de tokens de entrenamiento, la composición completa del dataset ni si hubo RLHF/DPO. Tampoco se documentan innovaciones técnicas del entrenamiento original en la información disponible.

Lo específico de esta publicación es la conversión a ONNX y la cuantización. El autor publica grafos separados por componente y precisión (`onnx/{component}_{precision}.onnx` con pesos externos `*.onnx_data`), medidos en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29. Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas. Los grafos en float32 se usan como referencia de fidelidad (cosine similarity) pero no se publican.

Los detalles de cada variante según la model card:

| Precision | Tamano | Ejecuta en | Calidad (rougeL) | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| `fp16` | 1.701 MB | GPU, CPU, WebGPU, WASM | cnn-dailymail 21,07 % · orangesum 17,21 % | 1,000 | 0,62 art/s (GPU) | 2.087 MB |
| `fp8` | 1.278 MB | TensorRT, CUDA | No reportada | 0,998 | 0,6 art/s (ganancia sobre fp16 en TensorRT) | 1.525 MB |
| `int16` | 1.267 MB | NPU, CPU, WebNN, WASM | No reportada | 1,000 | No medida | No medida |
| `yd-q4sf16` | 874 MB | GPU, CPU, WebGPU, WASM | cnn-dailymail 21,58 % · orangesum 17,74 % | 0,994 | 0,72 art/s (GPU) | 1.213 MB |
| `q4f16` | 993 MB | GPU, CPU, WebGPU, WASM | cnn-dailymail 21,09 % · orangesum 18,22 % | 0,986 | 0,71 art/s (GPU) | 1.317 MB |
| `mxfp4` | 977 MB | TensorRT, CPU | cnn-dailymail 19,78 % · orangesum 17,40 % | 0,986 | No medida | No medida |

La variante `mxfp4` almacena los pesos como float de 4 bits en bloques de 32 con una escala compartida (OCP Microscaling); la calidad se midió decodificando los mismos pesos a float16 porque ONNX Runtime 1.29 no tiene kernels de cálculo FP4 en la máquina de pruebas.

## Capacidades

- Generacion de resumenes extractivos/abstractivos de articulos periodisticos en 45 idiomas, incluido el español.
- Sumarizacion multilingue de textos largos dentro de la longitud de contexto soportada por mT5.
- Ejecucion en multiples backends: GPU CUDA, TensorRT, CPU, NPU, WebNN, WebGPU y WASM.
- Soporte de WebGPU en navegador mediante `onnxruntime-web` 1.30 o superior, con el provider `executionProviders: ["webgpu"]`; el import plano `onnxruntime-web` mantiene el provider WebGPU antiguo y presenta problemas (las capas de 8 bits de `yd-q4sf16` no cargan y algunos grafos `fp16` dan salidas incorrectas).
- No se documentan capacidades de tool calling, function calling, agentes, multi-step reasoning, vision ni audio en la informacion disponible.
- El idioma de entrada y salida es configurable entre los 45 declarados; no hay un modo "thinking" documentado.

## Casos de uso

- Resumen automatico de boletines de noticias en español: el modelo genera un resumen por artículo y se puede integrar en un pipeline batch que procese feeds RSS y publique sumarios diarios, aprovechando la variante `yd-q4sf16` (874 MB) en una GPU consumer para no saturar memoria.
- Agregador de contenido multilingüe: para piezas de prensa en árabe, hindi o ruso más su resumen en el mismo idioma, generando fichas traducidas o índices por idioma, dado el soporte de 45 lenguas documentado.
- Inferencia en el navegador: despliegue de un resumidor que se ejecute íntegramente en el cliente con WebGPU vía `onnxruntime-web` 1.30+, evitando enviar el texto a servidores por privacidad. La variante `q4f16` (993 MB) o `yd-q4sf16` son las candidatas por tamaño y compatibilidad WASM/WebGPU.
- Servicio de resumen en servidor con pocos recursos: con la versión `int16` (1.267 MB) en CPU o NPU se cubre el backend sin GPU; útil para despliegues on-premise en entornos Windows/Linux con Intel de gama media.
- Alimentación de bases de conocimiento o motores de búsqueda: generar resúmenes cortos de cada documento en una colección interna para indexarlos como snippet; la ventaja es la fidelidad de 0,994-1,000 respecto al grafo fp32 en las variantes cuantizadas, evitando derivas de calidad frente al modelo original.
- Integración en pipelines de inferencia gestionados con ONNX Runtime en C++, C# o Python: el paquete entrega grafos por componente y precisión, de modo que un equipo puede seleccionar la variante según el hardware destino (CUDA, TensorRT, CPU, WebGPU) sin tener que exportar el modelo original.
- Despliegue de resumen multilingüe en dispositivos embebidos o NPU con la variante `int16` (activaciones int16, pesos int8), donde no hay GPU pero sí NPU o WebNN.

## Benchmarks y rendimiento

La model card no reporta MMLU, HumanEval ni GSM8K. Sí reporta rougeL sobre cnn-dailymail y orangesum, además de fidelidad coseno frente al grafo float32 y velocidad/memoria medidas en RTX 4070 Ti (12 GB) + i7-8700K con ONNX Runtime 1.29.

| Precision | rougeL cnn-dailymail (%) | rougeL orangesum (%) | Fidelidad (cos a fp32) | Velocidad (art/s, GPU) | Memoria (MB) |
|---|---|---|---|---|---|
| `fp16` | 21,07 | 17,21 | 1,000 | 0,62 | 2.087 |
| `fp8` | No reportado | No reportado | 0,998 | 0,6 (estimación con ganancia TensorRT) | 1.525 (estimación) |
| `int16` | No reportado | No reportado | 1,000 | No medida | No medida |
| `yd-q4sf16` | 21,58 | 17,74 | 0,994 | 0,72 | 1.213 |
| `q4f16` | 21,09 | 18,22 | 0,986 | 0,71 | 1.317 |
| `mxfp4` | 19,78 | 17,40 | 0,986 | No medida | No medida |

Nota de la model card: la velocidad y memoria de `fp8` son la ganancia sobre `fp16` en TensorRT aplicada a la fila `fp16`; no se midieron directamente en esa precisión. Los espacios vacíos corresponden a mediciones no realizadas por el autor en las condiciones de esa precisión.

## Requisitos de hardware

- Memoria por variante (lo que ocupa el proceso con carga ligera): 2.087 MB para `fp16`, 1.525 MB para `fp8`, 1.213 MB para `yd-q4sf16`, 1.317 MB para `q4f16`. Para `int16` y `mxfp4` no se reporta memoria. Un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendada por biblioteca de ejecución: `fp8` y `mxfp4` requieren TensorRT o CUDA con soporte de cálculo FP8/FP4; el resto funcionan en GPU con CUDA, CPU, WebGPU o WASM.
- Cabe en GPU de consumo: las mediciones se realizaron en una NVIDIA RTX 4070 Ti de 12 GB, con margen amplio para todas las variantes (la mayor, `fp16`, consume 2,0 GB aproximadamente). En GPUs de 4-8 GB las variantes cuantizadas (`yd-q4sf16`, `q4f16`, `mxfp4`) caben holgadamente.
- Backends de despliegue compatibles: ONNX Runtime (Python, C++, C#), ONNX Runtime Web (`onnxruntime-web` 1.30+ para WebGPU), TensorRT, WebNN, WASM.
- Rendimiento observado en RTX 4070 Ti: 0,62 artículos/s con `fp16`, 0,71 con `q4f16`, 0,72 con `yd-q4sf16`, ~0,6 con `fp8` (estimación). Para `int16` y `mxfp4` no hay datos de velocidad.
- En CPU no se reportan cifras de rendimiento; las variantes `int16` están diseñadas para NPU, CPU, WebNN y WASM, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `Younicorn/mT5_multilingual_XLSum-ONNX` | No disponible (base mT5) | No disponible | 45 | other (base-model-licence) | ONNX cuantizado (6 precisiones) | rougeL cnn-dailymail 21,07-21,58 %, orangesum 17,21-18,22 % |
| `csebuetnlp/mT5_multilingual_XLSum` | No disponible en la informacion proporcionada | No disponible | 45 | Ver licencia del modelo base | PyTorch/safetensors (no documentado) | Modelo original del que se deriva la conversión ONNX |
| Otras conversiones ONNX de modelos de sumarización multilingüe | No disponibles | No disponibles | No disponibles | No disponibles | ONNX | No disponibles en la informacion proporcionada |

No se dispone de comparativas de rendimiento frente a otras alternativas (por ejemplo otros modelos de sumarización multilingüe) en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión del modelo base, no un modelo nuevo: hereda sesgos y limitaciones de `csebuetnlp/mT5_multilingual_XLSum` y del corpus XLSum (sesgo hacia noticias en inglés y hacia el estilo periodístico del dataset).
- Riesgo de alucinación en resúmenes generativos; los rougeL reportados (21-22 % en cnn-dailymail y 17-18 % en orangesum) indican calidad moderada y no garantizan fidelidad factual a la fuente.
- La model card no reporta longitud máxima de contexto ni parámetros totales; hay que consultarlos en el modelo base.
- La licencia es `other` con identificador `base-model-licence` que remite a la ficha de `csebuetnlp/mT5_multilingual_XLSum`. Las condiciones de uso comercial dependen de esa licencia y no se detallan en la información disponible.
- El repositorio ocupa 17,4 GB por incluir todas las precisiones; conviene descargar solo los ficheros de la variante elegida.
- `mxfp4` no se midió en ejecución con kernels FP4 en la máquina de pruebas de ONNX Runtime 1.29; la calidad indicada es la de los pesos decodificados a fp16. En producción requiere GPUs con soporte de cálculo FP4.
- `fp8` solo se ejecuta en TensorRT y CUDA; `int16` está orientado a NPU, CPU, WebNN y WASM, con medidas de velocidad y memoria no realizadas por el autor.
- En navegador, hay que usar `onnxruntime-web` 1.30 o superior con el import `onnxruntime-web/webgpu`; el import antiguo presenta fallos (capas de 8 bits no cargan en `yd-q4sf16`, salidas erróneas en algunos grafos `fp16`).
- Los grafos float32 de referencia no están publicados, por lo que no se puede reproducir la fidelidad coseno sin regenerarlos.
- La ficha del repositorio registra 127 descargas y 0 likes, cifras muy bajas que indican poca validación comunitaria.
- No hay validación documentada en idiomas específicos distintos del inglés (cnn-dailymail y orangesum están en inglés), de modo que la calidad en español u otros idiomas de la lista no está cuantificada en la información disponible.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/mT5_multilingual_XLSum-ONNX
- Modelo base: https://huggingface.co/csebuetnlp/mT5_multilingual_XLSum
- Licencia referenciada: https://huggingface.co/csebuetnlp/mT5_multilingual_XLSum
- ONNX Runtime Web (WebGPU requiere 1.30+): no se proporciona URL en la información disponible; el import indicado en la model card es `onnxruntime-web/webgpu`.
