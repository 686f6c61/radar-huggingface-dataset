# Younicorn/yolo-nas-s-ONNX

## Resumen

yolo-nas-s-ONNX es un repositorio de grafos ONNX derivados del modelo de deteccion de objetos YOLO-NAS-S publicado por Ultralytics en sus assets oficiales. El autor, Younicorn, empaqueta en un unico repositorio varias precisiones del mismo modelo (fp16, fp32 e int16) con pesos externos en ficheros `*.onnx_data`, de modo que cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, WASM) pueda cargarlos directamente.

El modelo subyacente es YOLO-NAS-S, un detector de objetos de la familia YOLO-NAS (Neural Architecture Search) de tamano pequeno, orientado a inferencia en tiempo real. El repositorio no es un modelo de lenguaje ni un modelo generativo: es un artefacto de despliegue de vision por computador con cuantizacion, pensado para integrarse en pipelines de deteccion en produccion sin depender del framework original de entrenamiento.

Su relevancia actual radica en que ofrece todas las precisiones en un solo lugar con metricas de fidelidad y rendimiento medidas, lo que facilita la seleccion de variante segun el hardware objetivo (GPU, CPU, NPU, WebGPU o WASM). El repo ocupa aproximadamente 0,1 GB y tiene 43 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO-NAS-S (detector de objetos basado en Neural Architecture Search) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp16, fp32, int16 (activaciones int16, pesos int8, A16W8) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es YOLO-NAS-S, un detector de objetos de una etapa perteneciente a la familia YOLO-NAS, que emplea busqueda de arquitectura neuronal para optimizar el equilibrio entre precision y latencia. El repositorio no documenta detalles del entrenamiento original (numero de imagenes, composicion del dataset, tecnicas de aumento de datos ni si hubo destilacion o cuantizacion consciente del entrenamiento); esa informacion corresponde al modelo original de Ultralytics y no se reproduce en la model card.

La innovacion tecnica del repositorio es el empaquetado multi-precision con pesos externos: cada componente se publica como `onnx/{component}_{precision}.onnx` acompanado de su fichero `*.onnx_data`. Se incluyen tres precisiones: fp16 (pesos y computo en float16), fp32 (referencia en float32) e int16 (activaciones int16 con pesos int8). Las variantes que perdian calidad o no aportaban ganancia fueron eliminadas. La fidelidad se mide como similitud coseno frente al grafo float32 sobre entradas reales.

## Capacidades

- Deteccion de objetos en imagenes (clases COCO, segun las metricas de coco-val reportadas).
- Inferencia en GPU, CPU, WebGPU, WASM, NPU y WebNN segun la precision seleccionada.
- Ejecucion mediante ONNX Runtime en Python, C++, C#, transformers.js y otros lenguajes con binding de ONNX Runtime.
- Seleccion de precision segun hardware: fp16 para GPU/CPU/WebGPU/WASM, fp32 como referencia, int16 para NPU/CPU/WebNN/WASM.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Deteccion de objetos en tiempo real en aplicaciones de videovigilancia: la variante fp16 alcanza 32,1 imagenes/s en una RTX 4070 Ti con 319 MB de memoria, adecuada para procesar flujos de video a resolucion moderada en un servidor con GPU consumer.
- Procesamiento en navegador mediante WebGPU o WASM: las variantes fp16 e int16 estan marcadas como compatibles con WebGPU y WASM, lo que permite ejecutar deteccion en el cliente sin backend, por ejemplo en aplicaciones web de analisis de imagenes.
- Despliegue en dispositivos edge con NPU: la variante int16 (A16W8, 14 MB) esta indicada para NPU, CPU y WebNN, lo que la hace apta para hardware de bajo consumo en camaras inteligentes o dispositivos IoT con acelerador neuronal.
- Integracion en pipelines de C++ o C#: al ser grafos ONNX estandar con pesos externos, se cargan directamente desde aplicaciones de escritorio o servicios backend sin dependencias del framework de entrenamiento original.
- Analisis de imagenes en servidores sin GPU: la variante int16 o fp32 puede ejecutarse en CPU (la model card menciona ejecucion en CPU para las precisiones disenadas para ella), util para entornos donde no hay acelerador disponible.
- Prototipado rapido de sistemas de vision: al publicarse tambien el grafo fp32 de referencia, los desarrolladores pueden validar resultados frente a la version de maxima fidelidad antes de migrar a fp16 o int16 en produccion.
- Control de calidad en lineas de produccion industrial: con 38,4 imagenes/s en fp32 sobre GPU, el modelo puede inspeccionar piezas en cinta transportadora a ritmos compatibles con lineas de fabricacion medias.

