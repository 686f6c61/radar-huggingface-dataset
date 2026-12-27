# Younicorn/ettin-reranker-32m-v1-ONNX

## Resumen

Ettin-reranker-32m-v1-ONNX es la version en formato ONNX del cross-encoder de reordenamiento (reranker) cross-encoder/ettin-reranker-32m-v1, publicada por el usuario Younicorn. Se trata de un modelo pequeno de 32 millones de parametros basado en arquitectura ModernBERT que puntua pares consulta-documento, una tarea clasica de segunda etapa en pipelines de recuperacion de informacion (RAG, busqueda semantica y sistemas de ranking).

El repositorio empaqueta en un unico lugar ocho precisiones numericas (fp32, fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4), con grafos ONNX y pesos externos (`*.onnx_data`), pensadas para ejecutarse en ONNX Runtime desde Python, C++, C#, transformers.js o el navegador (WebGPU y WASM con onnxruntime-web 1.30 o superior). La motivacion principal es ofrecer un abanico de compromisos entre tamano (de 128 MB en fp32 a 20 MB en yd-q4sf16), velocidad y fidelidad respecto al grafo float32 de referencia.

Es relevante en el momento actual porque reduce una tarea de reranking de 32M a una escala que cabe trivialmente en CPU, GPU consumer e incluso navegador, manteniendo en el conjunto squad-en unos valores de ndcg10 entre 95,34 % y 96,22 % segun precision, practicamente identicos al float32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (cross-encoder, text-ranking) |
| Parametros totales | 32M (segun denominacion del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | fp32, fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8 estatico), q8 (int8 dinamico), yd-q4sf16 (4,5 bits de media, computo fp16), mxfp4 (4 bits, bloques de 32) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (grafo `.onnx` con pesos externos `.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es un cross-encoder basado en ModernBERT de 32M de parametros, reentrenado para la tarea de reordenamiento de documentos (pipeline `text-ranking`). Los metadatos del repositorio indican una funcion de perdida MSELoss y un tamano de conjunto de datos de 143.393.475 ejemplos, pero la composicion exacta del dataset, el numero de tokens o el procedimiento de entrenamiento (por ejemplo, si hubo RLHF/DPO) no estan documentados en la informacion disponible. El autor del derivado ONNX unicamente expone el grafo convertido y sus precisiones; no introduce cambios arquitectonicos.

La innovacion tecnica del repositorio reside en la conversion a ONNX con grafo de referencia en float32 y ocho precisiones derivadas almacenadas de forma consistente (`onnx/{component}_{precision}.onnx`), ademas de la precision personalizada `yd-q4sf16` (Youni Dynamic, 4,5 bits de media con computo en fp16) y `mxfp4` (OCP Microscaling, bloques de 32). Las variantes que perdian calidad o no aportaban mejora fueron descartadas por el autor, y las mediciones de fidelidad y rendimiento se realizaron sobre una RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29.

## Capacidades

- Reranking de pares consulta-documento en ingles (cross-encoder puntuando la relevancia).
- Integracion directa con text-embeddings-inference (TEI) y servicios compatibles con `endpoints_compatible`.
- Ejecucion multiplataforma via ONNX Runtime en Python, C++, C# y transformers.js.
- Ejecucion en navegador con onnxruntime-web >= 1.30 (proveedores WebGPU y WASM).
- Variantes optimizadas para distintos backends: TensorRT/CUDA (fp8, mxfp4), NPU/WebNN/WASM (int16, int8), CPU/WASM (q8) y GPU/CPU/WebGPU/WASM (fp32, fp16, yd-q4sf16).
- Compromisos controlados entre tamano, latencia y fidelidad respecto a float32 (fidelidad int8 medida: 0,967; ndcg10 en squad-en entre 95,34 % y 96,22 %).
- No se documentan en la informacion disponible capacidades multilingues, tool calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- Reranking en pipelines RAG: colocar el cross-encoder como segunda etapa tras un retriever bi-encoder; con 32M de parametros y 20-128 MB por archivo, se puede servir en CPU o GPU compartida manteniendo la calidad casi identica al fp32.
- Busqueda empresarial en navegador: desplegar `q8` o `yd-q4sf16` con onnxruntime-web y WebGPU/WASM para reordenar resultados de busqueda localmente sin enviar consultas ni documentos al servidor.
- Busqueda semantica de bajo coste en microservicios: usar `int8` (W8A8) o `q8` en CPU para reordenar los top-k de un retriever en un servicio Python/C++ con presupuesto de memoria <100 MB por proceso.
- Filtrado de candidatos en motores de recomendacion de contenido: puntuar titulares/resumenes frente a una consulta o perfil en tiempo real; la variante `yd-q4sf16` (20 MB) permite multiples instancias por GPU en tareas de alta concurrencia.
- Pipeline de CI/CD con acabado en TensorRT: desplegar `fp8` (33 MB) en servidores con TensorRT/CUDA para alcanzar ~250 runs/s por GPU en el benchmark del autor y destilacion de resultados en tareas de evaluacion offline.
- Prototipado docente o de investigacion: comparar precisiones (fp32 vs fp16 vs int8 vs q8 vs xfp4) sobre el mismo modelo controlando fidelidad y latencia, usando el grafo float32 de referencia publicado.
- Aplicaciones edge o embebidas: ejecutar `int16` (A16W8) o `int8` sobre NPU o WASM/WebNN para reordenar resultados locales en dispositivos con recursos limitados.
- Despliegue como endpoint compatible: publicarlo en servidores compatibles con TEI/endpoints dado que el repositorio lleva el tag `endpoints_compatible` y el pipeline `text-ranking`.

## Benchmarks y rendimiento

Los datos siguientes provienen de las mediciones del autor del repositorio (RTX 4070 Ti 12 GB + Intel i7-8700K, ONNX Runtime 1.29). La metrica principal es ndcg10 en el conjunto squad-en (en fp32 se reporta 95,96 %). La fidelidad de int8 se midio como similitud coseno frente al grafo float32 (0,967). La velocidad se expresa en "runs/s", donde un "run" es una llamada de todos los componentes sobre entradas grabadas.

| Precision | Tamano | Entorno | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 128 MB | GPU/CPU/WebGPU/WASM | ndcg10 squad-en 95,96 % | 146,9 runs/s (GPU) | 335 MB |
| fp16 | 64 MB | GPU/CPU/WebGPU/WASM | ndcg10 squad-en 95,96 % | 152,3 runs/s (GPU) | 267 MB |
| fp8 | 33 MB | TensorRT, CUDA | ndcg10 squad-en 96,22 % | 249,7 runs/s (estimado via TensorRT vs fp16) | 234 MB |
| int16 | 91 MB | NPU/CPU/WebNN/WASM | ndcg10 squad-en 95,80 % | no disponible | no disponible |
| int8 | 91 MB | NPU/TensorRT/CPU/WebNN/WASM | fidelidad float32 0,967 | 66,7 runs/s (CPU) | 106 MB |
| q8 | 32 MB | CPU/WASM | ndcg10 squad-en 95,61 % | 81,1 runs/s | 48 MB |
| yd-q4sf16 | 20 MB | GPU/CPU/WebGPU/WASM | ndcg10 squad-en 95,78 % | 143,3 runs/s (GPU) | 225 MB |
| mxfp4 | 46 MB | TensorRT, CPU | ndcg10 squad-en 95,34 % | no disponible | no disponible |

Notas del autor: las celdas vacias corresponden a magnitudes no medidas en las condiciones propias de esa precision; la velocidad y memoria de fp8 son la mejora de fp8 sobre fp16 en TensorRT aplicada a la fila de fp16. Para mxfp4 no hay kernel nativo de 4 bits en ONNX Runtime 1.29 en la maquina de pruebas: la calidad se midio decodificando los pesos a float16 (calidad del archivo, no rendimiento).

## Requisitos de hardware

- VRAM/RAM estimada de inferencia segun el tamano de cada grafo: 335 MB (fp32), 267 MB (fp16), 234 MB (fp8), 106 MB (int8), 48 MB (q8), 225 MB (yd-q4sf16) en carga ligera; el autor advierte que lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el uso.
- GPUs probadas por el autor: NVIDIA RTX 4070 Ti (12 GB) con CUDA/TensorRT.
- Cabe con holgura en cualquier GPU consumer actual (RTX 30/40/50, incluso integradas) y en CPU de escritorio con avx2; el grafo `q8` (32 MB) e `int8` (91 MB) corren en CPU a 81,1 y 66,7 runs/s respectivamente.
- Plataformas soportadas: GPU+CPU via CUDA, TensorRT, NPU/WebNN, WebGPU y WASM; WebGPU en navegador requiere onnxruntime-web >= 1.30 (el import generico `onnxruntime-web` mantiene un proveedor WebGPU antiguo donde `yd-q4sf16` no carga y algunos grafos fp16 dan salidas incorrectas).
- Opciones de despliegue documentadas: ONNX Runtime (Python/C++/C#), transformers.js, text-embeddings-inference y backends compatibles con endpoints.
- Latencia y throughput: los datos del autor son runs/s agregados por precision (146,9-249,7 en GPU; 66,7-81,1 en CPU); no se aportan latencias por peticion ni mediciones de batch.

## Comparativa con modelos similares

El repositorio no incluye comparativas con otros rerankers en la informacion proporcionada. La referencia natural es el modelo base sin cuantizar frente a este derivado ONNX:

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cross-encoder/ettin-reranker-32m-v1 (base) | 32M | no disponible | ndcg10 squad-en 95,96 % (float32, referenciado en el repo ONNX) | apache-2.0 | Hugging Face (formato PyTorch/transformers) |
| Younicorn/ettin-reranker-32m-v1-ONNX (este) | 32M | no disponible | ndcg10 squad-en 95,34-96,22 % segun precision | apache-2.0 | Hugging Face (ONNX, 8 precisiones) |

No se dispone de datos para comparar con voxtral/otros rerankers de la misma categoria dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles (`language: ["en"]`); no hay evidencia de calidad en castellano u otros idiomas.
- Es un cross-encoder: requiere codificar consulta y documento conjuntamente, lo que limita su uso a reordenacion de candidatos top-k, no a primera etapa de recuperacion masiva.
- No se documentan sesgos; al derivar del modelo base y entrenar sobre un dataset grande (143M) en ingles, es probable que herede sesgos del corpus, aunque no hay analisis publicado en la informacion disponible.
- Riesgo de alucinacion bajo, propia de un modelo de ranking que devuelve scores; pero un score alto no garantiza que el documento responda correctamente a la consulta mas alla de la similitud aprendida en squad-en.
- En navegador, versiones anteriores a onnxruntime-web 1.30 pueden producir salidas incorrectas en fp16 y no cargar `yd-q4sf16`; es obligatorio el import `onnxruntime-web/webgpu` con `executionProvider: ["webgpu"]`.
- `mxfp4` no dispone de kernel nativo de 4 bits en ONNX Runtime 1.29 en el entorno del autor: no se han publicado datos de velocidad ni memoria; su uso practico requiere GPUs que computen FP4.
- Las cifras de rendimiento y memoria son de un autor concreto en una RTX 4070 Ti e i7-8700K; con lotes mayores o configuraciones distintas de ONNX Runtime pueden variar.
- La licencia apache-2.0 permite uso comercial sin restricciones relevantes, pero conviene verificar que el uso del dataset de entrenamiento del modelo base (143M) no imponga restricciones adicionales, extremo no detallado en la informacion disponible.
- El repositorio tiene muy baja adopcion en la fecha de consulta (116 descargas, 0 likes) y esta creado recientemente (diciembre de 2026): es conveniente validarlo internamente antes de adoptarlo en produccion.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/ettin-reranker-32m-v1-ONNX
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-32m-v1
- ONNX Runtime Web (documentacion general): https://onnxruntime.ai/docs/tutorials/web/ (referencia habitual; no enlazado explicitamente en la model card)
