# Younicorn/opus-mt-en-vi-ONNX

## Resumen

`opus-mt-en-vi-ONNX` es una coleccion de grafos ONNX cuantizados del modelo de traduccion automatica `Helsinki-NLP/opus-mt-en-vi`, publicada por el usuario Younicorn. El modelo base es una red neuronal de traduccion Marian (transformer encoder-decoder) entrenada para traducir de ingles a vietnamita, y esta version empaqueta multiples precisiones (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4) en un unico repositorio para su despliegue directo con ONNX Runtime en Python, C++, C#, transformers.js o navegador.

Su relevancia practica reside en que permite ejecutar traduccion en->vi con un peso de entre 101 MB y 200 MB segun la precision, con fidelidad coseno entre 0,970 y 1,000 respecto al grafo float32 de referencia, y con soporte para GPU (CUDA/TensorRT), CPU, NPU, WebGPU y WASM. El autor midio velocidad y memoria en una RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29, reportando hasta 46,0 ejecuciones por segundo en CPU (int8) y 40,5 en GPU (fp16).

Se trata, por tanto, de un artefacto de despliegue y no de un modelo nuevo: no aporta pesos entrenados por el autor, sino conversiones y cuantizaciones del modelo Marian original bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), int8 (W8A8 estatico), q8 (int8 dinamico), yd-q4sf16 (4,5 bits de media, computo fp16), mxfp4 (MXFP4, bloques de 32) |
| Idiomas soportados | en, vi |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Precisiones publicadas, con tamano, plataformas, fidelidad coseno respecto a float32, velocidad y memoria segun el autor:

| Precision | Tamano | Plataformas | Fidelidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 200 MB | GPU, CPU, WebGPU, WASM | 1,000 | 40,5 runs/s (GPU) | 1.479 MB |
| fp8 | 154 MB | TensorRT, CUDA | 0,997 | no disponible | no disponible |
| int16 | 156 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| int8 | 155 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,970 | 46,0 runs/s (CPU) | 633 MB |
| q8 | 101 MB | CPU, WASM | 0,989 | 19,5 runs/s | 304 MB |
| yd-q4sf16 | 141 MB | GPU, CPU, WASM | 0,993 | 37,8 runs/s (GPU) | 981 MB |
| mxfp4 | 136 MB | TensorRT, CPU | 0,976 | no disponible | no disponible |

## Arquitectura y entrenamiento

El modelo base es `Helsinki-NLP/opus-mt-en-vi`, de la familia OPUS-MT de Helsinki-NLP, basado en la arquitectura Marian: un transformer encoder-decoder con mecanismos de atencion estandar orientado a traduccion neuronal. La model card de esta version ONNX no detalla el numero de capas, dimension del modelo, cabezas de atencion ni la longitud maxima de secuencia, y tampoco se han aportado datos sobre tokens de entrenamiento, composicion del corpus ni si hubo RLHF o DPO.

La conversion publicada mantiene los pesos en archivos ONNX con datos externos (`*.onnx_data`) y ofrece todas las precisiones en un mismo repositorio, con la nomenclatura `onnx/{component}_{precision}.onnx`. El autor indica que las variantes que perdian calidad o no aportaban nada fueron eliminadas, y que los grafos float32 de referencia no se publican (solo se usaron para medir fidelidad). Para mxfp4 se almacena en bloques de 32 con una escala compartida segun OCP Microscaling; como ONNX Runtime 1.29 no dispone de kernel para calcular floats de 4 bits en la maquina de pruebas, la calidad se midio decodificando los pesos a float16, de modo que no se reportan velocidad ni memoria para esa precision.

## Capacidades

- Traduccion de textos de ingles a vietnamita (tarea principal, `pipeline_tag: translation`).
- Ejecucion mediante ONNX Runtime en Python, C++, C#, transformers.js y navegador.
- Aceleracion por GPU (CUDA, TensorRT), CPU, NPU y entornos web (WebGPU y WASM) segun la precision elegida.
- Cuantizaciones estaticas y dinamicas que cubren desde int8 en CPU hasta FP8/TensorRT y MXFP4 en hardware compatible con FP4.
- Soporte en navegador con onnxruntime-web 1.30 o superior; el autor advierte que la importacion `onnxruntime-web/webgpu` es necesaria para el proveedor WebGPU correcto y que con la importacion clasica algunos grafos fp16 producen salidas incorrectas.
- No consta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Traduccion de documentacion tecnica en->vi en pipelines offline: los grafos int8 (155 MB) o q8 (101 MB) permiten procesar lotes de documentos en servidores sin GPU con una fidelidad coseno de 0,970 y 0,989 respectivamente frente al modelo float32.
- Traduccion en tiempo real de tuits, opiniones o mensajes cortos en aplicaciones web: con fp16 en WebGPU (200 MB) o WASM se obtiene una latencia estimada de decenas de milisegundos por peticion segun los 40,5 runs/s reportados en GPU.
- Internacionalizacion de interfaces y catalogos de producto: el modelo traduce cadenas cortas en->vi; al ser Marian, no sirve para instrucciones de formato complejas ni para idiomas distintos de ingles y vietnamita.
- Preprocesado en buscadores y motores de recuperacion: traduccion de consultas y documentos en->vi antes de indexar en un indice en vietnamita, ejecutando la inferencia en CPU con int8 o q8.
- Servicio de traduccion en el borde (edge/NPU): la variante int16 (A16W8) mantiene fidelidad 1,000 respecto a float32 y esta pensada para NPU y WebNN, adecuada en dispositivos empotrados o moviles con esos aceleradores.
- Despliegue embebido en escritorio (C#, C++) o extensiones: integracion directa en aplicaciones .NET o C++ mediante ONNX Runtime con la precision q8 o int8 para minimizar huella de memoria (304 MB y 633 MB medidos).
- Prototipado rapido en navegador: uso de transformers.js con WebGPU para demos de traduccion en->vi sin backend, cargando los grafos fp16 desde este repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni BLEU/COMET reportados en la model card). Los unicos datos de rendimiento son los de conversion ONNX: la tabla de fidelidad coseno, velocidad (runs/s) y memoria ya recogida en especificaciones tecnicas, medida en una RTX 4070 Ti (12 GB) y un i7-8700K con ONNX Runtime 1.29.

