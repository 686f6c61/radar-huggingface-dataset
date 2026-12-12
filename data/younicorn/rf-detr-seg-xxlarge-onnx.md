# Younicorn/rf-detr-seg-xxlarge-ONNX

## Resumen

RF-DETR Seg XXLarge ONNX es una distribucion en formato ONNX del modelo Roboflow/rf-detr-seg-xxlarge, un detector y segmentador de objetos basado en la arquitectura RF-DETR desarrollada por Roboflow. Este repositorio, publicado por el usuario Younicorn, no entrena un modelo nuevo: convierte los pesos originales a grafos ONNX en multiples precisiones para facilitar su despliegue en entornos de inferencia heterogeneos (CPU, GPU, NPU, WebGPU y wasm) mediante ONNX Runtime.

El interes practico del repositorio reside en la bateria de cuantizaciones disponibles, desde fp16 hasta variantes de 4 bits propietarias denominadas "Youni Dynamic" (yd-q4mf16, yd-q4sf16, yd-q4xf16, yd-q8mf16, yd-q8xf16). Cada variante incluye una metrica de fidelidad respecto al grafo float32 de referencia, medida como similitud coseno sobre entradas reales, lo que permite al desarrollador elegir un compromiso entre tamano, precision numerica y calidad de salida.

El modelo resuelve tareas de deteccion y segmentacion de instancias, no generacion de texto. Su relevancia actual radica en que permite ejecutar un segmentador de alta capacidad (variante XXLarge) en hardware modesto: las versiones cuantizadas ocupan entre 26 MB y 71 MB, lo que las hace viables en GPUs de consumo, navegadores y dispositivos de borde. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (detector-segmentador transformer, derivado de DETR); grafo ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | fp16, int16 (A16W8), q4, q4f16, q8, q8f16, yd-q4mf16, yd-q4sf16, yd-q4xf16, yd-q8mf16, yd-q8xf16 |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base Roboflow/rf-detr-seg-xxlarge pertenece a la familia RF-DETR de Roboflow, una arquitectura de deteccion y segmentacion basada en transformers (linaje DETR) que combina un backbone de extraccion de caracteristicas con un decodificador transformer que predice cajas y mascaras de instancia. La variante XXLarge es la de mayor capacidad de la familia. Este repositorio no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no procede en un modelo de vision).

La contribucion tecnica de este repositorio es la conversion y cuantizacion del modelo original a ONNX. Los grafos float32 de referencia no se publican; el resto de precisiones se construyen a partir de ellos. Las variantes "Youni Dynamic" aplican un esquema de cuantizacion de precision mixta con medias de bits por peso que van de 4,5 bits (yd-q4sf16) a 9,0 bits (yd-q8xf16), manteniendo el computo en float16. La model card indica que las variantes que perdian calidad fueron descartadas y no se listan. Las mediciones de fidelidad se realizaron en una NVIDIA RTX 4070 Ti de 12 GB con ONNX Runtime 1.29.

## Capacidades

- Deteccion de objetos: localizacion de instancias con cajas delimitadoras sobre imagenes.
- Segmentacion de instancias: generacion de mascaras por objeto, segun la naturaleza del modelo base rf-detr-seg.
- Ejecucion multiplataforma: los grafos ONNX se cargan desde Python, C++, C#, transformers.js, wasm, WebGPU, CUDA y NPU.
- Seleccion de precision: once variantes de cuantizacion con fidelidad documentada respecto a float32.
- Despliegue en navegador: las variantes q4f16, q8f16 y yd-* son compatibles con WebGPU y wasm.
- Despliegue en CPU: variantes q4, q8 y yd-* ejecutables en CPU.
- No soporta tool calling, agentes, generacion de texto ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Deteccion y segmentacion en el navegador: usar la variante q4f16 (26 MB) o yd-q4sf16 (26 MB) con ONNX Runtime Web y WebGPU para procesar imagenes del usuario sin enviar datos al servidor, util en aplicaciones de privacidad estricta.
- Procesamiento en dispositivos de borde: desplegar int16 (47 MB) en NPUs o q8 (41 MB) en CPU de dispositivos embebidos para tareas de vision en tiempo real con presupuesto de memoria reducido.
- Anotacion asistida de datasets: ejecutar la variante fp16 (71 MB, fidelidad 0.981) en GPU para preetiquetar imagenes con cajas y mascaras antes de la revision humana, reduciendo el coste de etiquetado.
- Pipelines de vision en produccion con ONNX Runtime: integrar el grafo q8f16 (42 MB, fidelidad 0.982) en servicios C++ o C# que ya usan ONNX Runtime, evitando dependencias de frameworks de deep learning completos.
- Analisis de imagenes en aplicaciones de escritorio: incorporar yd-q8xf16 (44 MB, fidelidad 0.976) en aplicaciones .NET o Python de escritorio que requieren segmentacion sin GPU dedicada.
- Prototipado rapido y evaluacion: comparar las once precisiones sobre el mismo conjunto de imagenes para elegir el punto de equilibrio entre tamano, latencia y calidad antes de fijar la variante de produccion.
- Vision en entornos con restricciones de ancho de banda: distribuir grafos de 26-31 MB (q4, q4f16, yd-q4mf16, yd-q4sf16) en actualizaciones OTA o contenedores ligeros.

