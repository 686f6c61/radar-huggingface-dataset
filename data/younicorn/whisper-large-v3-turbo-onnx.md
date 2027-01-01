# Younicorn/whisper-large-v3-turbo-ONNX

## Resumen
whisper-large-v3-turbo-ONNX es una conversion a formato ONNX del modelo de reconocimiento automatico del habla openai/whisper-large-v3-turbo, publicada por el usuario Younicorn. El repositorio reune en un unico lugar varias precisiones del grafo ONNX (fp16, q8f16, q4f16 e int16), con sus pesos externos en ficheros .onnx_data, de modo que cualquier programa basado en ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlas directamente.

El modelo resuelve la transcripcion de audio a texto y la identificacion de idioma, con soporte declarado para 99 idiomas. Su relevancia practica esta en que ofrece versiones cuantizadas de 4 y 8 bits que reducen el peso de 1.618 MB (fp16) hasta 563 MB (q4f16), manteniendo una fidelidad alta respecto al grafo float32 de referencia (0,993 en fp16 y q8f16, 0,924 en q4f16) y velocidades de entorno a 37-38 veces tiempo real en una RTX 4070 Ti.

El modelo base es de arquitectura Whisper (transformer encoder-decoder para audio), con 809 millones de parametros en su version original y una ventana de contexto de audio de 30 segundos. La licencia es MIT, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de Whisper (modelo base: openai/whisper-large-v3-turbo) |
| Parametros totales | 809 millones (modelo base whisper-large-v3-turbo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (ventana nativa de Whisper) |
| Tipos de cuantizacion | fp16 (float16), q8f16 (pesos int8, computo float16), q4f16 (pesos 4-bit, computo float16), int16 (activaciones int16, pesos int8, A16W8) |
| Idiomas soportados | 99 idiomas declarados (en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su) |
| Licencia | MIT |
| Formato de pesos | ONNX (grafo .onnx con pesos externos en .onnx_data) |

## Arquitectura y entrenamiento
El modelo replica la arquitectura de openai/whisper-large-v3-turbo: un encoder y un decoder transformer que procesan espectrogramas de audio y generan tokens de texto. La version turbo de Whisper fue destilada por OpenAI a partir de whisper-large-v3, reduciendo el decoder de 32 a 4 capas y manteniendo el encoder de 32 capas, lo que baja los parametros totales a aproximadamente 809 millones. No se proporciona en la informacion disponible detalle sobre el dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO, ya que el repositorio solo documenta la conversion a ONNX del modelo base.

La innovacion tecnica de este repositorio es la cuantizacion sistematica del grafo ONNX en varias precisiones, con medidas de fidelidad frente al grafo float32 (no publicado) y de calidad en tareas de identificacion de idioma y transcripcion sobre conjuntos FLEURS (fleurs-5 para idioma, fleurs-en y fleurs-fr para transcripcion). Las variantes que perdian calidad o no aportaban mejora fueron eliminadas.

## Capacidades
- Transcripcion automatica de voz (ASR) en audio de hasta 30 segundos por ventana, con manejo de audio largo mediante segmentacion.
- Identificacion automatica del idioma en 99 idiomas declarados, con un 100 % de acierto en fleurs-5 segun las mediciones del autor para fp16, q8f16 y q4f16.
- Soporte multilingue amplio, incluido espanol, catalan, euskera y gallego entre los idiomas declarados.
- Ejecucion en multiples entornos: GPU y CPU via ONNX Runtime (CUDA), WebGPU y WebAssembly (requiere onnxruntime-web 1.30 o superior para WebGPU), y NPU/WebNN en la variante int16.
- No es un modelo generativo de texto general ni soporta tool calling, function calling, agentes, vision ni audio generativo; su funcion es exclusivamente ASR.

## Casos de uso
- Transcripcion de reuniones y llamadas en tiempo real: con velocidades de 37-38 veces tiempo real en GPU, el modelo puede procesar flujos de audio continuos segmentados en ventanas de 30 segundos con latencias reducidas y 99 idiomas disponibles.
- Subtitulado automatico de video en produccion: la variante q8f16 (930 MB) ofrece practicamente la misma calidad que fp16 (WER 6,63 % en fleurs-en y 4,94 % en fleurs-fr) con menos memoria, adecuada para pipelines de renderizado.
- Aplicaciones web en el navegador: las variantes q4f16 y q8f16 se ejecutan en WebGPU y WASM con onnxruntime-web 1.30 o superior, lo que permite transcripcion local sin enviar audio a servidores.
- Asistentes de voz multilingues: el modelo identifica el idioma de origen con un 100 % de acierto en fleurs-5 y transcribe en el mismo idioma, util para atencion al cliente en varios idiomas.
- Transcripcion en dispositivo (edge) con la variante int16: disenada para NPU, CPU, WebNN y WASM, permite ejecutar ASR en hardware sin GPU dedicada.
- Procesado por lotes de archiv familiar de audio: la variante q4f16 (563 MB) reduce los requisitos de memoria a 1.647 MB en proceso, facilitando el procesamiento de grandes volumenes en equipos modestos.
- Integracion en C#, C++ o aplicaciones moviles: al ser grafos ONNX estandar, puede cargarse en cualquier runtime ONNX sin dependencias de Python.

## Benchmarks y rendimiento

| Precision | Tamano | Fidelidad (coseno vs float32) | Idioma fleurs-5 | WER fleurs-en | WER fleurs-fr | WER audio largo fr | Velocidad (GPU) | Memoria |
|---|---|---|---|---|---|---|---|---|
| fp16 | 1.618 MB | 0,993 | 100,00 % | 6,63 % | 4,94 % | 9,78 % | 37,3x tiempo real | 2.915 MB |
| q8f16 | 930 MB | 0,993 | 100,00 % | 6,63 % | 4,94 % | 9,64 % | 38,2x tiempo real | 2.155 MB |
| int16 | 1.000 MB | 0,982 | no medido | no medido | no medido | no medido | no medido | no medido |
| q4f16 | 563 MB | 0,924 | 100,00 % | 6,78 % | 5,67 % | 10,19 % | 38,6x tiempo real | 1.647 MB |

Las medidas se realizaron en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 en GPU con CUDA, y en un Intel i7-8700K para las precisiones orientadas a CPU. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) por no tratarse de un modelo de lenguaje general.