## Requisitos de hardware

- VRAM/memoria estimada: el autor mide memoria de proceso de 1.479 MB (fp16 en GPU), 981 MB (yd-q4sf16 en GPU) y 633 MB (int8 en CPU); para q8 se reportan 304 MB.
- Tamano en disco por variante: 101 MB (q8), 136 MB (mxfp4), 141 MB (yd-q4sf16), 154 MB (fp8), 155 MB (int8), 156 MB (int16), 200 MB (fp16). El repositorio completo ocupa 2,4 GB.
- GPU recomendadas: cualquier GPU con CUDA suficiente para 1-1,5 GB de memoria; la medicion de referencia se hizo en una RTX 4070 Ti. Para fp8 se requiere TensorRT/CUDA; para mxfp4 se recomienda hardware con computo FP4. La compatibilidad con A100 u H100 no esta documentada explicitamente en la model card.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer reciente (menos de 2 GB de memoria para fp16, menos de 1 GB para yd-q4sf16 y alrededor de 0,3-0,6 GB para q8/int8), ademas de en CPU y en navegador.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebNN, WebGPU, TensorRT, CUDA), transformers.js en navegador y onnxruntime-web 1.30 o superior para WASM y WebGPU. No consta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 40,5 runs/s en GPU con fp16, 37,8 runs/s en GPU con yd-q4sf16, 46,0 runs/s en CPU con int8 y 19,5 runs/s con q8. Una ejecucion corresponde a una llamada de todos los componentes sobre entradas grabadas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/opus-mt-en-vi-ONNX` | Marian (transformer) | no disponible | Fidelidad coseno 0,970-1,000 frente a float32; 40-46 runs/s en GPU/CPU | apache-2.0 | Repositorio ONNX multiplataforma, 35 descargas y 0 likes |
| `Helsinki-NLP/opus-mt-en-vi` | Marian (transformer) | no disponible | Modelo float32 de referencia del que derivan los grafos; sin miniatura ONNX propia | apache-2.0 | Formato PyTorch original en Hugging Face |
| Otras traducciones en->vi de OPUS-MT o NLLB (no presentes en la informacion) | transformer | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con el propio modelo base `Helsinki-NLP/opus-mt-en-vi`: misma arquitectura y licencia, pero sin las cuantizaciones ni el empaquetado ONNX que reducen el peso de 200 MB a 101 MB en q8 y facilitan el despliegue en CPU, WebGPU y WASM. El autor no documenta ni compara otras alternativas en su model card.

## Limitaciones y advertencias

- Solo traduce ingles a vietnamita; no soporta otros idiomas, direccion inversa ni tareas generativas fuera de la traduccion.
- No se detallan sesgos, datos de entrenamiento ni evaluacion de calidad de traduccion (BLEU, COMET) en la informacion disponible.
- Riesgo de alucinacion y errores de traduccion en entradas fuera de dominio o de longitud larga, como en cualquier modelo Marian; no se documenta la longitud maxima de contexto.
- Las cuantizaciones pierden fidelidad: int8 baja a 0,970 y mxfp4 a 0,976 de similitud coseno respecto a float32; la variante de mayor fidelidad es fp16 o int16, esta ultima sin medicion de velocidad ni memoria.
- mxfp4 no dispone de kernel en ONNX Runtime 1.29 en la maquina de pruebas; solo esta pensado para GPUs con computo FP4 y no se han publicado velocidad ni memoria.
- En navegador, usar onnxruntime-web 1.30 o posterior e importar `onnxruntime-web/webgpu`; la importacion clasica de WebGPU produce salidas incorrectas con algunos grafos fp16.
- La memoria medida es a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero no se documentan garantias ni condiciones adicionales.
- El repositorio tiene muy poca traccion (35 descargas, 0 likes) y no se han publicado resultados de benchmarks; conviene validar la calidad en el dominio propio antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-vi-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-vi
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios de codigo adicionales ni demos.
