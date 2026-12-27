# Younicorn/opus-mt-bn-en-ONNX

## Resumen

`Younicorn/opus-mt-bn-en-ONNX` es una conversion a ONNX del modelo de traduccion automatica `Helsinki-NLP/opus-mt-bn-en`, un modelo Marian (transformer encoder-decoder) entrenado para traducir de bengali (bn) a ingles (en). El repositorio lo publica el usuario Younicorn y reune, en un unico paquete de 2,9 GB, todas las variantes de precision del grafo ONNX: fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4, cada una con sus pesos externos (`*.onnx_data`).

El objetivo no es ofrecer un modelo nuevo, sino facilitar el despliegue del modelo original en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js), incluyendo entornos de navegador con WebGPU y WASM. La relevancia practica esta en que permite ejecutar un traductor bn-en en hardware modesto: las variantes cuantizadas ocupan desde 121 MB (yd-q4sf16) hasta 528 MB (int16/int8), frente a los 285 MB de fp16, con fidelidad respecto al grafo float32 de referencia entre 0,968 y 1,000 segun la precision.

El modelo mantiene la licencia Apache 2.0 heredada de Helsinki-NLP y soporta unicamente el par de idiomas bengali-ingles. Su valor esta en la portabilidad y en la cuantizacion, no en capacidades generativas generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarianMT (transformer encoder-decoder) |
| Parametros totales | no disponible (tamano por precision: 121 MB a 528 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), int8 (W8A8 estatico), q8 (int8 dinamico), yd-q4sf16 (4,5 bits medios, computo fp16), mxfp4 (bloques de 32 con escala compartida) |
| Idiomas soportados | bengali (bn), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); fp32 de referencia no publicado |

