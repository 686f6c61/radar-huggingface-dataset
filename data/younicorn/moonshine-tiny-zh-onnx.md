# Younicorn/moonshine-tiny-zh-ONNX

## Resumen
moonshine-tiny-zh-ONNX es la conversion a formato ONNX del modelo de reconocimiento automatico del habla (ASR) UsefulSensors/moonshine-tiny-zh, orientado a transcripcion de audio en chino (zh). El repositorio, publicado por el usuario Younicorn, no contiene un modelo nuevo: empaqueta los mismos grafos de la familia Moonshine en cinco precisiones distintas (fp32, fp16, int16, q8 y q4) dentro de un unico repositorio de 0,7 GB, de modo que cualquier programa que use ONNX Runtime pueda cargarlos directamente.

El interes practico de esta ficha radica en la cuantizacion: el grafo fp32 ocupa 109 MB y el q4 baja hasta 35 MB con una fidelidad medida de 0,957 frente a float32, lo que permite ejecutar ASR en CPU, en navegador (WebGPU y WASM) o en aceleradores NPU sin depender de PyTorch. El modelo base es de tipo encoder-decoder (arquitectura Moonshine), entrenado especificamente para chino.

Se trata de un modelo pequeno ("tiny"), pensado para inferencia en dispositivo y despliegue ligero mas que para transcripcion de maxima calidad. El aviso de que los grafos requieren onnxruntime-web 1.30 o superior para WebGPU es relevante para integraciones web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder de la familia Moonshine (transformer), exportado a grafos ONNX |
| Parametros totales | No disponible (el autor no publica el recuento; el grafo fp32 pesa 109 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32, fp16, int16 (activaciones int16, pesos int8, A16W8), q8 (int8 dinamico en pesos y activaciones), q4 (pesos de 4 bits con computo en float32) |
| Idiomas soportados | Chino (zh) |
| Licencia | other, base-model-licence (la del modelo base UsefulSensors/moonshine-tiny-zh) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); ficheros `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento
El modelo es un encoder-decoder de la familia Moonshine, exportado a ONNX por componentes y precisiones: cada variante se almacena como `onnx/{component}_{precision}.onnx` con su fichero de pesos externo `*.onnx_data`. El repositorio incluye tanto el decoder fusionado como su version dividida en par; segun el autor, un programa carga uno u otro, no ambos.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del corpus, si hubo RLHF/DPO) no figuran en la informacion disponible. La unica informacion tecnica del proceso de cuantizacion es la fidelidad medida respecto al grafo float32: 1,000 para fp16 e int16, 0,997 para q8 y 0,957 para q4. El autor indica que las variantes que perdian calidad o no aportaban nada fueron eliminadas y no se listan; el grafo float32 se publica como referencia.

## Capacidades
- Reconocimiento automatico del habla en chino (pipeline `automatic-speech-recognition`).
- Ejecucion sobre ONNX Runtime en Python, C++, C#, transformers.js y navegador.
- Despliegue en GPU con CUDA, CPU, WebGPU, WASM, WebNN y NPU segun la precision.
- Variantes optimizadas para CPU y WASM (q8, q4) con fidelidad alta respecto a float32.
- No constan capacidades de vision, tool calling, agentes, razonamiento multi-paso ni modo thinking; es un modelo exclusivamente ASR.

## Casos de uso
- **Transcripcion en navegador sin backend**: con `onnxruntime-web` 1.30 o posterior y el proveedor WebGPU, o con WASM, se cargan los grafos fp16 o q8 directamente en el cliente, evitando enviar audio a un servidor.
- **Subtitulado y notas de voz en aplicaciones moviles o de escritorio**: los grafos q4 (35 MB) y q8 (38 MB) caben en memoria ligera (140 MB y 157 MB de proceso) y permiten transcripcion en tiempo casi real en CPU.
- **Aceleracion en NPU**: la variante int16 (A16W8, 33 MB) esta pensada para NPU, WebNN y WASM, util en portatiles y dispositivos con acelerador de IA integrado.
- **Procesamiento por lotes en servidor con GPU**: el grafo fp16 a 42,7 ejecuciones/s en una RTX 4070 Ti permite transcripcion masiva de audio en chino con alta fidelidad.
- **Integracion en pipelines C++ o C#**: al publicarse como grafos ONNX, se enlazan con ONNX Runtime en aplicaciones nativas sin dependencias de Python ni de PyTorch.
- **Prototipado de ASR en chino con presupuesto reducido**: el repo de 0,7 GB incluye todas las precisiones, lo que facilita comparar latencia y calidad sin descargar varios modelos.
- **Sistemas de voz en tiempo real con requisitos de memoria estrictos**: los grafos q4 o q8 ofrecen 12,4 a 13,5 ejecuciones/s en CPU con menos de 160 MB de proceso, adecuados para entornos embebidos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor si publica mediciones de fidelidad, velocidad y memoria de cada precision sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29 (una ejecucion es una llamada de todos los componentes sobre entradas grabadas):

| Precision | Tamano | Plataformas | Fidelidad frente a float32 | Velocidad | Memoria del proceso |
|---|---|---|---|---|---|
| fp32 | 109 MB | GPU, CPU, WebGPU, WASM | referencia | 46,8 ejecuciones/s (GPU) | 441 MB |
| fp16 | 55 MB | GPU, CPU, WebGPU, WASM | 1,000 | 42,7 ejecuciones/s (GPU) | 377 MB |
| int16 | 33 MB | NPU, CPU, WebNN, WASM | 1,000 | No medido | No medido |
| q8 | 38 MB | CPU, WASM | 0,997 | 12,4 ejecuciones/s | 157 MB |
| q4 | 35 MB | CPU, WASM | 0,957 | 13,5 ejecuciones/s | 140 MB |

## Requisitos de hardware
- **VRAM**: no disponible de forma explicita; el grafo fp32 pesa 109 MB y el fp16 55 MB, de modo que la huella en GPU es minima incluso en el caso fp32.
- **GPU**: medida por el autor en una NVIDIA RTX 4070 Ti (12 GB); cualquier GPU compatible con CUDA de gama media o alta es suficiente por el reducido tamano del modelo.
- **Consumer GPU**: si, cabe sobradamente en cualquier GPU de consumo; el autor midio con una RTX 4070 Ti.
- **CPU**: 12,4 ejecuciones/s (q8) y 13,5 ejecuciones/s (q4) en un Intel i7-8700K, con 157 MB y 140 MB de memoria de proceso respectivamente.
- **Plataformas**: Cuba con CUDA (GPU), CPU, WebGPU, WASM, WebNN y NPU segun precision.
- **Despliegue**: ONNX Runtime en Python, C++, C# y transformers.js; en navegador es obligatorio `onnxruntime-web` 1.30 o posterior para el proveedor WebGPU (`onnxruntime-web/webgpu` con `executionProviders: ["webgpu"]`). No constan soportes especificos de vLLM, Ollama o llama.cpp (no originalmente pensados para modelos ASR).
- **Memoria**: el autor advierte de que los valores de memoria son de carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.

## Comparativa con modelos similares

| Modelo | Precision / tamano | Plataformas | Fidelidad | Licencia |
|---|---|---|---|---|
| moonshine-tiny-zh-ONNX (este) | 5 precisiones ONNX; 35-109 MB | GPU, CPU, WebGPU, WASM, WebNN, NPU | 0,957-1,000 frente a fp32 | other (base-model-licence) |
| UsefulSensors/moonshine-tiny-zh (base) | Pesos en formato no ONNX; tamano no disponible | Depende del runtime (PyTorch) | Referencia | other (base-model-licence) |
| moonshine-tiny (familia Moonshine, ingles) | No disponible en la informacion | No disponible | No disponible | No disponible |

El autor indica que las precisiones descartadas se eliminaron por perder calidad o no aportar ganancias; esta comparativa con otros modelos ASR chinos de tamano similar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- **Sesgos**: no se documentan sesgos concretos; el modelo esta entrenado solo para chino (zh) y no se declaran otros idiomas.
- **Alucinacion en ASR**: los modelos ASR pueden generar texto plausible incorrecto con audio ruidoso o fuera de dominio; no hay evaluacion publicada de tasas de error (CER/WER) en la informacion disponible.
- **Compatibilidad WebGPU**: el autor advierte que la importacion simple `onnxruntime-web` incluye un proveedor WebGPU antiguo en el que algunos grafos fp16 producen salidas incorrectas; hay que usar `onnxruntime-web/webgpu` 1.30 o posterior.
- **Fidelidad de la cuantizacion**: q4 pierde calidad (fidelidad 0,957 frente a fp32) y q8 es casi identica (0,997); la medicion de fidelidad se realizo sobre entradas grabadas, no sobre benchmarks ASR estandar, por lo que no es una cifra equivalente a CER/WER.
- **Memoria**: los valores de memoria y velocidad son mediciones de carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.
- **Licencia**: la licencia es `other` con `base-model-licence` del modelo base UsefulSensors/moonshine-tiny-zh; antes de uso comercial hay que revisar las condiciones del fichero de licencia del repositorio base, no documentadas aqui.
- **Contexto y velas**: no se documenta la longitud maxima de audio por segmento ni la estrategia de ventana; conviene verificar en el modelo base.
- **Datos del autor**: el repositorio no publica numero de parametros, composicion del entrenamiento ni evaluaciones de calidad (CER/WER); la informacion es solo de empaquetado y cuantizacion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-tiny-zh-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-zh
- Enlace de licencia referenciado en la model card: https://huggingface.co/UsefulSensors/moonshine-tiny-zh
- No se han encontrado en la informacion proporcionada papers, blogs, demos ni repositorios adicionales.
