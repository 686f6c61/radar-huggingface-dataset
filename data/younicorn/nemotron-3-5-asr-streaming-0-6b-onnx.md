# Younicorn/nemotron-3.5-asr-streaming-0.6b-ONNX

## Resumen

`Younicorn/nemotron-3.5-asr-streaming-0.6b-ONNX` es una conversión a formato ONNX del modelo de reconocimiento automático del habla (ASR) `nvidia/nemotron-3.5-asr-streaming-0.6b`, publicado por el usuario Younicorn. El modelo base es un FastConformer con decodificador RNNT (transducer) de 0,6 mil millones de parámetros, diseñado para transcripción en streaming con mecanismo cache-aware, y soporta 35 idiomas.

La relevancia de esta ficha radica en que empaqueta en un único repositorio (5,4 GB) cuatro precisiones ONNX distintas (`fp16`, `q8f16`, `int16` y `yd-q4sf16`), lo que permite ejecutar el modelo con ONNX Runtime en Python, C++, C#, transformers.js y navegador (WebGPU/WASM), sin necesidad de PyTorch. El autor reporta métricas de WER, velocidad y memoria medidas en una RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador RNNT (transducer), cache-aware para streaming |
| Parametros totales | 0,6 mil millones (0.6B, segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8f16 (8 bits pesos, computo fp16), int16 (A16W8), yd-q4sf16 (Youni Dynamic, 4,5 bits de media, computo fp16) |
| Idiomas soportados | 35: en, es, de, fr, it, ar, ja, ko, pt, ru, hi, zh, vi, he, nl, cs, da, pl, no, sv, th, tr, bg, el, et, fi, hr, hu, lt, lv, ro, sk, uk, mt, sl |
| Licencia | other (base-model-licence, la del modelo base de NVIDIA) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es un FastConformer (variante de Conformer optimizada para ASR) con decodificador RNNT, orientado a transcripción en streaming mediante un mecanismo cache-aware que mantiene estado entre fragmentos de audio. El repositorio ONNX contiene grafos separados por componente (`onnx/{component}_{precision}.onnx`), con pesos externos adyacentes. No se dispone de información sobre el dataset de entrenamiento, número de tokens de audio, ni si hubo etapas de ajuste supervisado o refuerzo en la información proporcionada.

La innovación destacable de esta conversión es la precisión `yd-q4sf16` ("Youni Dynamic"), que promedia 4,5 bits con cómputo en float16 y alcanza una fidelidad de 0,958 (similitud coseno frente al grafo float32 de referencia). El autor indica que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas, y que los grafos float32 de referencia no se publican.

## Capacidades

- Reconocimiento automático del habla (ASR) en 35 idiomas, con etiquetas de idioma que incluyen inglés, español, alemán, francés, italiano, árabe, japonés, coreano, portugués, ruso, hindi, chino, vietnamita, hebreo, neerlandés, checo, danés, polaco, noruego, sueco, tailandés, turco, búlgaro, griego, estonio, finés, croata, húngaro, lituano, letón, rumano, eslovaco, ucraniano, maltés y esloveno.
- Transcripción en streaming con estado cache-aware, adecuada para audio continuo por fragmentos.
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C#, transformers.js y navegador (WebGPU y WASM con onnxruntime-web 1.30 o superior).
- Precisión configurable: fp16 para máxima fidelidad, q8f16 e int16 para equilibrio tamaño/calidad, yd-q4sf16 para el menor consumo de memoria (508 MB).
- No se mencionan capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento; el modelo es exclusivamente de extracción de características y reconocimiento de voz.

## Casos de uso

- Transcripción en tiempo real de reuniones y videollamadas: el modo streaming cache-aware permite procesar audio por fragmentos y emitir texto parcial, con 35 idiomas cubiertos para equipos internacionales.
- Subtitulado automático de vídeo y streaming: la precisión `q8f16` (772 MB) ofrece WER de 12,48 % en fleurs-en y 8,46 % en fleurs-fr con 15,3 ejecuciones por segundo en GPU, suficiente para subtitulado casi en directo.
- Asistentes de voz en navegador: los grafos `fp16`, `q8f16` e `int16` se ejecutan con onnxruntime-web 1.30+ en WebGPU o WASM, lo que permite dictado y búsqueda por voz sin backend.
- Procesado de audio en dispositivos embebidos o NPU: la precisión `int16` (A16W8, 915 MB) está pensada para NPU, CPU, WebNN y WASM, útil en dispositivos con aceleradores de bajo consumo.
- Despliegue en servidores con memoria limitada: `yd-q4sf16` ocupa 508 MB y consume 851 MB de memoria en carga ligera, adecuado para contenedores con presupuesto ajustado de RAM/VRAM.
- Integración en pipelines de transcripción por lotes en Python o C#: al ser ONNX, se integra en aplicaciones .NET o servicios Python sin dependencias de PyTorch, simplificando el empaquetado y la distribución.
- Transcripción multilingüe de contenido audiovisual (pódcast, archivos de archivo): el soporte de 35 idiomas permite un único modelo para catálogos con mezcla de idiomas europeos y asiáticos.

## Benchmarks y rendimiento

El autor publica métricas de calidad (WER en fleurs-en, fleurs-fr y long-fr), velocidad y memoria para cada precisión, medidas en una RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Plataformas | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 1.277 MB | GPU, CPU, WebGPU, WASM | fleurs-en WER 12,57 %; fleurs-fr WER 8,34 %; long-fr WER 13,09 % | 16,6 runs/s (GPU) | 1.577 MB |
| `q8f16` | 772 MB | GPU, CPU, WebGPU, WASM | fleurs-en WER 12,48 %; fleurs-fr WER 8,46 %; long-fr WER 13,24 % | 15,3 runs/s (GPU) | 1.093 MB |
| `int16` | 915 MB | NPU, CPU, WebNN, WASM | fleurs-en WER 12,66 %; fleurs-fr WER 8,46 %; long-fr WER 13,25 % | no disponible | no disponible |
| `yd-q4sf16` | 508 MB | GPU, CPU, WASM | fidelidad a float32: 0,958 (similitud coseno) | 16,8 runs/s (GPU) | 851 MB |

Notas del autor: una "run" es una llamada a cada componente sobre entradas grabadas; las celdas vacías no se midieron en las condiciones propias de esa precisión. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo es de ASR, no de lenguaje general.

## Requisitos de hardware

- VRAM estimada en inferencia: entre 851 MB (`yd-q4sf16`) y 1.577 MB (`fp16`) en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.
- GPU recomendadas: el autor midió en una NVIDIA RTX 4070 Ti (12 GB) con CUDA; por tamaño, cualquier GPU con 2 GB o más de VRAM puede ejecutar las precisiones fp16/q8f16.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 2 GB de VRAM; incluso `yd-q4sf16` (851 MB) es viable en GPUs integradas y en CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30+ para WebGPU y WASM, transformers.js; la precisión `int16` está orientada a NPU, CPU, WebNN y WASM.
- Latencia y throughput: 16,6 runs/s en GPU para `fp16`, 15,3 runs/s para `q8f16` y 16,8 runs/s para `yd-q4sf16` (RTX 4070 Ti); no se reportan métricas para `int16` ni latencias por fragmento.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La comparativa más directa es con el propio modelo base `nvidia/nemotron-3.5-asr-streaming-0.6b` en formato PyTorch, del que esta conversión hereda arquitectura, idiomas y licencia, pero no se publican métricas del original para contrastar.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| `Younicorn/nemotron-3.5-asr-streaming-0.6b-ONNX` | 0,6B | no disponible | 35 | other (base-model-licence) | ONNX (fp16, q8f16, int16, yd-q4sf16) |
| `nvidia/nemotron-3.5-asr-streaming-0.6b` (base) | 0,6B | no disponible | 35 | other (base-model-licence) | no disponible en esta ficha |
| Alternativas de ASR de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia es "other" (base-model-licence de NVIDIA); es necesario revisar los términos del modelo base antes de cualquier uso comercial.
- El modelo está orientado exclusivamente a ASR: no genera texto libre, no soporta tool calling ni razonamiento, y no debe evaluarse con benchmarks de LLM.
- En `yd-q4sf16` no se incluye el componente `joint`; el autor indica que debe tomarse el `joint` de la precisión `fp16`, lo que complica el despliegue si se busca un único grafo autocontenido.
- En navegador, la precisión `q8f16` no carga con el proveedor WebGPU antiguo de `onnxruntime-web` y algunos grafos `fp16` producen salidas incorrectas; es obligatorio usar `onnxruntime-web/webgpu` 1.30 o superior.
- Los grafos float32 de referencia no se publican, por lo que la fidelidad solo puede verificarse frente a las métricas reportadas por el autor.
- No se dispone de información sobre sesgos, tasas de alucinación en transcripción ni comportamiento por idioma más allá de las métricas de fleurs-en, fleurs-fr y long-fr.
- El repositorio tiene solo 89 descargas y 0 likes en el momento de la consulta; es una conversión de terceros, no oficial de NVIDIA, lo que implica menor garantía de mantenimiento.
- El tamaño del repositorio (5,4 GB) incluye todas las precisiones; en producción conviene descargar solo los ficheros de la precisión elegida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/nemotron-3.5-asr-streaming-0.6b-ONNX
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Licencia del modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
