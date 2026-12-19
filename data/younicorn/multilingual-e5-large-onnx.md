# Younicorn/multilingual-e5-large-ONNX

## Resumen

`Younicorn/multilingual-e5-large-ONNX` es una redistribución en formato ONNX del modelo de embeddings multilingüe `intfloat/multilingual-e5-large`, publicado por el usuario Younicorn. El modelo original es un encoder basado en XLM-RoBERTa (560 millones de parámetros) diseñado para generar representaciones vectoriales de frases y pasajes en más de 90 idiomas, orientado a tareas de recuperación de información, similitud semántica y RAG.

El valor de este repositorio no está en el modelo en sí, sino en el empaquetado: ofrece todos los grafos ONNX en un único repositorio con múltiples precisiones (fp16, fp8, int16, q8, q4f16, mxfp4 y una cuantización dinámica propietaria llamada `yd-q4sf16`) junto con sus pesos externos. Esto permite ejecutar el modelo con ONNX Runtime en Python, C++, C#, navegador (WebGPU/WASM) o NPU sin depender de PyTorch.

Es relevante ahora porque facilita el despliegue de un encoder multilingüe de calidad probada en entornos de producción con requisitos estrictos de tamaño (desde 351 MB en `yd-q4sf16` hasta 1,3 GB en `int16`) y de latencia (más de 1.200 consultas por segundo en GPU con `fp16`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer) |
| Parametros totales | 560 millones (modelo base `intfloat/multilingual-e5-large`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | fp16, fp8 (W8A8 E4M3), int16 (A16W8), q8 (int8 dinamico), yd-q4sf16 (4,5 bits medios, computo fp16), q4f16 (pesos 4 bits, computo fp16), mxfp4 (floats de 4 bits en bloques de 32) |
| Idiomas soportados | Mas de 90 idiomas (af, am, ar, as, az, be, bg, bn, br, bs, ca, cs, cy, da, de, el, en, eo, es, et, eu, fa, fi, fr, fy, ga, gd, gl, gu, ha, he, hi, hr, hu, hy, id, is, it, ja, jv, ka, kk, km, kn, ko, ku, ky, la, lo, lt, lv, mg, mk, ml, mn, mr, ms, my, ne, nl, no, om, or, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, so, sq, sr, su, sv, sw, ta, te, th, tl, tr, ug, uk, ur, uz, vi, xh, yi, zh) |
| Licencia | MIT |
| Formato de pesos | ONNX (grafos `onnx/{component}_{precision}.onnx` con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es `intfloat/multilingual-e5-large`, un encoder XLM-RoBERTa de 24 capas y 560 millones de parámetros entrenado por Microsoft como parte de la familia E5 (EmbEddings from bidirEctional Encoder rEpresentations). Está optimizado para producir embeddings de frases y pasajes mediante prefijos instructivos (`query:` y `passage:`), y se evaluó en el benchmark MTEB. La model card del repositorio ONNX no aporta detalles adicionales sobre el dataset de entrenamiento, el número de tokens vistos ni si hubo etapas de ajuste con datos sintéticos o contrastivos.

La innovación de este repositorio es exclusivamente de despliegue: reexporta los pesos a ONNX Runtime con múltiples esquemas de cuantización y publica métricas de fidelidad (similitud coseno frente al grafo fp32 de referencia) y de rendimiento medidas en una RTX 4070 Ti de 12 GB con un Intel i7-8700K y ONNX Runtime 1.29. Las variantes que perdían calidad o no aportaban ganancia fueron descartadas. Los grafos fp32 de referencia no se publican.

## Capacidades

- Generación de embeddings de frases y pasajes para similitud semántica y recuperación de información.
- Recuperación bilingüe y multilingüe (evaluada en `retrieval bitext-fr-en` y `retrieval squad-en`).
- Soporte de más de 90 idiomas, incluyendo español, catalán, euskera y gallego.
- Compatible con la librería `sentence-transformers` y con `text-embeddings-inference` (TGI).
- Ejecución en navegador mediante `onnxruntime-web` 1.30 o superior (WebGPU y WASM).
- Ejecución en NPU, CPU y GPU a través de ONNX Runtime (CUDA, TensorRT, WebNN).
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.

## Casos de uso

- Búsqueda semántica multilingüe: indexar documentos en varios idiomas y recuperar los más relevantes para una consulta en cualquier otro idioma gracias a los más de 90 idiomas soportados y a los 512 tokens de contexto por fragmento.
- RAG en producción: generar embeddings de chunks de documentación para alimentar un sistema de recuperación aumentada; la variante `q8` (561 MB) o `yd-q4sf16` (351 MB) permite desplegarlo en servidores con poca memoria.
- Deduplicación de contenidos: calcular similitud coseno entre pares de textos para detectar duplicados o casi duplicados en corpus multilingües; el rendimiento superior a 1.200 consultas por segundo en GPU con `fp16` lo hace viable sobre volúmenes grandes.
- Clasificación zero-shot y clustering de textos: agrupar tickets de soporte, reseñas o noticias por temática usando los embeddings como entrada de un clasificador ligero o de un algoritmo de clustering.
- Búsqueda en el navegador: usar la variante `q4f16` o `yd-q4sf16` con `onnxruntime-web` y WebGPU para ofrecer búsqueda semántica local en aplicaciones web sin enviar datos al servidor.
- Filtrado de contenido y moderación: comparar mensajes de usuario contra una base de patrones conocidos mediante similitud vectorial, aprovechando el soporte multilingüe para cubrir comunidades en varios idiomas.
- Sistemas de recomendación basados en contenido: representar ítems (artículos, vídeos, productos) como vectores y recuperar los más similares a la historial del usuario.

## Benchmarks y rendimiento

El repositorio publica métricas de fidelidad (similitud coseno frente al grafo fp32) y de rendimiento por precisión, medidas en una RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Calidad (bitext-fr-en ndcg10) | Calidad (squad-en ndcg10) | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 1.118 MB | GPU, CPU, WebGPU, WASM | 99,88 % | 91,91 % | 1.245,7 queries/s (GPU) | 1.275 MB |
| fp8 | 561 MB | TensorRT, CUDA | 99,83 % | 91,50 % | 1.565,0 queries/s | 993 MB |
| int16 | 1.332 MB | NPU, CPU, WebNN, WASM | 99,83 % | 91,74 % | no disponible | no disponible |
| q8 | 561 MB | CPU, WASM | 99,66 % | 91,01 % | 17,5 queries/s | 329 MB |
| yd-q4sf16 | 351 MB | GPU, CPU, WebGPU, WASM | 99,71 % | 91,44 % | 1.354,9 queries/s (GPU) | 555 MB |
| q4f16 | 684 MB | GPU, CPU, WebGPU, WASM | 99,54 % | 91,23 % | 1.228,5 queries/s (GPU) | 873 MB |
| mxfp4 | 675 MB | TensorRT, CPU | 99,63 % | 90,91 % | no disponible | no disponible |

La velocidad y memoria de `fp8` corresponden a su ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`. La calidad de `mxfp4` se midió con los mismos pesos decodificados a float16, ya que ONNX Runtime 1.29 no dispone de kernel para cómputo de floats de 4 bits en la máquina de pruebas. No se publican resultados de MTEB ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 329 MB (`q8` en CPU) y 1.275 MB (`fp16` en GPU); la variante `yd-q4sf16` requiere 555 MB y `q4f16` 873 MB.
- GPU recomendadas: cualquier GPU con soporte CUDA para las variantes `fp16`, `fp8`, `q4f16` y `yd-q4sf16`; TensorRT es necesario para `fp8` y `mxfp4`. Las pruebas se realizaron en una RTX 4070 Ti de 12 GB.
- Cabe en cualquier GPU de consumo actual: incluso una GPU integrada o una RTX 3060 de 8 GB puede ejecutar las variantes cuantizadas sin problemas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebNN), `onnxruntime-web` 1.30+ para navegador (WebGPU y WASM), `text-embeddings-inference` (TGI) y `sentence-transformers`. No se mencionan vLLM, llama.cpp ni Ollama, que no son aplicables a un encoder ONNX.
- Latencia y throughput estimados: 1.245,7 queries/s en GPU con `fp16`, 1.565,0 queries/s con `fp8` en TensorRT, 1.354,9 queries/s con `yd-q4sf16` y 17,5 queries/s en CPU con `q8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/multilingual-e5-large-ONNX | 560 M | 512 tokens | Mas de 90 | MIT | ONNX (multiples precisiones) |
| intfloat/multilingual-e5-large | 560 M | 512 tokens | Mas de 90 | MIT | PyTorch (safetensors) |
| intfloat/multilingual-e5-base | 278 M | 512 tokens | Mas de 90 | MIT | PyTorch (safetensors) |
| BAAI/bge-m3 | 568 M | 8.192 tokens | Mas de 100 | MIT | PyTorch (safetensors) |

El repositorio ONNX ofrece las mismas capacidades que `intfloat/multilingual-e5-large` pero con despliegue agnóstico de framework y cuantizaciones listas para producción. Frente a `multilingual-e5-base` es el doble de grande pero con mayor calidad de recuperación; frente a `bge-m3` pierde en longitud de contexto (512 frente a 8.192 tokens) pero gana en facilidad de despliegue en navegador y en variedad de precisiones publicadas. No se dispone de comparativas de rendimiento directas entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce embeddings; no puede responder preguntas ni generar texto.
- Longitud de contexto limitada a 512 tokens por fragmento, lo que obliga a trocear documentos largos antes de indexarlos.
- Riesgo de alucinación no aplica en el sentido generativo, pero la similitud semántica puede devolver resultados espurios si los embeddings se usan sin umbral de corte.
- La cuantización `q8` en CPU reduce el rendimiento a 17,5 queries/s, insuficiente para cargas de alta concurrencia sin GPU.
- La variante `mxfp4` no tiene velocidad ni memoria medidas en la máquina de pruebas y requiere GPUs con cómputo FP4.
- En navegador, la variante `yd-q4sf16` y algunos grafos `fp16` requieren `onnxruntime-web` 1.30 o superior con el proveedor WebGPU; la importación antigua `onnxruntime-web` puede dar resultados incorrectos.
- La licencia MIT del modelo base se mantiene, pero el autor del repositorio ONNX no ofrece garantías adicionales sobre las cuantizaciones publicadas.
- Los grafos fp32 de referencia no se publican, por lo que no es posible reproducir las métricas de fidelidad sin reconstruirlos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/multilingual-e5-large-ONNX
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large
- Paper E5 (arXiv): https://arxiv.org/abs/2212.03533
- Documentación de ONNX Runtime: https://onnxruntime.ai/docs/
- Documentación de `onnxruntime-web`: https://onnxruntime.ai/docs/tutorials/web/
- Librería `sentence-transformers`: https://www.sbert.net/
