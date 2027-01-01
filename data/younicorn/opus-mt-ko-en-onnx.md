# Younicorn/opus-mt-ko-en-ONNX

## Resumen

`Younicorn/opus-mt-ko-en-ONNX` es una recopilacion de grafos ONNX del modelo de traduccion automatica `Helsinki-NLP/opus-mt-ko-en`, un transformer de arquitectura Marian entrenado para traducir de coreano (ko) a ingles (en). El autor, Younicorn, publica en un unico repositorio todas las variantes de precision del modelo (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4), con los pesos externos en ficheros `*.onnx_data` adyacentes, de modo que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlas directamente.

El valor inmediato del repositorio no esta en el modelo en si, sino en la matriz de cuantizaciones que ofrece: permite elegir precision en funcion del entorno de despliegue (GPU CUDA, TensorRT, NPU, CPU, WebGPU o WASM) manteniendo una fidelidad declarada frente al grafo original en float32 de entre 0,976 y 1,000 en similitud coseno sobre entradas reales. Para un modelo de traduccion pequeno (del orden de decenas de millones de parametros), el repositorio ocupa 2,8 GB porque incluye todas las variantes a la vez.

Es relevante ahora porque el soporte de ONNX Runtime para WebGPU y WebNN permite ejecutar traduccion ko-en en el navegador o en dispositivos de sobremesa sin GPU dedicada, y porque la cuantizacion a 4 bits (mxfp4) anticipa el despliegue en hardware que ejecuta FP4 de forma nativa. La licencia apache-2.0 heredada del modelo base facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq Marian (encoder-decoder) |
| Parametros totales | No disponible (el modelo base Helsinki-NLP/opus-mt-ko-en no declara el numero en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 estatico (W8A8), q8 dinamico, yd-q4sf16 (4,5 bits de media, computo fp16), mxfp4 (flotantes de 4 bits en bloques de 32) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`onnx/{componente}_{precision}.onnx` + ficheros `*.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base `Helsinki-NLP/opus-mt-ko-en`: un transformer encoder-decoder de la familia Marian, orientado a traduccion automatica neuronal. El repositorio no incluye informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; todo eso corresponde al modelo original de Helsinki-NLP y no se detalla en la model card proporcionada.

La innovacion tecnica de este repositorio es la ingenieria de cuantizacion en ONNX. Cada componente del modelo se emite en una precision distinta: fp16 (pesos y computo), fp8 E4M3 con pesos y activaciones de 8 bits, int16 con activaciones de 16 bits y pesos de 8 bits, int8 estatico W8A8, q8 dinamico, yd-q4sf16 (denominado "Youni Dynamic", 4,5 bits de media con computo en float16) y mxfp4 segun el formato de bloques de 32 con una escala compartida (OCP Microscaling). La fidelidad se reporta como similitud coseno frente al grafo float32, que es la referencia y no se publica. Las variantes que perdian calidad o no aportaban nada fueron eliminadas y no figuran en el listado.

## Capacidades

- Traduccion automatica de coreano a ingles en un solo sentido (ko a en).
- Ejecucion via ONNX Runtime en Python, C++, C#, transformers.js, WebGPU y WASM.
- Preciso seleccionable por entorno: GPU CUDA/TensorRT, NPU, WebNN, CPU y navegador.
- Muy alta fidelidad frente al modelo float32 incluso en las cuantizaciones agresivas (0,976 en mxfp4, 0,992 en yd-q4sf16, 0,993 en int8).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multimodal, vision ni audio.
- No hay modo "thinking" ni etiquetas think mencionadas.

## Casos de uso

- Traduccion en navegador sin servidor: usando la variante fp16 o q8 con `onnxruntime-web` (version 1.30 o posterior para WebGPU) se puede traducir texto coreano a ingles integramente en el cliente, sin enviar datos a un backend; la fidelidad de 1,000 en fp16 respecto al float32 y la RAM medida de 354 MB con q8 lo hacen adecuado para portatiles modestos.
- Traduccion por lotes en CPU en una pipeline de datos: con la variante int8 (45,3 runs/s en un Intel i7-8700K) un proceso clasico puede traducir articulos, foros o comentarios coreanos a ingles sin GPU, con un modesto consumo de memoria (728 MB medidos).
- Atencion al cliente multilingue en edge o on-premise: desplegando el grafo int16 o int8 en un NPU o en un portatil se puede traducir en tiempo real un chat coreano como paso previo a un sistema de respuesta en ingles, manteniendo los datos dentro de la organizacion.
- Preprocesado en pipelines de busqueda o clasificacion: para un indice de documentos coreanos, la variante q8 (17,5 runs/s en CPU) permite traducir titulos y resumenes a ingles antes de indexarlos en un motor de busqueda o de pasarselos a un modelo de embeddings que solo acepta ingles.
- Despliegue en GPU consumer con ONNX Runtime: la variante fp16 a 41,6 runs/s en una RTX 4070 Ti (12 GB) sirve para demos interactivas o herramientas de escritorio que traducen texto o subtitulos con latencia baja.
- Inferencia sobre hardware con FP4: la variante mxfp4 esta pensada para GPUs que computan FP4 de forma nativa; en la model card se indica que ONNX Runtime 1.29 no tiene kernel para esos flotantes, pero el fichero ya esta listo para ser consumido por dicho hardware cuando el runtime lo soporte.
- Traduccion de subtitulos o transcripciones: con las variantes fp16 o yd-q4sf16 (39,8 runs/s en GPU) se pueden procesar segmentos cortos consecutivos de audio transcrito en coreano y volcarlos como subtitulos en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (BLEU, MMLU, HumanEval, etc.) en la informacion disponible. La model card solo reporta fidelidad y metricas de ejecucion medidas en una RTX 4070 Ti (12 GB) con un i7-8700K y ONNX Runtime 1.29:

| Precision | Tamano | Plataformas | Fidelidad (sim. coseno a float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 223 MB | GPU, CPU, WebGPU, WASM | 1,000 | 41,6 runs/s (GPU) | 1.245 MB |
| fp8 | 172 MB | TensorRT, CUDA | 0,997 | No medida | No medida |
| int16 | 173 MB | NPU, CPU, WebNN, WASM | 1,000 | No medida | No medida |
| int8 | 173 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,993 | 45,3 runs/s (CPU) | 728 MB |
| q8 | 113 MB | CPU, WASM | 0,996 | 17,5 runs/s | 354 MB |
| yd-q4sf16 | 174 MB | GPU, CPU, WASM | 0,992 | 39,8 runs/s (GPU) | 1.109 MB |
| mxfp4 | 159 MB | TensorRT, CPU | 0,976 | No medida | No medida |

Nota: la medicion de fidelidad de mxfp4 se realizo decodificando los mismos pesos a float16, porque ONNX Runtime 1.29 no dispone de kernel para 4 bits. Un "run" se define como una llamada a todos los componentes del modelo con entradas grabadas.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card indica la memoria del proceso en carga ligera, no la VRAM estricta. Con fp16 el proceso ocupa 1.245 MB; con yd-q4sf16, 1.109 MB; con int8, 728 MB; con q8, 354 MB.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA (se midieron las variantes fp16 y yd-q4sf16 en una RTX 4070 Ti). Las fp8 y mxfp4 estan pensadas para TensorRT y GPUs con computo FP4 nativo. int16 apunta a NPU y WebNN. No se proporcionan datos de latencia ni recomendaciones concretas para A100 o H100.
- Cabe en GPU consumer y en integradas: si, con 1,2 GB o menos de memoria del proceso en todas las variantes; incluso q8 con 354 MB puede ejecutarse en CPU y en WASM.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, onnxruntime-web (WebGPU y WASM), TensorRT, WebNN y NPU; en navegador se recomienda `onnxruntime-web/webgpu` 1.30 o posterior para evitar salidas erroneas en fp16.
- Latencia y throughput: 41,6 runs/s en GPU con fp16; 39,8 runs/s en GPU con yd-q4sf16; 45,3 runs/s en CPU con int8; 17,5 runs/s en CPU con q8; el resto no medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt-ko-en-ONNX | No disponible | No disponible | Fidelidad 0,976-1,000 frente a float32; hasta 45,3 runs/s en CPU (int8) | apache-2.0 | ONNX, cuantizaciones 4-16 bits |
| Helsinki-NLP/opus-mt-ko-en | No disponible | No disponible | Modelo base; sin cuantizar | apache-2.0 | PyTorch / Marian |
| Otras variantes cuantizadas de opus-mt (no especificadas) | No disponible | No disponible | No disponible | No disponible | No disponible |
| Modelos de traduccion neural de mayor tamano (NLLB, M2M100) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa principal es con el propio modelo base `Helsinki-NLP/opus-mt-ko-en`, del que este repositorio es una version cuantizada y exportada a ONNX; no se han aportado datos que permitan comparar con otros modelos de traduccion ko-en.

## Limitaciones y advertencias

- Direccion unica: el modelo solo traduce coreano a ingles; no soporta en a ko.
- Fidelidad menor en cuantizaciones agresivas: mxfp4 baja a 0,976 y yd-q4sf16 a 0,992; pueden aparecer errores en nombres propios o matices. Las variantes con peor calidad fueron descartadas, pero no se documentan sus resultados.
- mxfp4 sin soporte de ejecucion completa: en ONNX Runtime 1.29 no existe kernel para FP4, por lo que no se puede medir velocidad ni memoria en esa configuracion y esta pendiente de hardware compatible.
- WebGPU incompleto en versiones antiguas: con el import `onnxruntime-web` (no `/webgpu`), algunas graficas fp16 producen salidas incorrectas; es obligatorio usar `onnxruntime-web` 1.30 o posterior.
- Sesgos y alucinaciones: el repositorio no documenta analisis de sesgos del modelo base; al ser un modelo seq2seq de traduccion, los riesgos tipicos son omisiones, traducciones literales y errores en terminos tecnicos o nombres.
- Restricciones de licencia: apache-2.0 heredada del modelo base; se permite uso comercial, pero conviene revisar las condiciones de Helsinki-NLP si se redistribuye.
- El repositorio ocupa 2,8 GB al incluir todas las variantes; para produccion conviene descargar solo el componente y la precision necesarios.
- No hay informacion sobre longitud maxima de contexto ni sobre politicas de truncado, lo que es un caveat para entradas largas.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/opus-mt-ko-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ko-en
- ONNX Runtime (documentacion): no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
