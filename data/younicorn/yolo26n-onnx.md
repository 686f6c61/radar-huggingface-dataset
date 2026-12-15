# Younicorn/yolo26n-ONNX

## Resumen

yolo26n-ONNX es un repositorio de grafos ONNX derivados del modelo de deteccion de objetos yolo26n de Ultralytics, publicado por el usuario Younicorn. No se trata de un modelo de lenguaje, sino de un detector visual de la familia YOLO exportado a formato ONNX con precisiones fp16 y fp32, listo para ejecutarse en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js, etc.).

El repositorio agrupa en un unico espacio todas las precisiones relevantes, con pesos externos (`*.onnx_data`) junto a cada grafo. El modelo base yolo26n es la variante "nano" de la generacion 26 de YOLO, orientada a inferencia en tiempo real con un coste computacional minimo: el grafo fp16 ocupa 5 MB y el fp32 10 MB.

Su relevancia actual radica en que facilita el despliegue multiplataforma del detector sin depender del framework original de entrenamiento, con metricas de fidelidad frente al grafo fp32 de referencia y datos de rendimiento medidos en hardware concreto (RTX 4070 Ti e i7-8700K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO (yolo26n) exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp16, fp32 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es yolo26n, un detector de objetos de la familia YOLO de Ultralytics. El repositorio no contiene el entrenamiento original, sino la exportacion del checkpoint `yolo26n.pt` a grafos ONNX organizados como `onnx/{component}_{precision}.onnx`, con pesos externos adyacentes en ficheros `*.onnx_data`. Se publican dos precisiones: fp16 (pesos y computo en float16, 5 MB) y fp32 (pesos y computo en float32, 10 MB, usado como referencia de fidelidad).

No se detallan en la informacion disponible datos sobre el dataset de entrenamiento, numero de imagenes, composicion, ni si hubo tecnicas de aumento de datos o destilacion. La model card indica que las variantes que perdian calidad o no aportaban nada fueron eliminadas, y que el grafo fp32 se publica como referencia a partir de la cual se construyen las demas precisiones.

## Capacidades

- Deteccion de objetos en imagenes (tarea principal del modelo base yolo26n).
- Inferencia en GPU, CPU, WebGPU y WASM, segun la precision.
- Ejecucion mediante ONNX Runtime en multiples lenguajes (Python, C++, C#, transformers.js).
- Carga directa de grafos ONNX con pesos externos (`*.onnx_data`).
- Fidelidad medida frente al grafo fp32: similitud coseno de las salidas sobre entradas reales (1 = identico).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues, por tratarse de un modelo de vision.

## Casos de uso

- Deteccion de objetos en tiempo real en aplicaciones de escritorio: el grafo fp16 de 5 MB se carga en ONNX Runtime y procesa imagenes a 38,8 imagenes/s en una RTX 4070 Ti, adecuado para pipelines de vigilancia o analisis de video.
- Despliegue en navegador con WebGPU o WASM: al soportar ambos backends, el modelo puede ejecutarse en aplicaciones web sin servidor, por ejemplo para clasificacion visual en el cliente.
- Integracion en aplicaciones C# o C++: al ser ONNX, se integra en software de escritorio o sistemas embebidos con ONNX Runtime sin depender de PyTorch.
- Procesamiento en CPU: la model card indica ejecucion en CPU para las precisiones disenadas para ello, util en entornos sin GPU como servidores ligeros o dispositivos edge.
- Prototipado rapido de pipelines de vision: el grafo fp32 de referencia permite validar resultados y comparar fidelidad antes de pasar a fp16.
- Sistemas de conteo o localizacion de objetos en imagenes: aplicaciones de inventario, control de calidad industrial o analisis de aforo, aprovechando la velocidad de inferencia medida.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Calidad | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 5 MB | detection coco-val: f1 64,76 %; coco-val-agreement: agreement 89,95 % | 38,8 imagenes/s (GPU) | 313 MB |
| fp32 | 10 MB | detection coco-val: f1 64,02 % | 44,5 imagenes/s (GPU) | 283 MB |

La fidelidad se define como la similitud coseno de las salidas frente al grafo fp32 sobre entradas reales. La memoria corresponde al proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas. No se publican resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) por no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la memoria de proceso medida es de 313 MB (fp16) y 283 MB (fp32) en carga ligera.
- GPU recomendadas: RTX 4070 Ti (12 GB) es el hardware de referencia medido; cualquier GPU compatible con CUDA y ONNX Runtime deberia funcionar.
- Cabe en GPU de consumo: si, el modelo es de 5-10 MB y la memoria de proceso ronda los 300 MB.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, WASM.
- Latencia y throughput: 38,8 imagenes/s en fp16 y 44,5 imagenes/s en fp32 sobre RTX 4070 Ti; no se reportan latencias individuales ni throughput en CPU.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El repositorio no incluye comparativas frente a otras variantes de YOLO (yolo26s, yolo26m, etc.) ni frente a otros detectores ONNX.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y distribucion; es necesario revisar implicaciones para uso comercial en productos propietarios.
- Modelo de vision, no de lenguaje: no soporta generacion de texto, razonamiento ni tool calling.
- No se documentan sesgos, dominios de aplicacion ni limitaciones de idioma del detector base.
- La fidelidad se mide solo frente al grafo fp32 sobre entradas reales; no se detallan los conjuntos de validacion empleados.
- Los datos de rendimiento provienen de un unico hardware (RTX 4070 Ti e i7-8700K) y una version concreta de ONNX Runtime (1.29); el rendimiento en otros entornos puede variar.
- El repositorio tiene pocas descargas (52) y likes (1), lo que limita la validacion comunitaria.
- No se indica si el modelo base yolo26n esta disponible de forma estable o es preliminar en el momento de la publicacion.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26n-ONNX
- Checkpoint base yolo26n: https://github.com/ultralytics/assets/releases/latest/download/yolo26n.pt
- Ultralytics (repositorio del proyecto YOLO): https://github.com/ultralytics