## Benchmarks y rendimiento

| Precision | Tamano | Calidad (coco-val) | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 26 MB | f1 66,75 % · acuerdo con fp32 99,64 % | 32,1 imagenes/s (GPU) | 319 MB |
| fp32 | 52 MB | f1 69,15 % | 38,4 imagenes/s (GPU) | 401 MB |
| int16 | 14 MB | f1 69,47 % · acuerdo con fp32 96,14 % | no medida | no medida |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La velocidad en GPU usa CUDA; la CPU se empleo para las precisiones disenadas para ella. La memoria corresponde al proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas. Los campos vacios en la model card original no fueron medidos en las condiciones de esa precision.

## Requisitos de hardware

- VRAM estimada: 319 MB en fp16 y 401 MB en fp32 segun las mediciones en carga ligera; int16 no reporta memoria medida.
- GPU recomendadas: RTX 4070 Ti (12 GB) fue el hardware de referencia; por el bajo consumo de memoria, cualquier GPU con soporte CUDA y al menos 1 GB de VRAM libre deberia ser suficiente para lotes pequenos.
- Cabe en GPU consumer: si, con amplio margen; el modelo ocupa menos de 0,5 GB en las precisiones medidas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, WASM, WebNN y NPU segun la precision.
- Latencia y throughput: 32,1 imagenes/s en fp16 y 38,4 imagenes/s en fp32 sobre RTX 4070 Ti; int16 sin datos de velocidad.
- CPU: ejecutable en CPU con las precisiones indicadas (fp16, fp32 e int16 segun la tabla), aunque la model card no reporta throughput en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo-nas-s-ONNX (este repo) | no disponible | no aplica | f1 66,75 % (fp16) / 69,15 % (fp32) en coco-val | AGPL-3.0 | Hugging Face (43 descargas) |
| YOLO-NAS-S original (Ultralytics assets) | no disponible | no aplica | no disponible en la informacion | AGPL-3.0 | GitHub releases de Ultralytics |
| Otras variantes YOLO-NAS (M, L) | no disponible | no aplica | no disponible en la informacion | AGPL-3.0 | GitHub releases de Ultralytics |

No se dispone de datos comparativos con otros detectores (YOLOv8, YOLOv11, RT-DETR) en la informacion proporcionada; los unicos puntos de comparacion documentados son las propias variantes de precision del repositorio y el modelo original del que derivan.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso en productos o servicios en red puede requerir liberar el codigo fuente, lo que condiciona su adopcion comercial.
- Modelo de vision sin capacidades linguisticas: no sirve para tareas de texto, razonamiento ni generacion.
- No se documentan sesgos del dataset de entrenamiento ni comportamiento en dominios distintos de COCO; el rendimiento fuera de la distribucion de coco-val es desconocido.
- Riesgo de falsos positivos y negativos inherente a cualquier detector de objetos; la metrica f1 reportada (66,75 % en fp16, 69,15 % en fp32) indica un margen de error considerable en escenarios exigentes.
- La variante int16 pierde fidelidad frente a fp32 (acuerdo 96,14 % frente al 99,64 % de fp16); debe validarse en el caso de uso concreto antes de desplegarla.
- Los pesos se distribuyen como ficheros externos `*.onnx_data`; es necesario cargar ambos ficheros juntos y no mezclar componentes de distintas precisiones.
- No hay informacion sobre el pipeline de la libreria en Hugging Face ni sobre idiomas, al tratarse de un modelo de vision.
- Las mediciones de velocidad y memoria corresponden a un unico hardware (RTX 4070 Ti, i7-8700K) y a ONNX Runtime 1.29; el rendimiento en otras configuraciones puede variar.
- El repositorio tiene muy poca adopcion (43 descargas, 0 likes) y fue creado en diciembre de 2026; no hay garantia de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo-nas-s-ONNX
- Modelo original YOLO-NAS-S (Ultralytics assets): https://github.com/ultralytics/assets/releases/latest/download/yolo_nas_s.pt
