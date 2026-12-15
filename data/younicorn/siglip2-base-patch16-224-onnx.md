# Younicorn/siglip2-base-patch16-224-ONNX

## Resumen

`Younicorn/siglip2-base-patch16-224-ONNX` es una conversion a formato ONNX del modelo de vision-lenguaje SigLIP 2 en su variante base con patch de 16x16 y resolucion de entrada 224x224, originalmente publicado por Google bajo el identificador `google/siglip2-base-patch16-224`. El repositorio agrupa en un unico espacio los grafos ONNX de todos los componentes del modelo en multiples precisiones (fp16, fp8, int16, q4, q4f16, q8f16 y una cuantizacion dinamica propia denominada Youni Dynamic), de modo que cualquier runtime compatible con ONNX Runtime puede cargarlos directamente desde Python, C++, C#, WebGPU, WASM o transformers.js.

La relevancia de esta publicacion radica en que facilita el despliegue de SigLIP 2 fuera del ecosistema PyTorch, con variantes cuantizadas que reducen el peso desde los 751 MB de la version fp16 hasta los 256 MB de la variante `yd-q4mf16`, manteniendo una fidelidad coseno frente al grafo float32 de referencia entre 0,929 y 1,000 segun la precision. El autor ha medido velocidad y memoria en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29, lo que aporta datos concretos de rendimiento listos para produccion.

