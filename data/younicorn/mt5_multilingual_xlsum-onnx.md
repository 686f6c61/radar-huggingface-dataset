# Younicorn/mT5_multilingual_XLSum-ONNX

## Resumen
Younicorn/mT5_multilingual_XLSum-ONNX es una conversión a ONNX Runtime del modelo csebuetnlp/mT5_multilingual_XLSum, un modelo mT5 de la familia T5 entrenado para resumen automático multilingüe. El repositorio reúne en un mismo espacio diferentes precisiones cuantizadas (fp16, fp8, int16, q4f16, yd-q4sf16 y mxfp4) organizadas como grafos ONNX con pesos externos, de modo que cualquier programa ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlas directamente.

La relevancia del proyecto es práctico: elimina la necesidad de convertir o cuantizar el modelo uno mismo, y ofrece variantes de 874 MB a 2.993 MB con métricas de fidelidad y calidad medidas por el autor. Es útil para despliegues ligeros de resumen de noticias o documentos en GPU, CPU, NPU y navegador (WebGPU/WASM).

El modelo base mT5_multilingual_XLSum trabaja sobre 45 idiomas y hereda la arquitectura encoder-decoder de mT5. La información disponible no detalla el número de parámetros en esta ficha, pero el tamaño de los grafos ONNX (de 874 MB a 2.993 MB según precisión) corresponde a un modelo de escala de cientos de millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo T5 (mT5) convertida a grafos ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), yd-q4sf16 (4,5 bits promedio), q4f16 (4 bits), mxfp4 (4-bit float, bloques de 32) |
| Idiomas soportados | 45 idiomas: am, ar, az, bn, my, zh, en, fr, gu, ha, hi, ig, id, ja, rn, ko, ky, mr, ne, om, ps, fa, pcm, pt, pa, ru, gd, sr, si, so, es, sw, ta, te, th, ti, tr, uk, ur, uz, vi, cy, yo |
| Licencia | other ("base-model-licence"), remite a csebuetnlp/mT5_multilingual_XLSum |
| Formato de pesos | ONNX con pesos externos (archivos `*.onnx_data`) |
| Tamano del repositorio | 16,1 GB |
| Libreria | onnx (ONNX Runtime 1.29; onnxruntime-web 1.30+ para WebGPU) |
| Pipeline | summarization |

## Arquitectura y entrenamiento
El modelo base es mT5_multilingual_XLSum, un modelo de la familia mT5 (encoder-decoder transformer) entrenado para resumir textos en 45 idiomas. Esta ficha no incluye durante la conversión a ONNX información sobre el número exacto de parámetros del modelo base, la composición del corpus de entrenamiento ni si hubo técnicas de ajuste fino con RLHF o DPO. No obstante, la model card indica que los grafos en float32 son la referencia a partir de la cual se generaron todas las precisiones y que estos no se publican.

Las precisiones publicadas se produjeron con el objetivo de balancear tamaño, fidelidad y velocidad de ejecución. Para la variante `yd-q4sf16` se emplea un esquema "Youni Dynamic" de 4,5 bits promedio con cómputo en float16; `q4f16` aplica cuantización de 4 bits con cómputo float16; `mxfp4` usa pesos en formato FP4 con bloques de 32 y una escala compartida (OCP Microscaling); `int16` usa activaciones int16 y pesos int8 (A16W8); y `fp8` usa pesos y activaciones FP8 E4M3 (W8A8). La lista de variantes se depuró descartando las que perdían calidad o no aportaban ventaja.

