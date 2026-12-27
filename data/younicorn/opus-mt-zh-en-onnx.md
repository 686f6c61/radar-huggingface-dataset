# Younicorn/opus-mt-zh-en-ONNX

## Resumen

`Younicorn/opus-mt-zh-en-ONNX` es un paquete de grafos ONNX cuantizados del modelo de traduccion automatica `Helsinki-NLP/opus-mt-zh-en`, desarrollado por el usuario Younicorn sobre el modelo Marian de Helsinki-NLP. El original es un sistema de traduccion neuronal chino-ingles basado en la arquitectura Marian Transformer, entrenado por el grupo Language Technology de la Universidad de Helsinki como parte del proyecto OPUS.

El problema que resuelve es el de disponer de un modelo de traduccion zh-en ejecutable en multiples entornos (CPU, GPU, WebGPU, WASM, NPU, TensorRT) sin necesidad de PyTorch ni de recompilar el modelo, ofreciendo en un unico repositorio siete precisiones distintas (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4) con fidelidad medida frente al grafo float32 de referencia. Es relevante para despliegues en produccion ligera, navegador y edge, donde el control de tamaño (113-472 MB por variante) y latencia es critico.

El repositorio ocupa 2,4 GB porque aloja todas las precisiones y sus pesos externos (`*.onnx_data`), pero cada programa carga solo la variante que necesita. No se publican datos sobre parametros totales del modelo original ni sobre longitud de contexto en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian Transformer (encoder-decoder seq2seq) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 estatico (W8A8), q8 dinamico, yd-q4sf16 (Youni Dynamic, 4,5 bits medios), mxfp4 (4-bit floats en bloques de 32) |
| Idiomas soportados | zh, en |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Libreria | onnx |
| Tarea (pipeline) | translation |
| Modelo base | Helsinki-NLP/opus-mt-zh-en |
| Tamaño del repo | 2,4 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un Marian Transformer de traduccion automatica neuronal, una arquitectura encoder-decoder popularizada por la familia OPUS-MT de Helsinki-NLP. El paquete ONNX exporta cada componente (encoder, decoder fusionado o par decoder/decoder-with-past) en siete precisiones, permitiendo elegir el equilibrio entre fidelidad, tamaño y plataforma de ejecucion. La documentacion del autor indica que las variantes que perdian calidad o no aportaban mejora fueron eliminadas del repositorio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas especificas del entrenamiento original en la informacion proporcionada. La unica innovacion destacable es la cuantizacion propia `yd-q4sf16` (Youni Dynamic), que promedia 4,5 bits con computo en float16, y la inclusion de `mxfp4` con formato OCP Microscaling para GPUs capaces de computar FP4.

## Capacidades

- Traduccion automatica chino-ingles (zh -> en), tarea unica del pipeline.
- Ejecucion en multiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, WebNN, NPU y TensorRT.
- Compatibilidad con navegador: WebGPU y WASM requieren `onnxruntime-web` 1.30 o posterior; con importaciones anteriores (`onnxruntime-web` plano) algunos grafos `fp16` producen salidas incorrectas.
- Precision configurable: siete variantes que cubren desde float16 de alta fidelidad hasta mxfp4 de 4 bits para GPUs con computo FP4.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking en la informacion proporcionada.

## Casos de uso

- Traduccion en navegador sin servidor: la variante `q8` (113 MB, 353 MB de memoria, WASM) permite traducir texto zh-en en el cliente sin enviar contenido a un backend, usando `onnxruntime-web` 1.30 o superior.
- Servicio de traduccion de bajo coste en CPU: con `int8` (23,4 runs/s en un i7-8700K) se puede desplegar un microservicio en un contenedor sin GPU atendiendo traducciones de documentos o titulares en tiempo casi real.
- Pipeline de localizacion en CI/CD de videojuegos o aplicaciones: `fp16` (223 MB) sobre GPU con CUDA traduce cadenas zh-en en 38,5 runs/s, integrándose en un job de build para generar recursos multiidioma.
- Traduccion en movil o edge con NPU: la variante `int16` (472 MB) esta disenada para NPU y WebNN, y puede ejecutarse en dispositivos con aceleracion dedicada sin llamar a la nube.
- Despliegue en TensorRT para alta concurrencia: `fp8` (172 MB, fidelidad 0,996) o `int8` (fidelidad 0,984) sobre TensorRT permiten maximizar throughput en servidores de inferencia con GPUs modernas.
- Traduccion de contenido generado por usuarios en foros o chats: el modelo es pequeno y predecible, lo que reduce la superficie de deriva frente a LLM generalistas en una tarea acotada de traduccion zh-en.
- Aplicacion offline en dispositivos embebidos: `q8` o `yd-q4sf16` caben en menos de 200 MB de almacenamiento y funcionan en CPU o WASM, adecuados para kioscos o aplicaciones de escritorio sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU) en la informacion disponible. El autor si proporciona metricas de fidelidad (similitud coseno frente al grafo float32) y rendimiento medido en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamaño | Plataformas | Fidelidad float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 223 MB | GPU, CPU, WebGPU, WASM | 1,000 | 38,5 runs/s (GPU) | 1.493 MB |
| fp8 | 172 MB | TensorRT, CUDA | 0,996 | no disponible | no disponible |
| int16 | 472 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| int8 | 471 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,984 | 23,4 runs/s (CPU) | 792 MB |
| q8 | 113 MB | CPU, WASM | 0,990 | 14,4 runs/s | 353 MB |
| yd-q4sf16 | 171 MB | GPU, CPU, WASM | 0,989 | 34,8 runs/s (GPU) | 989 MB |
| mxfp4 | 159 MB | TensorRT, CPU | 0,973 | no disponible | no disponible |

