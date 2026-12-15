# Younicorn/distilbert-multilingual-toxicity-classifier-ONNX

## Resumen

`Younicorn/distilbert-multilingual-toxicity-classifier-ONNX` es un repositorio de grafos ONNX cuantizados del clasificador de toxicidad multilingüe `onnx-community/distilbert-multilingual-toxicity-classifier-ONNX`, basado en la arquitectura DistilBERT. El autor, Younicorn, publica en un único repositorio siete precisiones distintas del mismo modelo (`fp16`, `fp8`, `int16`, `mxfp4`, `q8`, `yd-q4mf16` y `yd-q4sf16`) con pesos externos adyacentes (`*.onnx_data`), de modo que cualquier programa con ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlas directamente.

El modelo resuelve la clasificación de toxicidad en textos multilingües, con evaluaciones reportadas en inglés y francés. Su relevancia práctica radica en la variedad de precisiones publicadas: desde 271 MB en `fp16` hasta 86 MB en `yd-q4sf16`, lo que permite desplegar el clasificador en GPU, CPU, WebGPU, WASM, TensorRT o NPU según el compromiso entre fidelidad, velocidad y memoria deseado.

El repositorio ocupa 1,5 GB en total (suma de todas las precisiones) y se distribuye bajo licencia OpenRAIL++. No se dispone de información sobre el número de parámetros ni sobre la longitud de contexto del modelo base en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer destilado), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (FP8 E4M3, W8A8), int16 (A16W8), mxfp4 (4-bit floats, bloques de 32), q8 (int8 dinamico), yd-q4mf16 (Youni Dynamic, 4,85 bits de media, computo fp16), yd-q4sf16 (Youni Dynamic, 4,5 bits de media, computo fp16) |
| Idiomas soportados | no disponibles (evaluado en ingles y frances) |
| Licencia | OpenRAIL++ |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es un clasificador basado en DistilBERT, una versión destilada de BERT que reduce el número de capas y parámetros respecto al modelo original manteniendo la mayor parte de su capacidad. El repositorio de Younicorn no entrena un modelo nuevo: reempaqueta el modelo `onnx-community/distilbert-multilingual-toxicity-classifier-ONNX` en grafos ONNX con distintas precisiones numéricas, eliminando las variantes que perdían calidad o no aportaban ganancias.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. La innovación técnica destacable del repositorio es la familia de cuantizaciones "Youni Dynamic" (`yd-q4mf16` y `yd-q4sf16`), que comprimen los pesos a 4,85 y 4,5 bits de media respectivamente manteniendo el cómputo en float16, con tamaños de 92 MB y 86 MB y velocidades superiores a 2.800 textos por segundo en GPU. Los grafos float32 de referencia no se publican.

## Capacidades

- Clasificación de toxicidad en textos, evaluada en inglés y francés con puntuaciones superiores al 93 % en todas las precisiones.
- Ejecución en múltiples backends mediante ONNX Runtime: GPU con CUDA, CPU, WebGPU, WASM, TensorRT, WebNN y NPU.
- Compatibilidad con entornos Python, C++, C# y transformers.js.
- Selección de precisión según el hardware objetivo, desde `fp16` (271 MB) hasta `yd-q4sf16` (86 MB).
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio; se trata de un modelo de clasificación.

## Casos de uso

- Moderación de contenido en plataformas sociales: clasificar comentarios y publicaciones como tóxicos o no tóxicos en tiempo real, aprovechando el rendimiento de más de 2.800 textos por segundo en GPU con `yd-q4sf16` o `fp16`.
- Filtrado de comentarios en foros y comunidades: desplegar la versión `q8` (136 MB, 116 textos por segundo en CPU) en servidores sin GPU para moderar en lote.
- Moderación en el navegador: usar `fp16` o las variantes Youni Dynamic con WebGPU o WASM para clasificar texto en el cliente sin enviar datos a un servidor.
- Análisis de toxicidad en pipelines de investigación: procesar grandes corpus en inglés y francés con `fp16` en GPU a más de 3.000 textos por segundo para estudios de sesgo o evolución del discurso.
- Integración en sistemas de atención al cliente: filtrar mensajes abusivos antes de que lleguen a los agentes humanos, con despliegue en CPU mediante `q8` o `int16`.
- Clasificación en dispositivos edge con NPU: usar `int16` (413 MB, activaciones int16 y pesos int8) en hardware con acelerador neuronal compatible con WebNN.
- Preprocesado en pipelines de IA generativa: detectar entradas tóxicas antes de pasarlas a un modelo generativo, con la variante `mxfp4` (208 MB) en TensorRT o CPU.

