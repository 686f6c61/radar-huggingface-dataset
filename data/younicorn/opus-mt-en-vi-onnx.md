# Younicorn/opus-mt-en-vi-ONNX

## Resumen

opus-mt-en-vi-ONNX es una recopilacion de grafos ONNX del modelo de traduccion automatica Helsinki-NLP/opus-mt-en-vi, publicada por el usuario Younicorn. Se trata de una conversion del modelo original (familia Marian, arquitectura transformer encoder-decoder) a formato ONNX con multiples precisiones de cuantizacion en un unico repositorio, cubriendo desde fp16 y fp8 hasta int8, q8, mxfp4 y una cuantizacion propia denominada Youni Dynamic (`yd-q4sf16`).

El modelo resuelve la tarea de traduccion de ingles a vietnamita y esta pensado para integrarse en aplicaciones ONNX Runtime (Python, C++, C#, transformers.js) incluyendo navegador mediante WebGPU y WASM. Su relevancia ahora radica en que ofrece todos los niveles de precision con metricas de fidelidad medidas frente al grafo float32 de referencia, lo que facilita elegir un compromiso entre tamano, calidad y plataforma de despliegue sin recurrir a pipelines de conversion propios.

El repositorio ocupa 2,1 GB y contiene los grafos ONNX junto a sus pesos externos (`*.onnx_data`). La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian, familia OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 estatico (W8A8), q8 dinamico, yd-q4sf16 (Youni Dynamic, 4,5 bits de media), mxfp4 (bloques de 32) |
| Idiomas soportados | ingles (en), vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Tamano de cada variante segun la model card: fp16 200 MB, fp8 154 MB, int16 402 MB, int8 401 MB, q8 101 MB, yd-q4sf16 141 MB, mxfp4 136 MB.

## Arquitectura y entrenamiento

El modelo base es Helsinki-NLP/opus-mt-en-vi, un sistema de traduccion neuronal de la familia Marian basado en transformer encoder-decoder con mecanismo de atencion. Esta especializado en la direccion ingles a vietnamita y se distribuye como modelo de traduccion en el pipeline `translation` de Hugging Face.

Esta publicacion no reentrena el modelo: genera grafos ONNX y aplica cuantizacion post-entrenamiento en varias precisiones. Se anaden dos variantes destacadas: fp8 con pesos y activaciones en FP8 E4M3 (W8A8), orientada a TensorRT y CUDA; y `yd-q4sf16`, una cuantizacion dinamica propia con 4,5 bits promedio y computo en float16. La variante mxfp4 almacena pesos como floats de 4 bits en bloques de 32 con una escala compartida (OCP Microscaling), pensada para GPUs con calculo FP4. Las variantes que perdian calidad o no aportaban mejoria fueron eliminadas, y el grafo float32 de referencia no se publica.

La model card indica que la comprobacion de fidelidad se realizo midiendo la similitud coseno frente a las salidas del grafo float32 sobre entradas reales. No hay datos sobre tokens de entrenamiento, composicion del dataset ni proceso de alineacion (RLHF/DPO) en la informacion disponible.

## Capacidades

- Traduccion automatica de texto de ingles a vietnamita.
- Ejecucion multiplataforma via ONNX Runtime: Python, C++, C#, transformers.js.
- Despliegue en navegador con onnxruntime-web 1.30 o superior, mediante WebGPU o WASM.
- Multiples precisiones seleccionables: fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4.
- Compatibilidad con aceleradores de hardware: TensorRT, CUDA, NPU, CPU, WebNN y WASM.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Traduccion en navegador: la variante q8 (101 MB) o fp16 (200 MB) puede ejecutarse con onnxruntime-web 1.30 y WebGPU o WASM dentro de una aplicacion cliente, sin servidor, para traducir texto de interface o formularios de ingles a vietnamita.
- API de traduccion en servidor: con vLLM no aplica, pero ONNX Runtime con CUDA/TensorRT permite servir la variante fp16 en una GPU de tarjeta intermedia, con un rendimiento de aproximadamente 40,5 llamadas por segundo por componente en una RTX 4070 Ti, adecuado para traduccion de contenido de alto trafico.
- Traduccion en dispositivos con NPU: la variante int16 (402 MB) esta disenada para NPU, CPU, WebNN y WASM, por lo que encaja en aplicaciones de escritorio o movil que requieran inferencia en hardware de bajo consumo.
- Despliegue en CPU sin GPU: la variante q8 (19,5 runs/s en CPU) o int8 (24,1 runs/s en CPU) permite traducir documentos o tickets de soporte en entornos sin acelerador, con huellas de memoria de 304 MB y 677 MB respectivamente.
- Traduccion de contenido editorial en lotes: la variante yd-q4sf16 (141 MB, 37,8 runs/s en GPU) ofrece un equilibrio entre tamano reducido y fidelidad de 0,993 frente a float32, apropiada para procesar grandes volumenes de articulos o descripciones.
- Integracion en pipelines de tiempo real: el grafo onnx puede importarse desde C# o C++ en aplicaciones nativas (por ejemplo, sistemas de mensajeria o localizacion) sin necesidad de dependencias de frameworks de aprendizaje profundo.
- Traduccion en entornos con memoria restringida: la variante fp8 (154 MB) o mxfp4 (136 MB) reduce el consumo de memoria y puede resultar util en GPUs de datacenter con calculo FP8/FP4 cuando hay una GPU adecuada disponible.

## Benchmarks y rendimiento

La model card no presenta resultados de BLEU ni de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.). Los unicos datos disponibles son las metricas de fidelidad y velocidad frente al grafo float32 de referencia:

| Precision | Tamano | Plataformas | Fidelidad (coseno vs float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 200 MB | GPU, CPU, WebGPU, WASM | 1,000 | 40,5 runs/s (GPU) | 1.479 MB |
| fp8 | 154 MB | TensorRT, CUDA | 0,997 | no medido | no medido |
| int16 | 402 MB | NPU, CPU, WebNN, WASM | 1,000 | no medido | no medido |
| int8 | 401 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,970 | 24,1 runs/s (CPU) | 677 MB |
| q8 | 101 MB | CPU, WASM | 0,989 | 19,5 runs/s | 304 MB |
| yd-q4sf16 | 141 MB | GPU, CPU, WASM | 0,993 | 37,8 runs/s (GPU) | 981 MB |
| mxfp4 | 136 MB | TensorRT, CPU | 0,976 | no medido | no medido |

Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29. Una ejecucion corresponde a una llamada de cada componente sobre entradas grabadas. El mxfp4 se evaluo decodificando los pesos a float16 porque ONNX Runtime 1.29 carece de kernel para 4-bit floats en la maquina de prueba, asi que la cifra de fidelidad corresponde al archivo pero no hay datos de velocidad ni memoria.

## Requisitos de hardware

- VRAM estimada: alrededor de 1,5 GB para fp16 en GPU (según la medicion de 1.479 MB de memoria de proceso a carga ligera); 981 MB para yd-q4sf16; el resto de variantes disenadas para CPU o TensorRT no tienen medicion de GPU en la ficha.
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) es la tarjeta de referencia con la que se han medido los datos. Para fp8 y mxfp4 se indica compatibilidad con TensorRT y GPUs con calculo FP4 o FP8; no se especifican modelos concretos.
- Cabe en GPU de consumo: si, el modelo base es de tamano pequeno y la variante fp16 ocupa 200 MB en disco con unos 1,5 GB de memoria de proceso, por lo que cabe en GPUs de gama media y en soluciones integradas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebGPU, WASM), onnxruntime-web 1.30 o superior para navegador, TensorRT y ejecucion en CPU con las variantes int8, q8, int16 y mxfp4. No se menciona vLLM, Ollama ni TGI.
- Latencia y throughput: 40,5 runs/s en GPU con fp16, 37,8 runs/s en GPU con yd-q4sf16, 24,1 runs/s en CPU con int8 y 19,5 runs/s en CPU con q8, siempre según la medicion descrita (una ejecucion por llamada de cada componente).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Younicorn/opus-mt-en-vi-ONNX | no disponible | no disponible | en, vi | Apache 2.0 | ONNX (multiples precisiones) | Hugging Face, 0 descargas, 0 likes |
| Helsinki-NLP/opus-mt-en-vi | no disponible | no disponible | en, vi | Apache 2.0 | PyTorch | Hugging Face (modelo base) |
| Otros modelos de traduccion en ONNX | no disponible | no disponible | no disponible | no disponible | ONNX | no disponible |

No se han proporcionado datos de otros modelos comparables en la informacion disponible, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- Solo traduce ingles a vietnamita: no cubre otras direcciones ni otros pares de idiomas.
- La fidelidad de int8 baja a 0,970 y la de mxfp4 a 0,976 respecto a float32, lo que implica degradacion medible frente a fp16 o int16 (1,000).
- El grafo float32 de referencia no se publica; si se necesita la maxima calidad numerica hay que partir del modelo base en PyTorch o usar fp16/int16.
- La variante mxfp4 no dispone de velocidad ni memoria medidas, y su fidelidad se evaluo decodificando a float16, no ejecutando el kernel nativo.
- En WebGPU es obligatorio importar onnxruntime-web/webgpu (1.30 o posterior) porque el proveedor WebGPU heredado produce salidas incorrectas en algunos grafos fp16.
- No se han publicado datos sobre sesgos, riesgo de alucinacion ni calidad traductologica (BLEU, COMET, etc.) del modelo.
- No se ha probado en produccion ni se dispone de historial de uso (0 descargas, 0 likes en el momento de la consulta).
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Helsinki-NLP/opus-mt-en-vi, del que se hereda.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-vi-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-vi
- ONNX Runtime: https://onnxruntime.ai/
- Onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
- Especificacion OCP Microscaling (MXFP4): no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponible
