# Younicorn/yolo26x-obb-ONNX

## Resumen

yolo26x-obb-ONNX es un paquete de grafos ONNX derivados del modelo Ultralytics yolo26x-obb, un detector de objetos orientados (oriented bounding boxes, OBB) pensado para imagenes aereas y de satelite. El repositorio lo publica el usuario Younicorn e incluye tres variantes de precision (fp16, yd-q8mf16 y yd-q8xf16) en formato ONNX con pesos externos, cargables directamente desde cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js). El modelo base pesa 116 MB en fp16 y las versiones cuantizadas bajan hasta 61 MB, con una fidelidad respecto al grafo float32 de referencia de entre el 99,44 % y el 100 %.

La relevancia de esta publicacion es practica: no introduce un modelo nuevo, sino que empaqueta en un unico repositorio todas las precisiones de un detector OBB de la familia YOLO26 para su despliegue en produccion sobre ONNX Runtime, con mediciones de velocidad y VRAM sobre una RTX 4070 Ti. El interes esta en la portabilidad (GPU, CPU, WebAssembly, WebGPU) y en el esquema de cuantizacion propietario "Youni Dynamic", que reduce el peso entre un 44 % y un 47 % manteniendo una similitud coseno casi identica a la del modelo en float32.

Se trata, por tanto, de un artefacto de despliegue mas que de un modelo entrenado desde cero: no hay informacion publica sobre el dataset de entrenamiento, el numero de parametros ni la longitud de contexto, y la licencia AGPL-3.0 hereda las restricciones del modelo Ultralytics original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (detector de objetos orientados, familia YOLO26 de Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp16, yd-q8mf16 (8,4 bits de media), yd-q8xf16 (9,0 bits de media) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base yolo26x-obb ni sobre su proceso de entrenamiento: la model card no detalla el numero de capas, el backbone, el dataset ni el numero de tokens o imagenes utilizadas. Lo unico documentado es la tarea: deteccion de objetos con cajas orientadas (aerial-obb), lo que implica prediccion de cajas rotadas en lugar de rectangulos alineados a los ejes, habitual en imagenes aereas donde los objetos aparecen en cualquier orientacion.

La innovacion tecnica de esta publicacion es el esquema de cuantizacion "Youni Dynamic", que produce grafos de 8,4 y 9,0 bits de media con computo en float16. Segun las mediciones del autor sobre una RTX 4070 Ti con ONNX Runtime 1.29, la variante yd-q8mf16 alcanza una fidelidad del 99,44 % respecto al grafo float32 y la yd-q8xf16 el 100,00 %, con velocidades de 35,9 y 36,1 items/s frente a los 36,0 items/s del fp16. El autor indica que las variantes que perdian calidad fueron descartadas y que los grafos float32 de referencia no se publican.

## Capacidades

- Deteccion de objetos con cajas orientadas (OBB) en imagenes, orientada a escenarios aereos y de satelite.
- Inferencia en GPU, CPU y WebAssembly mediante ONNX Runtime; soporte de WebGPU en las variantes cuantizadas cuando ningun MatMul opera a 8 bits.
- Carga directa desde Python, C++, C# y transformers.js.
- Tres niveles de precision intercambiables segun el compromiso entre tamano, VRAM y fidelidad.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Deteccion de vehiculos y embarcaciones en imagenes de satelite: el modelo predice cajas orientadas, adecuadas para objetos alargados en cualquier angulo, y las variantes cuantizadas permiten desplegarlo en servidores con poca VRAM.
- Inspeccion de infraestructuras con drones: procesamiento de fotogramas aereos en tiempo casi real (36 items/s en una RTX 4070 Ti) para localizar grietas, paneles solares o torres de telecomunicaciones.
- Analisis de imagenes de teledeteccion en el navegador: la variante yd-q8mf16 (61 MB) puede ejecutarse via WebAssembly o WebGPU en aplicaciones web sin backend dedicado.
- Monitorizacion agricola: conteo y localizacion de cultivos o maquinaria en ortomosaicos aereos, con la variante fp16 como referencia de maxima fidelidad.
- Despliegue en dispositivos de borde con CPU: las variantes cuantizadas reducen el peso a 61-65 MB y permiten inferencia en CPU dentro de ONNX Runtime, util para estaciones remotas sin GPU.
- Integracion en pipelines de C# o C++: el formato ONNX con pesos externos se carga directamente en aplicaciones de escritorio o servicios industriales sin dependencias de Python.
- Prototipado rapido en transformers.js: la variante cuantizada permite validar un detector OBB en una demo web antes de pasar a produccion.

## Benchmarks y rendimiento

Las unicas metricas publicadas son las del autor sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29:

| Precision | Tamano | Calidad (fidelidad a float32) | Velocidad | VRAM |
|---|---|---|---|---|
| fp16 | 116 MB | 100,00 % | 36,0 items/s | 531 MB |
| yd-q8mf16 | 61 MB | 99,44 % | 35,9 items/s | 461 MB |
| yd-q8xf16 | 65 MB | 100,00 % | 36,1 items/s | 465 MB |

No se han publicado resultados de benchmarks estandar (mAP, precisión/recall por clase) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 531 MB en fp16, 461 MB en yd-q8mf16 y 465 MB en yd-q8xf16, segun mediciones del autor.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; el autor valido sobre una RTX 4070 Ti. Por tamano, cabe en GTX 1650, RTX 3050, RTX 4060 y superiores.
- Cabe holgadamente en GPU de consumo: el grafo completo ocupa menos de 0,6 GB de VRAM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebAssembly), transformers.js y WebGPU en las variantes cuantizadas.
- Latencia y throughput: aproximadamente 36 items/s en una RTX 4070 Ti con ONNX Runtime 1.29 y CUDA, practicamente identico entre las tres precisiones.
- En CPU el rendimiento no esta documentado; las variantes cuantizadas estan marcadas como compatibles con CPU y wasm.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26x-obb-ONNX | no disponible | no aplica | 36 items/s en RTX 4070 Ti; fidelidad 99,44-100 % a float32 | AGPL-3.0 | Hugging Face (ONNX) |
| yolo26x-obb.pt (Ultralytics) | no disponible | no aplica | no disponible | AGPL-3.0 | GitHub Ultralytics assets |
| Otras variantes YOLO-OBB de Ultralytics | no disponible | no aplica | no disponible | AGPL-3.0 | GitHub Ultralytics assets |

No se dispone de datos publicados de otros detectores OBB comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia AGPL-3.0 es copyleft fuerte: el uso comercial en un servicio en red obliga a liberar el codigo fuente del servicio; conviene revisarlo antes de integrarlo en produccion.
- Es un artefacto de despliegue, no un modelo entrenado: no hay garantias ni documentacion sobre el dataset, los sesgos o el dominio de aplicacion mas alla de "aerial-obb".
- La fidelidad declarada se mide como similitud coseno frente al grafo float32, no como mAP; una fidelidad del 99,44 % no equivale a una caida de precision del 0,56 % en deteccion.
- Las metricas de velocidad y VRAM provienen de una unica GPU (RTX 4070 Ti) y una unica version de ONNX Runtime (1.29); el rendimiento en otros hardware puede diferir.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la comparacion de fidelidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- Riesgo de alucinacion no aplica (modelo de vision); el riesgo principal es la deteccion de falsos positivos en dominios distintos al aereo.
- No se documentan limitaciones de idioma porque el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26x-obb-ONNX
- Pesos originales Ultralytics: https://github.com/ultralytics/assets/releases/latest/download/yolo26x-obb.pt
