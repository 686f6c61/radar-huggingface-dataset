# Younicorn/Qwen3-ASR-1.7B-ONNX

## Resumen
Younicorn/Qwen3-ASR-1.7B-ONNX es una distribucion en formato ONNX del modelo de reconocimiento automatico del habla Qwen/Qwen3-ASR-1.7B-hf, publicada por el usuario Younicorn. El modelo base es un sistema ASR de 1.700 millones de parametros orientado a la transcripcion de audio a texto multilingue y empaquetado aqui como grafos ONNX ejecutables en ONNX Runtime desde Python, C++, C#, transformers.js y navegador (WebGPU y WASM).

Su relevancia radica en que agrupa en un unico repositorio cuatro precisiones (fp16, q8f16, q4f16 y una cuantizacion dinamica propia llamada yd-q8mf16), de modo que cualquier aplicacion puede cargar directamente los pesos sin depender de PyTorch. El autor documenta pruebas de fidelidad respecto al grafo de referencia en float32 (coseno de 1.000 en fp16, 0.999 en yd-q8mf16, 0.998 en q8f16 y 0.904 en q4f16), asi como velocidades y consumo de memoria medidos sobre una RTX 4070 Ti de 12 GB.

El repositorio ocupa 18,7 GB y esta bajo licencia Apache 2.0, la misma del modelo base. Esta pensado para desarrolladores que necesiten desplegar ASR en entornos con requisitos de portabilidad (CPU, movil, navegador) mas que para investigacion sobre el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX derivado de Qwen3-ASR (arquitectura interna del modelo base no detallada en la informacion disponible) |
| Parametros totales | 1.700 millones (1.7B, segun el identificador del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16, q8f16 (8 bits, computo float16), q4f16 (4 bits, computo float16), yd-q8mf16 (dinamica "Youni Dynamic", 8,4 bits de media, computo float16) |
| Idiomas soportados | 31 codigos: zh, en, yue, ar, de, fr, es, pt, id, it, ko, ru, th, vi, ja, tr, hi, ms, nl, sv, da, fi, pl, cs, fil, fa, el, hu, mk, ro |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); grafo de referencia float32 no publicado |

## Arquitectura y entrenamiento
Esta publicacion no es un modelo entrenado desde cero, sino una conversion a ONNX del modelo Qwen/Qwen3-ASR-1.7B-hf. La model card no detalla la arquitectura interna (numero de capas, atencion, cabezales ni uso de un codificador audiovisual), unicamente declara que se trata de grafos ONNX por componente con pesado externo en ficheros `*.onnx_data`. Se indica tambien que el grafo de referencia en float32 no se publica y que las variantes que perdian calidad o no aportaban mejora fueron eliminadas.

El autor mide el rendimiento de cada precision en una NVIDIA RTX 4070 Ti de 12 GB bajo ONNX Runtime 1.29, comparando la fidelidad con el grafo de referencia float32 mediante similitud coseno sobre entradas reales. No hay informacion disponible sobre el corpus de entrenamiento, el numero de tokens, la composicion de los datos, ni si se aplicaron tecnicas como RLHF o DPO en el modelo base.

## Capacidades
- Reconocimiento automatico del habla: transcripcion de audio a texto en 31 idiomas (incluidos chino, cantones, ingles, espanol, portugues, aleman, frances, arabe, coreano, japones, hindi, turco, tailandes y vietnamita).
- Ejecucion multi-backend: los grafos son cargables desde Python, C++, C# y transformers.js, sin dependencia de PyTorch en inferencia.
- Ejecucion en navegador: soporte WebGPU con `onnxruntime-web` 1.30 o superior (el import `onnxruntime-web/webgpu` es necesario para las capas de 8 bits) y WASM con cualquiera de los dos imports.
- Varias precisiones en un mismo repositorio, con equilibrio documentado entre tamano, memoria y fidelidad.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso
- Transcripcion en navegador sin backend: cargar los grafos yd-q8mf16, q8f16 o q4f16 con `onnxruntime-web` 1.30 y WebGPU para transcribir audio del usuario sin enviar datos a servidores. Adecuado por la portabilidad WebGPU/WASM documentada y la fidelidad de 0.998-0.999 (o 0.904 en q4f16).
- Transcripcion en servidor con ONNX Runtime (CUDA): usar fp16 con ONNX Runtime y GPU NVIDIA para procesar audio en lotes; el autor reporta 17.3 llamadas/s en RTX 4070 Ti y ~5.179 MB de memoria de proceso.
- Aplicaciones de escritorio en C++ o C#: integrar los grafos en clientes nativos sin desplegar Python; la tabla muestra memoria de 2.895 MB (q4f16) a 5.179 MB (fp16) por proceso.
- Transcripcion en CPU en entornos sin GPU: usar q8f16, yd-q8mf16 o q4f16, todas compatibles con CPU segun la tabla (`runs on: GPU, CPU, WebGPU, WASM`).
- Subtitulado y transcripcion multilingue en produccion: los 31 idiomas listados permiten cubrir mercados con una sola tuberia de inferencia y sin cambiar de modelo.
- Prototipado de pipelines de ASR en Jupyter o servicios ligeros: util para equipos que quieran evaluar Qwen3-ASR sin instalar el stack completo de PyTorch, cargando directamente los ONNX desde Python.
- Despliegue en dispositivos con memoria limitada: q4f16 ocupa 2.215 MB por programa cargado, lo que permite ejecutarlo en equipos con menos de 8 GB de RAM/VRAM.

