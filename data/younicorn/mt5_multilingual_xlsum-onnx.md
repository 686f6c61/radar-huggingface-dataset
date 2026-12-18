# Younicorn/mT5_multilingual_XLSum-ONNX

## Resumen

`Younicorn/mT5_multilingual_XLSum-ONNX` es una conversión a ONNX del modelo `csebuetnlp/mT5_multilingual_XLSum`, un modelo de resumen automático multilingüe basado en la arquitectura mT5 (encoder-decoder transformer). Lo publica el usuario Younicorn como una colección de grafos ONNX en múltiples precisiones (fp16, fp8, int16, yd-q4sf16, q4f16 y mxfp4) dentro de un único repositorio, con pesos externos adyacentes. El objetivo es facilitar el despliegue en entornos de inferencia variados: Python, C++, C#, transformers.js, navegador (WebGPU/WASM), TensorRT o NPU.

El modelo resuelve la tarea de summarization (generación de resúmenes de texto) en más de 40 idiomas, incluyendo español, inglés, chino, árabe, hindi, ruso, portugués y muchos otros. Su relevancia actual radica en que ofrece versiones cuantizadas (4 y 8 bits) con métricas de fidelidad y rendimiento medidas, lo que permite ejecutar el modelo en GPU de consumo, CPU o navegador sin perder calidad apreciable frente a float32. El repositorio ocupa 15,0 GB e incluye todas las precisiones en un solo lugar, lo que simplifica la selección del formato según el hardware objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mT5 (encoder-decoder transformer) |
| Parametros totales | no disponible (modelo base mT5; el repo ONNX ocupa 15,0 GB con todas las precisiones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), yd-q4sf16 (4,5 bits dinámico), q4f16 (4 bits), mxfp4 (4 bits float, bloques de 32) |
| Idiomas soportados | 41 idiomas: am, ar, az, bn, my, zh, en, fr, gu, ha, hi, ig, id, ja, rn, ko, ky, mr, ne, om, ps, fa, pcm, pt, pa, ru, gd, sr, si, so, es, sw, ta, te, th, ti, tr, uk, ur, uz, vi, cy, yo |
| Licencia | other (base-model-licence, heredada de csebuetnlp/mT5_multilingual_XLSum) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `csebuetnlp/mT5_multilingual_XLSum` emplea la arquitectura mT5, un transformer encoder-decoder preentrenado de forma multilingüe. La conversión a ONNX mantiene la estructura del modelo original y genera grafos separados por componente y precisión (`onnx/{component}_{precision}.onnx`), con los pesos externos en archivos `*.onnx_data` adyacentes. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base dentro de la información proporcionada.

La innovación técnica destacable de esta publicación es la oferta de múltiples precisiones cuantizadas con métricas medidas en un entorno concreto (NVIDIA RTX 4070 Ti de 12 GB e Intel i7-8700K, ONNX Runtime 1.29). Se incluye una precisión propietaria denominada `yd-q4sf16` (Youni Dynamic) que promedia 4,5 bits con cómputo en float16, y una versión `mxfp4` con pesos en float de 4 bits en bloques de 32 con escala compartida (OCP Microscaling). Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas. Los grafos float32 de referencia no se publican.

## Capacidades

- Generación de resúmenes de texto (pipeline `summarization`) en 41 idiomas.
- Generación de texto text2text (pipeline `text2text-generation`).
- Soporte multilingüe amplio: español, inglés, chino, árabe, hindi, ruso, portugués, japonés, coreano, turco, vietnamita, entre otros.
- Ejecución en múltiples entornos: Python, C++, C#, transformers.js, navegador (WebGPU y WASM con onnxruntime-web 1.30 o superior), TensorRT, CUDA, NPU, WebNN.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Resumen automático de noticias y artículos periodísticos: el modelo puede generar resúmenes concisos de artículos largos en cualquiera de los 41 idiomas soportados, integrándose en un pipeline de procesamiento de contenido editorial.
- Resumen de documentación técnica multilingüe: útil para condensar manuales, informes o documentación de producto en varios idiomas antes de su publicación o traducción.
- Procesamiento de resúmenes en el navegador: gracias a las versiones WebGPU y WASM, se puede ejecutar la summarización en el cliente sin enviar datos a un servidor, útil para aplicaciones de privacidad o extensiones de navegador.
- Resumen de correos electrónicos o hilos de conversación: integrable en clientes de correo o asistentes de productividad para generar vistas previas de mensajes largos en múltiples idiomas.
- Generación de resúmenes para accesibilidad: condensar contenido extenso en versiones más cortas para lectores con dificultades de lectura o para síntesis de voz.
- Despliegue en entornos con recursos limitados: las versiones cuantizadas (q4f16, yd-q4sf16, mxfp4) permiten ejecutar el modelo en GPU de consumo, CPU o dispositivos con NPU, reduciendo el consumo de memoria a partir de 874 MB en yd-q4sf16.
- Resumen de documentos legales o administrativos en varios idiomas: siempre que se valide la calidad del resumen en el dominio específico, el modelo puede condensar contratos o informes multilingües.

