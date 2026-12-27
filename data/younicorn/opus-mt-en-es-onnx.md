# Younicorn/opus-mt-en-es-ONNX

## Resumen

`Younicorn/opus-mt-en-es-ONNX` es una conversion a formato ONNX del modelo de traduccion automatica `Helsinki-NLP/opus-mt-en-es`, publicado por el usuario Younicorn el 27 de diciembre de 2026. El modelo original es un transformer Marian entrenado para traduccion ingles-castellano, y esta version empaqueta sus grafos en ONNX en multiples precisiones (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4) dentro de un unico repositorio.

El principal valor del paquete es la portabilidad: al estar en ONNX, los grafos se cargan directamente desde cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) y pueden ejecutarse en GPU, CPU, WebGPU y WASM. El autor ofrece tablas de fidelidad (cosine similarity frente al grafo float32 de referencia), velocidad y memoria medidas en una RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29.

Es relevante ahora porque permite desplegar traduccion ingles-castellano de calidad casi identica al modelo de referencia en entornos muy restringidos (navegador, CPU sin GPU, NPU) con ficheros de entre 113 MB y 472 MB segun la precision elegida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Marian (seq2seq), exportado a ONNX |
| Parametros totales | No disponible (el modelo base `Helsinki-NLP/opus-mt-en-es` no detalla el recuento en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16, fp8 (W8A8), int16 (A16W8), int8 (W8A8 estatico), q8 (int8 dinamico), yd-q4sf16 (4,5 bits medios, computo fp16), mxfp4 (4-bit floats, bloques de 32) |
| Idiomas soportados | Ingles (en) y castellano (es) |
| Licencia | apache-2.0 (heredada de `Helsinki-NLP/opus-mt-en-es`) |
| Formato de pesos | ONNX con pesos externos (`onnx/{componente}_{precision}.onnx` y `*.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Marian, un transformer encoder-decoder de traduccion automatica neural desarrollado originalmente por el proyecto OPUS de la Universidad de Helsinki. Esta publicacion no reentrena el modelo: exporta los pesos de `Helsinki-NLP/opus-mt-en-es` a grafos ONNX y genera variantes cuantizadas a partir de un grafo float32 de referencia que el autor no publica. Los componentes se distribuyen como ficheros separados por componente y precision (`onnx/{componente}_{precision}.onnx`), con pesos externos en `*.onnx_data`.

No se dispone de informacion en la model card sobre volumen de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales. Las precisiones cuantizadas incluyen esquemas de cuantizacion dinamica propia (`yd-q4sf16`, "Youni Dynamic", 4,5 bits medios con computo en float16) y `mxfp4` conforme al estandar OCP Microscaling (bloques de 32 con una escala compartida). El autor indica que las variantes que perdian calidad o no aportaban nada fueron eliminadas y no aparecen listadas.

## Capacidades

- Traduccion automatica de ingles a castellano (pipeline `translation`).
- Ejecucion en multiples backends mediante ONNX Runtime: GPU CUDA, CPU, TensorRT, WebNN, NPU, WebGPU y WASM.
- Ejecucion en navegador: el autor indica que WebGPU y WASM requieren onnxruntime-web 1.30 o posterior; con el import generico `onnxruntime-web` algunos grafos fp16 producen salidas incorrectas y hay que importar `onnxruntime-web/webgpu`.
- Compatibilidad directa con transformers.js, Python, C++ y C#.
- No consta soporte de tool calling, function calling, modo agente, razonamiento multi-paso ni multilingue mas alla del par en-es.

## Casos de uso

- Traduccion de contenidos web en el navegador: importando el grafo q8 (113 MB) o fp16 (223 MB) con onnxruntime-web 1.30+, se puede traducir texto en cliente sin enviar datos a un servidor, util para articulos, formularios y contenido generado por usuarios.
- Traduccion por lotes en servidor con GPU: la variante fp16 ofrece 39,9 ejecuciones por segundo en RTX 4070 Ti con fidelidad 1.000 respecto al grafo float32, adecuada para procesar documentacion tecnica o catalogos.
- Traduccion en CPU sin GPU: la variante int8 da 20,5 ejecuciones por segundo con fidelidad 0.954 y 792 MB de memoria, o la q8 con 17,6 ejecuciones por segundo y 353 MB, util en entornos virtualizados o contenedores sin aceleracion.
- Despliegue en dispositivos embebidos o NPU: las variantes int16 e int8 estan pensadas para NPU y WebNN, adecuadas para aplicaciones de traduccion local en portatiles y dispositivos de borde.
- Extension de navegador o PWA de traduccion offline: con el grafo q8 (113 MB) y WASM se puede implementar una utilidad de traduccion que funciona sin conexion una vez descargado el modelo.
- Inferencia de alta eficiencia en TensorRT: las variantes fp8, int8 y mxfp4 estan orientadas a TensorRT y GPUs capaces de computar FP4 o FP8, utiles en pipelines con requisitos de latencia baja.
- Traduccion integrada en aplicaciones .NET: usando las librerias de ONNX Runtime para C# se puede traducir texto en aplicaciones de escritorio Windows sin dependencias Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (BLEU, MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor proporciona metricas de fidelidad, velocidad y memoria por precision medidas en una RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Plataformas | Fidelidad (cosine sim. vs float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 223 MB | GPU, CPU, WebGPU, WASM | 1.000 | 39,9 runs/s (GPU) | 1.205 MB |
| fp8 | 172 MB | TensorRT, CUDA | 0.995 | No disponible | No disponible |
| int16 | 472 MB | NPU, CPU, WebNN, WASM | 1.000 | No disponible | No disponible |
| int8 | 471 MB | NPU, TensorRT, CPU, WebNN, WASM | 0.954 | 20,5 runs/s (CPU) | 792 MB |
| q8 | 113 MB | CPU, WASM | 0.969 | 17,6 runs/s | 353 MB |
| yd-q4sf16 | 174 MB | GPU, CPU, WASM | 0.980 | 37,8 runs/s (GPU) | 1.117 MB |
| mxfp4 | 159 MB | TensorRT, CPU | 0.983 | No disponible | No disponible |

El autor define una ejecucion como una llamada de cada componente sobre entradas grabadas (un run = llamada de todos los componentes). La calidad mxfp4 se midio decodificando los pesos a float16, ya que ONNX Runtime 1.29 no dispone de kernel FP4 en la maquina de prueba; por ello no se reportan velocidad ni memoria.

## Requisitos de hardware

- VRAM/memoria en ejecucion segun la tabla del autor: entre 353 MB (q8 en CPU) y 1.205 MB (fp16 en GPU) a carga ligera. Un batch mayor o el pool de memoria por defecto de ONNX Runtime consume mas.
- Tamano en disco por variante: de 113 MB (q8) a 472 MB (int16); el repositorio completo ocupa 2,4 GB.
- GPU probada por el autor: NVIDIA RTX 4070 Ti (12 GB) con CUDA y ONNX Runtime 1.29.
- Cabe en GPU de consumo: si; el paquete pesa entre 113 y 472 MB, por lo que es viable en cualquier GPU consumer reciente con al menos 1-2 GB de VRAM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), TensorRT (fp8, int8, mxfp4), WebGPU y WASM via onnxruntime-web 1.30+, WebNN, transformers.js.
- Latencia y throughput: 39,9 runs/s en GPU con fp16, 37,8 runs/s en GPU con yd-q4sf16, 20,5 runs/s en CPU con int8, 17,6 runs/s con q8. Para fp8, int16 y mxfp4 no se dieron mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Younicorn/opus-mt-en-es-ONNX | No disponible | No disponible | en, es | ONNX (7 precisiones) | apache-2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-en-es (base) | No disponible | No disponible | en, es | PyTorch/safetensors (no indicado) | apache-2.0 | Hugging Face |
| Otros modelos ONNX de traduccion de Marian | Variable (no disponible) | No disponible | Variable | ONNX | Variable | No disponible |

La comparativa se limita al modelo base, dado que la informacion disponible no incluye cifras de parametros ni de contexto para ninguna de las alternativas y no se han identificado otros paquetes ONNX comparables en los datos proporcionados.

## Limitaciones y advertencias

- Solo cubre el par ingles-castellano; no traduce otros idiomas ni funciona como modelo general.
- La fidelidad de algunas variantes baja respecto al float32: int8 0.954 y q8 0.969, lo que puede introducir errores en frases largas o dominio tecnico.
- El grafo float32 de referencia no se publica, por lo que no es posible reproducir las mediciones de fidelidad ni partir de el.
- La variante mxfp4 requiere kernels FP4 no presentes en ONNX Runtime 1.29; solo es adecuada en GPUs que computen FP4.
- En el navegador, con el import generico `onnxruntime-web` algunos grafos fp16 dan salidas incorrectas; hay que usar `onnxruntime-web/webgpu` 1.30+ para WebGPU.
- El repositorio ocupa 2,4 GB; cargar una sola variante con su `*.onnx_data` reduce el consumo, pero no se deben cargar el decodificador fusionado y el par separado a la vez.
- No hay datos sobre sesgos, alucinacion ni evaluacion de calidad de traduccion; en un pipeline de produccion conviene validar con corpus propios antes de desplegar.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente y sin uso comunitario documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-es-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-es
- Repositorio del proyecto OPUS-MT (Helsinki-NLP): https://huggingface.co/Helsinki-NLP (referencia general, no enlazado en la model card)