El modelo base SigLIP 2 es un codificador vision-lenguaje de tipo contrastivo, pensado para tareas de alineamiento imagen-texto como clasificacion zero-shot, recuperacion multimodal o extraccion de embeddings. Esta ficha describe el paquete ONNX y sus caracteristicas de despliegue, dado que el repositorio no incluye informacion adicional sobre el entrenamiento del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-lenguaje contrastivo, transformer con patch 16x16 y entrada 224x224) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no generativo de texto) |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), q4, q4f16, q8f16, yd-q4mf16 (Youni Dynamic, 4,85 bits de media) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (grafos `onnx/{component}_{precision}.onnx` con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El repositorio contiene los grafos ONNX exportados del modelo `google/siglip2-base-patch16-224`. SigLIP 2 es la segunda generacion de la familia SigLIP de Google, un codificador vision-lenguaje contrastivo que sustituye la perdida softmax por una perdida sigmoide, lo que permite entrenar con pares imagen-texto de forma mas eficiente. La variante base utiliza parches de 16x16 sobre imagenes de 224x224 pixeles. El repositorio no documenta detalles del entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos no estan disponibles en la informacion proporcionada.

La innovacion de este paquete es la conversion a ONNX con cuantizacion multiple y verificada. El autor reporta fidelidad coseno frente al grafo float32 de referencia: 1,000 para fp16 y q8f16, 0,999 para int16, 0,980 para yd-q4mf16, 0,964 para fp8 y q4f16, y 0,929 para q4. Las variantes que perdian calidad o no aportaban ganancia fueron eliminadas. Los grafos float32 de referencia no se publican. Los pesos se distribuyen como ficheros `*.onnx_data` junto a cada grafo `.onnx`, y el repositorio completo ocupa 6,1 GB.

## Capacidades

- Codificacion de imagenes y texto en un espacio compartido para tareas contrastivas (imagen-texto).
- Clasificacion zero-shot de imagenes mediante prompts textuales.
- Recuperacion multimodal imagen-texto y texto-imagen (busqueda semantica).
- Extraccion de embeddings visuales y textuales para sistemas de recomendacion o indexado.
- Ejecucion en multiples backends via ONNX Runtime: Python, C++, C#, WebGPU, WASM, WebNN, TensorRT y transformers.js.
- Ejecucion en GPU (CUDA, TensorRT), CPU, NPU y navegador (WebGPU, WASM) segun la precision elegida.
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Busqueda semantica de imagenes en un catalogo: usar la variante `fp16` (751 MB, 76 runs/s en GPU) para codificar las imagenes y los textos de consulta y recuperar las mas cercanas por similitud coseno, con latencia baja en una RTX 4070 Ti.
- Clasificacion zero-shot en produccion sin reentrenamiento: emplear `q8f16` (587 MB, fidelidad 1,000) para etiquetar imagenes contra un conjunto de prompts textuales definidos por negocio, manteniendo la calidad del modelo float32.
- Moderacion de contenido visual: desplegar `yd-q4mf16` (256 MB, 64,6 runs/s en GPU, fidelidad 0,980) en un servidor con GPU modesta para filtrar imagenes en tiempo real con un coste de memoria de 487 MB.
- Despliegue en navegador o edge: usar `q4f16` (500 MB, WebGPU/WASM) o `fp16` en WebGPU para aplicaciones cliente que necesitan codificar imagenes localmente sin enviar datos a un servidor.
- Procesamiento en CPU sin GPU: elegir `q4` (896 MB, 7,3 runs/s en CPU) cuando no hay acelerador disponible, aceptando una fidelidad de 0,929 a cambio de ejecucion puramente en CPU.
- Aceleracion con TensorRT: usar `fp8` (379 MB, 79,5 runs/s, fidelidad 0,964) en un pipeline TensorRT para maximizar throughput en GPU con precision reducida.
- Sistemas de recomendacion multimodal: generar embeddings con `int16` (975 MB, fidelidad 0,999) en NPU o CPU para indexar imagenes y textos y alimentar un motor de recomendacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor si reporta metricas de despliegue (fidelidad coseno frente a float32, velocidad en runs/s y memoria en MB) medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Fidelidad (coseno vs float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 751 MB | GPU, CPU, WebGPU, WASM | 1,000 | 76,0 runs/s (GPU) | 1.093 MB |
| fp8 | 379 MB | TensorRT, CUDA | 0,964 | 79,5 runs/s | 871 MB |
| int16 | 975 MB | NPU, CPU, WebNN, WASM | 0,999 | no disponible | no disponible |
| q4 | 896 MB | CPU, WASM | 0,929 | 7,3 runs/s | 884 MB |
| q4f16 | 500 MB | GPU, CPU, WebGPU, WASM | 0,964 | 70,1 runs/s (GPU) | 709 MB |
| q8f16 | 587 MB | GPU, CPU, WASM | 1,000 | 61,9 runs/s (GPU) | 869 MB |
| yd-q4mf16 | 256 MB | GPU, CPU, WASM | 0,980 | 64,6 runs/s (GPU) | 487 MB |

Notas del autor: una ejecucion es una llamada de cada componente sobre entradas grabadas; la velocidad y memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila `fp16`; los datos vacios no se midieron en las condiciones propias de esa precision.

## Requisitos de hardware

- VRAM estimada: entre 487 MB (yd-q4mf16) y 1.093 MB (fp16) en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: el autor ha validado en NVIDIA RTX 4070 Ti (12 GB); `fp8` requiere TensorRT o CUDA; `fp16`, `q4f16`, `q8f16` y `yd-q4mf16` funcionan en GPU con CUDA.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 2 GB de VRAM para las variantes cuantizadas; la RTX 4070 Ti es la referencia medida.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebGPU, WASM, WebNN), TensorRT para `fp8`, transformers.js para navegador.
- Latencia y throughput: 76,0 runs/s (`fp16`), 79,5 runs/s (`fp8`), 70,1 runs/s (`q4f16`), 64,6 runs/s (`yd-q4mf16`), 61,9 runs/s (`q8f16`) en GPU; 7,3 runs/s (`q4`) en CPU i7-8700K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/siglip2-base-patch16-224-ONNX | no disponible | no disponible | 76 runs/s fp16 en RTX 4070 Ti; fidelidad 0,929-1,000 | apache-2.0 | ONNX en Hugging Face |
| google/siglip2-base-patch16-224 | no disponible | no disponible | no disponible en la informacion | apache-2.0 | PyTorch/safetensors en Hugging Face |
| Otras variantes SigLIP 2 (large, so400m) | no disponible | no disponible | no disponible en la informacion | apache-2.0 | Hugging Face |

No se dispone de datos comparativos de benchmarks frente a otros modelos en la informacion proporcionada. La comparativa se limita al modelo base original (formato PyTorch) y a esta conversion ONNX cuantizada, que anade soporte multi-runtime y opciones de cuantizacion verificada.

## Limitaciones y advertencias

- El repositorio no documenta sesgos conocidos del modelo original; al ser un codificador contrastivo hereda los sesgos de los datos de entrenamiento de SigLIP 2, no detallados aqui.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la clasificacion zero-shot puede producir etiquetas incorrectas si los prompts no estan bien disenados.
- Limitaciones de contexto o idioma: no disponible; el modelo es de vision-lenguaje y no generativo, por lo que no tiene ventana de contexto conversacional.
- Restricciones de licencia: apache-2.0, permisiva para uso comercial, heredada de `google/siglip2-base-patch16-224`.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la fidelidad reportada sin el modelo original.
- Las metricas de velocidad y memoria se midieron en un hardware concreto (RTX 4070 Ti, i7-8700K) y con ONNX Runtime 1.29; otros entornos pueden diferir.
- La variante `q4` en CPU rinde solo 7,3 runs/s, insuficiente para cargas de alta concurrencia.
- El repositorio ocupa 6,1 GB por incluir todas las precisiones; en despliegue conviene descargar solo los ficheros de la precision elegida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/siglip2-base-patch16-224-ONNX
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
