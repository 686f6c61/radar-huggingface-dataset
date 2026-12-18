# Younicorn/distil-small.en-ONNX

## Resumen

Younicorn/distil-small.en-ONNX es un paquete de grafos ONNX derivados de distil-whisper/distil-small.en, un modelo de reconocimiento automatico del habla en ingles destilado de la familia Whisper. El autor, Younicorn, publica en un unico repositorio todas las precisiones disponibles (`onnx/{componente}_{precision}.onnx`), con pesos externos en ficheros `*.onnx_data`, de modo que cualquier programa basado en ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlas directamente.

El modelo resuelve la transcripcion de audio a texto en ingles con una huella de memoria reducida: la variante mas ligera (`q8`) ocupa 172 MB y la mas pesada (`int16`) 492 MB, frente a los 333 MB de `fp16`. La relevancia actual reside en que cubre tanto despliegue en servidor con GPU (CUDA, TensorRT) como inferencia en navegador (WebGPU y WASM con onnxruntime-web 1.30 o superior) y en NPU, sin necesidad de reexportar el modelo.

La arquitectura subyacente es la de Whisper (transformer encoder-decoder con atencion), en su variante destilada `distil-small.en` de aproximadamente 166 millones de parametros (dato no confirmado en la informacion proporcionada; se indica como referencia de la familia). El repositorio ocupa 2,6 GB e incluye todas las precisiones, no una sola.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper destilado (transformer encoder-decoder con atencion) exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, yd-q8xf16 (Youni Dynamic, 9,0 bits de media), fp8 (E4M3, W8A8), int16 (A16W8), q8 (int8 dinamico) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es distil-whisper/distil-small.en, una version destilada de Whisper small.en orientada a transcripcion en ingles con menor coste computacional. La exportacion a ONNX mantiene la topologia encoder-decoder y la divide en componentes (`onnx/{componente}_{precision}.onnx`), con un decoder fusionado o su pareja separada. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

La innovacion tecnica del repositorio es la publicacion de varias precisiones en un mismo paquete, cada una con un compromiso distinto entre tamano, calidad y plataforma de ejecucion. La precision `yd-q8xf16` (Youni Dynamic) usa pesos de 9,0 bits de media con computo en float16. La variante `fp8` emplea pesos y activaciones FP8 E4M3 (W8A8) y esta pensada para TensorRT y CUDA. La variante `int16` usa activaciones int16 y pesos int8 (A16W8) para NPU, CPU, WebNN y WASM. La `q8` es int8 dinamico en pesos y activaciones. Las variantes que perdian calidad o no aportaban ganancia fueron eliminadas; los grafos float32 de referencia no se publican.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles: transcripcion de audio a texto.
- Ejecucion en multiples plataformas via ONNX Runtime: GPU (CUDA, TensorRT), CPU, WebGPU, WASM, WebNN y NPU.
- Inferencia en navegador con onnxruntime-web 1.30 o superior (proveedor WebGPU) o mediante WASM.
- Carga directa desde Python, C++, C# y transformers.js.
- Variantes cuantizadas con distinto equilibrio calidad/tamano: `q8` (172 MB), `fp8` (248 MB), `yd-q8xf16` (294 MB), `fp16` (333 MB), `int16` (492 MB).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio adicional ni modo de razonamiento.

## Casos de uso

- Transcripcion de reuniones y notas de voz en ingles: el modelo convierte audio a texto con la variante `fp16` o `yd-q8xf16` en GPU a 64,5 y 61,9 veces tiempo real respectivamente, adecuado para procesar grabaciones largas en servidor.
- Subtitulado y transcripcion en navegador: con onnxruntime-web 1.30 y el proveedor WebGPU, la variante `fp16` o `yd-q8xf16` permite transcribir audio del cliente sin enviar datos a un servidor, usando el grafo ONNX directamente.
- Despliegue en dispositivos con NPU: la variante `int16` (A16W8, 492 MB) esta disenada para NPU, CPU, WebNN y WASM, util en portatiles y dispositivos embebidos con acelerador neuronal.
- Transcripcion en CPU de bajo consumo: la variante `q8` (172 MB) corre a 5,0 veces tiempo real en CPU y ocupa 666 MB de memoria, adecuada para servidores sin GPU o contenedores con limites estrictos de RAM.
- Inferencia de alto rendimiento con TensorRT: la variante `fp8` (248 MB) ofrece un 66,0 veces tiempo real en GPU con TensorRT, pensada para pipelines de transcripcion masiva en produccion.
- Integracion en aplicaciones .NET o C++: al ser grafos ONNX estandar, se cargan directamente desde C# o C++ con ONNX Runtime sin dependencias de Python, util en software de escritorio o backend empresarial.
- Procesamiento por lotes en servidores con GPU: la variante `fp16` con CUDA (1.195 MB de memoria en carga ligera) permite lotes mayores y mayor throughput en pipelines de analitica de audio.

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad es la similitud coseno de las salidas frente al grafo float32 en entradas reales (1 = identico). El WER se mide sobre fleurs-en (menor es mejor).