## Requisitos de hardware
- VRAM estimada para inferencia segun la precision: q4f16 requiere aproximadamente 1,65 GB de memoria de proceso; q8f16 unos 2,15 GB; fp16 unos 2,9 GB (cifras medidas por el autor en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas).
- GPU recomendadas: NVIDIA RTX 4070 Ti (usada en las mediciones), cualquier GPU NVIDIA con CUDA y al menos 4-6 GB de VRAM; en el navegador, GPU con soporte WebGPU.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM para las variantes cuantizadas; la variante int16 esta pensada para CPU, NPU y WebNN.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, JS), onnxruntime-web 1.30 o superior para WebGPU/WASM, Windows Machine Learning, WebNN. No se proporciona integracion directa con vLLM, llama.cpp, Ollama o TGI por tratarse de un formato ONNX.
- Latencia y throughput estimados: entre 37,3 y 38,6 veces tiempo real en GPU RTX 4070 Ti con ONNX Runtime 1.29; no se proporcionan datos de latencia en CPU ni en NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-ONNX (este) | 809 M (base) | 30 s por ventana | MIT | Hugging Face, ONNX multi-precision | Variantes fp16/q8f16/q4f16/int16, ejecucion GPU/CPU/WebGPU/WASM/NPU |
| openai/whisper-large-v3-turbo | 809 M | 30 s por ventana | MIT | Hugging Face (PyTorch safetensors) | Modelo original en PyTorch, sin cuantizar oficialmente |
| openai/whisper-large-v3 | 1.550 M | 30 s por ventana | MIT | Hugging Face | Mayor tamano y mas calidad que turbo, pero mas costoso de ejecutar |
| whisper-small / whisper-base | 244 M / 74 M | 30 s por ventana | MIT | Hugging Face | Menor calidad, sin la arquitectura turbo optimizada |

No hay datos comparativos de benchmarks con otros modelos ONNX en la informacion disponible; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias
- Riesgo de alucinacion: como en todos los modelos Whisper, el modelo puede inventar texto, repetir segmentos o alucinar frases completas en silencios, ruido o audios ambiguos, especialmente en idiomas poco representados.
- Ventana de 30 segundos: audio mas largo exige segmentacion externa, con riesgo de cortes de palabras y errores en la frontera entre segmentos.
- Sesgos: no se documentan sesgos especificos en la informacion disponible, pero al derivar de Whisper-large-v3-turbo hereda los sesgos del dataset original de OpenAI, con peor rendimiento en idiomas y acentos de baja representacion.
- Limitaciones de idioma: aunque se declaran 99 idiomas, la calidad varia considerablemente entre los principales (ingles, frances, espanol) y los de menor representacion.
- Compatibilidad WebGPU: requiere onnxruntime-web 1.30 o superior para WebGPU; el import antiguo "onnxruntime-web" mantiene el proveedor WebGPU anterior, donde las capas q8f16 no cargan y algunos grafos fp16 dan salidas incorrectas.
- Fidelidad reducida en q4f16: la similitud coseno baja a 0,924 y el WER empeora ligeramente (6,78 % en ingles frente a 6,63 % en fp16), por lo que no es recomendable para transcripcion de maxima precision.
- Licencia MIT: permisiva para uso comercial, pero sin garantias; el autor no asume responsabilidad sobre el uso.
- Repositorio con 9,0 GB: al contener todas las precisiones en un unico repo, el espacio en disco necesario es elevado aunque solo se cargue una variante.
- El grafo float32 de referencia no se publica, por lo que la fidelidad solo puede comprobarse frente a las cifras reportadas por el autor.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Younicorn/whisper-large-v3-turbo-ONNX
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Documentacion de onnxruntime-web (requerida para WebGPU): no disponible en la informacion proporcionada
- Paper de Whisper (modelo base): no disponible en la informacion proporcionada
- Demos o notebooks: no disponibles en la informacion proporcionada
