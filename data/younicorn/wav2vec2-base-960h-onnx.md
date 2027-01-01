# Younicorn/wav2vec2-base-960h-ONNX

## Resumen

`Younicorn/wav2vec2-base-960h-ONNX` es un paquete de grafos ONNX cuantizados del modelo de reconocimiento automático del habla `wav2vec2-base-960h`, derivado a su vez de `onnx-community/wav2vec2-base-960h-ONNX`. Lo publica el usuario Younicorn y su aportación principal no es un entrenamiento nuevo, sino una reempaquetación con dos precisiones (fp16 e int16, esta última con activaciones de 16 bits y pesos de 8 bits) en un único repositorio con pesos externos (`*.onnx_data`), listo para cargarse desde cualquier runtime de ONNX (Python, C++, C#, transformers.js, onnxruntime-web).

El modelo resuelve la transcripción de voz a texto en inglés (el checkpoint base está entrenado sobre LibriSpeech 960h) y su interés actual está en el despliegue ligero: 122 MB en int16 y 189 MB en fp16, con una fidelidad respecto al grafo original en float32 de 0,999 medida por similitud de coseno. Eso permite ejecutar ASR en CPU, NPU o directamente en navegador vía WebGPU/WASM sin depender de un backend pesado.

El repositorio ocupa 0,4 GB, tiene 72 descargas y 0 likes en el momento de la consulta, y se actualizó el 31 de diciembre de 2026. La licencia es "other" con nombre `base-model-licence`, heredada del modelo base de onnx-community.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (transformer encoder sobre representaciones convolucionales de audio), exportada a grafo ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de ASR por ventanas de audio; el checkpoint base se asocia a segmentos de hasta ~10 s, dato no confirmado en la informacion disponible) |
| Tipos de cuantizacion | fp16 (pesos y computo float16) e int16 (activaciones int16, pesos int8, A16W8) |
| Idiomas soportados | no disponible (el checkpoint de origen 960h se entrena sobre LibriSpeech, en ingles) |
| Licencia | other (`base-model-licence`, heredada de `onnx-community/wav2vec2-base-960h-ONNX`) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Wav2Vec2 base: un extractor convolucional que transforma la onda de audio en representaciones latentes y un codificador transformer que produce las representaciones de contexto, sobre las que se aplica una cabeza de clasificación CTC para emitir tokens de texto. El paquete no contiene entrenamiento propio: los grafos ONNX son derivaciones del modelo de `onnx-community/wav2vec2-base-960h-ONNX`, que a su vez procede del checkpoint `wav2vec2-base-960h` entrenado sobre LibriSpeech 960h.

La innovación técnica del repositorio es la cuantización y el empaquetado multi-precisión: se publican `onnx/{componente}_{precision}.onnx` con sus ficheros `*.onnx_data` al lado, de modo que un mismo directorio sirve para todas las precisiones. Según la model card, las variantes que perdían calidad o no aportaban nada se eliminaron y los grafos float32 no se publican. Las mediciones reportadas usan ONNX Runtime 1.29 sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K.

## Capacidades

- Reconocimiento automático del habla (ASR) en modo off-line, con salida de transcripción CTC.
- Ejecución en múltiples backends de ONNX Runtime: Python, C++, C#, transformers.js, onnxruntime-web (WebGPU y WASM).
- Compatible con aceleración en NPU, CPU, GPU y WebNN en la precisión int16.
- Ejecución en navegador con onnxruntime-web 1.30 o superior (imprescindible para WebGPU correcto con grafos fp16).
- No soporta generación de texto libre, tool calling, agentes ni capacidades multimodales: es un modelo específico de ASR.
- No hay modo "thinking", visión ni audio generativo.

## Casos de uso

- Transcripción en el navegador: integrar el grafo int16 con onnxruntime-web (WASM o WebGPU) en una web para dictado o subtitulado sin enviar el audio a un servidor, aprovechando los 122 MB del paquete.
- Subtitulado de grabaciones de reuniones en inglés: procesar clips de audio en lotes en CPU con ONNX Runtime y generar transcripciones con marcas temporales derivadas de la salida CTC.
- Aplicaciones de escritorio en C# o C++: cargar el grafo fp16 con ONNX Runtime y ofrecer transcripción local sin dependencias de Python.
- Nodos de preprocesado en pipelines de datos: transcribir corpus de audio en inglés para construir datasets de texto, con throughput medido de 8,1 clips/s en GPU en fp16.
- Asistentes de voz en dispositivos con NPU: usar la variante int16 (activaciones int16, pesos int8) para reducir huella de memoria y energía en hardware de borde.
- Prototipado de productos de accesibilidad: dictado por voz para personas con movilidad reducida en aplicaciones web o de escritorio, dado el tamaño reducido y la ausencia de requisitos de GPU dedicada.