## Capacidades
- Generación de resúmenes de texto en 45 idiomas, incluidos español, inglés, francés, alemán, árabe, hindi, chino, japonés, coreano, ruso, portugués y yoruba, entre otros.
- Resumen de longitudes variables: la model card reporta evaluación sobre cnn-dailymail y orangesum, con resultados ROUGE-L superiores al 17 %.
- Ejecución en múltiples backends: ONNX Runtime (GPU con CUDA, CPU), TensorRT, WebNN y navegador mediante WebGPU y WASM.
- Compatible con múltiples lenguajes anfitriones: Python, C++, C# y transformers.js.
- Soporte de cuantización dinámica (yd-q4sf16) y de baja precisión para entornos con memoria limitada.
- Capacidades de resumen multilingüe sin necesidad de prompts específicos; no se menciona en la información proporcionada soporte de tool calling, agentes multi-step, visión, audio o modo "thinking".
- Soporte de etiquetas think: no se menciona en la información disponible.

## Casos de uso
- Resumen automático de noticias multilingües: permite generar resúmenes de artículos en 45 idiomas con un único modelo, lo cual es útil para agregadores de prensa o boletines internacionales; la variante fp16 ofrece un ROUGE-L de 21,07 % en cnn-dailymail.
- Resumen de documentos en producción con GPU de gama media: con q4f16 (993 MB) o yd-q4sf16 (874 MB) el modelo cabe en GPUs de 12 GB como la RTX 4070 Ti y ofrece alrededor de 0,71 a 0,72 artículos por segundo según el autor.
- Resumen de documentos en navegador: las variantes fp16, yd-q4sf16 y q4f16 son compatibles con WebGPU y WASM (onnxruntime-web 1.30 o superior), lo que permite resumir textos del lado del cliente sin enviar datos a servidores.
- Resumen de noticias en aplicaciones offline: la variante int16 (A16W8) puede ejecutarse en CPU, NPU o WebNN, con fidelidad 1.000 respecto al grafo float32, por lo que es adecuada para dispositivos embebidos o sin GPU.
- Resumen en pipelines de análisis de datos: se puede integrar en procesos batch de Python o C++ que consuman los grafos ONNX a través de ONNX Runtime, aprovechando los archivos `*.onnx_data` adjuntos.
- Despliegue con TensorRT y FP8: en GPUs con aceleración FP8, la variante fp8 permite reducir memoria (1.525 MB estimados) con fidelidad 0.998 a float32, útil para entornos empresariales con NVIDIA H100 o GPUs compatibles con FP8.
- Resumen multilingüe para atención al cliente: el modelo admite 45 idiomas, por lo que puede resumir tickets o hilos de conversación (en los idiomas soportados) antes de pasarlos a agentes humanos.

## Benchmarks y rendimiento
Los datos publicados en la model card corresponden a evaluaciones de resumen (ROUGE-L) y fidelidad frente al grafo float32. No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K en la información disponible.

| Precision | Tamaño | Calidad (ROUGE-L cnn-dailymail / orangesum) | Velocidad (RTX 4070 Ti) | Memoria |
|---|---|---|---|---|
| fp16 | 1.701 MB | 21,07 % / 17,21 % | 0,62 artículos/s (GPU) | 2.087 MB |
| fp8 | 1.278 MB | fidelidad float32: 0,998 | 0,60 artículos/s | 1.525 MB |
| int16 | 2.993 MB | fidelidad float32: 1,000 | no disponible | no disponible |
| yd-q4sf16 | 874 MB | 21,58 % / 17,74 % | 0,72 artículos/s (GPU) | 1.213 MB |
| q4f16 | 993 MB | 21,09 % / 18,22 % | 0,71 artículos/s (GPU) | 1.317 MB |
| mxfp4 | 977 MB | 19,78 % / 17,40 % | no disponible | no disponible |

Notas: las mediciones se hicieron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29, usando CUDA en GPU y CPU en las precisiones destinadas a ella. La memoria es la que consume el proceso en carga ligera. Para mxfp4, la calidad se midió decodificando los pesos a float16, ya que ONNX Runtime 1.29 no dispone de kernel para cómputo FP4; no se ofrecen datos de velocidad ni memoria.

