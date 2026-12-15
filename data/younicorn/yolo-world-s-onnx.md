# Younicorn/yolo-world-s-ONNX

## Resumen

Younicorn/yolo-world-s-ONNX es un repositorio de grafos ONNX derivados del modelo YOLO-World v2 en su variante small (yolov8s-worldv2), un detector de objetos de vocabulario abierto desarrollado por Ultralytics. El repositorio publica el modelo convertido a ONNX en tres precisiones (fp32, fp16 e int16) junto con sus pesos externos, de modo que cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlo directamente sin depender del ecosistema PyTorch.

El modelo resuelve deteccion de objetos con vocabulario abierto: en lugar de limitarse a las clases fijas de COCO, acepta descripciones textuales como clases a detectar. La variante small de YOLOv8-World v2 prioriza velocidad y huella reducida, con un grafo fp32 de 52 MB y fp16 de 26 MB, lo que facilita su despliegue en GPU de consumo, CPU, WebGPU y WASM.

Es relevante ahora porque el repositorio ofrece todas las precisiones en un unico lugar, con datos medidos de fidelidad (similitud coseno frente al grafo fp32), velocidad y memoria, lo que simplifica la eleccion de variante para produccion. El repositorio ocupa 0,1 GB y tiene 61 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO-World v2 (yolov8s-worldv2), detector de objetos de vocabulario abierto, exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32, fp16, int16 (activaciones int16, pesos int8, A16W8) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es yolov8s-worldv2 de Ultralytics, un detector de objetos de una etapa basado en la arquitectura YOLOv8 adaptada a vocabulario abierto mediante representaciones de texto que permiten definir clases en tiempo de inferencia. El repositorio no incluye informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo tecnicas de ajuste como RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion del repositorio es la conversion a ONNX con pesos externos y la publicacion de tres precisiones validadas. Segun la model card, las variantes que perdian calidad o no aportaban nada fueron eliminadas. El grafo fp32 se publica como referencia y las demas precisiones se construyen a partir de el. Se midio la fidelidad como similitud coseno de las salidas frente al grafo fp32 sobre entradas reales.

## Capacidades

- Deteccion de objetos de vocabulario abierto: acepta clases descritas en texto, no solo clases fijas de COCO.
- Inferencia en multiples entornos: GPU con CUDA, CPU, WebGPU, WASM y NPU (esta ultima para int16).
- Carga directa desde ONNX Runtime en Python, C++, C# y transformers.js.
- Tres precisiones con calidad medida: fp16 con f1 63,07 % en coco-val y acuerdo del 99,53 % con fp32; fp32 con f1 64,75 %; int16 con f1 64,57 % y acuerdo del 96,18 %.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes; es un modelo de vision por computador.

## Casos de uso

- Deteccion en navegador: usar la variante fp16 (26 MB) con WebGPU o WASM para detectar objetos en imagenes del cliente sin enviar datos a un servidor, aprovechando que la model card indica compatibilidad con WebGPU y WASM.
- Despliegue en dispositivos de borde con NPU: emplear la variante int16 (13 MB, A16W8) en hardware con NPU o WebNN, donde la model card la marca como compatible y mantiene un f1 de 64,57 %.
- Servicio de deteccion en CPU: usar fp32 o int16 en servidores sin GPU, dado que la model card documenta ejecucion en CPU y el grafo fp32 ocupa 52 MB.
- Integracion en pipelines C++ o C#: cargar los grafos ONNX directamente en aplicaciones nativas mediante ONNX Runtime, sin dependencia de PyTorch.
- Deteccion con clases personalizadas: definir en tiempo de inferencia clases descritas en texto (por ejemplo, tipos concretos de producto o vehiculo) gracias al vocabulario abierto de YOLO-World.
- Prototipado rapido en Python: usar transformers.js u ONNX Runtime en Python para validar deteccion sobre lotes de imagenes con la variante fp16 en GPU, con 36,8 imagenes/s medidas en una RTX 4070 Ti.
- Control de calidad en linea de produccion: desplegar fp32 en GPU (45,5 imagenes/s en RTX 4070 Ti) para inspeccion visual con la maxima fidelidad disponible.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Calidad | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 26 MB | coco-val f1 63,07 %; acuerdo con fp32 99,53 % | 36,8 imagenes/s (GPU) | 307 MB |
| fp32 | 52 MB | coco-val f1 64,75 % | 45,5 imagenes/s (GPU) | 403 MB |
| int16 | 13 MB | coco-val f1 64,57 %; acuerdo con fp32 96,18 % | no medido | no medido |

La model card aclara que la memoria corresponde a lo que ocupa el proceso con carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas. Los campos de velocidad y memoria vacios no se midieron en las condiciones propias de esa precision.

## Requisitos de hardware

- VRAM estimada: 307 MB de memoria de proceso con fp16 y 403 MB con fp32 en carga ligera, segun la model card; int16 no tiene medicion de memoria.
- GPU recomendadas: la model card midio en una RTX 4070 Ti (12 GB); cualquier GPU con CUDA es compatible con ONNX Runtime.
- Cabe en GPU de consumo: si, con fp16 (26 MB de pesos) y fp32 (52 MB de pesos) en tarjetas de gama media y baja.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#; transformers.js; WebGPU; WASM; WebNN y NPU para int16.
- Latencia y throughput: 36,8 imagenes/s con fp16 y 45,5 imagenes/s con fp32 en RTX 4070 Ti; int16 sin medicion de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/yolo-world-s-ONNX (fp32) | no disponible | no disponible | coco-val f1 64,75 % | AGPL-3.0 | ONNX en Hugging Face |
| Younicorn/yolo-world-s-ONNX (fp16) | no disponible | no disponible | coco-val f1 63,07 % | AGPL-3.0 | ONNX en Hugging Face |
| Younicorn/yolo-world-s-ONNX (int16) | no disponible | no disponible | coco-val f1 64,57 % | AGPL-3.0 | ONNX en Hugging Face |
| yolov8s-worldv2.pt (Ultralytics) | no disponible | no disponible | no disponible en esta informacion | AGPL-3.0 | PyTorch (.pt) |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada; la comparativa se limita a las variantes del propio repositorio y al modelo original en PyTorch del que derivan.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red; conviene revisar su compatibilidad con el uso comercial previsto.
- La model card no documenta sesgos ni riesgos de alucinacion; al ser un detector, el riesgo principal es de falsos positivos y negativos en clases no representadas.
- La variante int16 tiene un acuerdo del 96,18 % con fp32, inferior al 99,53 % de fp16; puede degradar detecciones en escenarios exigentes.
- La medicion de velocidad y memoria se hizo en una unica configuracion (RTX 4070 Ti e i7-8700K) con ONNX Runtime 1.29; el rendimiento en otro hardware puede diferir.
- Los campos de velocidad y memoria de int16 no estan medidos; no hay datos para planificar capacidad con esa precision.
- El repositorio no documenta parametros totales, idiomas ni datos de entrenamiento; no se puede evaluar el coste de reentrenamiento a partir de esta informacion.
- El modelo es de vision por computador: no soporta texto, razonamiento ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo-world-s-ONNX
- Modelo original (Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/yolov8s-worldv2.pt
- Repositorio de Ultralytics: https://github.com/ultralytics/ultralytics