## Benchmarks y rendimiento

Datos de la model card medidos sobre RTX 4070 Ti (12 GB) e i7-8700K con ONNX Runtime 1.29:

| Precisión | Tamano | Ejecuta en | Calidad (alignment fleurs-en_us, within, %) | Fidelidad (similitud coseno vs float32) | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 189 MB | GPU, CPU, WebGPU, WASM | 99,55 | 0,999 | 8,1 clips/s (GPU) | 675 MB |
| int16 | 122 MB | NPU, CPU, WebNN, WASM | 98,65 | 0,999 | no medido | no medido |

No se han publicado resultados de benchmarks en la informacion disponible más allá de las métricas anteriores de calidad, fidelidad, velocidad y memoria.

## Requisitos de hardware

- VRAM/RAM estimada: 675 MB de proceso en carga ligera con fp16 en GPU; mayor con lotes grandes o con el pool de memoria por defecto de ONNX Runtime.
- GPU recomendadas: cualquier GPU con CUDA compatible con ONNX Runtime; la medición de referencia se hizo en una RTX 4070 Ti (12 GB), y el consumo real es muy inferior a esa VRAM.
- Cabe en GPU de consumo: sí; los 189 MB de fp16 lo hacen viable en GPUs modestas e incluso en iGPU.
- Alternativas sin GPU: int16 diseñado para NPU, CPU, WebNN y WASM; fp16 también ejecuta en CPU, WebGPU y WASM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, onnxruntime-web 1.30+ (WebGPU/WASM), WebNN.
- Latencia y throughput: 8,1 clips/s en fp16 sobre GPU según la model card; no se han publicado datos de latencia ni de throughput para int16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/wav2vec2-base-960h-ONNX | no disponible | no disponible | 99,55% calidad / 0,999 fidelidad (fp16); 8,1 clips/s GPU | other (`base-model-licence`) | Hugging Face, 72 descargas, 0 likes |
| onnx-community/wav2vec2-base-960h-ONNX | no disponible | no disponible | no disponible en la informacion facilitada | licencia del modelo base | Hugging Face (modelo base del anterior) |
| wav2vec2-base-960h (checkpoint original, no ONNX) | no disponible en la informacion facilitada | no disponible | no disponible en la informacion facilitada | licencia del modelo base | Hugging Face |

No se dispone de datos adicionales de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un derivado cuantizado y reempaquetado: la calidad no es superior al modelo base y la propia model card indica que las variantes con pérdida de calidad se eliminaron.
- La licencia es "other" con nombre `base-model-licence` y enlaza a la del modelo base de onnx-community; conviene revisar las condiciones de uso comercial antes de producción.
- Los idiomas soportados no están declarados en el repositorio; el checkpoint de origen está entrenado sobre LibriSpeech, por lo que el uso en castellano no está garantizado.
- En navegador, usar la importación simple `onnxruntime-web` puede producir salidas incorrectas con algunos grafos fp16; es obligatorio `onnxruntime-web/webgpu` 1.30 o superior para WebGPU.
- La medición de memoria corresponde a carga ligera; el pool de memoria por defecto de ONNX Runtime y los lotes grandes aumentan el consumo.
- El repositorio tiene pocas señales comunitarias (72 descargas, 0 likes), sin evidencia de mantenimiento continuado más allá de la actualización de diciembre de 2026.
- Riesgo de alucinación en transcripciones: como todo ASR CTC, puede producir texto plausible pero incorrecto en audio ruidoso o con acentos no vistos durante el entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/wav2vec2-base-960h-ONNX
- Modelo base en Hugging Face: https://huggingface.co/onnx-community/wav2vec2-base-960h-ONNX
- Enlace de licencia declarado: https://huggingface.co/onnx-community/wav2vec2-base-960h-ONNX
