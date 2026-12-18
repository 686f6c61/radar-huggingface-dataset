# Younicorn/yolo26x-obb-ONNX

## Resumen

Younicorn/yolo26x-obb-ONNX es un repositorio de grafos ONNX exportados a partir del modelo YOLO26x-OBB de Ultralytics, un detector de objetos orientados (oriented bounding boxes, OBB) de la familia YOLO. El autor, Younicorn, publica en un unico repositorio el grafo de referencia en float32 y una variante en float16, con pesos externos en archivos `*.onnx_data` adjuntos. El objetivo es ofrecer una version portable del modelo original (`.pt`) que cualquier runtime de ONNX Runtime pueda cargar directamente desde Python, C++, C#, transformers.js o el navegador.

El modelo resuelve la deteccion de objetos con cajas delimitadoras rotadas, lo que resulta adecuado para escenas donde los objetos no estan alineados con los ejes de la imagen (imagenes aereas, satelitales, documentos rotados o productos en estanterias). Su relevancia practica radica en que permite ejecutar inferencia en GPU, CPU, WebGPU y WASM sin depender del ecosistema de PyTorch, con un peso de 116 MB en fp16 y 231 MB en fp32.

El repositorio ocupa 0,5 GB y se distribuye bajo licencia AGPL-3.0, heredada del modelo original de Ultralytics. No se proporcionan datos sobre parametros, contexto ni idiomas, ya que se trata de un modelo de vision por computador, no de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de deteccion de objetos YOLO26x con cabeza OBB (oriented bounding boxes); grafo exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | fp32 y fp16 (variantes de menor calidad eliminadas por el autor) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano del repositorio | 0,5 GB |
| Tamano por variante | fp32: 231 MB; fp16: 116 MB |
| Pipeline | object-detection |
| Libreria | onnx |

## Arquitectura y entrenamiento

El modelo es un detector YOLO26x en su variante OBB, exportado a ONNX. La arquitectura subyacente corresponde a la familia YOLO de Ultralytics (backbone convolucional con cuello de agregacion multi-escala y cabeza de prediccion), adaptada para predecir cajas delimitadoras orientadas con un angulo de rotacion ademas de las coordenadas y la clase. No se dispone de informacion sobre el numero de parametros, la composicion del dataset de entrenamiento, el numero de tokens o imagenes vistas, ni sobre si se aplicaron tecnicas de ajuste fino o refuerzo.

La innovacion tecnica del repositorio no esta en el entrenamiento sino en la exportacion: se publican grafos ONNX con pesos externos para dos precisiones (fp32 como referencia y fp16 como variante optimizada), medidos en una NVIDIA RTX 4070 Ti de 12 GB con ONNX Runtime 1.29. La fidelidad de fp16 respecto a fp32 se reporta como 100,00 % en la tarea `vision aerial-obb` (similitud coseno de las salidas). El autor indica que las variantes que perdian calidad o no aportaban ganancia fueron eliminadas y no se listan.

## Capacidades

