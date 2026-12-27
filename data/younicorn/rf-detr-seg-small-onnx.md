# Younicorn/rf-detr-seg-small-ONNX

## Resumen

RF-DETR Seg Small ONNX es la conversión a formato ONNX del modelo Roboflow/rf-detr-seg-small, un detector-segmentador de instancias basado en arquitectura DETR (RF-DETR) desarrollado originalmente por Roboflow. La versión publicada por Younicorn empaqueta en un único repositorio los grafos ONNX de cinco precisiones distintas (fp32, fp16, int16, int8 y q8), con los pesos externos en ficheros `.onnx_data` adyacentes, de modo que cualquier runtime compatible con ONNX (Python, C++, C#, transformers.js) puede cargarlos directamente.

El objetivo del modelo es la segmentación de instancias sobre imágenes: produce máscaras por objeto junto con sus cajas y etiquetas de clase. Su relevancia para desarrolladores radica en la cuantización: la variante int8 reduce el tamaño a 39 MB y la memoria en proceso a 129 MB manteniendo una fidelidad coseno de 0.949 respecto al grafo float32, lo que permite desplegar segmentación de instancias en NPU, CPU, WebNN o WASM, y en navegador mediante onnxruntime-web 1.30 o superior.

El repositorio ocupa 0.8 GB en total (incluye todas las precisiones), está licenciado bajo Apache 2.0 —la misma licencia que el modelo base de Roboflow— y la model card reporta 134 descargas en Hugging Face. El modelo base es Roboflow/rf-detr-seg-small; los detalles de arquitectura interna, número de parámetros o datos de entrenamiento no están incluidos en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (familia DETR para deteccion y segmentacion de instancias), exportada como grafo ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | fp32, fp16, int16 (activaciones int16, pesos int8, A16W8), int8 estatico (W8A8), q8 dinamico (pesos y activaciones int8) |
| Idiomas soportados | no disponible (modelo de vision; sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`.onnx_data`) segun componente y precision (`onnx/{component}_{precision}.onnx`) |

Precisiones disponibles y metricas reportadas por el autor (medidas en NVIDIA RTX 4070 Ti de 12 GB y CPU Intel i7-8700K, ONNX Runtime 1.29):

| Precision | Tamano | Ejecuta en | Fidelidad a float32 (coseno) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 124 MB | GPU, CPU, WebGPU, WASM | referencia | 68.8 runs/s (GPU) | 495 MB |
| fp16 | 62 MB | GPU, CPU, WebGPU, WASM | 1.000 | 62.5 runs/s (GPU) | 339 MB |
| int16 | 39 MB | NPU, CPU, WebNN, WASM | 0.970 | no medida | no medida |
| int8 | 39 MB | NPU, TensorRT, CPU, WebNN, WASM | 0.949 | 3.8 runs/s (CPU) | 129 MB |
| q8 | 33 MB | CPU, WASM | 0.960 | 2.3 runs/s (CPU) | 140 MB |

"A run" se define en la model card como una llamada de todos los componentes con entradas grabadas. La memoria es la del proceso con carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.

## Arquitectura y entrenamiento

Es una exportacion ONNX de Roboflow/rf-detr-seg-small, un modelo de la familia RF-DETR (variante DETR de Roboflow) orientado a deteccion y segmentacion de instancias. El repositorio publica por separado cada componente del modelo en cinco precisiones (fp32, fp16, int16, int8, q8), de modo que un programa ONNX Runtime carga tanto el decodificador fusionado como el par dividido, pero no ambos. La grafica fp32 se publica como referencia y las demas se derivan de ella; las variantes que perdian calidad o no aportaban mejora fueron eliminadas por el autor y no se listan.

Los datos de entrenamiento del modelo base (numero de tokens o imagenes, composicion del dataset, tecnicas de ajuste como RLHF/DPO —no aplicables a vision—, y el detalle de innovaciones tecnicas como decodificacion especulativa o atencion lineal) no estan disponibles en la informacion proporcionada. La model card solo describe el proceso de exportacion y cuantizacion y sus mediciones de fidelidad, tamano y velocidad.

## Capacidades

- Segmentacion de instancias sobre imagenes: genera mascaras por objeto individual, tarea cubierta por el pipeline `image-segmentation`.
- Deteccion y localizacion de objetos: la rama de deteccion de RF-DETR produce cajas y etiquetas de clase junto a las mascaras.
- Ejecucion multiplataforma via ONNX Runtime: Python, C++, C#, transformers.js y aplicaciones de escritorio o servidor.
- Ejecucion en navegador: soporte de WebGPU y WASM mediante onnxruntime-web 1.30 o posterior; WASM funciona tanto desde `onnxruntime-web/webgpu` como desde el import plano.
- Ejecucion en NPU y aceleradores: las variantes int16 e int8 incluyen rutas para NPU, TensorRT y WebNN.
- Cuantizacion seleccionable por precision: el desarrollador puede elegir entre cinco grafos segun el compromiso entre fidelidad, tamano y velocidad.
- Sin capacidades linguisticas, de generacion de texto, de codigo ni de tool calling: es un modelo puramente de vision.

## Casos de uso

- Segmentacion en el navegador sin servidor: cargando la variante q8 (33 MB) o int8 (39 MB) con onnxruntime-web 1.30+ sobre WebGPU o WASM, una aplicacion web puede segmentar objetos en el cliente sin enviar imagenes a un backend.
- Analisis de imagenes en el borde con NPU: las variantes int16 e int8 estan pensadas para NPU y WebNN, lo que permite integrar segmentacion de instancias en dispositivos embebidos con runtime ONNX.
- Automatizacion industrial por CPU: con 3.8 runs/s en un i7-8700K y 129 MB de memoria para int8, es viable inspeccionar imagenes de camara en linea en equipos sin GPU dedicada.
- Procesado de imagenes satelitales o de dron: la rama de deteccion-segmentacion de RF-DETR es adecuada para localizar y delimitar objetos sobre imagenes de gran tamano si se trocean en teselas, usando fp16 o fp32 en GPU.
- Aplicacion de escritorio en C++ o C#: el formato ONNX con pesos externos `.onnx_data` se carga desde cualquier runtime ONNX, lo que encaja en herramientas de escritorio de analisis de imagen (por ejemplo, conteo de objetos o recorte automatico) sin dependencias de PyTorch.
- Servicio de moderacion o inventario visual de baja latencia: en GPU, la variante fp32 alcanza 68.8 runs/s y fp16 62.5 runs/s con 495 y 339 MB de memoria respectivamente, suficiente para preprocesado por lotes en pipelines de datos o revision de inventario.
- Prototipado y verificacion de precisión: disponer del grafo fp32 de referencia y de las cinco precisiones en el mismo repositorio permite medir fidelidad y elegir la cuantizacion antes de pasar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks sobre conjuntos estandar (COCO, etc.) en la informacion disponible. El autor solo reporta metricas de fidelidad y eficiencia de la exportacion, resumidas aqui frente al grafo float32 de referencia:

| Metrica | fp32 | fp16 | int16 | int8 | q8 |
|---|---|---|---|---|---|
| Tamano del grafo | 124 MB | 62 MB | 39 MB | 39 MB | 33 MB |
| Fidelidad coseno a float32 | referencia | 1.000 | 0.970 | 0.949 | 0.960 |
| Velocidad | 68.8 runs/s GPU | 62.5 runs/s GPU | no medida | 3.8 runs/s CPU | 2.3 runs/s CPU |
| Memoria de proceso | 495 MB | 339 MB | no medida | 129 MB | 140 MB |

## Requisitos de hardware

- Memoria en proceso (carga ligera, ONNX Runtime 1.29): 495 MB en fp32, 339 MB en fp16, 129 MB en int8 y 140 MB en q8. La model card advierte de que estos valores corresponden a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.
- GPU: las mediciones del autor se hicieron en una NVIDIA RTX 4070 Ti de 12 GB, holgada para todas las variantes. El grafo fp32 pesa 124 MB y el fp16 62 MB, por lo que cualquiera de las precisiones GPU cabe sin problema en memorias de 4-8 GB. En la informacion proporcionada no se reportan mediciones para A100, H100 u otras GPU.
- Consumer GPU: cabe en cualquier tarjeta NVIDIA con CUDA, incluidas gamas medias y portatiles, dado el tamano reducido de los grafos. La variante int8 tiene ruta explicitamente indicada para TensorRT.
- CPU: la variante int8 corre a 3.8 runs/s y la q8 a 2.3 runs/s en un Intel i7-8700K con ONNX Runtime 1.29. Las variantes fp32 y fp16 tambien pueden ejecutarse en CPU.
- NPU y WebNN: las variantes int16 e int8 son las indicadas para NPU y WebNN; las mediciones de velocidad y memoria para int16 no fueron realizadas por el autor.
- Navegador: WebGPU y WASM mediante onnxruntime-web 1.30 o posterior; el import `onnxruntime-web/webgpu` con `executionProviders: ["webgpu"]` es el recomendado porque el import clasico mantiene un proveedor WebGPU antiguo en el que algunos grafos fp16 producen salidas incorrectas.
- Opciones de despliegue: cualquier runtime ONNX (ONNX Runtime en Python, C++, C#; transformers.js; onnxruntime-web) y TensorRT para int8. No se mencionan conversiones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput: solo estan documentados los valores de runs/s indicados en la tabla para GPU (fp32 y fp16) y CPU (int8 y q8); no se reportan latencias por imagen ni mediciones para int16.

## Comparativa con modelos similares

No se han encontrado en la informacion proporcionada datos de modelos comparables de la misma categoria con los que contrastar parametros, contexto o rendimiento. Como referencia interna, la comparativa natural es entre las propias precisiones publicadas:

| Modelo | Formato | Tamano | Fidelidad a fp32 | Velocidad | Licencia |
|---|---|---|---|---|---|
| rf-detr-seg-small ONNX fp32 | ONNX | 124 MB | referencia | 68.8 runs/s GPU | Apache 2.0 |
| rf-detr-seg-small ONNX fp16 | ONNX | 62 MB | 1.000 | 62.5 runs/s GPU | Apache 2.0 |
| rf-detr-seg-small ONNX int16 | ONNX | 39 MB | 0.970 | no medida | Apache 2.0 |
| rf-detr-seg-small ONNX int8 | ONNX | 39 MB | 0.949 | 3.8 runs/s CPU | Apache 2.0 |
| rf-detr-seg-small ONNX q8 | ONNX | 33 MB | 0.960 | 2.3 runs/s CPU | Apache 2.0 |

## Limitaciones y advertencias

- El modelo es unicamente de deteccion-segmentacion de imagenes: no procesa texto, no genera lenguaje, no soporta tool calling ni agentes.
- La fidelidad de las cuantizaciones es una similitud coseno global frente al grafo fp32 en entradas reales, no una medida de mIoU u otra metrica de calidad de segmentacion; una fidelidad de 0.949 (int8) o 0.970 (int16) no equivale directamente a una perdida proporcional en mascaras y puede afectar de forma distinta a objetos pequenos o clases raras.
- En navegador con WebGPU, el import clasico `onnxruntime-web` mantiene un proveedor antiguo en el que algunos grafos fp16 dan salidas incorrectas; hay que usar `onnxruntime-web/webgpu` 1.30 o posterior.
- La memoria en proceso reportada es en carga ligera; con lotes grandes o el pool por defecto de ONNX Runtime el consumo crece, lo que puede exceder presupuestos de memoria en dispositivos embebidos.
- No se ha publicado informacion sobre sesgos del modelo base, riesgo de alucinacion (menos aplicable a vision, aunque puede generar falsos positivos de objetos), limitaciones de resolucion de entrada o idioma de las etiquetas de clase.
- No hay mediciones de velocidad ni de memoria para la variante int16, ni mediciones en GPU para int8 y q8; los valores de CPU no son extrapolables a GPU.
- Licencia Apache 2.0 heredada de Roboflow/rf-detr-seg-small: permite uso comercial con atribucion, pero conviene verificar las condiciones del modelo base para confirmar la aplicabilidad en produccion.
- La curacion de variantes fue manual: el autor indica que elimino las variantes que perdian calidad o no aportaban mejora, pero no documenta criterios numericos de descarte.

## Enlaces

- Repositorio principal: https://huggingface.co/Younicorn/rf-detr-seg-small-ONNX
- Modelo base (Roboflow): https://huggingface.co/Roboflow/rf-detr-seg-small
- ONNX Runtime (runtime generico para los grafos): https://onnxruntime.ai
- ONNX Runtime Web (navegador, WebGPU/WASM, version 1.30 o superior): https://github.com/microsoft/onnxruntime
- transformers.js: https://github.com/huggingface/transformers.js