Nota: una run corresponde a una llamada de cada componente sobre entradas grabadas. La memoria se midio en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas. La calidad de `mxfp4` se midio decodificando sus pesos a float16, porque ONNX Runtime 1.29 no dispone de kernel para computar FP4 en la maquina de pruebas.

## Requisitos de hardware

- Inferencia en GPU de consumo: las cifras del autor se midieron en una RTX 4070 Ti (12 GB) con CUDA; `fp16` y `yd-q4sf16` alcanzan 38,5 y 34,8 runs/s respectivamente.
- Inferencia en CPU: `int8` (23,4 runs/s) y `q8` (14,4 runs/s) probadas en un Intel i7-8700K; `q8` consume 353 MB y `int8` 792 MB.
- Caben en GPU de consumo: todas las precisiones, dado que la mayor (`int16`, 472 MB) es insuficiente para superar los 12 GB de una 4070 Ti o similares; en tarjetas de 8 GB no hay problema.
- Plataformas especiales: `int16` para NPU y WebNN; `fp8` y `mxfp4` para TensorRT; `mxfp4` requiere GPUs con computo FP4.
- Despliegue: ONNX Runtime en Python, C++, C#, transformers.js; en navegador requiere `onnxruntime-web` 1.30 o posterior con provider WebGPU para `fp16`.
- Latencia y throughput: los valores por precision arriba indican latencia aproximada de 26-69 ms por run en las configuraciones medidas. No hay mediciones de concurrencia ni de batch grande.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt-zh-en-ONNX | no disponible (hereda Marian) | no disponible | zh, en | CC-BY-4.0 | Hugging Face, 7 precisiones ONNX |
| Helsinki-NLP/opus-mt-zh-en | no disponible | no disponible | zh, en | CC-BY-4.0 | Hugging Face, pesos PyTorch/Safetensors |
| Helsinki-NLP/opus-mt-en-zh | no disponible | no disponible | en, zh | CC-BY-4.0 | Hugging Face, direccion opuesta |
| Modelos NLLB de Meta | no disponible | no disponible | multilingue | CC-BY-NC-4.0 | Hugging Face, cobertura mas amplia pero uso comercial restringido |

La comparativa directa con benchmarks de calidad (BLEU) no esta disponible en la informacion proporcionada. Frente al modelo base, la version ONNX anade portabilidad y cuantizacion; frente a alternativas multilingues como NLLB, el modelo esta especializado en zh-en y tiene licencia permisiva para uso comercial.

## Limitaciones y advertencias

- La calidad de traduccion solo esta caracterizada frente al propio grafo float32 mediante similitud coseno; no hay BLEU ni evaluacion humana publicada.
- `mxfp4` no tiene velocidad ni memoria medidas y su ejecucion dependera de GPUs con soporte FP4 y kernels disponibles; ONNX Runtime 1.29 no puede computarlo en la maquina de pruebas del autor.
- Algunos grafos `fp16` dan salidas incorrectas si se importa el paquete `onnxruntime-web` antiguo; es obligatorio `onnxruntime-web/webgpu` 1.30 o superior.
- La variante `fp8` (W8A8) requiere TensorRT/CUDA; no es portable a CPU, WASM u otras plataformas.
- Cobertura limitada a chino-ingles; no soporta otros idiomas ni direccion en-zh.
- El modelo es de traduccion secuencial; puede tener problemas con textos muy largos, frases con jerga, codigo, entidades raras o nombres propios, aunque no hay datos de contexto maximo publicados.
- Riesgo de alucinacion bajo en traduccion pero existente: Marian puede omitir o duplicar frases en textos largos o mal formateados, por lo que se recomienda segmentacion previa por frases.
- Licencia CC-BY-4.0: uso comercial permitido con atribucion al autor original (Helsinki-NLP) y a la adaptacion ONNX.
- Los pesos float32 originales no se publican en el repositorio; si se necesita maxima fidelidad sin cuantizar, debe recurrirse al modelo base.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/opus-mt-zh-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-zh-en
- Proyecto OPUS-MT de Helsinki-NLP: https://github.com/Helsinki-NLP/Opus-MT-train
- ONNX Runtime: https://onnxruntime.ai/
- Paquete onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
- Especificacion OCP Microscaling (MXFP4): https://www.opencompute.org/documents/ocp-microscaling-formats-mx-v1-0-spec-final-pdf
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