## Benchmarks y rendimiento

La model card no publica metricas de tarea (mAP, IoU) ni datos de velocidad o VRAM; las columnas de speed y VRAM de su tabla estan vacias. Solo se documenta la fidelidad a float32 (similitud coseno, 1 = identico):

| Precision | Tamano | Plataforma | Fidelidad a float32 |
|---|---|---|---|
| fp16 | 71 MB | GPU, WebGPU | 0.981 |
| int16 | 47 MB | NPU | 0.987 |
| q4 | 31 MB | CPU, CUDA | 0.923 |
| q4f16 | 26 MB | GPU, WebGPU | 0.909 |
| q8 | 41 MB | CPU | 0.964 |
| q8f16 | 42 MB | GPU, wasm | 0.982 |
| yd-q4mf16 | 27 MB | GPU, CPU, wasm | 0.928 |
| yd-q4sf16 | 26 MB | GPU, CPU, wasm | 0.931 |
| yd-q4xf16 | 29 MB | GPU, CPU, wasm | 0.960 |
| yd-q8mf16 | 42 MB | GPU, CPU, wasm | 0.967 |
| yd-q8xf16 | 44 MB | GPU, CPU, wasm | 0.976 |

No se han publicado resultados de benchmarks de tarea (mAP, mascaras) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los grafos pesan entre 26 MB y 71 MB, por lo que el consumo de memoria es muy bajo comparado con el modelo en float32.
- GPU recomendadas: cualquier GPU con soporte CUDA o WebGPU; las mediciones del autor se hicieron en una NVIDIA RTX 4070 Ti (12 GB).
- GPU de consumo: si, cabe holgadamente en cualquier GPU consumer moderna (RTX 3060 en adelante, e incluso integradas con WebGPU para las variantes ligeras).
- CPU: variantes q4, q8 y yd-* ejecutables en CPU; int16 orientada a NPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js, wasm, WebGPU, CUDA, NPU).
- Latencia y throughput: no disponibles; la model card deja vacias las columnas de speed y VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/rf-detr-seg-xxlarge-ONNX | no disponible | no aplica | Deteccion + segmentacion | Apache 2.0 | ONNX en HF |
| Roboflow/rf-detr-seg-xxlarge | no disponible | no aplica | Deteccion + segmentacion | Apache 2.0 | Pesos originales en HF |
| Otras variantes RF-DETR de Roboflow (tamanos menores) | no disponible | no aplica | Deteccion + segmentacion | Apache 2.0 | HF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso; cualquier uso en ese sentido es invalido.
- La fidelidad a float32 no equivale a calidad de tarea: una similitud coseno de 0.909 (q4f16) puede traducirse en perdida apreciable de mAP o IoU, que el autor no documenta.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir las mediciones de fidelidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad.
- El autor del repositorio (Younicorn) no es Roboflow; la conversion y cuantizacion no estan avaladas oficialmente por el desarrollador del modelo base.
- Las variantes "Youni Dynamic" usan un esquema de cuantizacion propietario sin publicacion de detalles tecnicos del algoritmo.
- La model card no documenta sesgos, limitaciones de idioma ni comportamiento en dominios distintos al de entrenamiento del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Roboflow/rf-detr-seg-xxlarge por si hubiera terminos adicionales.
- No hay informacion sobre latencia ni throughput, imprescindible para dimensionar un despliegue en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/rf-detr-seg-xxlarge-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-seg-xxlarge
