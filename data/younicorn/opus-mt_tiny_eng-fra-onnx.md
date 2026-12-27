# Younicorn/opus-mt_tiny_eng-fra-ONNX

## Resumen

`Younicorn/opus-mt_tiny_eng-fra-ONNX` es una conversion a formato ONNX del modelo de traduccion automatica `Helsinki-NLP/opus-mt_tiny_eng-fra`, un transformer Marian entrenado para traducir de ingles a frances. El repositorio publica todos los grafos ONNX organizados por componente y precision (`onnx/{componente}_{precision}.onnx`, con los pesos externos en ficheros `*.onnx_data`), de modo que cualquier programa basado en ONNX Runtime (Python, C++, C#, transformers.js, WebGPU o WASM) puede cargarlos directamente.

La aportacion principal del repositorio es la bateria de cuantizaciones: fp32, fp16, int16, int8, q8, q4 y mxfp4, con medidas de tamano, fidelidad frente al grafo fp32, velocidad y memoria sobre una RTX 4070 Ti de 12 GB y un Intel i7-8700K. Los grafos q8 (34 MB) y mxfp4 (43 MB) reducen el modelo a decenas de megabytes, lo que habilita traduccion ingles-frances en navegador, en CPUs sin acelerador y en dispositivos de borde.

Es relevante ahora porque combina un modelo de traduccion pequeno y consolidado con un empaquetado de inferencia listo para produccion en multiples precisiones, con datos de fidelidad verificados. El repositorio ocupa 1,9 GB y acumula 91 descargas desde su creacion el 12 de diciembre de 2026, con licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq Marian (modelo base `Helsinki-NLP/opus-mt_tiny_eng-fra`) |
| Parametros totales | No disponible (tamano del grafo fp32: 135 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), int8 estatico (W8A8), q8 dinamico, q4 (pesos 4 bits, computo fp32), mxfp4 (OCP Microscaling, bloques de 32) |
| Idiomas soportados | Ingles (en) y frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Tabla de precisiones medida por el autor (RTX 4070 Ti 12 GB con CUDA y i7-8700K, ONNX Runtime 1.29):

| Precision | Tamano | Ejecuta en | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 135 MB | GPU, CPU, WebGPU, WASM | referencia | 79,8 runs/s (GPU) | 393 MB |
| fp16 | 68 MB | GPU, CPU, WebGPU, WASM | 1,000 | 82,0 runs/s (GPU) | 329 MB |
| int16 | 128 MB | NPU, CPU, WebNN, WASM | 1,000 | No medida | No medida |
| int8 | 128 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,997 | 74,7 runs/s (CPU) | 135 MB |
| q8 | 34 MB | CPU, WASM | 0,997 | 107,7 runs/s | 55 MB |
| q4 | 76 MB | CPU, WASM | 0,968 | 65,8 runs/s | 94 MB |
| mxfp4 | 43 MB | TensorRT, CPU | 0,964 | No medida | No medida |

Definiciones segun la model card: `int16` usa activaciones int16 y pesos int8 (A16W8); `int8` es cuantizacion estatica W8A8; `q8` es int8 dinamico en pesos y activaciones; `q4` almacena pesos de 4 bits y calcula en fp32; `mxfp4` almacena pesos como flotantes de 4 bits en bloques de 32 con una escala compartida. La fidelidad es la similitud coseno de las salidas frente al grafo fp32 sobre entradas reales. Una "run" corresponde a una llamada de todos los componentes con entradas registradas. Las precisiones que perdian calidad o no aportaban nada fueron descartadas y no figuran en el repositorio.

## Arquitectura y entrenamiento

El modelo base es un transformer encoder-decoder de la familia Marian, orientado a traduccion automatica neuronal y entrenado por el proyecto OPUS (Helsinki-NLP). La variante `tiny` indica un modelo compacto de la familia opus-mt, pensada para inferencia ligera. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del corpus (OPUS), uso de RLHF/DPO ni innovaciones tecnicas especificas del entrenamiento.

La aportacion de este repositorio es la conversion a ONNX del modelo base y su cuantizacion en siete precisiones, manteniendo el grafo fp32 como referencia. El repositorio incluye componentes separados (se menciona un decoder fusionado o su par dividido) y pesos externos junto a cada grafo. Para mxfp4, ONNX Runtime 1.29 no dispone de kernel que calcule flotantes de 4 bits en la maquina de pruebas; la calidad se midio decodificando esos mismos pesos a float16, por lo que los valores de calidad corresponden al fichero pero no se publican velocidad ni memoria. En navegador, WebGPU y WASM requieren onnxruntime-web 1.30 o superior; el import `onnxruntime-web` clasico conserva el proveedor WebGPU antiguo, con el que algunos grafos fp16 dan salidas incorrectas. WASM funciona con cualquiera de los dos imports.

## Capacidades

- Traduccion automatica de texto de ingles a frances (pipeline `translation`).
- Inferencia en multiples precisiones con distintos compromisos de tamano, velocidad y fidelidad.
- Ejecucion en GPU (CUDA), CPU, NPU, TensorRT, WebNN, WebGPU y WASM mediante ONNX Runtime.
- Integracion directa en programas ONNX Runtime de Python, C++, C# y transformers.js.
- Uso en navegador con WebGPU o WASM (onnxruntime-web >= 1.30 para WebGPU).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento en la informacion disponible.
- Soporte multilingue limitado a la direccion en->fr.

## Casos de uso

- Traduccion en navegador: cargar el grafo q8 (34 MB) o fp16 (68 MB) con onnxruntime-web y traducir texto de interfaz en cliente, sin servidor, usando el proveedor WebGPU con onnxruntime-web 1.30 o superior.
- Traduccion en el borde o sin GPU: el grafo q8 rinde 107,7 runs/s y consume 55 MB de memoria en CPU, adecuado para dispositivos con recursos limitados o entornos WASM.
- Servicio de traduccion de bajo coste en CPU: int8 estatico (W8A8) ofrece 74,7 runs/s en CPU con 135 MB de memoria y fidelidad 0,997, apropiado para microservicios sin acelerador.
- Despliegue en NPU o TensorRT: las variantes int16, int8 y mxfp4 estan orientadas a aceleradores (NPU, TensorRT, WebNN); mxfp4 apunta a GPUs que calculan FP4.
- Traduccion por lotes de documentos cortos: el grafo fp32 o fp16 con CUDA en una RTX 4070 Ti procesa aproximadamente 80 runs/s, util para pipelines de localizacion de contenidos en->fr.
- Prototipado y validacion de calidad: usar el grafo fp32 como referencia y comparar salidas coseno con las variantes cuantizadas antes de elegir precision en produccion.
- Integracion en aplicaciones de escritorio o moviles: los grafos ONNX con pesos externos se cargan desde Python, C++ o C#, sin dependencias de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de traduccion (BLEU, MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento publicados son las medidas de inferencia del repositorio:

| Precision | Tamano | Velocidad | Memoria | Fidelidad a fp32 |
|---|---|---|---|---|
| fp32 | 135 MB | 79,8 runs/s (GPU) | 393 MB | referencia |
| fp16 | 68 MB | 82,0 runs/s (GPU) | 329 MB | 1,000 |
| int8 | 128 MB | 74,7 runs/s (CPU) | 135 MB | 0,997 |
| q8 | 34 MB | 107,7 runs/s | 55 MB | 0,997 |
| q4 | 76 MB | 65,8 runs/s | 94 MB | 0,968 |

Medido en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La memoria corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.

## Requisitos de hardware

- VRAM estimada: no se dispone de la huella de VRAM; la memoria de proceso medida va de 55 MB (q8) a 393 MB (fp32).
- GPU de pruebas del autor: NVIDIA RTX 4070 Ti de 12 GB con CUDA. No se publican recomendaciones para A100, H100 u otras GPU.
- Cabe en cualquier GPU de consumo: con 55-393 MB de memoria de proceso, el modelo es viable en GPUs integradas y de gama baja.
- Plataformas de ejecucion: CUDA, CPU, NPU, TensorRT, WebNN, WebGPU y WASM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, onnxruntime-web 1.30 o superior para WebGPU. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 107,7 runs/s en q8, 74,7 runs/s en int8 (CPU), 79,8-82,0 runs/s en fp32/fp16 (GPU). No se publica latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/opus-mt_tiny_eng-fra-ONNX | No disponible (fp32: 135 MB) | No disponible | Fidelidad a fp32: 0,964-1,000 segun precision | Apache 2.0 | ONNX (7 precisiones) |
| Helsinki-NLP/opus-mt_tiny_eng-fra (base) | No disponible (mismo modelo sin cuantizar) | No disponible | Referencia fp32 | Apache 2.0 | PyTorch/transformers |
| Otras variantes opus-mt de Helsinki-NLP | No disponibles | No disponibles | No disponible | No disponible | No disponible |

La unica comparativa documentada es frente al modelo base del que deriva, que publica los pesos en formato native de transformers; este repositorio anade el empaquetado ONNX y las cuantizaciones. No hay datos de comparacion con modelos de traduccion de terceros en la informacion disponible.

## Limitaciones y advertencias

- El modelo solo traduce de ingles a frances; no cubre otras direcciones ni pares de idiomas.
- Las variantes cuantizadas pierden fidelidad frente a fp32: q4 baja a 0,968, mxfp4 a 0,964, int8 y q8 a 0,997. La fidelidad se mide como similitud coseno, no como calidad de traduccion (BLEU).
- mxfp4 no se pudo medir en velocidad ni memoria porque ONNX Runtime 1.29 carece de kernel de FP4 en la maquina de pruebas; su rendimiento real dependera de GPUs con calculo FP4.
- En navegador, onnxruntime-web clasico (import `onnxruntime-web`) usa un proveedor WebGPU antiguo con el que algunos grafos fp16 producen salidas incorrectas; hay que importar `onnxruntime-web/webgpu` 1.30 o superior para WebGPU.
- La memoria medida es a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni datos de evaluacion de calidad de traduccion.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar obligaciones de atribucion al redistribuir los grafos.
- El repositorio pesa 1,9 GB porque contiene todas las precisiones; desplegar solo los ficheros de la precision elegida reduce la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/opus-mt_tiny_eng-fra-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt_tiny_eng-fra
