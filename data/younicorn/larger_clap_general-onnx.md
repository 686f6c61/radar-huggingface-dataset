# Younicorn/larger_clap_general-ONNX

## Resumen

`Younicorn/larger_clap_general-ONNX` es un repositorio de grafos ONNX cuantizados del modelo de audio CLAP (Contrastive Language-Audio Pretraining) en su variante *larger*, derivado de `Xenova/larger_clap_general` (a su vez port de CLAP general de LAION a ONNX). No es un modelo de lenguaje: es un encoder dual audio-texto que produce embeddings multimodales para tareas como clasificación de audio zero-shot, recuperación audio-texto y extracción de características acústicas.

Su relevancia radica en que reúne en un único repositorio todas las precisiones cuantizadas (fp16, int16, int8, q8, q4f16, mxfp4 y dos variantes propias "Youni Dynamic" de 4.5 y 4.85 bits promedio), permitiendo ejecutar el modelo en Python, C++, C#, transformers.js o directamente en navegador vía onnxruntime-web (WebGPU/WASM). El repositorio ocupa 4,7 GB e incluye pesos externos (`*.onnx_data`) junto a cada grafo.

Según la model card, la fidelidad frente al grafo float32 se mantiene por encima de 0,93 incluso en las variantes de 4 bits, y la precisión en ESC-50 (top-1) oscila entre 85,33 % y 87,67 % según la cuantización, con velocidades de ~11,7-11,9 ejecuciones/s en una RTX 4070 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder dual audio-texto tipo CLAP (audio encoder + text encoder con espacio de embeddings contrastivo); grafos ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 estático (W8A8), q8 dinámico, yd-q4mf16 (4,85 bits medios, cómputo fp16), yd-q4sf16 (4,5 bits medios, cómputo fp16), q4f16, mxfp4 (bloques de 32) |
| Idiomas soportados | no disponible (la tarea es audio; el encoder de texto no declara idiomas soportados) |
| Licencia | other — base-model-licence (remite a la licencia de Xenova/larger_clap_general) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Tamaños y fidelidad declarados (fidelidad = similitud coseno frente a float32):

| Precision | Tamano | Plataformas | Fidelidad | ESC-50 top-1 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 789 MB | GPU, CPU, WASM | 1,000 | 86,00 % | 11,9 runs/s (GPU) | 1.167 MB |
| int16 | 645 MB | NPU, CPU, WebNN, WASM | 1,000 | 85,33 % | no disponible | no disponible |
| int8 | 528 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,982 | no disponible | 1,1 runs/s (CPU) | 1.064 MB |
| q8 | 431 MB | CPU, WASM | 0,997 | 85,33 % | 1,5 runs/s | 665 MB |
| yd-q4mf16 | 280 MB | GPU, CPU, WASM | 0,982 | 87,67 % | 11,7 runs/s (GPU) | 587 MB |
| yd-q4sf16 | 263 MB | GPU, CPU, WASM | 0,977 | 86,67 % | 11,6 runs/s (GPU) | 569 MB |
| q4f16 | 351 MB | GPU, CPU, WASM | 0,957 | 86,67 % | 11,7 runs/s (GPU) | 641 MB |
| mxfp4 | 335 MB | TensorRT, CPU | 0,937 | 87,33 % | no disponible | no disponible |

## Arquitectura y entrenamiento

El modelo subyacente CLAP (*Contrastive Language-Audio Pretraining*) emplea una arquitectura dual: un encoder de audio (espectrograma/audio crudo a embedding) y un encoder de texto, entrenados de forma contrastiva para alinear audio y descripciones textuales en un mismo espacio vectorial. Esta versión ONNX conserva dicha arquitectura pero reorganiza el grafo para ONNX Runtime y publica múltiples precisiones cuantizadas.

No se dispone de información detallada sobre el volumen de datos de entrenamiento, composición del dataset ni técnicas post-entrenamiento (RLHF, DPO u otras) en la información proporcionada. La innovación principal de este repositorio es la cuantización: destacan las variantes propias **Youni Dynamic** (yd-q4mf16 y yd-q4sf16), que aplican cuantización dinámica a ~4,5-4,85 bits con cómputo en fp16, y la variante **mxfp4** de 4-bit float en bloques de 32 con escala compartida (OCP Microscaling), orientada a GPUs con soporte FP4.

## Capacidades

- Clasificación de audio zero-shot mediante similitud entre embeddings de audio y etiquetas textuales.
- Recuperación y búsqueda audio-texto / texto-audio por embedding vectorial.
- Extracción de características de audio (pipeline declarado: `feature-extraction`).
- Inferencia en Python (onnxruntime), C++, C#, transformers.js.
- Ejecución en navegador mediante onnxruntime-web 1.30 o superior (WebGPU y WASM).
- Ejecución en CPU, GPU (CUDA), NPU, WebNN y TensorRT (según precisión).
- No dispone de capacidades de generación de texto, tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Clasificación de eventos sonoros en aplicaciones móviles/web: usar la precisión q8 o yd-q4sf16 para desplegar en navegador con WASM y clasificar sonidos ambientales sin servidor.
- Búsqueda de audio en archivos multimedia: indexar embeddings de audio (fp16/q8) y consultar con texto para localizar fragmentos concretos en bibliotecas de podcasts o vídeo.
- Moderación de contenido sonoro: clasificar audio generado por usuarios por categorías ("discurso de odio", "música", "silencio") con etiquetas zero-shot.
- Sistemas de recomendación acústica: calcular embeddings de audio para medir similitud entre pistas y personalizar listas.
- Investigación en audios con habla no etiquetados: agrupar segmentos por similitud de embeddings para descubrir categorías latentes.
- Detección de sonidos en entornos de producción (monitorización industrial): desplegar mxfp4 en GPU con FP4 o int8 en NPU para detección en tiempo real de sonidos anómalos.
- Evaluación de modelos de audio: usar las variantes de baja precisión como referencia rápida en prototipos de investigación antes de pasar a fp16.