- Deteccion de objetos con cajas delimitadoras orientadas (OBB), es decir, cajas rotadas con angulo, no solo rectangulos alineados a los ejes.
- Inferencia en GPU (CUDA), CPU, WebGPU y WASM mediante ONNX Runtime.
- Ejecucion en navegador con `onnxruntime-web` 1.30 o superior (importando `onnxruntime-web/webgpu` para WebGPU; la importacion plana mantiene el proveedor WebGPU antiguo y puede dar salidas incorrectas en algunos grafos fp16).
- Integracion en programas Python, C++, C# y transformers.js sin dependencia de PyTorch.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Deteccion de objetos en imagenes aereas o satelitales: el modelo esta evaluado precisamente en la tarea `vision aerial-obb`, donde los vehiculos, barcos o edificios aparecen con orientaciones arbitrarias; las cajas rotadas permiten estimar tamano y rumbo con mayor precision que cajas alineadas.
- Analisis de documentos y formularios rotados: permite localizar campos, sellos o firmas que aparecen inclinados en escaneos, usando la cabeza OBB para ajustar la orientacion.
- Inspeccion industrial en linea de produccion: con 34,6-34,8 imagenes/s en GPU (RTX 4070 Ti), el modelo puede procesar flujos de camara en tiempo real para detectar piezas orientadas y medir su angulo.
- Despliegue en navegador sin backend: gracias a la exportacion ONNX y al soporte de WebGPU/WASM, se puede ejecutar la deteccion en el cliente con `onnxruntime-web` 1.30 o superior, evitando enviar imagenes a un servidor.
- Aplicaciones de retail y logistica: deteccion de productos en estanterias o paquetes en cintas transportadoras donde la orientacion es variable, con un modelo de 116 MB en fp16 que cabe en memoria de dispositivos modestos.
- Integracion en pipelines C++ o C#: al ser un grafo ONNX estandar con pesos externos, se puede cargar con ONNX Runtime en aplicaciones de escritorio o embebidas sin portar el framework de entrenamiento.
- Prototipado rapido en CPU: la variante fp32 corre tambien en CPU, lo que permite validar el pipeline de deteccion en equipos sin GPU antes de desplegar en produccion.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad, memoria y fidelidad en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 231 MB | GPU, CPU, WebGPU, WASM | referencia (fidelidad a float32) | 34,6 imagenes/s (GPU) | 827 MB |
| fp16 | 116 MB | GPU, CPU, WebGPU, WASM | `vision aerial-obb`: fidelidad 100,00 % | 34,8 imagenes/s (GPU) | 529 MB |

No se han publicado resultados de benchmarks estandar (mAP, COCO, etc.) en la informacion disponible. La memoria indicada corresponde al proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 827 MB de memoria de proceso en fp32 y 529 MB en fp16 en carga ligera (medido en RTX 4070 Ti con ONNX Runtime 1.29). El repositorio completo ocupa 0,5 GB en disco.
- GPU recomendadas: cualquier GPU con soporte CUDA para ONNX Runtime; el autor midio en una RTX 4070 Ti de 12 GB. No se reportan mediciones en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, con margen amplio; el consumo de memoria en carga ligera es inferior a 1 GB, por lo que deberia caber en GPU de gama media y baja con suficiente memoria libre.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), `onnxruntime-web` 1.30 o superior para WebGPU/WASM en navegador, y transformers.js. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision ONNX.
- Latencia y throughput: 34,6 imagenes/s en fp32 y 34,8 imagenes/s en fp16 sobre RTX 4070 Ti (GPU, ONNX Runtime 1.29). No se reportan cifras para CPU, WebGPU ni WASM.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. Como referencia cualitativa, el modelo original YOLO26x-OBB de Ultralytics (formato `.pt`) es la fuente de la que se exportan estos grafos ONNX; la diferencia principal es el formato de despliegue (ONNX portable frente a PyTorch) y la licencia AGPL-3.0 comun a ambos. No se han encontrado en la informacion disponible comparativas con otras familias de detectores OBB (por ejemplo, variantes de RTMDet, Oriented R-CNN o YOLOv8-OBB) con cifras verificables.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos distribuidos o en servicios en red requiere evaluar el cumplimiento de la AGPL, no es una licencia permisiva.
- No se dispone de informacion sobre sesgos, dominios de entrenamiento ni clases detectadas; el rendimiento fuera de imagenes aereas u objetos rotados no esta documentado.
- Riesgo de alucinacion en el sentido de falsos positivos o detecciones con angulo impreciso: no se publican metricas de mAP ni de error angular, por lo que la calidad de las cajas rotadas no esta cuantificada en la informacion disponible.
- La variante fp16 en WebGPU requiere `onnxruntime-web` 1.30 o superior importando `onnxruntime-web/webgpu`; con la importacion plana (proveedor WebGPU antiguo) algunos grafos fp16 dan salidas incorrectas.
- La memoria reportada corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- No se publican datos de parametros, contexto, idiomas ni benchmarks estandar, lo que limita la evaluacion objetiva frente a alternativas.
- El repositorio tiene 82 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/yolo26x-obb-ONNX
- Modelo original (Ultralytics assets): https://github.com/ultralytics/assets/releases/latest/download/yolo26x-obb.pt
