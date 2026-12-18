# Younicorn/whisper-large-v3-turbo-ONNX

## Resumen
whisper-large-v3-turbo-ONNX es una exportación a formato ONNX del modelo de reconocimiento automático del habla openai/whisper-large-v3-turbo, publicada por el usuario Younicorn. El repositorio empaqueta el modelo base en varias precisiones (fp16, q8f16, int16 y q4f16) con pesos externos en ficheros `*.onnx_data`, de modo que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlos directamente sin necesidad de convertir el modelo original.

La relevancia de esta ficha radica en que ofrece una alternativa cuantizada y portable del Whisper turbo de OpenAI, con tamaños que van de 563 MB (q4f16) a 1.618 MB (fp16) y métricas de fidelidad y WER publicadas por el autor sobre un banco concreto (RTX 4070 Ti de 12 GB e Intel i7-8700K con ONNX Runtime 1.29). El modelo base mantiene la arquitectura encoder-decoder transformer de Whisper, con soporte para más de 90 idiomas y una licencia MIT heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | fp16, q8f16 (pesos 8 bits, computo fp16), int16 (activaciones int16, pesos int8, A16W8), q4f16 (pesos 4 bits, computo fp16) |
| Idiomas soportados | más de 90 idiomas (lista completa en la model card: en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento
El modelo subyacente es openai/whisper-large-v3-turbo, un transformer encoder-decoder para reconocimiento automático del habla. La exportación a ONNX conserva la topología del modelo original y separa los grafos por componente y precisión (`onnx/{component}_{precision}.onnx`), con los pesos externos en ficheros adyacentes. Los grafos en float32 son la referencia a partir de la cual se construyen las demás precisiones y no se publican.

El autor indica que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas del repositorio. No se documentan en la información disponible detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO del modelo base.

## Capacidades
- Reconocimiento automático del habla (ASR) en más de 90 idiomas.
- Identificación de idioma (language detection), con precisión del 100,00 % en fleurs-5 según las métricas del autor.
- Transcripción de audio corto y de audio largo (evaluado con fleurs-en, fleurs-fr y long-fr).
- Ejecución en GPU, CPU, WASM, WebGPU y WebNN según la precisión.
- Integración directa en aplicaciones Python, C++, C# y transformers.js mediante ONNX Runtime.
- Compatibilidad con onnxruntime-web 1.30 o superior para navegador (WebGPU y WASM).
- No se documentan capacidades de generación de texto, visión, tool calling ni agentes, propias de modelos de lenguaje, no de este modelo ASR.

## Casos de uso
- Transcripción de reuniones y llamadas: el modelo convierte audio en texto en más de 90 idiomas, y las variantes q8f16 y q4f16 reducen el tamaño a 930 MB y 563 MB respectivamente, lo que permite desplegarlo en servidores modestos o en el navegador.
- Subtitulado de vídeo en producción: con 37-38 veces tiempo real en GPU (RTX 4070 Ti), un pipeline puede procesar horas de material en minutos usando fp16 o q8f16.
- Aplicaciones web sin backend: la variante q4f16 (563 MB) o int16 (1.397 MB) puede cargarse con onnxruntime-web 1.30 en WebGPU o WASM, habilitando dictado y transcripción local en el navegador.
- Atención al cliente con voz: el modelo transcribe la entrada de audio del usuario en el idioma detectado (precisión del 100 % en fleurs-5) para alimentar un sistema de diálogo posterior.
- Archivado y búsqueda de audio: transcripción masiva de grabaciones en varios idiomas con un único modelo y licencia MIT, sin restricciones comerciales.
- Investigación en ASR multilingüe: el repositorio ofrece cuatro precisiones comparables con métricas de fidelidad y WER publicadas, útil para estudios de compromiso calidad/tamaño.
- Integración en aplicaciones de escritorio C# o C++: al ser grafos ONNX estándar, se cargan directamente con ONNX Runtime sin dependencias de Python.

## Benchmarks y rendimiento
Datos publicados por el autor, medidos en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29. La fidelidad es la similitud coseno frente al grafo float32 (1 = idéntico); menor WER es mejor.

| Precisión | Tamaño | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 1.618 MB | GPU, CPU, WASM | language fleurs-5: 100,00 % · WER fleurs-en: 6,63 % · WER fleurs-fr: 4,94 % · WER long-fr: 9,78 % | 37,3x tiempo real (GPU) | 2.915 MB |
| q8f16 | 930 MB | GPU, CPU, WASM | language fleurs-5: 100,00 % · WER fleurs-en: 6,63 % · WER fleurs-fr: 4,94 % · WER long-fr: 9,64 % | 38,2x tiempo real (GPU) | 2.155 MB |
| int16 | 1.397 MB | NPU, CPU, WebNN, WASM | fidelidad a float32: 0,994 | no disponible | no disponible |
| q4f16 | 563 MB | GPU, CPU, WASM | language fleurs-5: 100,00 % · WER fleurs-en: 6,78 % · WER fleurs-fr: 5,67 % · WER long-fr: 10,19 % | 38,6x tiempo real (GPU) | 1.721 MB |

No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo es de ASR, no de lenguaje.

## Requisitos de hardware
- VRAM estimada: entre 1.721 MB (q4f16) y 2.915 MB (fp16) de memoria total del proceso en carga ligera según las mediciones del autor; un batch mayor o el pool de memoria por defecto de ONNX Runtime consumen más.
- GPU recomendadas: el autor midió en una RTX 4070 Ti (12 GB) con CUDA. Cualquier GPU con soporte CUDA y al menos 3 GB de VRAM libre puede ejecutar las variantes fp16 y q8f16; q4f16 reduce el requisito a unos 2 GB.
- Consumer GPU: sí, cabe en GPUs de gama media y entrada con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 4060 o superiores).
- CPU: las variantes fp16, q8f16, int16 y q4f16 están marcadas para ejecutarse en CPU; int16 está orientada a NPU, CPU, WebNN y WASM.
- Navegador: WASM y WebGPU requieren onnxruntime-web 1.30 o superior.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), onnxruntime-web (WebGPU/WASM) y WebNN. No se documenta soporte directo de vLLM, llama.cpp, Ollama ni TGI, que no están orientados a Whisper ONNX.
- Latencia y throughput: 37,3x tiempo real con fp16, 38,2x con q8f16 y 38,6x con q4f16 en GPU (RTX 4070 Ti). No se publican cifras de latencia absoluta ni de throughput en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-ONNX (este) | no disponible | ventana de 30 s (Whisper) | MIT | ONNX con pesos externos | Hugging Face, 86 descargas |
| openai/whisper-large-v3-turbo | no disponible | ventana de 30 s (Whisper) | MIT | safetensors / PyTorch | Hugging Face (modelo base oficial) |
| whisper-large-v3 | no disponible | ventana de 30 s (Whisper) | MIT | safetensors / PyTorch | Hugging Face (modelo oficial OpenAI) |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada. La diferencia principal de este repositorio frente al modelo base es el formato ONNX cuantizado y la publicación de métricas de fidelidad y WER por precisión.