## Benchmarks y rendimiento

El autor publica una tabla comparativa de precisiones (medida sobre una RTX 4070 Ti de 12 GB y un Intel i7-8700K, con ONNX Runtime 1.29). No se reportan resultados de benchmarks tipo MMLU, HumanEval o WER/GSM8K:

| Precision | Tamano del grafo | Ejecucion | Fidelidad (coseno vs float32) | Velocidad (GPU) | Memoria del proceso |
|---|---|---|---|---|---|
| fp16 | 4.700 MB | GPU, CPU | 1.000 | 17,3 runs/s | 5.179 MB |
| yd-q8mf16 | 2.534 MB | GPU, CPU, WebGPU, WASM | 0.999 | 17,8 runs/s | 3.803 MB |
| q8f16 | 3.079 MB | GPU, CPU, WebGPU, WASM | 0.998 | 17,9 runs/s | 3.719 MB |
| q4f16 | 2.215 MB | GPU, CPU, WebGPU, WASM | 0.904 | 18,6 runs/s | 2.895 MB |

Una "run" se define como una llamada a cada componente con las mismas entradas de audio grabadas. La velocidad y memoria no medidas en las condiciones propias de cada precision aparecen vacias en la tabla original. No se han publicado resultados de benchmarks de reconocimiento del habla (WER/CER) en la informacion disponible.

## Requisitos de hardware
- Memoria por proceso: 2.895 MB con q4f16, 3.719 MB con q8f16, 3.803 MB con yd-q8mf16 y 5.179 MB con fp16, segun las mediciones del autor bajo carga ligera. Un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementa el consumo.
- GPU usada como referencia: NVIDIA RTX 4070 Ti de 12 GB, con ONNX Runtime y backend CUDA; ahi el autor obtiene entre 17,3 y 18,6 runs/s segun la precision.
- CPU usada como referencia: Intel Core i7-8700K, con las precisiones habilitadas para CPU (fp16, yd-q8mf16, q8f16 y q4f16).
- Cabida en GPU de consumo: su tamano (2,2-4,7 GB de pesos) entra sobradamente en tarjetas con 8 GB o mas; no hay datos de prueba en tarjetas de gama baja.
- Despliegue: ONNX Runtime (Python, C++, C#) y onnxruntime-web 1.30 o superior (WebGPU) o WASM. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Nota de carga: yd-q8mf16 no incluye `embed_tokens`; debe usarse el de la variante fp16.
- Latencia y throughput: 17,3-18,6 runs/s en RTX 4070 Ti segun la precision; no hay datos para CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Cuantizaciones | Licencia | Observaciones |
|---|---|---|---|---|---|
| Younicorn/Qwen3-ASR-1.7B-ONNX | 1,7B | ONNX | fp16, q8f16, q4f16, yd-q8mf16 | Apache 2.0 | Conversion ONNX, ejecucion sin PyTorch, WebGPU/WASM |
| Qwen/Qwen3-ASR-1.7B-hf | 1,7B | Pesos Hugging Face originales | No disponible en esta informacion | Apache 2.0 | Modelo base; no se documentan precisiones alternativas |
| Alternativas ASR comparables | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias
- La model card no detalla sesgos, tasas de error (WER/CER) ni resultados de evaluacion sobre el modelo base, por lo que no hay evidencia publicada en esta ficha sobre su calidad en idiomas concretos.
- Riesgo de alucinacion tipico de sistemas ASR: no se documentan mecanismos de mitigacion en la informacion disponible.
- La precision q4f16 reduce la fidelidad a 0,904 respecto a float32; el autor la mantiene porque gana velocidad y reduce memoria, pero puede degradar la calidad de transcripcion frente a q8f16 (0,998).
- yd-q8mf16 carece del tensor `embed_tokens`; hay que sustituirlo por el de la variante fp16 al montar la aplicacion.
- En navegador, las capas de 8 bits no cargan con el import antiguo de `onnxruntime-web`; es necesario `onnxruntime-web/webgpu` 1.30 o superior.
- Los datos de memoria corresponden a carga ligera; con lotes grandes o configuracion por defecto de ONNX Runtime el consumo crece.
- No hay datos de contexto maximo documentados, por lo que la duracion maxima de audio procesable en una sola llamada no esta confirmada.
- La licencia Apache 2.0 del modelo base se aplica a esta redistribucion, pero no se documentan restricciones adicionales ni permisos especificos del autor de la conversion.

## Enlaces
- Hugging Face (esta publicacion): https://huggingface.co/Younicorn/Qwen3-ASR-1.7B-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf
