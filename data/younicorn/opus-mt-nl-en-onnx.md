# Younicorn/opus-mt-nl-en-ONNX

## Resumen

`Younicorn/opus-mt-nl-en-ONNX` es un paquete de grafos ONNX cuantizados del modelo de traduccion automatica `Helsinki-NLP/opus-mt-nl-en`, un transformer Marian entrenado para traducir de neerlandes (`nl`) a ingles (`en`). El autor, Younicorn, no entrena un modelo nuevo: convierte el modelo original de OPUS-MT a ONNX Runtime y publica en un mismo repositorio varias precisiones de pesos y activaciones (FP16, FP8, int16, int8 estatico, q8 dinamico, mxfp4 y una variante propia llamada `yd-q4sf16`).

La relevancia practica del repositorio es que permite ejecutar la traduccion nl→en fuera de PyTorch, en entornos donde solo hay ONNX Runtime: servidores C++, aplicaciones C#, WebNN/WASM y, sobre todo, navegador con WebGPU. El autor aporta mediciones reales de fidelidad (similitud coseno frente al grafo float32 de referencia), tamano de fichero, velocidad y memoria en un RTX 4070 Ti de 12 GB y un Intel i7-8700K, lo que facilita elegir la precision adecuada sin probar a ciegas.

El repositorio ocupa 2,5 GB porque agrupa todas las variantes, pero cada ejecucion carga solo una de ellas: entre 115 MB (q8) y 484 MB (int16). Licencia Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq Marian (grafo ONNX exportado de Helsinki-NLP/opus-mt-nl-en) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), int8 estatico (W8A8), q8 dinamico, yd-q4sf16 (4,5 bits de media, computo fp16), mxfp4 (floats de 4 bits en bloques de 32) |
| Idiomas soportados | neerlandes (nl) como origen, ingles (en) como destino |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); cada componente en `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

El modelo base es `Helsinki-NLP/opus-mt-nl-en`, un transformer secuencia a secuencia de la familia Marian, desarrollado por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. La arquitectura corresponde al clasico encoder-decoder con atencion multi-cabeza; el repositorio no documenta el numero de capas, dimensiones ocultas ni vocabulario, ni los datos de entrenamiento exactos del modelo original: esos datos estan en la model card de Helsinki-NLP, no en esta.

Lo especifico de esta ficha es la ingenieria de conversion. Younicorn exporta el modelo a ONNX Runtime dividido por componentes (encoder y decodificador, que puede estar fusionado o en par separado) y genera variantes de cuantizacion con distintos compromisos de fidelidad, tamano y compatibilidad hardware. Descarta explicitamente las variantes que perdian calidad o no aportaban nada, y no publica los grafos float32 de referencia. Para MXFP4 indica que ONNX Runtime 1.29 no tiene kernel que calcule floats de 4 bits en la maquina de pruebas, por lo que la calidad se midio decodificando los mismos pesos a float16; esa cifra es representativa del fichero, pero no hay datos de velocidad ni memoria. No se documenta RLHF, DPO ni ningun ajuste posterior: es un modelo de traduccion supervisada.

## Capacidades

- Traduccion automatica neerlandes→ingles en un unico sentido (modelo no inverso).
- Ejecucion en ONNX Runtime desde Python, C++, C#, transformers.js y aplicaciones ONNX en general.
- Ejecucion en navegador con `onnxruntime-web` 1.30 o posterior: provider WebGPU para `fp16` (con impacto en calidad si se usa la importacion antigua de WebGPU) y WASM para las variantes compatibles.
- Compatibilidad con aceleradores heterogeneos segun precision: TensorRT y CUDA para fp8/int8/mxfp4, NPU y WebNN para int16/int8, CPU y WASM para q8, int8, int16 y yd-q4sf16.
- Precisiones con fidelidad cercana a float32: fp16 (coseno 1,000), int16 (1,000), fp8 (0,998) y yd-q4sf16 (0,992).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Traduccion en navegador sin backend: con `onnxruntime-web/webgpu` >= 1.30 y la variante `fp16` (227 MB), el navegador puede traducir neerlandes a ingles en local, sin enviar texto del usuario a un servidor; encaja en herramientas de accesibilidad, extensiones o editores web.
- Microservicio de traduccion compacto: la variante `q8` (115 MB, 17,0 runs/s en CPU) cabe en contenedores ligeros o funciones serverless sin GPU y da una fidelidad de 0,984, suficiente para traduccion de contenido no critico.
- Procesamiento por lotes en CPU en entornos sin GPU: con `int8` estatico (19,8 runs/s en CPU, 810 MB de proceso) se pueden traducir catalogos de productos, descripciones o metadatos neerlandeses a ingles dentro de un pipeline ETL.
- Despliegue en GPU con throughput alto: `fp16` alcanza 41,0 runs/s en un RTX 4070 Ti con ONNX Runtime 1.29, adecuado para una puerta de entrada de traduccion en tiempo real que atienda conversaciones o tickets.
- Integracion en aplicaciones de escritorio o moviles: las variantes `int16` e `int8` estan pensadas para NPU, CPU, WebNN y WASM, de modo que una app nativa en C++ o C# puede correr el modelo sin dependencias de PyTorch.
- Aceleracion con TensorRT en centros de datos: las variantes `fp8` (W8A8, fidelidad 0,998) y `mxfp4` estan orientadas a GPUs con computo FP8/FP4; `fp8` mantener calidad casi identica mientras reduce el fichero a 175 MB.
- Normalizacion de contenido multilingue previa a analisis: traducir evaluaciones, resenas o documentos neerlandeses a ingles antes de un pipeline de NLP en ingles (clasificacion, RAG o busqueda), usando `q8` o `yd-q4sf16` segun la critica del texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, BLEU, COMET ni similares). Las unicas metricas son las mediciones del autor sobre ONNX Runtime 1.29 en un RTX 4070 Ti (12 GB) e Intel i7-8700K:

| Precision | Tamano por ejecucion | Ejecuta en | Fidelidad (coseno vs float32) | Velocidad (runs/s) | Memoria (proceso) |
|---|---|---|---|---|---|
| fp16 | 227 MB | GPU, CPU, WebGPU, WASM | 1,000 | 41,0 (GPU) | 1.961 MB |
| fp8 | 175 MB | TensorRT, CUDA | 0,998 | no disponible | no disponible |
| int16 | 484 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| int8 | 483 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,968 | 19,8 (CPU) | 810 MB |
| q8 | 115 MB | CPU, WASM | 0,984 | 17,0 | 368 MB |
| yd-q4sf16 | 175 MB | GPU, CPU, WASM | 0,992 | 38,4 (GPU) | 1.525 MB |
| mxfp4 | 163 MB | TensorRT, CPU | 0,979 | no disponible | no disponible |

Cada «run» es una llamada de cada componente (encoder y decodificador) sobre entradas registradas. Las celdas vacias de speed y memory no se midieron en las condiciones de esa precision. La fidelidad de `mxfp4` (0,979) se obtuvo decodificando sus pesos a float16, porque ONNX Runtime 1.29 no tiene kernel de FP4 en la maquina de prueba.

## Requisitos de hardware

- VRAM: no se publican cifras de VRAM por precision, solo memoria total del proceso. Como referencia, `fp16` consume aproximadamente 1.961 MB de proceso y `yd-q4sf16` 1.525 MB en la maquina de prueba, lo que cabe sobradamente en cualquier GPU consumer moderna.
- GPU observadas: el autor mide en un NVIDIA RTX 4070 Ti de 12 GB con CUDA. `fp8` requiere computo FP8 (TensorRT/CUDA), `mxfp4` esta pensado para GPUs que calculen FP4 y en la prueba no tenia kernel nativo.
- GPU consumer: `fp16` y `yd-q4sf16` son las opciones rapidas (41,0 y 38,4 runs/s en la RTX 4070 Ti) y caben en tarjetas de 8 GB o menos incluso con margen amplio de batch.
- CPU: `q8` (17,0 runs/s, 368 MB) e `int8` (19,8 runs/s, 810 MB) son las opciones mas eficientes en Intel i7-8700K.
- Aceleradores especiales: `int16` e `int8` estan orientadas a NPU y WebNN; `int8` tambien a TensorRT.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# o transformers.js; `onnxruntime-web` 1.30 o posterior para WebGPU (`executionProviders: ["webgpu"]`) y WASM.
- Latencia y throughput: con 41,0 runs/s (fp16 en GPU) la latencia media es de unos 24 ms por run, siempre que los textos tengan longitud comparable a las entradas registradas de la medicion; no se especifican longitudes ni condiciones de batch. El autor advierte que un batch mayor o el pool de memoria por defecto de ONNX Runtime aumentan el consumo.

## Comparativa con modelos similares

| Modelo | Formato | Precision / tamano | Ejecucion | Licencia |
|---|---|---|---|---|
| Younicorn/opus-mt-nl-en-ONNX | ONNX (multi-precision) | 115 MB (q8) a 484 MB (int16) | ONNX Runtime, WebGPU, WASM, TensorRT, NPU | apache-2.0 |
| Helsinki-NLP/opus-mt-nl-en | PyTorch safetensors/bin | float32 (tamano no disponible) | PyTorch/transformers | apache-2.0 |
| Otros Marian nl-en cuantizados a GGUF | GGUF | no disponible | llama.cpp / Ollama (no verificado para Marian) | depende del autor |

No hay datos de benchmarks del modelo base ni de los alternativos en la informacion proporcionada, por lo que la comparativa se limita a formato, tamano medido, plataformas de ejecucion y licencia. La ventaja diferencial de este repositorio son las variantes WebGPU/WASM/WASM/WebNN y la fidelidad medida frente a float32.

## Limitaciones y advertencias

- Modelo unidireccional nl→en: no traduce de ingles a neerlandes.
- Solo cubre dos idiomas; para otras lenguas se necesita otro paquete.
- La fidelidad de `int8` estatico baja a 0,968 y la de `mxfp4` a 0,979 frente a float32; para calidad maxima usar `fp16` o `int16` (1,000).
- En WebGPU, la importacion generica de `onnxruntime-web` (no `/webgpu`) usa un provider antiguo con el que algunos grafos `fp16` dan salidas incorrectas; es obligatorio `onnxruntime-web/webgpu` 1.30 o posterior.
- `mxfp4` no tiene kernel de computo FP4 en ONNX Runtime 1.29 en la maquina de prueba: no hay datos de velocidad ni memoria, y la calidad se midio con pesos decodificados a float16.
- Longitud de contexto y parametros no documentados en el repositorio; el limite de tokens de entrada viene del modelo base Marian y no se especifica aqui.
- Como todo modelo de traduccion neuronal, riesgo de alucinacion o deformacion en nombres propios, jerga, textos muy largos y dominios especializados (juridico, medico) sin evaluacion de calidad sobre corpus real.
- El repositorio pesa 2,5 GB al incluir todas las variantes; en despliegue conviene descargar solo la precision necesaria.
- Sin resultados de BLEU/COMET publicados: la unica metrica disponible es la fidelidad frente al float32, que mide parecido numerico, no calidad de traduccion.
- Licencia Apache 2.0 permisiva para uso comercial, pero sin garantias; el modelo base es de Helsinki-NLP y cualquier obligacion adicional debe revisarse en su model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-nl-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-nl-en