## Limitaciones y advertencias
- El modelo es exclusivamente de reconocimiento del habla; no genera texto libre, no razona ni soporta tool calling.
- Las métricas de calidad (WER y fidelidad) provienen de un banco concreto (fleurs-en, fleurs-fr, long-fr, fleurs-5) medido por el autor en un único entorno; no hay validación independiente publicada.
- La variante q4f16 empeora el WER de forma apreciable frente a fp16 (6,78 % vs 6,63 % en inglés; 5,67 % vs 4,94 % en francés; 10,19 % vs 9,78 % en audio largo), por lo que en producción conviene validar la precisión elegida con datos propios.
- Las cifras de memoria corresponden a carga ligera; batches mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- Los grafos float32 de referencia no se publican, lo que limita la reproducibilidad de las métricas de fidelidad.
- La licencia MIT se hereda del modelo base; conviene revisar las condiciones de uso del modelo original de OpenAI para casos comerciales.
- No se documentan sesgos específicos ni tasas de alucinación del modelo base en la información disponible.
- El repositorio tiene 86 descargas y 0 likes en el momento de la consulta, por lo que su adopción y mantenimiento son limitados.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Younicorn/whisper-large-v3-turbo-ONNX
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- No se han encontrado otros enlaces (papers, blogs, demos o repositorios) en la información proporcionada.
