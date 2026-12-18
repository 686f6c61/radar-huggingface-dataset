# Younicorn/yolo26m-obb-ONNX

## Resumen

yolo26m-obb-ONNX es un repositorio de grafos ONNX exportados a partir del modelo Ultralytics yolo26m-obb.pt, un detector de objetos orientados (oriented bounding boxes, OBB) de la familia YOLO. Lo publica el usuario Younicorn en Hugging Face y su proposito es ofrecer el modelo listo para inferencia en cualquier runtime compatible con ONNX (Python, C++, C#, transformers.js) sin necesidad de convertir el peso original.

El repositorio incluye dos precisiones, fp32 y fp16, con pesos externos en ficheros *.onnx_data, y ocupa 0,2 GB en total. La model card reporta mediciones de velocidad y memoria en una RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29, lo que permite estimar requisitos de despliegue con datos reales.

Su relevancia actual radica en que facilita el despliegue de deteccion orientada en navegador (WebGPU y WASM con onnxruntime-web 1.30 o superior) y en entornos de produccion con ONNX Runtime, aunque la licencia AGPL-3.0 impone obligaciones importantes para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO con cabecera de cajas orientadas (OBB); grafo ONNX exportado |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32 y fp16 (variantes descartadas por perdida de calidad o sin ganancia) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (*.onnx_data) |
| Tamano del repositorio | 0,2 GB |
| Tamano por variante | fp32: 85 MB; fp16: 43 MB |
| Entrada/salida | Deteccion de objetos con cajas orientadas (OBB) |
| Runtime medido | ONNX Runtime 1.29 |

## Arquitectura y entrenamiento

El modelo es un detector YOLO de la generacion 26 en variante "m" (medium) con cabecera OBB, exportado a grafo ONNX. El repositorio no documenta la arquitectura interna, el numero de capas ni el tamano de los parametros; solo indica que los grafos derivan de yolo26m-obb.pt publicado en los assets de Ultralytics.

No se proporciona informacion sobre el dataset de entrenamiento, el numero de imagenes, el regimen de aumentos ni si hubo tecnicas de destilacion o ajuste fino. La model card unicamente indica que las variantes con perdida de calidad o sin ganancia fueron eliminadas y que el grafo fp32 es la referencia a partir de la cual se construyen las demas precisiones. La fidelidad se mide como similitud coseno de las salidas frente al grafo fp32 sobre entradas reales: fp16 alcanza un 99,89 % en la tarea "vision aerial-obb".

## Capacidades

- Deteccion de objetos con cajas delimitadoras orientadas (OBB), adecuada para objetos rotados como vehiculos, barcos, edificios o cultivos en imagenes aereas.
- Inferencia en cualquier programa compatible con ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecucion en navegador mediante onnxruntime-web 1.30 o superior con proveedor WebGPU, y tambien mediante WASM.
- Dos precisiones disponibles (fp32 y fp16) con pesos externos, lo que permite elegir entre maxima fidelidad y menor huella.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Deteccion de vehiculos y embarcaciones en imagenes aereas o satelitales: la cabecera OBB permite estimar orientacion ademas de posicion, util para conteo de trafico o vigilancia maritima en pipelines de ONNX Runtime.
- Analisis de imagenes de dron en tiempo real: con 44,9 imagenes/s en fp32 sobre una RTX 4070 Ti, el modelo cubre flujos de video a 30 fps con margen para preprocesado y postprocesado.
- Aplicaciones web sin backend de inferencia: la variante fp16 (43 MB) puede ejecutarse en el navegador con WebGPU o WASM, lo que permite procesar imagenes localmente sin enviar datos a un servidor.
- Inspeccion industrial de objetos rotados: deteccion de piezas, palets o componentes en lineas de produccion donde la orientacion es relevante para el control de calidad.
- Agricultura de precision: deteccion orientada de cultivos, maquinaria o parcelas en ortomosaicos, aprovechando la variante fp16 con fidelidad del 99,89 % respecto a fp32.
- Integracion en aplicaciones de escritorio en C++ o C#: al ser un grafo ONNX estandar, se carga directamente con ONNX Runtime sin dependencias de Python ni de Ultralytics.
- Despliegue en entornos con memoria limitada: fp16 reduce el peso a 43 MB y la memoria del proceso a 385 MB en carga ligera, adecuado para dispositivos embebidos o contenedores pequenos.

## Benchmarks y rendimiento

La model card no publica metricas de precision (mAP) sobre datasets estandar como DOTA o VisDrone. Los unicos datos disponibles son de fidelidad, velocidad y memoria medidos por el autor:

| Precision | Tamano | Plataformas | Fidelidad frente a fp32 | Velocidad (GPU) | Memoria (carga ligera) |
|---|---|---|---|---|---|
| fp32 | 85 MB | GPU, CPU, WebGPU, WASM | referencia | 44,9 imagenes/s | 557 MB |
| fp16 | 43 MB | GPU, CPU, WebGPU, WASM | 99,89 % (vision aerial-obb) | 40,3 imagenes/s | 385 MB |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La memoria corresponde al proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas. Las celdas de velocidad o memoria vacias en la fuente original no se midieron en las condiciones propias de esa precision.

## Requisitos de hardware

- VRAM estimada: 557 MB de memoria de proceso en fp32 y 385 MB en fp16 en carga ligera; con lotes mayores o el pool por defecto de ONNX Runtime el consumo aumenta.
- GPU recomendadas: el autor midio en una RTX 4070 Ti (12 GB); por el tamano del grafo (85 MB en fp32), cualquier GPU consumer con CUDA y al menos 2 GB de VRAM deberia poder ejecutarlo, aunque no hay mediciones publicadas en otras tarjetas.
- Cabe en GPU consumer: si, con amplio margen; tambien en CPU (el autor indica que las precisiones "made for it" se midieron en CPU, sin cifras concretas).
- Opciones de despliegue: ONNX Runtime en Python, C++ y C#; onnxruntime-web 1.30 o superior con WebGPU o WASM para navegador; transformers.js.
- Latencia y throughput: 44,9 imagenes/s en fp32 y 40,3 imagenes/s en fp16 sobre RTX 4070 Ti con ONNX Runtime 1.29. No hay datos de latencia por imagen ni de throughput en CPU.

## Comparativa con modelos similares

No se han publicado datos de benchmarks de precision (mAP) en la informacion disponible, por lo que no es posible comparar el rendimiento frente a alternativas como yolo11m-obb, yolo26m-obb en formato PyTorch u otros detectores OBB (por ejemplo, RT-DETR con cabecera rotada). La comparativa se limita a aspectos de formato y licencia:

| Modelo | Formato | Precisiones | Licencia | Disponibilidad |
|---|---|---|---|---|
| yolo26m-obb-ONNX | ONNX con pesos externos | fp32, fp16 | AGPL-3.0 | Hugging Face (Younicorn) |
| yolo26m-obb.pt (Ultralytics) | PyTorch | pesos originales | AGPL-3.0 | GitHub Ultralytics assets |
| Otros detectores OBB | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso comercial o distribucion de un servicio basado en el modelo exige cumplir las obligaciones de la AGPL, incluida la publicacion del codigo fuente de la aplicacion en determinados supuestos. Es un caveat critico para produccion.
- No se publican metricas de precision (mAP) ni evaluaciones sobre datasets de referencia, por lo que no hay evidencia independiente de la calidad de deteccion mas alla de la fidelidad frente al grafo fp32.
- La fidelidad del 99,89 % de fp16 se reporta unicamente para la tarea "vision aerial-obb"; no se detalla el conjunto de validacion ni el tamano de la muestra.
- En navegador, la model card advierte de que el import plano de onnxruntime-web mantiene un proveedor WebGPU antiguo que produce salidas incorrectas con algunos grafos fp16; es necesario usar onnxruntime-web 1.30 o superior con el import onnxruntime-web/webgpu.
- La memoria y la velocidad medidas corresponden a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- No hay informacion sobre sesgos, dominios de aplicacion previstos ni limitaciones geograficas o de condiciones de captura.
- El modelo no procesa texto ni idiomas; cualquier expectativa de capacidades linguisticas o multimodales es inaplicable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/yolo26m-obb-ONNX
- Pesos originales Ultralytics (yolo26m-obb.pt): https://github.com/ultralytics/assets/releases/latest/download/yolo26m-obb.pt
- ONNX Runtime: https://onnxruntime.ai
- onnxruntime-web (WebGPU y WASM): https://www.npmjs.com/package/onnxruntime-web
- transformers.js: https://github.com/huggingface/transformers.js