| Precision | Tamano | Plataformas | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 333 MB | GPU, CPU, WebGPU, WASM | WER fleurs-en: 8,33 % | 64,5x tiempo real (GPU) | 1.195 MB |
| `yd-q8xf16` | 294 MB | GPU, CPU, WebGPU, WASM | WER fleurs-en: 8,33 % | 61,9x tiempo real (GPU) | 1.019 MB |
| `fp8` | 248 MB | TensorRT, CUDA | fidelidad a float32: 0,997 | 66,0x tiempo real | 1.062 MB |
| `int16` | 492 MB | NPU, CPU, WebNN, WASM | fidelidad a float32: 1,000 | no disponible | no disponible |
| `q8` | 172 MB | CPU, WASM | WER fleurs-en: 8,07 % | 5,0x tiempo real | 666 MB |

La velocidad y memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`. Los datos de velocidad y memoria de `int16` no se midieron en sus condiciones propias.

## Requisitos de hardware

- VRAM/RAM estimada segun la tabla del autor: 666 MB (`q8`), 1.019 MB (`yd-q8xf16`), 1.062 MB (`fp8`), 1.195 MB (`fp16`); `int16` no disponible. Son consumos en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.
- GPU recomendadas: el autor midio en una RTX 4070 Ti (12 GB); `fp8` requiere TensorRT o CUDA; `fp16` y `yd-q8xf16` funcionan en GPU con CUDA.
- Cabe en GPU de consumo: si, con margen amplio; incluso la variante `fp16` necesita alrededor de 1,2 GB de memoria, por lo que cabe en tarjetas de 4 GB o superiores.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; WebGPU y WASM con onnxruntime-web 1.30 o superior; TensorRT y CUDA para `fp8`; WebNN y NPU para `int16`.
- Latencia y throughput: 64,5x tiempo real en GPU (`fp16`), 61,9x (`yd-q8xf16`), 66,0x (`fp8` con TensorRT) y 5,0x en CPU (`q8`). No se proporcionan latencias absolutas por segundo de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/distil-small.en-ONNX | no disponible | no disponible | WER 8,07-8,33 % en fleurs-en; 5-66x tiempo real | MIT | ONNX en HF, 5 precisiones |
| distil-whisper/distil-small.en | no disponible | no disponible | no disponible en la informacion | MIT | HF (modelo base, pesos PyTorch) |
| Whisper small.en | no disponible | no disponible | no disponible en la informacion | MIT | HF (modelo original) |
| Whisper large-v3 | no disponible | no disponible | no disponible en la informacion | MIT | HF (modelo original, mayor tamano) |

No se dispone en la informacion proporcionada de cifras de parametros, contexto ni benchmarks de los modelos comparados; la comparativa se limita a lo documentado.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no es adecuado para transcripcion multilingue.
- El modelo base es destilado, por lo que su precision puede ser inferior a la de Whisper small.en completo en audio dificil; no se proporcionan datos comparativos.
- Riesgo de alucinacion y errores en audio con ruido, acentos marcados o vocabulario especializado, inherente a los modelos Whisper.
- En navegador, el importe `onnxruntime-web` clasico mantiene el proveedor WebGPU antiguo: alli las capas de 8 bits (`yd-q8xf16`) no cargan y algunos grafos `fp16` dan salidas incorrectas; es necesario `onnxruntime-web/webgpu` 1.30 o superior.
- Los grafos float32 de referencia no se publican, por lo que no se puede reproducir la comparacion de fidelidad sin reexportar el modelo base.
- Los consumos de memoria y velocidad son mediciones en carga ligera; en produccion con lotes grandes o el pool de memoria por defecto de ONNX Runtime seran mayores.
- La licencia MIT del modelo base se mantiene; no se indican restricciones adicionales para uso comercial.
- El repositorio tiene 83 descargas y 0 likes; es un paquete reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/distil-small.en-ONNX
- Modelo base: https://huggingface.co/distil-whisper/distil-small.en
- ONNX Runtime Web (documentacion de WebGPU): no disponible en la informacion proporcionada
- Paper de Distil-Whisper: no disponible en la informacion proporcionada
