# Younicorn/opus-mt_tiny_fra-eng-ONNX

## Resumen

Younicorn/opus-mt_tiny_fra-eng-ONNX es una redistribución en formato ONNX del modelo de traducción automática Helsinki-NLP/opus-mt_tiny_fra-eng, un sistema de traducción francés-inglés basado en la arquitectura Marian (transformer encoder-decoder) desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El autor de esta variante, Younicorn, publica en un único repositorio los grafos ONNX del modelo en catorce precisiones distintas, desde fp16 hasta cuantizaciones dinámicas propietarias de 4 y 8 bits, con pesos externos almacenados junto a cada grafo.

El problema que resuelve esta publicación es la portabilidad del modelo: al convertir los pesos originales a ONNX con pesos externos, cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js, wasm) puede cargar los grafos directamente sin depender de PyTorch ni de la librería transformers. Esto facilita el despliegue en entornos de inferencia ligeros, aplicaciones web del lado del cliente y dispositivos con recursos limitados.

La relevancia actual del repositorio es principalmente práctica: el modelo base es un sistema de traducción "tiny" de francés a inglés, y esta variante ofrece una matriz de compromisos entre tamaño (desde 51 MB hasta 144 MB por componente) y fidelidad al grafo float32 de referencia (medida como similitud coseno entre 0,946 y 1,000). No se trata de un modelo nuevo ni de un avance en calidad de traducción, sino de un empaquetado de despliegue del modelo existente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16, fp8, int16, int8, mxfp4, q4, q4f16, q8, q8f16, yd-q4mf16, yd-q4sf16, yd-q4xf16, yd-q8mf16, yd-q8xf16 |
| Idiomas soportados | francés (origen) e inglés (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Modelo base | Helsinki-NLP/opus-mt_tiny_fra-eng |
| Tamaño del repositorio | 1,3 GB |
| Librería | onnx |

## Arquitectura y entrenamiento

El modelo base es un Marian, la arquitectura de traducción automática neuronal desarrollada por el equipo de Helsinki-NLP y utilizada en la familia OPUS-MT. Se trata de un transformer encoder-decoder estándar, en este caso la variante "tiny" del par francés-inglés, pensada para ofrecer un equilibrio entre calidad de traducción y coste computacional reducido. No se dispone en la información proporcionada de detalles sobre el número de parámetros, la composición del corpus de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de ajuste fino como RLHF o DPO.

La innovación técnica de esta publicación no está en el entrenamiento sino en el empaquetado de inferencia. Cada precisión se distribuye como un grafo ONNX independiente con sus pesos externos, y el autor documenta para cada una el tamaño, el hardware o runtime en el que se ejecuta y una métrica de fidelidad al grafo float32 de referencia (similitud coseno de las salidas sobre entradas reales). Las variantes que perdieron calidad fueron eliminadas del repositorio, y los grafos float32 de referencia, de los que se derivan el resto, no se publican. Las precisiones "Youni Dynamic" (yd-q4mf16, yd-q4sf16, yd-q4xf16, yd-q8mf16, yd-q8xf16) son esquemas de cuantización dinámica propios del autor, con medias de 4,5 a 9,0 bits por peso y cómputo en float16.

## Capacidades

- Traducción automática de francés a inglés, tarea única del modelo base.
- Ejecución en múltiples runtimes mediante ONNX Runtime: Python, C++, C#, transformers.js, wasm.
- Despliegue en GPU (fp16, q4f16, q8f16), en CPU (q4, q8, yd-*), en NPU (int16, int8), en TensorRT (fp8, int8, mxfp4) y en WebGPU (fp16, q4f16).
- Selección de precisión según el compromiso deseado entre tamaño y fidelidad al float32, con valores documentados de similitud coseno.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al par francés-inglés.

## Casos de uso

- Traducción de documentación técnica del francés al inglés en pipelines de CI/CD: el grafo q8 o yd-q8mf16, de 73 a 81 MB, puede cargarse en un runner de CPU sin GPU y traducir fragmentos de documentación en cada commit.
- Traducción en el navegador con transformers.js: las variantes q4f16 (89 MB) y fp16 (144 MB) se ejecutan en WebGPU, lo que permite ofrecer traducción local de contenido sin enviar texto a un servidor.
- Preprocesado de corpus para investigación: al ser un modelo tiny, permite traducir grandes volúmenes de texto francés a inglés como paso previo a tareas de análisis, con coste computacional bajo.
- Integración en aplicaciones de escritorio en C# o C++: los grafos ONNX con pesos externos se cargan directamente con ONNX Runtime sin dependencia de Python ni de PyTorch.
- Servicio de traducción de baja latencia en CPU: las variantes q4 (154 MB) y q8 (73 MB) están pensadas para CPU y permiten atender peticiones cortas sin acelerador.
- Despliegue en dispositivos edge con NPU: las variantes int16 e int8 (128 MB) están orientadas a NPU y permiten traducción local en hardware de bajo consumo.
- Evaluación comparativa de esquemas de cuantización: el repositorio ofrece catorce precisiones del mismo modelo con métricas de fidelidad documentadas, útil para estudiar el impacto de la cuantización en una tarea de traducción concreta.

## Benchmarks y rendimiento

La model card no publica métricas de calidad de traducción (BLEU, chrF, COMET) sobre conjuntos de evaluación estándar. Solo documenta la fidelidad de cada precisión respecto al grafo float32, medida como similitud coseno de las salidas sobre entradas reales (1 = idéntico):

| Precisión | Tamaño | Hardware/runtime | Fidelidad a float32 |
|---|---|---|---|
| fp16 | 144 MB | GPU, WebGPU | 1,000 |
| fp8 | 54 MB | CUDA, TensorRT | 0,971 |
| int16 | 128 MB | NPU | 1,000 |
| int8 | 128 MB | NPU, TensorRT, CPU | 0,984 |
| mxfp4 | 87 MB | TensorRT (FP4), compiladores | 0,946 |
| q4 | 154 MB | CPU | 0,951 |
| q4f16 | 89 MB | GPU, WebGPU | 0,966 |
| q8 | 73 MB | CPU | 0,995 |
| q8f16 | 108 MB | GPU, wasm | 1,000 |
| yd-q4mf16 | 54 MB | GPU, CPU, wasm | 0,983 |
| yd-q4sf16 | 51 MB | GPU, CPU, wasm | 0,978 |
| yd-q4xf16 | 57 MB | GPU, CPU, wasm | 0,987 |
| yd-q8mf16 | 81 MB | GPU, CPU, wasm | 1,000 |
| yd-q8xf16 | 85 MB | GPU, CPU, wasm | 1,000 |

No se han publicado resultados de benchmarks de calidad de traducción en la información disponible. La model card indica que las cifras de velocidad y VRAM solo se dan donde se midieron en las condiciones propias de cada precisión, y que no hay datos para mxfp4, fp8 e int16.

## Requisitos de hardware

- VRAM estimada: no se documenta de forma explícita; el tamaño de cada grafo más sus pesos externos oscila entre 51 MB (yd-q4sf16) y 154 MB (q4), por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el autor midió las precisiones en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA; las variantes fp16 y q4f16 están pensadas para GPU y WebGPU, y fp8, int8 y mxfp4 para TensorRT.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos unos pocos cientos de MB de VRAM libre; también en CPU y NPU.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js y wasm; TensorRT para fp8, int8 y mxfp4; WebGPU para fp16 y q4f16.
- Latencia y throughput: no disponibles; la model card no publica cifras de velocidad para este modelo.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamaño | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/opus-mt_tiny_fra-eng-ONNX | Marian | 51-154 MB por precisión | no disponible | Apache 2.0 | ONNX |
| Helsinki-NLP/opus-mt-tiny_fra-eng (base) | Marian | no disponible | no disponible | Apache 2.0 | PyTorch/safetensors |
| Helsinki-NLP/opus-mt-fr-en | Marian | no disponible | no disponible | Apache 2.0 | PyTorch/safetensors |

La comparativa se limita a la familia OPUS-MT porque no se dispone de datos de rendimiento de traducción que permitan contrastar con otros sistemas. La diferencia principal de esta variante frente al modelo base es el formato de despliegue: ONNX con pesos externos y catorce precisiones documentadas, frente a los pesos PyTorch del original.

## Limitaciones y advertencias

- Es un modelo de traducción de una sola tarea (francés a inglés); no sirve para generación de texto general, código, razonamiento ni otras tareas.
- No se publican métricas de calidad de traducción (BLEU, chrF, COMET); la única métrica documentada es la fidelidad al float32, que no mide calidad lingüística.
- La variante "tiny" del modelo base implica menor calidad de traducción que las variantes estándar de OPUS-MT; no se dispone de datos comparativos en la información proporcionada.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la métrica de fidelidad desde el repositorio.
- Riesgo de alucinación y sesgos: no documentados en la model card; al ser un modelo de traducción, los errores se manifiestan como traducciones incorrectas u omisiones, no como texto inventado en sentido estricto.
- Licencia Apache 2.0, que permite uso comercial, pero heredada del modelo base; conviene verificar las condiciones del modelo original Helsinki-NLP.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay validación externa de las precisiones publicadas.
- El tamaño del repositorio (1,3 GB) es notable para un modelo de este tamaño debido a la acumulación de catorce precisiones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt_tiny_fra-eng-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt_tiny_fra-eng
