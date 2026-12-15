# Younicorn/punctuate-all-ONNX

## Resumen

`punctuate-all-ONNX` es una conversión a formato ONNX del modelo `kredor/punctuate-all`, un modelo basado en arquitectura XLM-RoBERTa orientado a la tarea de puntuación automática (restauración de signos de puntuación en texto sin puntuar o mal puntuado). Lo publica el usuario Younicorn y su aportación principal no es el modelo en sí, sino empaquetar en un único repositorio varias precisiones (fp16, fp8, int16 y q4f16) listas para cargar directamente en cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, WASM, TensorRT).

El problema que resuelve es el de desplegar un modelo de puntuación multilingüe en entornos heterogéneos sin depender de PyTorch: desde servidores con GPU NVIDIA hasta navegadores o dispositivos con NPU. El repositorio ocupa 2,9 GB e incluye pesos externos (`*.onnx_data`) junto a cada grafo. La licencia es MIT, heredada del modelo base.

Por su naturaleza (XLM-RoBERTa base, encoder), no es un modelo generativo: no produce texto libre ni razonamiento, sino etiquetas de puntuación por token. Su relevancia actual radica en la variedad de precisiones publicadas y en las métricas de fidelidad y rendimiento medidas por el autor sobre hardware concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q4f16 (pesos 4 bits, computo fp16) |
| Idiomas soportados | no disponible (el modelo base se evalua en fleurs-en y fleurs-fr) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Precisiones publicadas y su tamano en disco segun la model card:

| Precision | Tamano | Ejecuta en |
|---|---|---|
| fp16 | 555 MB | GPU, CPU, WebGPU, WASM |
| fp8 | 279 MB | TensorRT, CUDA |
| int16 | 856 MB | NPU, CPU, WebNN, WASM |
| q4f16 | 433 MB | GPU, CPU, WebGPU, WASM |

## Arquitectura y entrenamiento

El modelo subyacente es `kredor/punctuate-all`, un encoder XLM-RoBERTa adaptado a una tarea de etiquetado por token (prediccion de signos de puntuacion). Esta ficha se centra en la conversion ONNX, no en el entrenamiento original: la model card no documenta el dataset, el numero de tokens de entrenamiento ni si hubo ajuste fino con RLHF o DPO. Tampoco se detalla si el modelo base emplea una cabeza de clasificacion token a token o alguna variante; lo unico que se indica es que existen componentes separados (la card menciona "a merged decoder, or its split pair"), lo que sugiere que el grafo exportado puede dividirse en dos componentes.

La innovacion tecnica de este repositorio es la exportacion a multiples precisiones con pesos externos y la publicacion de metricas de fidelidad (similitud coseno frente al grafo float32 de referencia, que no se publica). Segun el autor, las variantes que perdian calidad o no aportaban nada fueron eliminadas.

## Capacidades

- Restauracion de signos de puntuacion en texto sin puntuar o mal puntuado (tarea principal).
- Ejecucion en multiplos backends via ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, TensorRT, WebNN.
- Soporte de precisiones para GPU (fp16, fp8), CPU/NPU (int16) y entornos web (fp16, q4f16 via WASM/WebGPU).
- Multilingue en la medida en que lo sea el modelo base; la evaluacion publicada cubre ingles y frances (fleurs-en, fleurs-fr).
- No dispone de generacion de texto libre, tool calling, agentes, vision ni audio: es un encoder de etiquetado.

## Casos de uso

- Normalizacion de transcripciones ASR: tras un sistema de reconocimiento de voz que produce texto sin puntuacion, el modelo inserta signos y mayusculas. La variante q4f16 (433 MB) permite ejecutarlo en el mismo dispositivo o servidor que el ASR.
- Limpieza de corpus para entrenamiento de LLM: textos extraidos de fuentes sin puntuar (subtitulos, foros) se procesan en lote; con 1660-1709 textos/s en GPU sobre RTX 4070 Ti, un millon de textos se procesa en minutos.
- Puntuacion en navegador con transformers.js: la precision fp16 o q4f16 corre en WebGPU/WASM y permite ofrecer correccion de puntuacion en una aplicacion web sin backend.
- Procesamiento en dispositivos con NPU: la variante int16 (A16W8) esta pensada para NPU, CPU y WebNN, util en portatiles o edge con acelerador neuronal.
- Servicio de alta concurrencia con TensorRT: la variante fp8 (279 MB) alcanza 2140,6 textos/s sobre RTX 4070 Ti, adecuada para APIs de normalizacion de texto a gran escala.
- Integracion en pipelines de datos en C# o C++: al ser ONNX, se carga directamente desde aplicaciones de escritorio o servicios empresariales sin stack de Python.
- Post-procesado de OCR: documentos escaneados que pierden puntuacion se restauran antes de indexarlos o enviarlos a un LLM.