## Benchmarks y rendimiento

Los datos de calidad y rendimiento publicados en la model card se midieron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad es la similitud coseno de las salidas frente al grafo float32 en entradas reales (1 = idéntico). La memoria es la que consume el proceso en carga ligera. El tamaño es lo que carga un programa (un decoder fusionado o su par dividido, no ambos).

| Precisión | Tamaño | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 1.701 MB | GPU, CPU, WebGPU, WASM | cnn-dailymail: rougeL 21,07 % · orangesum: rougeL 17,21 % | 0,62 artículos/s (GPU) | 2.087 MB |
| fp8 | 1.278 MB | TensorRT, CUDA | fidelidad a float32: 0,998 | 0,6 artículos/s | 1.525 MB |
| int16 | 2.993 MB | NPU, CPU, WebNN, WASM | fidelidad a float32: 1,000 | no disponible | no disponible |
| yd-q4sf16 | 874 MB | GPU, CPU, WebGPU, WASM | cnn-dailymail: rougeL 21,58 % · orangesum: rougeL 17,74 % | 0,72 artículos/s (GPU) | 1.213 MB |
| q4f16 | 993 MB | GPU, CPU, WebGPU, WASM | cnn-dailymail: rougeL 21,09 % · orangesum: rougeL 18,22 % | 0,71 artículos/s (GPU) | 1.317 MB |
| mxfp4 | 977 MB | TensorRT, CPU | cnn-dailymail: rougeL 19,78 % · orangesum: rougeL 17,40 % | no disponible | no disponible |

Notas: la velocidad y memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`. La calidad de `mxfp4` se midió decodificando los mismos pesos a float16, ya que ONNX Runtime 1.29 no dispone de kernel para cómputo de float de 4 bits en la máquina de pruebas.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 874 MB (yd-q4sf16) y 2.993 MB (int16) de tamaño de modelo; memoria de proceso medida entre 1.213 MB (yd-q4sf16) y 2.087 MB (fp16) en carga ligera.
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) fue la GPU de pruebas; fp8 requiere TensorRT o CUDA; mxfp4 está pensado para GPU que computen FP4.
- Cabe en GPU de consumo: sí, todas las precisiones caben en GPU de consumo con 12 GB o menos; las versiones cuantizadas (yd-q4sf16, q4f16, mxfp4) caben incluso en GPU con 2-4 GB de VRAM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, onnxruntime-web (WebGPU y WASM, versión 1.30 o superior para WebGPU), TensorRT, CUDA, NPU, WebNN.
- Latencia y throughput estimados: 0,62 artículos/s en fp16 (GPU), 0,6 artículos/s en fp8, 0,72 artículos/s en yd-q4sf16, 0,71 artículos/s en q4f16. No se proporcionan latencias en milisegundos ni throughput para int16 ni mxfp4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad resumen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/mT5_multilingual_XLSum-ONNX | no disponible (base mT5) | no disponible | rougeL 21,07-21,58 % (cnn-dailymail, según precisión) | other (base-model-licence) | ONNX, 6 precisiones, 41 idiomas |
| csebuetnlp/mT5_multilingual_XLSum (base) | no disponible (mT5) | no disponible | referencia float32 | other (base-model-licence) | PyTorch/HF, 41 idiomas |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables en la información proporcionada. La única comparación directa posible es frente al modelo base `csebuetnlp/mT5_multilingual_XLSum`, del cual esta publicación es una conversión cuantizada a ONNX.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al ser un modelo multilingüe entrenado con datos web, es previsible que herede sesgos del corpus de entrenamiento del modelo base.
- Riesgo de alucinación: no se cuantifica en la información disponible; como modelo generativo de resúmenes, puede producir contenido no fiel al texto original, especialmente en dominios especializados.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; aunque se listan 41 idiomas, no se garantiza la misma calidad en todos ellos.
- Restricciones de licencia para uso comercial: la licencia es "other" con nombre "base-model-licence", heredada de `csebuetnlp/mT5_multilingual_XLSum`; es necesario consultar los términos de la licencia del modelo base antes de un uso comercial.
- Caveats para producción: los grafos float32 de referencia no se publican; la precisión `mxfp4` no tiene kernel de cómputo FP4 en ONNX Runtime 1.29 en la máquina de pruebas (su calidad se midió decodificando a float16, sin datos de velocidad ni memoria); en navegador, la versión antigua del proveedor WebGPU de onnxruntime-web no carga las capas de 8 bits (`yd-q4sf16`) y algunos grafos `fp16` dan salidas incorrectas, por lo que se requiere onnxruntime-web 1.30 o superior; las métricas de memoria corresponden a carga ligera y aumentan con lotes mayores o con el pool de memoria por defecto de ONNX Runtime; las variantes que perdían calidad o no aportaban ganancia fueron eliminadas y no están disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/mT5_multilingual_XLSum-ONNX
- Modelo base: https://huggingface.co/csebuetnlp/mT5_multilingual_XLSum
- Licencia del modelo base: https://huggingface.co/csebuetnlp/mT5_multilingual_XLSum
