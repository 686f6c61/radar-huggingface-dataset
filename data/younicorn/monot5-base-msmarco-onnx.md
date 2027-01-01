# Younicorn/monot5-base-msmarco-ONNX

## Resumen

`Younicorn/monot5-base-msmarco-ONNX` es una conversion a ONNX del modelo de reranking `castorini/monot5-base-msmarco`, un T5-base (encoder-decoder, ~220 millones de parametros) ajustado sobre MS MARCO para puntuar la relevancia de documentos respecto a una consulta. El modelo original es ampliamente usado como segunda fase en pipelines de recuperacion de informacion (BM25 + reranker), y esta version empaqueta los grafos ONNX en nueve precisiones distintas en un unico repositorio.

El aporte de esta publicacion es la distribucion (no el entrenamiento): ofrece variantes cuantizadas desde `fp16` (772 MB) hasta `q4f16` (182 MB) o `mxfp4` (317 MB), con fidelidad medida frente al grafo float32 de referencia (coseno entre 0,973 y 1,000) y NDCG@10 sobre SQuAD-en entre 95,22 % y 95,99 %. Esto permite ejecutar el reranker en GPU de consumo, CPU, NPU y navegador (WebGPU/WASM) con ONNX Runtime 1.30 o superior.

Es relevante ahora porque facilita desplegar reranking de buena calidad en entornos sin infraestructura GPU dedicada, incluidos clientes web, y porque documenta de forma explicita el compromiso entre tamano, velocidad, memoria y calidad de cada precision. El repositorio ocupa 3,4 GB y acumula 109 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (transformer encoder-decoder), exportado a grafos ONNX |
| Parametros totales | ~220 millones (modelo base T5-base; no indicado explicitamente en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base T5 se entrena habitualmente con 512 tokens, pero la ficha no lo especifica) |
| Tipos de cuantizacion | fp16, q8f16, fp8 (E4M3, W8A8), int16 (A16W8), q8 (int8 dinamico), yd-q4sbf16 (Youni Dynamic, 4,5 bits), q4bf16, q4f16, mxfp4 (bloques de 32) |
| Idiomas soportados | no disponible en la ficha (el modelo base esta orientado a ingles, MS MARCO) |
| Licencia | "other" (base-model-licence, heredada de `castorini/monot5-base-msmarco`) |
| Formato de pesos | ONNX (pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es `castorini/monot5-base-msmarco`, un T5-base ajustado como modelo de ranking punto a punto: recibe una consulta y un documento y genera una puntuacion de relevancia. Esta publicacion no entrena nada nuevo: exporta el modelo a ONNX en varias precisiones, con un grafo float32 interno de referencia (no publicado) del que derivan todas las variantes.

Las cuantizaciones documentadas incluyen: `fp16` (pesos y computo float16), `q8f16` (pesos de 8 bits, computo float16), `fp8` (pesos y activaciones FP8 E4M3, W8A8), `int16` (activaciones int16, pesos int8, A16W8), `q8` (int8 dinamico en pesos y activaciones), `yd-q4sbf16` ("Youni Dynamic", 4,5 bits de media con computo bfloat16), `q4bf16` y `q4f16` (pesos de 4 bits), y `mxfp4` (flotantes de 4 bits en bloques de 32 con una escala compartida, formato OCP Microscaling). Las variantes que perdian calidad o no aportaban ganancia fueron eliminadas. Para `fp8` no existe `encoder_model`: debe usarse el de `fp16`.

## Capacidades

- Reranking de documentos para busqueda: puntua pares consulta-documento en pipeline `text-ranking`.
- Integracion directa en ONNX Runtime desde Python, C++, C#, transformers.js y onnxruntime-web.
- Ejecucion en multiples backends segun la precision: GPU (CUDA, TensorRT), CPU, NPU, WebNN, WebGPU y WASM.
- Ejecucion en navegador con WebGPU (`onnxruntime-web/webgpu` 1.30+) o WASM.
- Empaquetado multi-precision en un solo repositorio con pesos externos junto a cada grafo.
- No soporta generacion libre, tool calling, agentes, vision ni audio: es un modelo de ranking.

## Casos de uso

- Segunda fase de motores de busqueda (recuperacion + reranking): tras una recuperacion BM25 o densa, reordenar los 50-100 candidatos con la variante `q8f16` o `q4f16` sin depender de una GPU grande.
- Busqueda dentro de aplicaciones web en el cliente: usar `q4f16` o `q8` con onnxruntime-web (WebGPU/WASM) para reranking local sin enviar consultas a un servidor.
- Reranking en servidores CPU: la variante `q8` (273 MB) ocupa 291 MB en proceso y funciona en CPU/WASM, adecuada para entornos con recursos limitados aunque a ~0,25 queries/s.
- Busqueda empresarial interna sobre corpus moderados: desplegar `fp16` (772 MB) en una GPU de 12 GB como la RTX 4070 Ti documentada, con ~10 queries/s.
- Servicios de alta eficiencia con TensorRT: usar `fp8` (206 MB, 10,3 queries/s en las condiciones medidas) en GPUs compatibles con TensorRT y CUDA.
- Despliegue en dispositivos edge con NPU: la variante `int16` (275 MB, A16W8) esta pensada para NPU, CPU, WebNN y WASM.
- Evaluacion rapida de hipotesis de ranking en portatiles: `yd-q4sbf16` (183 MB, fidelidad 0,987) permite probar pipelines de recuperacion en una GPU de consumo sin sacrificar calidad apreciable (NDCG@10 95,22 % frente a 95,74 % de `fp16`).

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (reranking squad-en, NDCG@10; fidelidad = similitud coseno frente al grafo float32; medidos en una NVIDIA RTX 4070 Ti 12 GB e Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Ejecuta en | NDCG@10 | Fidelidad | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 772 MB | GPU, CPU, WebGPU, WASM | 95,74 % | 1,000 | 9,9 q/s (GPU) | 1.539 MB |
| q8f16 | 340 MB | GPU, CPU, WASM | 95,74 % | 1,000 | 9,8 q/s (GPU) | 1.139 MB |
| fp8 | 206 MB | TensorRT, CUDA | no disponible | 1,000 | 10,3 q/s | 1.241 MB |
| int16 | 275 MB | NPU, CPU, WebNN, WASM | 95,92 % | 1,000 | no disponible | no disponible |
| q8 | 273 MB | CPU, WASM | 95,99 % | 0,989 | 0,25 q/s | 291 MB |
| yd-q4sbf16 | 183 MB | CUDA | 95,22 % | 0,987 | 10,0 q/s | 901 MB |
| q4bf16 | 225 MB | CUDA | 95,59 % | 0,984 | 10,0 q/s | 941 MB |
| q4f16 | 182 MB | GPU, CPU, WebGPU, WASM | 95,59 % | 0,984 | 9,5 q/s (GPU) | 947 MB |
| mxfp4 | 317 MB | TensorRT, CPU | 95,71 % | 0,973 | no disponible | no disponible |

Notas: la velocidad y memoria de `fp8` corresponden a la ganancia sobre `fp16` en TensorRT aplicada a la fila `fp16`. `mxfp4` se evaluo decodificando sus pesos a float16 porque ONNX Runtime 1.29 no dispone de kernel para computar FP4 en la maquina de pruebas, por lo que no hay datos de velocidad ni memoria. No hay resultados de benchmarks generales (MMLU, HumanEval, GSM8K) porque no aplican a un modelo de ranking.

## Requisitos de hardware

- VRAM/memoria en proceso segun variante (medido en carga ligera): de 291 MB (`q8`) a 1.539 MB (`fp16`). Un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementa el consumo.
- GPU recomendadas: RTX 4070 Ti (12 GB) como referencia medida; cualquier GPU con CUDA 12+ para `yd-q4sbf16`, `q4bf16`, `q4f16` y `fp16`; TensorRT para `fp8` y `mxfp4`.
- Cabe en cualquier GPU de consumo: la variante mas grande (`fp16`, 772 MB de pesos) entra holgadamente en tarjetas de 4 GB o mas.
- CPU y navegador: `q8f16`, `q8`, `q4f16`, `fp16` e `int16` incluyen soporte WASM; WebGPU disponible para `fp16`, `q8f16` y `q4f16` con onnxruntime-web 1.30+.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web (WebGPU/WASM), TensorRT (para `fp8`/`mxfp4`). No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI.
- Latencia/throughput medidos: ~9,5-10,3 queries/s en GPU para las variantes de 4 a 16 bits, 0,25 queries/s para `q8` en CPU.

## Comparativa con modelos similares

La ficha no proporciona datos de modelos comparables. Comparacion orientativa con el modelo base en float32 (no publicado como grafo, pero es la referencia):

| Modelo | Parametros | Formato | Licencia | Disponibilidad | Calidad de referencia |
|---|---|---|---|---|---|
| Younicorn/monot5-base-msmarco-ONNX (fp16) | ~220 M | ONNX | other (base-model-licence) | Hugging Face | NDCG@10 95,74 % (squad-en), fidelidad 1,000 |
| castorini/monot5-base-msmarco | ~220 M | PyTorch | licence del modelo base | Hugging Face | no disponible en esta ficha |
| Alternativas ONNX de rerankers (p. ej. bge-reranker, cross-encoders) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo de ranking, no un generador: no debe usarse para tareas de generacion libre, chat, codigo o agentes.
- Entrenado sobre MS MARCO (ingles); el rendimiento fuera de ingles no esta documentado y previsiblemente sera pobre. Idiomas soportados: no disponible.
- Riesgo de alucinacion bajo en el sentido generativo, pero un reranker puede puntuar alto documentos incorrectos si se le presentan sesgos o dominios fuera de distribucion.
- Licencia "other" heredada del modelo base (`castorini/monot5-base-msmarco`): revisar las condiciones antes de uso comercial.
- La variante `fp8` no incluye `encoder_model`: hay que mezclar el encoder de `fp16` o fallara.
- `mxfp4` no tiene velocidad/memoria medidas y requiere GPUs con computo FP4 o decodificacion a float16.
- WebGPU: la importacion simple de onnxruntime-web usa el proveedor antiguo, con el que algunos grafos `fp16` dan salidas incorrectas; es necesario `onnxruntime-web/webgpu` 1.30+.
- Las cifras de velocidad y memoria son de carga ligera y en un hardware concreto (RTX 4070 Ti, i7-8700K); lotes mayores cambian el consumo.
- Los grafos float32 de referencia no se publican, por lo que no es posible verificar la fidelidad original de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/monot5-base-msmarco-ONNX
- Modelo base: https://huggingface.co/castorini/monot5-base-msmarco
- Licencia del modelo base: https://huggingface.co/castorini/monot5-base-msmarco