## Benchmarks y rendimiento

Metricas publicadas en la model card (similitud coseno 1 = identico al grafo float32 de referencia; velocidad y memoria medidas con ONNX Runtime 1.29 sobre NVIDIA RTX 4070 Ti 12 GB e Intel i7-8700K):

| Precision | Tamano | Calidad (punct_f1 fleurs-en) | Calidad (punct_f1 fleurs-fr) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 555 MB | 80,14 % | 87,81 % | 1709,3 textos/s (GPU) | 809 MB |
| fp8 | 279 MB | 80,38 % | 87,12 % | 2140,6 textos/s | 740 MB |
| int16 | 856 MB | 80,14 % | 87,81 % | no disponible | no disponible |
| q4f16 | 433 MB | 80,22 % | 87,25 % | 1660,0 textos/s (GPU) | 631 MB |

Notas del autor: la velocidad y memoria de fp8 son la mejora sobre fp16 en TensorRT aplicada a la fila de fp16; la memoria corresponde a carga ligera del proceso; un lote mayor o el pool de memoria por defecto de ONNX Runtime consume mas.

## Requisitos de hardware

- VRAM estimada: entre 631 MB (q4f16) y 809 MB (fp16) en carga ligera; int16 y fp8 sin medicion publicada propia (fp8 con 740 MB segun la extrapolacion del autor).
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) es el hardware de referencia; fp8 requiere CUDA o TensorRT; fp16 y q4f16 funcionan en GPU, CPU, WebGPU y WASM.
- Cabe en GPU de consumo: si, con margen amplio; cualquier GPU con al menos ~1 GB de VRAM libre puede ejecutar fp16 o q4f16.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebGPU, WASM, WebNN), TensorRT para fp8, transformers.js para navegador.
- Latencia y throughput: 1709,3 textos/s (fp16, GPU), 2140,6 textos/s (fp8, TensorRT), 1660,0 textos/s (q4f16, GPU). No se publican latencias por texto ni throughput en CPU.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Younicorn/punctuate-all-ONNX | XLM-RoBERTa (ONNX) | no disponible | MIT | ONNX (fp16, fp8, int16, q4f16) | Conversion del modelo base con metricas propias |
| kredor/punctuate-all | XLM-RoBERTa | no disponible | MIT | no disponible | Modelo base original; pesos float32 de referencia no publicados |
| Otros modelos de puntuacion (p. ej. basados en RoBERTa/XLM-R) | encoder transformer | no disponible | variable | PyTorch/ONNX | No se dispone de datos comparativos en la informacion proporcionada |

No hay datos publicados en la informacion disponible para comparar con alternativas concretas en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Es un modelo de etiquetado, no generativo: no responde preguntas ni genera texto; solo inserta signos de puntuacion.
- Las metricas de calidad se limitan a fleurs-en y fleurs-fr; el rendimiento en otros idiomas (incluido el castellano) no esta documentado.
- La similitud coseno de fidelidad frente al float32 no se publica como numero por precision; solo se ofrecen las metricas punct_f1.
- El grafo float32 de referencia no se publica, por lo que no es posible reproducir la comparacion de fidelidad.
- La memoria indicada es en carga ligera; lotes grandes o el pool por defecto de ONNX Runtime incrementan el consumo.
- fp8 solo es utilizable en CUDA/TensorRT; en otros backends hay que usar fp16, q4f16 o int16.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base `kredor/punctuate-all`, del que se hereda.
- No se documentan sesgos, tasa de alucinacion (no aplica en sentido generativo) ni limite de longitud de secuencia del encoder.
- El repositorio ocupa 2,9 GB porque incluye todas las precisiones; en despliegue conviene descargar solo los archivos de la precision elegida.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/punctuate-all-ONNX
- Modelo base: https://huggingface.co/kredor/punctuate-all
