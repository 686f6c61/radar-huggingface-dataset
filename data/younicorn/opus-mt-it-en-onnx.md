# Younicorn/opus-mt-it-en-ONNX

## Resumen
Repositorio de grafos ONNX del modelo de traduccion automatica Helena-NLP `Helsinki-NLP/opus-mt-it-en`, publicado por el usuario Younicorn. Incluye el modelo en multiples precisiones (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4) para su uso directo en ONNX Runtime desde Python, C++, C#, transformers.js o en navegador via WebGPU y WASM. La tarea es traduccion italiano-ingles.

El modelo base es un transformer Marian entrenado por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS, pensado para traduccion neuronal de calidad en un tamano compacto. Este repositorio lo empaqueta en un formato portatil y cuantizado, lo que permite ejecutarlo en CPU, GPU o incluso en el navegador sin depender de PyTorch.

Su relevancia actual reside en que unifica todas las precisiones en un mismo repositorio y documenta fidelidad, velocidad y memoria de cada una, lo que facilita elegir el equilibrio adecuado entre calidad y recursos para despliegues de traduccion ligeros en produccion o en cliente.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder Marian (modelo base Helsinki-NLP/opus-mt-it-en) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8 estatico), q8 (int8 dinamico), yd-q4sf16 (4,5 bits de media, computo fp16), mxfp4 (4-bit float en bloques de 32) |
| Idiomas soportados | italiano (it) a ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (grafos `.onnx` con pesos externos `.onnx_data`) |

## Arquitectura y entrenamiento
El modelo base `Helsinki-NLP/opus-mt-it-en` es un transformer encoder-decoder de la familia Marian, entrenado por el grupo de Tecnologias del Lenguaje de la Universidad de Helsinki (proyecto OPUS) para traduccion automatica neuronal. Este repositorio no reentrena el modelo: exporta los pesos originales a grafos ONNX y genera variantes cuantizadas con distintos esquemas de precision.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Las innovaciones tecnicas destacables de este repositorio son la cuantizacion dinamica propia `yd-q4sf16` (Youni Dynamic, 4,5 bits de media con computo fp16) y el empaquetado MXFP4 con bloques de 32 y escala compartida segun el estandar OCP Microscaling. Las variantes que perdian calidad o no aportaban ventaja fueron descartadas.

## Capacidades
- Traduccion automatica de italiano a ingles.
- Generacion de texto secuencial (idioma destino en ingles).
- Ejecucion multiplataforma via ONNX Runtime en Python, C++, C#, transformers.js y navegador.
- Soporte de WebGPU y WASM en navegador con onnxruntime-web 1.30 o superior.
- Uso en CPU (int8, q8, int16, mxfp4), GPU NVIDIA (fp16, fp8, yd-q4sf16) y aceleradores (NPU, TensorRT, WebNN).
- Compatible con despliegue ligero y offline sin dependencia de PyTorch.
- No dispone de vision, audio, tool calling ni modos de razonamiento extendido.

## Casos de uso
- Traduccion de documentacion tecnica de italiano a ingles en pipelines por lotes, aprovechando el modelo q8 o int8 en CPU para reducir coste de infraestructura.
- Internacionalizacion de interfaces web en el cliente: el grafo `q8` o `fp16` puede ejecutarse en el navegador con WebGPU/WASM, traduciendo contenido de usuario sin enviar datos a un servidor.
- Procesado de contenidos editoriales y articulos italianos para su publicacion en ingles, usando `fp16` en GPU para preservar calidad cercana a float32.
- Traduccion en tiempo real de mensajes de chat o soporte al cliente, con `yd-q4sf16` para mantener latencia baja (36,6 ejecuciones/s) en GPU.
- Integracion en aplicaciones de escritorio o moviles con ONNX Runtime en C#/C++ para traduccion offline.
- Servicios de traduccion en dispositivos con NPU o TensorRT, usando `int8`, `int16` o `fp8` segun el acelerador disponible.
- Preprocesado de corpora italianos para proyectos de investigacion NLP en ingles, con cuantizaciones compactas para ahorrar almacenamiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (BLEU, MMLU, HumanEval, etc.) en la informacion disponible. El autor publica metricas internas de fidelidad a float32, velocidad y memoria en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29:

| Precision | Tamano | Plataforma | Fidelidad (coseno vs float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 255 MB | GPU, CPU, WebGPU, WASM | 1,000 | 38,9 ejec/s (GPU) | 2.137 MB |
| fp8 | 196 MB | TensorRT, CUDA | 0,997 | no disponible | no disponible |
| int16 | 566 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| int8 | 565 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,982 | 21,2 ejec/s (CPU) | 945 MB |
| q8 | 129 MB | CPU, WASM | 0,988 | 14,3 ejec/s | 423 MB |
| yd-q4sf16 | 198 MB | GPU, CPU, WASM | 0,986 | 36,6 ejec/s (GPU) | 1.445 MB |
| mxfp4 | 190 MB | TensorRT, CPU | 0,981 | no disponible | no disponible |

La medida de velocidad corresponde a una ejecucion de todos los componentes del modelo sobre entradas grabadas.

## Requisitos de hardware
- VRAM estimada: 2.137 MB para fp16 en GPU con un batch pequeno y pool de memoria predeterminado de ONNX Runtime; 1.445 MB para yd-q4sf16.
- GPU recomendadas: NVIDIA con CUDA para fp16, fp8 y yd-q4sf16; TensorRT para fp8, int8 y mxfp4.
- Cabe en GPU consumer: si, el autor reporta mediciones en una RTX 4070 Ti (12 GB) y el consumo es inferior a 2,2 GB en las variantes probadas.
- CPU: int8 (945 MB, 21,2 ejec/s en i7-8700K), q8 (423 MB, 14,3 ejec/s), int16 y mxfp4.
- Navegador: WebGPU con onnxruntime-web 1.30 o superior para fp16 y yd-q4sf16; WASM para fp16, int16, int8, q8 y yd-q4sf16.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transforms.js/transformers.js, onnxruntime-web; TensorRT para fp8, int8 y mxfp4; WebNN para int16 e int8.
- Latencia y throughput: segun tabla anterior (38,9 ejec/s en GPU fp16; 36,6 ejec/s GPU yd-q4sf16; 21,2 ejec/s CPU int8).
- Nota: en la version actual de ONNX Runtime 1.29 no hay kernel que compute FP4 en la maquina del autor; mxfp4 se evaluo decodificando pesos a fp16 y esta orientado a GPU con computo FP4.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt-it-en-ONNX | no disponible | no disponible | apache-2.0 | ONNX cuantizado | Hugging Face |
| Helsinki-NLP/opus-mt-it-en | no disponible | no disponible | apache-2.0 | PyTorch / safetensors | Hugging Face |
| Otros modelos Marian traducidos a ONNX | no disponible | no disponible | variable | ONNX | Hugging Face |

El principal comparable es el modelo base `Helsinki-NLP/opus-mt-it-en`, que ofrece los mismos pesos en formato PyTorch frente a las variantes ONNX cuantizadas de este repositorio. Otros modelos comparables de traduccion italiano-ingles disponibles en Hugging Face no se detallan en la informacion disponible.

## Limitaciones y advertencias
- El modelo solo admite la direccion italiano a ingles; no traduce a la inversa ni entre otros pares de idiomas.
- La calidad de la cuantizacion a 4 bits (yd-q4sf16, mxfp4) puede degradar la fidelidad respecto a float32, con cosenos de 0,986 y 0,981 respectivamente.
- mxfp4 no tiene kernel de computo FP4 en ONNX Runtime 1.29; su velocidad y memoria no se han podido medir y esta pensado para hardware con computo FP4.
- El import plano `onnxruntime-web` usa un proveedor WebGPU antiguo en el que algunos grafos fp16 producen salidas incorrectas; es necesario importar `onnxruntime-web/webgpu` 1.30 o superior.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir directamente la comparativa de fidelidad.
- La memoria reportada es para carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementa el consumo.
- Al ser un modelo de traduccion neuronal, existe riesgo de omisiones, invenciones o errores terminologicos, particularmente en dominios tecnicos o jerga.
- No se dispone de datos sobre sesgos especificos ni sobre composicion del dataset de entrenamiento.
- Licencia apache-2.0 heredada del modelo base, que permite uso comercial, pero se recomienda revisar los terminos del proyecto OPUS y del modelo original.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-it-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-it-en
- Modelo base (cuantizado referenciado): https://huggingface.co/Helsinki-NLP/opus-mt-it-en
- ONNX Runtime: https://onnxruntime.ai/
- Proyecto OPUS y modelos Marian: https://github.com/Helsinki-NLP
