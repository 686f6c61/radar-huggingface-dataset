# Younicorn/moonshine-base-ONNX

## Resumen

`Younicorn/moonshine-base-ONNX` es un paquete de grafos ONNX derivados de `UsefulSensors/moonshine-base`, un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado originalmente por Moonshine AI y redistribuido bajo licencia MIT. El repositorio no contiene pesos nuevos ni un modelo entrenado desde cero: es una conversión y cuantización del modelo base a formato ONNX, con varias precisiones numéricas en un mismo espacio (`fp32`, `fp16`, `int16` y `yd-q4mf16`).

La relevancia de esta ficha está en la portabilidad: al estar en ONNX, los grafos se cargan directamente desde ONNX Runtime en Python, C++, C#, `transformers.js` o el navegador (WebGPU y WASM con `onnxruntime-web` 1.30 o superior). El modelo base es un encoder-decoder de tipo transformer orientado a transcripción de voz, con pesos de 247 MB en `fp32` y 85 MB en la variante cuantizada de 4 bits, lo que lo hace viable en entornos de borde, escritorio y web.

El autor de la conversión es el usuario `Younicorn`, con 83 descargas y sin likes en el momento de la consulta. El repositorio ocupa 1,2 GB e incluye todas las precisiones junto con sus ficheros de pesos externos (`*.onnx_data`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (modelo base Moonshine); grafo exportado a ONNX |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | `fp32`, `fp16`, `int16` (activaciones int16, pesos int8, A16W8), `yd-q4mf16` (Youni Dynamic, 4,85 bits de media, computo en float16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es `UsefulSensors/moonshine-base`, un modelo de reconocimiento automático del habla en inglés con arquitectura encoder-decoder de tipo transformer. La model card del repositorio de conversión no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo etapas de ajuste con RLHF o DPO; esa informacion corresponde al modelo base y no se reproduce aqui.

La innovacion tecnica de este repositorio es la exportacion a ONNX con multiples precisiones y una cuantizacion propia denominada Youni Dynamic (`yd-q4mf16`), que promedia 4,85 bits por peso con computo en float16. Segun las mediciones del autor en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29, la variante `yd-q4mf16` obtiene un WER de 8,54 % en `fleurs-en`, frente al 15,23 % de `fp32` y `fp16` en las mismas condiciones, lo que sugiere que la cuantizacion no solo reduce tamano sino que mejora la transcripcion en ese conjunto. Las variantes que perdian calidad o no aportaban nada fueron eliminadas del repositorio.

## Capacidades

- Reconocimiento automático del habla en ingles (pipeline `automatic-speech-recognition`).
- Transcripcion de audio con precision configurable: `fp32` y `fp16` para maxima fidelidad, `int16` para NPU/CPU/WebNN/WASM, y `yd-q4mf16` para el menor consumo de memoria.
- Ejecucion en GPU, CPU, WebGPU, WASM y WebNN segun la precision.
- Integracion directa con ONNX Runtime en Python, C++, C# y `transformers.js`.
- Ejecucion en navegador mediante `onnxruntime-web` 1.30 o superior (import `onnxruntime-web/webgpu` para el proveedor WebGPU).
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripcion en el navegador: cargando el grafo `yd-q4mf16` (85 MB) con `onnxruntime-web` y el proveedor WebGPU, se puede transcribir audio del usuario sin enviar datos a un servidor, util para aplicaciones de notas de voz o accesibilidad web.
- Subtitulado de video en tiempo casi real: con `fp16` o `yd-q4mf16` en GPU se alcanzan 19,0 y 19,5 veces tiempo real respectivamente en una RTX 4070 Ti, suficiente para generar subtitulos en directo de contenido en ingles.
- Asistentes de voz en dispositivos de borde: la variante `int16` (195 MB) esta pensada para NPU, CPU, WebNN y WASM, lo que permite desplegar transcripcion en Raspberry Pi, moviles o portatiles sin GPU dedicada.
- Procesamiento por lotes de grabaciones: con `fp32` (247 MB) y 871 MB de memoria de proceso en carga ligera, se pueden transcribir archivos de audio en servidores CPU o GPU para actas de reuniones, entrevistas o call centers.
- Integracion en aplicaciones de escritorio multiplataforma: al ser ONNX, el mismo grafo se carga desde C++, C# o Python, lo que simplifica incrustar dictado por voz en herramientas nativas de Windows, Linux o macOS.
- Pipelines de analitica de audio: la salida de transcripcion puede alimentar busqueda de texto completo, clasificacion de llamadas o deteccion de palabras clave en flujos de datos en ingles.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29. La fidelidad es la similitud coseno de las salidas frente al grafo `fp32` en entradas reales (1 = identico). Menor WER es mejor.

| Precision | Tamano | Plataformas | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp32` | 247 MB | GPU, CPU, WebGPU, WASM | WER 15,23 % en fleurs-en | 21,4x tiempo real (GPU) | 871 MB |
| `fp16` | 124 MB | GPU, CPU, WebGPU, WASM | WER 15,23 % en fleurs-en | 19,0x tiempo real (GPU) | 607 MB |
| `int16` | 195 MB | NPU, CPU, WebNN, WASM | Fidelidad a float32: 1,000 | No medido | No medido |
| `yd-q4mf16` | 85 MB | GPU, CPU, WebGPU, WASM | WER 8,54 % en fleurs-en | 19,5x tiempo real (GPU) | 437 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que el modelo es exclusivamente de reconocimiento de voz.

## Requisitos de hardware

- VRAM/memoria de proceso en carga ligera: 871 MB (`fp32`), 607 MB (`fp16`), 437 MB (`yd-q4mf16`); `int16` sin medir. Un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: el autor midio en una NVIDIA RTX 4070 Ti (12 GB) con CUDA. Cualquier GPU con soporte CUDA y al menos 1 GB libre deberia ejecutar las variantes GPU; no se han publicado mediciones en A100, H100 ni otras tarjetas.
- Cabe en GPU de consumo: si, con margen amplio en tarjetas de 4 GB o superiores para `fp16` y `yd-q4mf16`; `fp32` requiere aproximadamente 1 GB de memoria de proceso.
- Despliegue: ONNX Runtime (Python, C++, C#), `transformers.js`, `onnxruntime-web` 1.30+ con WebGPU o WASM, y WebNN para `int16`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: 21,4x tiempo real (`fp32` GPU), 19,0x (`fp16` GPU) y 19,5x (`yd-q4mf16` GPU) en la RTX 4070 Ti. No hay datos de latencia en CPU ni en NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/moonshine-base-ONNX` (`yd-q4mf16`) | No disponible | No disponible | WER 8,54 % en fleurs-en | MIT | ONNX, 85 MB |
| `UsefulSensors/moonshine-base` (base original) | No disponible | No disponible | No disponible en esta ficha | MIT | Pesos originales |
| Whisper base (referencia de la misma categoria) | No disponible en esta ficha | No disponible | No disponible en esta ficha | MIT | Multiples formatos |
| Whisper small (referencia de la misma categoria) | No disponible en esta ficha | No disponible | No disponible en esta ficha | MIT | Multiples formatos |

No se dispone de datos de parametros, contexto ni benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a categoria, licencia y formato de distribucion.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no hay soporte multilingue documentado.
- Es un modelo de reconocimiento de voz, no un modelo de lenguaje: no genera texto libre, no hace razonamiento ni tool calling.
- El WER de 15,23 % en `fleurs-en` para `fp32` y `fp16` es relativamente alto; la variante `yd-q4mf16` mejora a 8,54 %, pero estas cifras provienen de una unica medicion del autor y no de un benchmark estandar publicado.
- Las mediciones de velocidad y memoria se hicieron en una sola configuracion (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29); el rendimiento en otros hardware puede diferir.
- En navegador, el proveedor WebGPU antiguo de `onnxruntime-web` no carga las capas de 8 bits (`yd-q4mf16`) y produce salidas incorrectas en algunos grafos `fp16`; es obligatorio usar `onnxruntime-web` 1.30 o superior con el import `onnxruntime-web/webgpu`.
- La licencia MIT permite uso comercial, pero el modelo base es de terceros (`UsefulSensors/moonshine-base`) y conviene verificar sus terminos y los del dataset de entrenamiento original antes de un despliegue en produccion.
- El repositorio tiene 83 descargas y 0 likes, sin validacion comunitaria extensa; la calidad de la cuantizacion `yd-q4mf16` es una afirmacion del autor.
- No se documentan sesgos conocidos del modelo base en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-base-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-base