## Benchmarks y rendimiento

Los datos publicados en la model card son mediciones de fidelidad y rendimiento por precisión, no benchmarks estándar de toxicidad. Se midieron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad es la similitud coseno de las salidas respecto al grafo float32.

| Precision | Tamano | Calidad (toxicidad-en / toxicity-fr) | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 271 MB | 94,00 % / 94,00 % | 3147,7 textos/s (GPU) | 513 MB |
| fp8 | 136 MB | 94,00 % / 94,00 % | 2926,3 textos/s | 416 MB |
| int16 | 413 MB | 94,00 % / 94,00 % | no medido | no medido |
| mxfp4 | 208 MB | 93,33 % / 93,67 % | no medido | no medido |
| q8 | 136 MB | 94,67 % / 93,33 % | 116,3 textos/s (CPU) | 181 MB |
| yd-q4mf16 | 92 MB | 94,33 % / 94,67 % | 2825,3 textos/s (GPU) | 331 MB |
| yd-q4sf16 | 86 MB | 93,33 % / 94,67 % | 2890,6 textos/s (GPU) | 317 MB |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible. La velocidad y memoria de `fp8` corresponden a su ganancia sobre `fp16` en TensorRT.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 317 MB y 513 MB según la precisión (`yd-q4sf16` 317 MB, `yd-q4mf16` 331 MB, `fp8` 416 MB, `fp16` 513 MB).
- GPU recomendadas: cualquier GPU con CUDA para las variantes `fp16`, `fp8`, `yd-q4mf16` y `yd-q4sf16`; TensorRT para `fp8` y `mxfp4`. Las mediciones publicadas se hicieron en una RTX 4070 Ti (12 GB).
- Cabe en cualquier GPU de consumo: con menos de 1 GB de memoria, funciona en tarjetas integradas y de gama baja, así como en CPU.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; TensorRT para `fp8` y `mxfp4`; WebGPU y WASM para navegador; WebNN y NPU para `int16`.
- Latencia y throughput: 3.147,7 textos/s en GPU con `fp16`, 2.890,6 textos/s con `yd-q4sf16`, 2.825,3 textos/s con `yd-q4mf16`, 2.926,3 textos/s con `fp8` en TensorRT y 116,3 textos/s en CPU con `q8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/distilbert-multilingual-toxicity-classifier-ONNX | no disponible | no disponible | 93-95 % en toxicidad en/fr | OpenRAIL++ | ONNX, 7 precisiones |
| onnx-community/distilbert-multilingual-toxicity-classifier-ONNX | no disponible | no disponible | no disponible | OpenRAIL++ | ONNX |
| DistilBERT multilingue (base) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva este repositorio, ya que no se dispone de datos de otros clasificadores de toxicidad en la información proporcionada.

## Limitaciones y advertencias

- Solo se han publicado evaluaciones en inglés y francés; el rendimiento en otros idiomas no está verificado.
- No se documentan sesgos conocidos ni tasas de falsos positivos o negativos.
- La licencia OpenRAIL++ impone restricciones de uso (uso responsable) que deben revisarse antes de un despliegue comercial.
- Los grafos float32 de referencia no se publican, por lo que no es posible verificar la fidelidad frente al modelo original sin reproducir la conversión.
- La memoria indicada corresponde a una carga ligera; lotes grandes o el pool de memoria por defecto de ONNX Runtime consumen más.
- No se dispone de información sobre la longitud máxima de secuencia soportada ni sobre el número de parámetros del modelo.
- El repositorio tiene 32 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/distilbert-multilingual-toxicity-classifier-ONNX
- Modelo base: https://huggingface.co/onnx-community/distilbert-multilingual-toxicity-classifier-ONNX