Tabla de precisiones publicada por el autor (medida en RTX 4070 Ti de 12 GB e Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Ejecucion | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 285 MB | GPU, CPU, WebGPU, WASM | 1,000 | 41,6 runs/s (GPU) | 1.253 MB |
| fp8 | 235 MB | TensorRT, CUDA | 0,997 | no disponible | no disponible |
| int16 | 528 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| int8 | 528 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,997 | 24,8 runs/s (CPU) | 530 MB |
| q8 | 144 MB | CPU, WASM | 0,995 | 41,1 runs/s | 176 MB |
| yd-q4sf16 | 121 MB | GPU, CPU, WASM | 0,990 | 40,3 runs/s (GPU) | 1.127 MB |
| mxfp4 | 173 MB | TensorRT, CPU | 0,968 | no disponible | no disponible |

## Arquitectura y entrenamiento

Se trata de una instancia de MarianMT, la arquitectura de traduccion neuronal de OPUS-MT desarrollada por el grupo Language Technology de la Universidad de Helsinki. Es un transformer encoder-decoder estandar, orientado especificamente a traduccion secuencia a secuencia, sin mecanismos MoE, SSM ni atencion lineal. El modelo original fue entrenado sobre corpus paralelos de OPUS; los datos concretos de entrenamiento (numero de tokens, composicion del dataset, uso de tecnicas de ajuste como RLHF o DPO) no estan disponibles en la informacion proporcionada.

La innovacion de este repositorio no reside en el entrenamiento sino en el empaquetado: el autor ha exportado el modelo original a ONNX y ha generado varias precisiones con fidelidad controlada respecto al grafo float32 de referencia. Se indica que las variantes que perdian calidad o no aportaban nada fueron eliminadas y no se listan. La precision `mxfp4` usa el formato de microescalado OCP (bloques de 32 con una escala compartida); ONNX Runtime 1.29 no dispone de kernel que compute float4 en la maquina de pruebas, por lo que su fidelidad se midio decodificando los pesos a float16 y no se publican velocidad ni memoria. Para el navegador, el autor indica que WebGPU requiere `onnxruntime-web` 1.30 o posterior con el provider `webgpu`; la importacion clasica de `onnxruntime-web` mantiene un provider WebGPU antiguo que produce salidas incorrectas en algunos grafos fp16.

## Capacidades

- Traduccion automatica bengali a ingles (unico par de idiomas soportado).
- Ejecucion en multiples runtimes ONNX: Python, C++, C#, JS/TS via transformers.js.
- Despliegue en navegador mediante WebGPU o WASM con onnxruntime-web 1.30+.
- Ejecucion en hardware variado: GPU (CUDA, TensorRT, WebGPU), CPU, NPU y WebNN segun la precision.
- Cuantizacion dinamica y estatica para reducir huella de memoria (hasta 121 MB en yd-q4sf16).
- No soporta tool calling, function calling, razonamiento multi-paso, agentes ni multimodalidad.
- No dispone de modo de pensamiento (etiquetas think) ni de capacidades de audio o vision.
- No es multilingue fuera del par bn-en.

## Casos de uso

- Traduccion de documentos bengali a ingles en entornos con recursos limitados: usar la variante `q8` (144 MB) en CPU para procesar lotes de frases o parrafos en un servidor pequeno, con fidelidad de 0,995 frente a float32.
- Procesamiento de noticias y contenidos web en bengali: integrar la variante `fp16` en un servicio backend en GPU (41,6 runs/s en RTX 4070 Ti) para traducir titulares y articulos de forma casi instantanea.
- Aplicaciones web sin backend: cargar la variante `fp16` o `q8` con onnxruntime-web (WebGPU/WASM) para ofrecer traduccion en el navegador del usuario sin enviar texto a servidores externos, utilizando onnxruntime-web 1.30+.
- Sistemas de atencion al cliente con corpus en bengali: normalizar consultas de usuarios bengali a ingles antes de pasarlas a un LLM o a un motor de recuperacion, actuando como capa SQL-trady de preprocesado.
- Investigacion en traduccion automatica de bajos recursos: usar las distintas precisiones como linea base reproducible para comparar fidelidad y latencia con ONNX Runtime en una GPU domestica (RTX 4070 Ti) o CPU (i7-8700K).
- Despliegue en dispositivos con NPU o WebNN: emplear `int16` o `int8` que mantienen fidelidad de 0,997 y 1,000 respectivamente para escenarios de inferencia en el borde.
- Pipelines de transcripcion y subtitulado: traducir transcripciones ASR en bengali a ingles en lotes con `yd-q4sf16` (40,3 runs/s en GPU, 121 MB) para ahorrar VRAM en pipelines con otros modelos en la misma GPU.

## Benchmarks y rendimiento

El autor no publica metricas de calidad de traduccion (BLEU, chrF, COMET) en la informacion disponible. La unica tabla de rendimiento es la fidelidad (similitud coseno de salidas respecto al grafo float32) y las tasas de ejecucion incluidas en la seccion de especificaciones tecnicas. No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K, ya que el modelo no esta orientado a esas tareas.

## Requisitos de hardware

- VRAM/memoria observada por el autor (RTX 4070 Ti, 12 GB; i7-8700K): fp16 1.253 MB, int8 530 MB, q8 176 MB, yd-q4sf16 1.127 MB. fp8, int16 y mxfp4 sin datos de memoria.
- GPU recomendadas: RTX 4070 Ti (probada, 12 GB); el modelo cabe holgadamente en GPUs consumer de gama media y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en consumer GPU: si, cualquier GPU con al menos ~1,5 GB de VRAM libre para fp16 o yd-q4sf16 en carga ligera, y en CPU para q8/int8.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Node), transformers.js, onnxruntime-web (WebGPU/WASM, version 1.30+), TensorRT y CUDA para fp8, WebNN y NPU para int16/int8.
- Latencia y throughput observados: fp16 41,6 runs/s en GPU; q8 41,1 runs/s; yd-q4sf16 40,3 runs/s en GPU; int8 24,8 runs/s en CPU. Un "run" es una llamada de todos los componentes sobre entradas grabadas. No se publica longitud de secuencia ni tamaño de lote exacto.
- Hit de memoria adicional: ONNX Runtime con su pool por defecto o lotes mayores consume mas memoria de la reportada.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt-bn-en-ONNX | ~121-528 MB por precision | no disponible | fidelidad 0,968-1,000 vs fp32; 24,8-41,6 runs/s | Apache 2.0 | Hugging Face (ONNX) |
| Helsinki-NLP/opus-mt-bn-en (original) | no disponible | no disponible | referencia; sin metricas publicadas en la info | Apache 2.0 | Hugging Face (PyTorch) |
| Modelos NLLB / M2M100 (familia, fuera de la info) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Solo traduce bengali a ingles; no soporta la direccion inversa ni otros idiomas.
- No dispone de ventana de contexto documentada; el comportamiento con secuencias largas no esta medido.
- Las cuantizaciones mas agresivas (`mxfp4`, yd-q4sf16) degradan la fidelidad a 0,968 y 0,990 respectivamente; `mxfp4` ademas carece de mediciones reales de velocidad y memoria en ONNX Runtime 1.29.
- El uso de WebGPU en navegador exige onnxruntime-web 1.30 o posterior con `executionProviders: ["webgpu"]`; con la importacion clasica algunos grafos fp16 producen salidas incorrectas.
- `mxfp4` esta pensado para GPUs que computen FP4; en maquinas sin esos kernels no se recomienda su uso en produccion.
- El modelo base Marian no incluye filtros de contenido ni garantias de fidelidad semantica; el riesgo de alucinacion en traduccion (omisiones o adiciones) no esta evaluado en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso en produccion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los datos de entrenamiento originales de OPUS-MT para requisitos adicionales de atribucion.
- Los datos de velocidad y memoria se midieron en un hardware concreto (RTX 4070 Ti, i7-8700K) con ONNX Runtime 1.29; los valores escalaran segun el entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/opus-mt-bn-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-bn-en
- Documentacion de ONNX Runtime WebGPU y WASM: no disponible en los datos proporcionados
- Paper o blog del autor: no disponible en los datos proporcionados
- Repositorio de codigo del autor: no disponible en los datos proporcionados
