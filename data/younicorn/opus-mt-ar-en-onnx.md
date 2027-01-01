# Younicorn/opus-mt-ar-en-ONNX

## Resumen

`Younicorn/opus-mt-ar-en-ONNX` es una conversion a ONNX del modelo de traduccion automatica `Helsinki-NLP/opus-mt-ar-en`, que traduce de arabe a ingles. El modelo original pertenece a la familia Opus-MT, basada en la arquitectura Marian (transformer encoder-decoder), desarrollada por el grupo de investigacion de la Universidad de Helsinki (Language Technology Research Group). Esta version ONNX la publica el usuario Younicorn y su aportacion principal es reunir en un unico repositorio grafos ONNX del mismo modelo en siete precisiones distintas (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4), con pesos externos en archivos `*.onnx_data`.

El objetivo de esta ficha es evaluar rapidamente el modelo: se trata de un traductor de un unico par de idiomas (arabe a ingles), no de un modelo generativo general, por lo que su uso natural es integrarse en aplicaciones de traduccion como componente especializado. La relevancia de esta version reside en la disponibilidad de grafos ONNX listos para ONNX Runtime en Python, C++, C#, WebGPU y WASM, lo que permite desplegar la traduccion tanto en servidor como en navegador sin necesidad de entorno PyTorch.

El repositorio ocupa 2,7 GB porque incluye todas las variantes, pero cada una de las precisiones pesa entre 111 MB y 219 MB, y el autor proporciona mediciones de fidelidad (similitud coseno frente al grafo float32) y velocidad en una RTX 4070 Ti y un Intel i7-8700K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (familia Marian, modelo base Helsinki-NLP/opus-mt-ar-en) |
| Parametros totales | no disponible (los tamanos de fichero por precision oscilan entre 111 MB y 219 MB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (FP8 E4M3, W8A8), int16 (A16W8), int8 estatico (W8A8), q8 (int8 dinamico), yd-q4sf16 (Youni Dynamic, 4,5 bits de media), mxfp4 (MXFP4, floats de 4 bits en bloques de 32) |
| Idiomas soportados | arabe (ar) y ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); el modelo base original no usa safetensors en esta version, se distribuye exclusivamente en ONNX |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder disenado especificamente para traduccion automatica neuronal. La informacion disponible no detalla el numero de capas, dimensiones de atencion ni el recuento de parametros exacto. Proviene del modelo base `Helsinki-NLP/opus-mt-ar-en`, cuyo entrenamiento y datos originales (numero de tokens, composicion del corpus, posibles tecnicas de ajuste) no se describen en la model card disponible de esta version ONNX.

La innovacion tecnica de esta version se centra en la cuantizacion y el empaquetado: cada componente del grafo se exporta por separado y por precision (patron `onnx/{component}_{precision}.onnx`), con pesos externos. El autor indica que las variantes que perdian calidad o no aportaban beneficio fueron eliminadas, y que los grafos float32 de referencia no se publican. Para la precision `yd-q4sf16` (llamada Youni Dynamic) se emplean 4,5 bits de media con computo en float16. Para `mxfp4` se almacenan pesos en bloques de 32 con una escala compartida (OCP Microscaling); en la maquina de pruebas no existia kernel FP4, por lo que su fidelidad se midio decodificando los pesos a float16. Respecto al uso en navegador, WebGPU requiere `onnxruntime-web` 1.30 o superior importado como `onnxruntime-web/webgpu`; el proveedor WebGPU antiguo del import `onnxruntime-web` produce salidas incorrectas con algunos grafos fp16, mientras que WASM funciona desde cualquiera de los dos imports.

## Capacidades

- Traduccion automatica de arabe a ingles con modelos ONNX para ONNX Runtime.
- Ejecucion en Python, C++, C# y entornos de navegador (onnxruntime-web via WebGPU y WASM).
- Precisiones binaras optimizadas en varios destinos: GPU (fp16, fp8, yd-q4sf16), CPU (fp16, int16, int8, q8, yd-q4sf16, mxfp4), NPU (int16, int8), TensorRT (fp8, int8, mxfp4), WASM/WebNN (fp16, int16, int8, q8, yd-q4sf16).
- Soporte de cuantizacion con distintos equilibrios de fidelidad, tamano y velocidad (fidelidad de 0,980 a 1,000 frente al grafo float32).
- No dispone de capacidades generales de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni funcionamiento agente.
- No posee modo de razonamiento (etiquetas think) ni capacidades de audio.

## Casos de uso

- Traduccion de documentos internos del arabe al ingles: el modelo procesa texto en lotes mediante ONNX Runtime; para lotes moderados y con GPU, el throughput medido es de 41,3 ejecuciones por segundo en fp16.
- Preprocesamiento de quejas o formularios en arabE para equipos de analitica en ingles: al traducir las entradas antes del analisis, se elimina la dependencia de personal bilingue.
- Traduccion en el navegador: los grafos ONNX permiten traducir texto de usuario dentro de la propia page con WebGPU o WASM, sin enviar los datos a un servidor. Se recomienda onnxruntime-web 1.30 o superior.
- Despliegue en CPU en entornos sin GPU: las variantes int8 (42,6 ejecuciones por segundo en CPU, 706 MB de memoria) y q8 (18,5 ejecuciones por segundo, 340 MB de memoria) son adecuadas para servidores modestos o contenedores.
- Uso en dispositivos con NPU o aceleradores TensorRT: las variantes int16 e int8 sobre NPU, y fp8/int8/mxfp4 sobre TensorRT, facilitan la integracion en certos sistemas de produccion.
- Traduccion en aplicaciones de mensajeria o soporte en tiempo real: con una latencia baja y un modelo de ~200 MB en fp16, se puede integrar como microservicio de traduccion en pipelines de atencion al cliente.
- Prototipado rapido con ONNX Runtime: los grafos son compatibles con C++, C# y atributos ONNX standard, lo que permite incrustar la traduccion en aplicaciones de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (tipo MMLU, HumanEval, GSM8K, BLEU, etc.) en la informacion disponible. El autor si publica mediciones propias de fidelidad, velocidad y memoria de las variantes:

| Precision | Tamano | Ejecucion | Fidelidad (cosseno a fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 219 MB | GPU, CPU, WebGPU, WASM | 1,000 | 41,3 runs/s (GPU) | 1.223 MB |
| fp8 | 168 MB | TensorRT, CUDA | 0,998 | no medida | no medida |
| int16 | 170 MB | NPU, CPU, WebNN, WASM | 1,000 | no medida | no medida |
| int8 | 169 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,986 | 42,6 runs/s (CPU) | 706 MB |
| q8 | 111 MB | CPU, WASM | 0,994 | 18,5 runs/s | 340 MB |
| yd-q4sf16 | 164 MB | GPU, CPU, WASM | 0,990 | 40,6 runs/s (GPU) | 981 MB |
| mxfp4 | 154 MB | TensorRT, CPU | 0,980 | no medida | no medida |

Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29, y "run" equivale a una llamada de todos los componentes del modelo. En mxfp4 no se publican velocidad ni memoria porque la maquina de pruebas carecia de kernel FP4. Una celda vacia indica que esa metrica no se midio en las condiciones de esa precision.

## Requisitos de hardware

- VRAM estimada: el grafo fp16 consume 1.223 MB de memoria de proceso a carga ligera; yd-q4sf16 consume 981 MB; int8 en CPU consume 706 MB. En GPU con CUDA o TensorRT, las variantes fp16, fp8 y yard-q4sf16 son las recomendadas.
- GPUs recomendadas: cualquier GPU NVIDIA con CUDA para fp16 (probada en RTX 4070 Ti); TensorRT requiere GPUs que soporten FP8 (fp8) o FP4 (mxfp4). Las precisiones int16 e int8 estan pensadas para NPU, CPU, WebNN y WASM.
- Consumer GPU: si cabe en GPUs consumer con CUDA y al menos ~2 GB de VRAM, como la RTX 4070 Ti citada; en el caso de WASM/WebGPU en navegador, los recursos dependen del entorno del usuario.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y JS (onnxruntime-web); proveedores de ejecucion WebGPU, WASM, WebNN, TensorRT y CPU.
- Latencia y throughput: 41,3 llamadas/s en GPU fp16, 40,6 llamadas/s en GPU yd-q4sf16, 42,6 llamadas/s en CPU int8, 18,5 llamadas/s en CPU q8. No se detalla la latencia por peticion ni el tamano de lote usado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|---|
| Younicorn/opus-mt-ar-en-ONNX | no disponible (repo 2,7 GB; 111-219 MB por variante) | no disponible | ar, en | Apache 2.0 | ONNX (multiples precisiones) | Conversion ONNX del modelo Helsinki-NLP; fidelidad medida frente a fp32 |
| Helsinki-NLP/opus-mt-ar-en | no disponible | no disponible | ar, en | Apache 2.0 | no especificado en la informacion disponible | Modelo base original de la familia Opus-MT/Marian |
| Otros modelos de traduccion ar-en de la misma familia | no disponible | no disponible | ar, en | no disponible | no disponible | No se dispone de datos comparativos |

Las alternativas de la misma tarea o tamano no se han podido contrastar con datos numericos: la informacion disponible no incluye comparaciones con modelos de otros proveedores. La comparativa mas segura es la del modelo base del que deriva: la version ONNX mantiene la calidad del modelo original en fp16 e int16 (fidelidad 1,000) y la reduce ligeramente en int8 (0,986), q8 (0,994), yd-q4sf16 (0,990) y mxfp4 (0,980).

## Limitaciones y advertencias

- El modelo solo traduce arabe a ingles; no es un modelo generativo general y carece de capacidades de razonamiento, codigo o matematicas.
- No hay informacion sobre sesgos del corpus de entrenamiento original, por lo que pueden aparecer sesgos de genero, dialecto o dominio.
- Riesgo de alucinacion y errores en entradas ambiguas, propias de los modelos de traduccion neuronal; conviene validar terminos tecnicos y nombres propios.
- No se documenta la longitud de contexto del modelo; las entradas muy largas pueden degradar la calidad o provocar truncamiento.
- Limitaciones de idioma: no se documentan variantes dialectales del arabe.
- En la precision mxfp4, la velocidad y la memoria no se han medido en la maquina de pruebas; su uso en produccion requiere hardware con soporte FP4.
- Con `onnxruntime-web`, la WebGPU antigua del import `onnxruntime-web` produce salidas incorrectas con algunos grafos fp16; es obligatorio usar `onnxruntime-web/webgpu` 1.30 o superior.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir localmente la medicion de fidelidad frente a fp32.
- La licencia Apache 2.0 es permisiva y permite uso comercial; sin embargo, conviene revisar las condiciones del modelo base original en caso de redistribucion.
- La memoria publicada corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- El autor de la conversion no es el autor original del modelo; existe un riesgo de mantenimiento si el modelo base se actualiza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/opus-mt-ar-en-ONNX
- Modelo base original: https://huggingface.co/Helsinki-NLP/opus-mt-ar-en
- ONNX Runtime: https://onnxruntime.ai/
- Documentacion de ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- Repositorio de OPUS-MT: https://github.com/Helsinki-NLP/OPUS-MT
- Referencia OCP Microscaling (MXFP4): no se ha incluido enlace en la informacion disponible