## Requisitos de hardware
- VRAM estimada: entre aproximadamente 1,2 GB (yd-q4sf16) y 2,1 GB (fp16) de memoria de proceso en carga ligera según el autor.
- GPU recomendadas: RTX 4070 Ti (12 GB) como referencia del autor; GPUs con soporte CUDA para fp16 y fp8; GPUs con cómputo FP4 para mxfp4; TensorRT está soportado para las variantes fp8 y mxfp4.
- Cabe en GPU de consumo: sí. La model card mide el modelo en una RTX 4070 Ti (12 GB), lo que sugiere compatibilidad con GPUs de 8-12 GB o superiores, aunque no se publican mediciones específicas en GPUs de 8 GB.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), TensorRT, onnxruntime-web (WebGPU 1.30+ y WASM), WebNN.
- Latencia y throughput: 0,62 artículos/s en fp16, 0,60 en fp8, 0,71 en q4f16 y 0,72 en yd-q4sf16, todo en una RTX 4070 Ti con CUDA. Las variantes int16 y mxfp4 no tienen velocidad publicada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño / formato | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Younicorn/mT5_multilingual_XLSum-ONNX | Resumen ONNX (varias precisiones) | 874 MB - 2.993 MB (ONNX) | 45 | Base-model-licence | Fidelidad y throughput medidos por el autor; uso en WebGPU/WASM |
| csebuetnlp/mT5_multilingual_XLSum | Resumen mT5 (modelo base) | no disponible (pesos originales) | 45 | Base-model-licence | Requiere conversión/cuantización propia; referencia del modelo ONNX |
| Google mT5 (google/mt5-base, mt5-small) | Modelo mT5 genérico | 580M (base) | 101 | Apache 2.0 | No especializado en resumen, requiere ajuste fino |
| Facebook BART (facebook/bart-large-cnn) | Resumen (inglés) | 400M | inglés | MIT | Solo inglés; no multilingüe |

No se dispone de resultados de benchmarks del base mT5_multilingual_XLSum en esta información; la comparativa se basa en características conocidas y en los datos de calidad publicados para las variantes ONNX.

## Limitaciones y advertencias
- Sesgos: no se documentan sesgos conocidos en la información disponible; al ser un modelo entrenado con datos web multilingües, es esperable que herede sesgos de esos datos, pero no se aportan evidencias en la ficha.
- Riesgo de alucinación: no se cuantifica; como cualquier modelo generativo de resumen, puede producir contenidos no presentes en la fuente.
- Limitaciones de contexto: no se especifica la longitud máxima de entrada en la información proporcionada; los benchmarks se hicieron en cnn-dailymail y orangesum, lo que sugiere documentos de longitud periodística.
- Idiomas: 45 idiomas soportados, mayoritariamente de cobertura variable; la calidad puede diferir entre idiomas.
- Licencia: "other" con nombre base-model-licence; es necesario consultar la licencia del modelo base csebuetnlp/mT5_multilingual_XLSum antes de uso comercial, ya que la información disponible no concreta las condiciones.
- mxfp4: la calidad se midió con pesos decodificados a float16; para aprovechar el formato se necesita hardware con cómputo FP4 y TensorRT.
- int16: no se han medido velocidad ni memoria.
- WebGPU: con la importación "onnxruntime-web" clásica no cargan las capas de 8 bits (yd-q4sf16) y algunos grafos fp16 dan salidas incorrectas; se requiere onnxruntime-web 1.30 o superior con "onnxruntime-web/webgpu".
- Los grafos float32 no se publican, por lo que no se puede reproducir la fidelidad 1.000 directamente.

## Enlaces
- https://huggingface.co/Younicorn/mT5_multilingual_XLSum-ONNX
- https://huggingface.co/csebuetnlp/mT5_multilingual_XLSum
- Model card del autor: https://huggingface.co/Younicorn/mT5_multilingual_XLSum-ONNX (README con la descripción de precisiones y mediciones)
- ONNX Runtime: https://onnxruntime.ai
- onnxruntime-web (WebGPU y WASM): https://www.npmjs.com/package/onnxruntime-web
- TensorRT: https://developer.nvidia.com/tensorrt
