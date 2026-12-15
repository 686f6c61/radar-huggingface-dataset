# Younicorn/yolo26n-cls-ONNX

## Resumen

`Younicorn/yolo26n-cls-ONNX` es un repositorio de grafos ONNX exportados a partir del modelo de clasificacion `yolo26n-cls` de Ultralytics (variante "n" de la familia YOLO, orientada a clasificacion de imagenes y no a deteccion). Lo publica el usuario Younicorn y su proposito es ofrecer los pesos en formatos listos para inferencia con ONNX Runtime en cualquier lenguaje (Python, C++, C#, transformers.js), evitando la dependencia del framework original de entrenamiento.

El repositorio incluye dos precisiones: `fp16` (6 MB, computo y pesos en float16) y `fp32` (11 MB, referencia float32). No se trata de un modelo de lenguaje: es un clasificador de imagenes de vision por computador, por lo que no tiene contexto, parametros en el sentido de un LLM ni capacidades de generacion de texto. Su relevancia practica esta en la portabilidad y el bajo coste de despliegue en entornos de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (red convolucional de clasificacion de imagenes, exportada a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin ventana de contexto) |
| Tipos de cuantizacion | fp16, fp32 |
| Idiomas soportados | no disponible (modelo de vision, sin interfaz de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

Se trata de un export a ONNX de `yolo26n-cls.pt`, la variante "n" (nano) de clasificacion de la familia YOLO26 de Ultralytics. La arquitectura subyacente es una red convolucional de clasificacion de imagenes, no un transformer ni un modelo de lenguaje. El repositorio no documenta el numero de parametros, el dataset de entrenamiento ni si hubo etapas de ajuste adicionales; toda esa informacion corresponde al modelo original de Ultralytics y no se reproduce aqui.

La innovacion tecnica del repositorio es el empaquetado: se publican todos los grafos (`onnx/{component}_{precision}.onnx`) con los pesos externos en ficheros `*.onnx_data` adyacentes, de modo que cualquier programa de ONNX Runtime puede cargarlos directamente. El autor indica que las variantes que perdian calidad o no aportaban nada fueron eliminadas y no listadas. La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales.

## Capacidades

- Clasificacion de imagenes: el modelo devuelve una distribucion de clases para una imagen de entrada (tarea `image-classification`).
- Inferencia en multiples runtimes: los grafos ONNX son consumibles desde Python, C++, C#, transformers.js y otros bindings de ONNX Runtime.
- Ejecucion en GPU, CPU, WebGPU y WASM segun la precision.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificacion de imagenes en el borde: con 6 MB en fp16 y 229 MB de memoria de proceso en carga ligera, el modelo cabe en dispositivos con recursos limitados y permite clasificar imagenes localmente sin conexion.
- Clasificacion en navegador: el soporte de WebGPU y WASM permite ejecutar el grafo ONNX directamente en el cliente mediante transformers.js, sin backend adicional.
- Filtrado previo en pipelines de vision: usar el clasificador como primera etapa para descartar o etiquetar imagenes antes de enviarlas a un modelo mayor, reduciendo coste computacional.
- Microservicio de clasificacion: servir el grafo con ONNX Runtime en un contenedor pequeno (11 MB en fp32) para clasificar lotes de imagenes en un servicio interno.
- Integracion en aplicaciones de escritorio en C# o C++: la portabilidad de ONNX Runtime permite incrustar el clasificador en aplicaciones nativas sin dependencias de Python.
- Prototipado rapido de clasificadores: el grafo fp32 sirve como referencia para validar resultados y comparar fidelidad frente a las versiones fp16 en nuevos entornos de despliegue.
- Clasificacion por lotes de bajo coste: el rendimiento medido de 163,0 imagenes/s en GPU (fp16) y 155,5 imagenes/s en GPU (fp32) lo hace adecuado para procesar volumenes moderados de imagenes.

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 6 MB | GPU, CPU, WebGPU, WASM | vision coco-cls: fidelidad 100,00 % | 163,0 imagenes/s (GPU) | 229 MB |
| fp32 | 11 MB | GPU, CPU, WebGPU, WASM | fidelidad al float32: referencia | 155,5 imagenes/s (GPU) | 251 MB |

No se han publicado resultados de benchmarks de precision (accuracy sobre ImageNet u otros conjuntos) en la informacion disponible; la metrica reportada es la fidelidad de salida frente al grafo float32, no la precision de clasificacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma desglosada; la memoria de proceso medida es de 229 MB en fp16 y 251 MB en fp32, con carga ligera y el pool de memoria por defecto de ONNX Runtime.
- GPU recomendadas: el autor midio con una NVIDIA RTX 4070 Ti (12 GB); el modelo es lo bastante pequeno para GPUs consumer de gama media y baja.
- Cabe en GPU consumer: si, con margen amplio (6-11 MB de pesos).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), con ejecucion en GPU CUDA, CPU, WebGPU y WASM.
- Latencia y throughput estimados: 163,0 imagenes/s en GPU para fp16 y 155,5 imagenes/s en GPU para fp32, segun las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/yolo26n-cls-ONNX (fp16) | no disponible | no aplica | 163,0 imagenes/s (GPU), fidelidad 100,00 % vs float32 | AGPL-3.0 | Hugging Face (47 descargas) |
| yolo26n-cls.pt (original Ultralytics) | no disponible | no aplica | no disponible | AGPL-3.0 | Release de Ultralytics |
| Otras variantes YOLO26-cls | no disponible | no aplica | no disponible | AGPL-3.0 | Release de Ultralytics |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada; la comparativa se limita a licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el software que la integra; para uso comercial cerrado puede requerir licencia alternativa de Ultralytics.
- Es un modelo de vision, no de lenguaje: no admite prompts de texto ni generacion; cualquier expectativa de uso como LLM es erronea.
- Riesgo de alucinacion no aplica en el sentido de LLM, pero si existe riesgo de clasificaciones erroneas en imagenes fuera de la distribucion de entrenamiento.
- La fidelidad reportada (100,00 % en coco-cls) mide la coincidencia con el grafo float32, no la precision real del clasificador.
- El repositorio tiene 47 descargas y 0 likes, sin pipeline declarado: la documentacion y el soporte comunitario son minimos.
- El tamano del repo figura como 0.0 GB, lo que indica que los pesos externos pueden no estar incluidos o no reportarse correctamente; conviene verificar los ficheros `*.onnx_data` antes de desplegar.
- No hay informacion sobre sesgos, idiomas ni datos de entrenamiento en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26n-cls-ONNX
- Modelo original: https://github.com/ultralytics/assets/releases/latest/download/yolo26n-cls.pt
- Ultralytics: https://github.com/ultralytics/assets/releases
