# Younicorn/yolo26l-ONNX

## Resumen

yolo26l-ONNX es un repositorio de grafos ONNX del modelo de deteccion de objetos yolo26l, publicado por el usuario Younicorn a partir de los pesos oficiales de Ultralytics (`yolo26l.pt`). No es un modelo de lenguaje ni un transformer generativo: es un detector de objetos de la familia YOLO, exportado a ONNX Runtime en dos precisiones (fp16 y fp32) para que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlo directamente sin depender de PyTorch.

El repositorio empaqueta todas las precisiones en un unico espacio (`onnx/{componente}_{precision}.onnx`, con pesos externos en ficheros `*.onnx_data`) y publica tambien el grafo float32 de referencia. El modelo resuelve la tarea de deteccion de objetos en imagenes con un equilibrio razonable entre velocidad y fidelidad: en una RTX 4070 Ti alcanza 35-36 imagenes por segundo con una F1 de 75,78 % en COCO-val para fp16.

Es relevante ahora porque permite desplegar un detector YOLO de ultima generacion en entornos sin PyTorch (aplicaciones web con WebGPU/WASM, servicios en C# o C++, edge computing) manteniendo una fidelidad del 99,95 % respecto al grafo float32 original. El repositorio ocupa 0,2 GB y la licencia es AGPL-3.0, heredada de los pesos originales de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (detector de objetos de una etapa, familia Ultralytics yolo26l) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp16 y fp32 (solo estas dos precisiones; las variantes que perdian calidad o no aportaban se eliminaron) |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

Se trata de un detector de objetos YOLO de la generacion 26 en variante "l" (large), exportado a formato ONNX. La arquitectura interna concreta (backbone, neck, cabeza de deteccion, numero de capas) no esta detallada en la model card; el autor remite al fichero oficial `yolo26l.pt` de Ultralytics como origen. El repositorio contiene los grafos ONNX por componente y precision, con los pesos externos almacenados en ficheros `*.onnx_data` adyacentes.

No se proporciona informacion sobre el dataset de entrenamiento, el numero de imagenes, el proceso de anotacion ni si hubo tecnicas de aumento de datos o destilacion. La unica metrica de calidad publicada es la evaluacion en COCO-val: F1 de 75,78 % para fp16 y 75,75 % para fp32, con una concordancia del 99,95 % entre fp16 y fp32 en deteccion. El grafo float32 se publica como referencia a partir del cual se construyen las demas precisiones.

## Capacidades

- Deteccion de objetos en imagenes (clasificacion y localizacion de instancias).
- Inferencia en dos precisiones: fp16 (51 MB, pesos y computo en float16) y fp32 (101 MB, pesos y computo en float32).
- Ejecucion en GPU (CUDA), CPU, WebGPU y WASM mediante ONNX Runtime.
- Carga directa desde Python, C++, C# y transformers.js sin dependencia de PyTorch.
- Fidelidad alta respecto al grafo float32 de referencia (concordancia del 99,95 % en deteccion COCO-val).
- No dispone de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Deteccion de objetos en navegador con WebGPU o WASM: el grafo fp16 (51 MB) se carga en transformers.js o en ONNX Runtime Web, permitiendo inferencia local en el cliente sin enviar imagenes a un servidor.
- Servicios de vision en C# o C++: al ser ONNX puro, se integra en aplicaciones .NET o nativas mediante ONNX Runtime sin necesidad de un entorno Python ni de PyTorch.
- Procesamiento por lotes en servidor con GPU: en una RTX 4070 Ti el grafo fp16 procesa 35 imagenes por segundo, adecuado para pipelines de analitica de video o revision de imagenes a escala moderada.
- Edge computing en CPU: la precision fp16 puede ejecutarse en CPU (segun la tabla de la model card), lo que permite desplegar deteccion en dispositivos sin GPU dedicada.
- Prototipado rapido de pipelines de deteccion: el grafo fp32 de referencia (101 MB) sirve como linea base para comparar otras precisiones o cuantizaciones antes de pasar a produccion.
- Integracion en aplicaciones de escritorio o moviles con ONNX Runtime: al no requerir PyTorch, reduce el tamano del paquete distribuido y las dependencias del entorno de ejecucion.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 51 MB | GPU, CPU, WebGPU, WASM | detection coco-val: F1 75,78 %; agreement con fp32: 99,95 % | 35,0 imagenes/s (GPU) | 381 MB |
| fp32 | 101 MB | GPU, CPU, WebGPU, WASM | detection coco-val: F1 75,75 % | 36,3 imagenes/s (GPU) | 535 MB |

Notas de la model card: la fidelidad se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = identico); la memoria corresponde al proceso en carga ligera (lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas); el tamano es lo que carga un programa (un decoder fusionado o su par dividido, no ambos). Las celdas vacias de velocidad o memoria no se midieron en las condiciones propias de esa precision.

## Requisitos de hardware

- VRAM estimada: 381 MB de memoria de proceso para fp16 y 535 MB para fp32 en carga ligera (segun la model card, en RTX 4070 Ti con ONNX Runtime 1.29); lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: el autor midio sobre una NVIDIA RTX 4070 Ti (12 GB); no se publican mediciones en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, con margen amplio (381-535 MB de memoria de proceso), aunque no se detallan pruebas en tarjetas concretas mas alla de la RTX 4070 Ti.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, WebGPU y WASM (transformers.js); el autor indica que cualquier programa de ONNX Runtime puede cargar los grafos directamente.
- Latencia y throughput: 35,0 imagenes/s (fp16) y 36,3 imagenes/s (fp32) en GPU RTX 4070 Ti; no se publican cifras de latencia por imagen ni throughput en CPU.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros modelos de deteccion (por ejemplo, otras variantes de YOLO o detectores de una etapa alternativos). Los unicos datos comparativos internos son entre las dos precisiones del propio repositorio:

| Modelo | Precision | Tamano | F1 COCO-val | Velocidad (RTX 4070 Ti) | Memoria | Licencia |
|---|---|---|---|---|---|---|
| yolo26l-ONNX fp16 | fp16 | 51 MB | 75,78 % | 35,0 img/s | 381 MB | AGPL-3.0 |
| yolo26l-ONNX fp32 | fp32 | 101 MB | 75,75 % | 36,3 img/s | 535 MB | AGPL-3.0 |

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso, modificacion o distribucion del modelo (incluido el uso en red) debe cumplir las obligaciones de la AGPL, lo que puede ser restrictivo para productos comerciales cerrados.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de falsos positivos y falsos negativos en deteccion; la F1 publicada (75,78 %) implica un margen de error no despreciable.
- Solo se publican dos precisiones (fp16 y fp32); el autor elimino las variantes que perdian calidad o no aportaban, por lo que no hay opciones cuantizadas a int8 ni a otras precisiones.
- No hay informacion sobre sesgos, dominios de aplicacion, condiciones de iluminacion o tipos de objetos fuera de COCO-val.
- El modelo no es un modelo de lenguaje: no soporta texto, idiomas, tool calling ni agentes.
- La memoria medida corresponde a carga ligera; en produccion con lotes mayores o con el pool de memoria por defecto de ONNX Runtime el consumo sera superior.
- No se detallan requisitos de version de ONNX Runtime mas alla de la 1.29 usada en las mediciones.
- El repositorio tiene pocas descargas (44) y ningun like, lo que indica una adopcion muy limitada y poca validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/yolo26l-ONNX
- Pesos originales de Ultralytics: https://github.com/ultralytics/assets/releases/latest/download/yolo26l.pt