## Benchmarks y rendimiento

Datos publicados en la model card (medidos en una RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29; ESC-50 top-1):

| Modelo o variante | ESC-50 top-1 | Fidelidad vs float32 | Velocidad declarada |
|---|---|---|---|
| fp16 (referencia) | 86,00 % | 1,000 | 11,9 runs/s (GPU) |
| int16 (A16W8) | 85,33 % | 1,000 | no disponible |
| int8 | no disponible | 0,982 | 1,1 runs/s (CPU) |
| q8 | 85,33 % | 0,997 | 1,5 runs/s (CPU) |
| yd-q4mf16 | 87,67 % | 0,982 | 11,7 runs/s (GPU) |
| yd-q4sf16 | 86,67 % | 0,977 | 11,6 runs/s (GPU) |
| q4f16 | 86,67 % | 0,957 | 11,7 runs/s (GPU) |
| mxfp4 | 87,33 % | 0,937 | no disponible |

No se han publicado resultados de benchmarks en la información disponible más allá de los anteriores.

## Requisitos de hardware

- VRAM/RAM estimada (memoria de proceso en carga ligera declarada): entre 569 MB (yd-q4sf16, GPU) y 1.167 MB (fp16, GPU); en CPU entre 665 MB (q8) y 1.064 MB (int8).
- Tamaños de fichero por precisión: de 263 MB (yd-q4sf16) a 789 MB (fp16); el repositorio completo ocupa 4,7 GB.
- GPU de referencia medida: NVIDIA RTX 4070 Ti (12 GB), con CUDA; válida también para GPUs de gama media con CUDA o TensorRT.
- Cabe en GPUs de consumo: sí, en cualquier GPU con al menos ~1,2 GB libres en fp16 y ~0,6 GB en cuantizaciones de 4 bits (RTX 3060, RTX 4060, RTX 4070 Ti, etc.).
- También ejecutable en CPU (i7-8700K como referencia) a ~1-1,5 runs/s en int8/q8; ejecutable en NPU y WebNN con int16/int8; en navegador vía WASM con onnxruntime-web ≥ 1.30.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, C API), transformers.js, onnxruntime-web (WebGPU/WASM), TensorRT (int8/mxfp4), WebNN (int16/int8).
- Latencia/throughput: ~11,6-11,9 runs/s en GPU para fp16 y cuantizaciones de 4 bits; 1,5 runs/s en CPU con q8; 1,1 runs/s en CPU con int8. La variante mxfp4 no tiene velocidad medida en la máquina de referencia.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Rendimiento declarado | Licencia |
|---|---|---|---|---|---|
| Younicorn/larger_clap_general-ONNX | Embeddings audio-texto (zero-shot audio classification) | no disponible | no disponible | ESC-50 top-1 85,33-87,67 % | other (base-model-licence) |
| Xenova/larger_clap_general | Embeddings audio-texto | no disponible | no disponible | no disponible | licencia del modelo original CLAP |
| CLAP (LAION, modelo original) | Embeddings audio-texto | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos suficientes en la información proporcionada para comparar frente a modelos concretos de audio como Whisper, AST o PANNs; no se ha verificable información de sus parámetros, benchmark o licencia en este contexto.

## Limitaciones y advertencias

- No es un modelo generativo de texto ni mantiene conversación: no sirve para tareas de lenguaje, razonamiento o agentes.
- La model card no especifica sesgos ni cobertura lingüística del encoder de texto; el comportamiento multilingüe puede variar y no está documentado.
- Riesgo de alucinación en clasificación zero-shot: las etiquetas textuales que recibe el modelo son libres y pueden producir errores o clasificaciones pese a no corresponder; se recomienda calibrar umbrales.
- Los grafos de referencia float32 no se publican: la comparación de calidad se limita a la tabla de fidelidad proporcionada por el autor.
- La licencia es "other" (base-model-licence) y remite a la del modelo base; no se ha verificado si permite uso comercial sin condiciones adicionales. Revisar la licencia de `Xenova/larger_clap_general` antes de producción.
- La variante mxfp4 depende de kernels que computen FP4; ONNX Runtime 1.29 no los tenía en la máquina de pruebas, lo que deja sin medir velocidad y memoria. No usar en hardware sin soporte FP4.
- En navegador, las precisiones WASM requieren onnxruntime-web 1.30 o superior; versiones anteriores pueden no cargar correctamente los grafos.
- Los tamaños de memoria dependen del batch y del pool de memoria de ONNX Runtime por defecto: cargas mayores consumirán más de lo indicado en la tabla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/larger_clap_general-ONNX
- Modelo base: https://huggingface.co/Xenova/larger_clap_general
- Licencia base: https://huggingface.co/Xenova/larger_clap_general (sección de licencia)
