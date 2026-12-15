# Younicorn/wav2vec2-large-xlsr-53-french-ONNX

## Resumen

`wav2vec2-large-xlsr-53-french-ONNX` es una exportación a ONNX del modelo de reconocimiento automático del habla (ASR) `jonatasgrosman/wav2vec2-large-xlsr-53-french`, publicada por el usuario Younicorn. El modelo base es un wav2vec2-large fine-tuneado con XLSR-53 (preentrenamiento multilingüe sobre 53 idiomas) y ajustado específicamente para transcripción de francés. Esta versión ONNX empaqueta los grafos en varias precisiones (fp16, int16 y q8f16) para su uso directo en ONNX Runtime desde Python, C++, C#, WebGPU, WASM o transformers.js.

El interés de esta ficha radica en que resuelve el problema de desplegar ASR francés en entornos sin PyTorch: ofrece grafos cuantizados con pesos externos (`*.onnx_data`) y métricas de fidelidad frente al grafo float32 de referencia, además de velocidad y memoria medidas en una RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. El repositorio ocupa 1,3 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer encoder sobre representaciones convolucionales de audio), base XLSR-53 large |
| Parametros totales | no disponible (modelo base wav2vec2-large; cifra exacta no publicada en la información disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de entrada; no especificada en la información disponible) |
| Tipos de cuantizacion | fp16 (float16 pesos y cómputo), int16 (activaciones int16, pesos int8, A16W8), q8f16 (pesos 8 bits, cómputo float16) |
| Idiomas soportados | francés (modelo fine-tuneado para francés; el preentrenamiento XLSR-53 es multilingüe pero el ajuste es solo francés) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); grafos por componente y precisión en `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

El modelo base es `jonatasgrosman/wav2vec2-large-xlsr-53-french`, un wav2vec2-large preentrenado con el corpus XLSR-53 (53 idiomas) y posteriormente fine-tuneado para ASR en francés. La arquitectura wav2vec2 combina un extractor convolucional de características de audio con un encoder transformer que produce representaciones contextuales, sobre las que se aplica una cabeza de clasificación de tokens para transcripción.

Esta versión concreta no reentrena el modelo: exporta los grafos a ONNX en tres precisiones y mide la fidelidad de cada una frente al grafo float32 de referencia mediante similitud coseno sobre entradas reales. Según la model card, las variantes que perdían calidad o no aportaban ganancia fueron eliminadas, y los grafos float32 de referencia no se publican. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO (no aplica en un modelo ASR supervisado).

## Capacidades

- Reconocimiento automático del habla (ASR) en francés: transcripción de audio a texto.
- Inferencia en múltiples runtimes ONNX: Python, C++, C#, transformers.js, WebGPU, WASM, WebNN y NPU (según la precisión).
- Ejecución en GPU (CUDA), CPU y aceleradores web según el grafo elegido.
- Cuantización integrada con fidelidad medida: 99,75 % (fp16), 98,97 % (int16) y 99,70 % (q8f16) de similitud coseno respecto al float32.
- No dispone de tool calling, capacidades de agente, modo de razonamiento ni visión/audio generativo: es un modelo ASR puro.
- Soporte multilingüe: no; el ajuste es específico para francés.

## Casos de uso

- Transcripción de audio en producción sin dependencia de PyTorch: los grafos ONNX se cargan directamente en ONNX Runtime desde servicios en Python, C++ o C#, lo que simplifica el despliegue en entornos con requisitos de runtime ligeros.
- Subtitulado y transcripción de contenido en francés en aplicaciones web: la variante fp16 soporta WebGPU y WASM, permitiendo transcripción en el navegador con transformers.js sin servidor.
- Procesamiento por lotes en CPU: la variante int16 (356 MB) está orientada a CPU, NPU, WebNN y WASM, adecuada para pipelines de transcripción masiva en servidores sin GPU.
- Integración en aplicaciones de escritorio o móviles con C#/C++: los grafos ONNX con pesos externos se cargan directamente en runtimes nativos, útil para asistentes de voz o notas de voz en francés.
- Sistemas de atención al cliente con transcripción de llamadas: el modelo convierte grabaciones en francés a texto para su posterior análisis o indexación, con la variante q8f16 (348 MB, 795 MB de memoria) como opción equilibrada en GPU.
- Pipelines de accesibilidad: generación de transcripciones y subtítulos para vídeos o reuniones en francés, desplegando la variante fp16 en GPU con 6,7 clips/s de rendimiento medido.
- Evaluación y prototipado rápido: al incluir varias precisiones en un mismo repositorio, permite comparar calidad, velocidad y memoria en el mismo entorno antes de fijar una variante para producción.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (WER, MMLU, etc.), pero sí métricas de fidelidad y rendimiento de las precisiones exportadas, medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Calidad (alineamiento fleurs-fr_fr, %) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 632 MB | GPU, CPU, WebGPU, WASM | 99,75 | 6,7 clips/s (GPU) | 1.065 MB |
| int16 | 356 MB | NPU, CPU, WebNN, WASM | 98,97 | no disponible | no disponible |
| q8f16 | 348 MB | GPU, CPU, WASM | 99,70 | 6,6 clips/s (GPU) | 795 MB |

La calidad se mide como similitud coseno de las salidas frente al grafo float32 de referencia sobre entradas reales (1 = idéntico). La memoria corresponde al proceso en carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime consume más. El tamaño es lo que carga un programa (un decoder fusionado o su par separado, no ambos).

## Requisitos de hardware

- VRAM estimada: 1.065 MB de memoria de proceso en carga ligera para fp16; 795 MB para q8f16; int16 no tiene memoria medida (orientada a CPU/NPU).
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) es la GPU de referencia donde se midieron los datos; cualquier GPU con CUDA y al menos ~1-2 GB de VRAM libre debería poder ejecutar fp16 y q8f16.
- Cabe en GPU de consumo: sí; con 632 MB (fp16) y 348 MB (q8f16) de tamaño de modelo, es apto para GPUs de consumo con CUDA.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, WebGPU, WASM, WebNN y NPU según la precisión.
- Latencia y throughput: 6,7 clips/s en GPU para fp16 y 6,6 clips/s en GPU para q8f16 (medidos en RTX 4070 Ti con ONNX Runtime 1.29); int16 sin datos de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/wav2vec2-large-xlsr-53-french-ONNX | no disponible (base wav2vec2-large) | no disponible | 6,7 clips/s GPU (fp16); fidelidad 99,75 % | apache-2.0 | ONNX en HF |
| jonatasgrosman/wav2vec2-large-xlsr-53-french | no disponible (base wav2vec2-large) | no disponible | no disponible en la información proporcionada | apache-2.0 | PyTorch en HF (modelo base) |
| Otras precisiones del mismo repo (int16, q8f16) | mismas | mismas | 6,6 clips/s GPU (q8f16); fidelidad 99,70 % | apache-2.0 | ONNX en HF |

No se dispone en la información proporcionada de datos comparativos con otros modelos ASR franceses (por ejemplo, Whisper) ni de sus benchmarks; por tanto, la comparativa se limita al modelo base y a las variantes del propio repositorio.

## Limitaciones y advertencias

- Modelo especializado solo en francés: no debe usarse para transcripción en otros idiomas, aunque el preentrenamiento XLSR-53 sea multilingüe.
- Riesgo de errores de transcripción (WER no publicado en la información disponible): no hay métricas estándar de calidad ASR en la model card.
- Las variantes cuantizadas introducen pérdida de fidelidad respecto al float32 (98,97 % en int16, 99,70 % en q8f16, 99,75 % en fp16); para aplicaciones sensibles a la precisión, conviene validar la variante elegida.
- Los grafos float32 de referencia no se publican, lo que limita la reproducción exacta de las mediciones de fidelidad.
- La memoria medida corresponde a carga ligera; lotes grandes o el pool de memoria por defecto de ONNX Runtime consumen más.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso de licencia correspondientes.
- El repositorio tiene pocas descargas (35) y likes (1) en el momento de la consulta, lo que indica poca validación comunitaria de esta exportación concreta.
- No se especifican en la información disponible la longitud de audio soportada, el preprocesado exacto ni el vocabulario/tokenizer, datos necesarios para una integración en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/wav2vec2-large-xlsr-53-french-ONNX
- Modelo base: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-french
- Repositorio del autor en Hugging Face: https://huggingface.co/Younicorn
