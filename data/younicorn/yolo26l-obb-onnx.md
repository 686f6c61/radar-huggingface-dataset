# Younicorn/yolo26l-obb-ONNX

## Resumen

Younicorn/yolo26l-obb-ONNX es un repositorio de grafos ONNX derivados del modelo YOLO26L-OBB de Ultralytics, una red de deteccion de objetos orientados (oriented bounding boxes, OBB), una variante pensada para localizar objetos con rotacion arbitraria en imagenes aereas y de satelite. El autor, Younicorn, publica el modelo convertido a formato ONNX en dos precisiones (fp16 y fp32) con pesos externos, de modo que cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlo directamente sin depender de la libreria original de Ultralytics.

El modelo no es un modelo de lenguaje ni un transformer generativo: es un detector visual convolucional de la familia YOLO, con salida de cajas orientadas. El repositorio ocupa 0,2 GB e incluye tanto los grafos cuantizados como el grafo de referencia en float32. La relevancia actual radica en que facilita el despliegue de deteccion orientada en entornos de produccion heterogeneos (GPU, CPU, WebGPU, WASM) con una fidelidad documentada respecto al modelo original.

La licencia es AGPL-3.0, heredada del modelo base de Ultralytics, lo que condiciona el uso comercial y la distribucion de derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26L-OBB (detector convolucional con salida de cajas orientadas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp16 y fp32 (grafos ONNX con pesos externos `*.onnx_data`) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (con pesos externos `.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a YOLO26L-OBB, la variante de deteccion de objetos orientados de la familia YOLO26 de Ultralytics. Se trata de una red convolucional de una sola etapa que predice cajas delimitadoras rotadas, adecuada para objetos que no estan alineados con los ejes de la imagen (vehiculos, barcos, aviones, edificios en imagenes aereas). El repositorio no documenta la arquitectura interna, el numero de parametros ni los detalles de entrenamiento del modelo original.

El autor ha realizado la exportacion a ONNX en dos precisiones: `fp16` (pesos y computo en float16) y `fp32` (referencia en float32). Segun la model card, las variantes que perdian calidad o no aportaban nada fueron eliminadas. La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales; para `fp16` se reporta una fidelidad del 100,00 % en la tarea vision aerial-obb. No se documentan datos de entrenamiento, composicion del dataset ni tecnicas de ajuste como RLHF o DPO, que no aplican a un detector.

## Capacidades

- Deteccion de objetos con cajas delimitadoras orientadas (OBB) en imagenes, especialmente en escenarios aereos y de satelite.
- Inferencia en multiples precisiones (fp16 y fp32) con pesos externos ONNX.
- Ejecucion en GPU (CUDA), CPU, WebGPU y WASM a traves de ONNX Runtime.
- Carga directa desde Python, C++, C# y transformers.js.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni tool calling: es un modelo puramente visual.
- No dispone de modo de razonamiento ni capacidades multimodales mas alla de la vision.

## Casos de uso

- Deteccion de vehiculos en imagenes aereas: el modelo predice cajas orientadas que se ajustan a la rotacion de cada vehiculo, algo que las cajas axis-aligned no capturan; es adecuado para conteo y analisis de trafico en ortofotos.
- Monitorizacion de puertos y aparcamientos: permite localizar barcos o coches con orientacion arbitraria en imagenes de satelite, facilitando el calculo de ocupacion y la deteccion de cambios.
- Analisis de infraestructura en teledeteccion: la salida OBB mejora la localizacion de edificios, naves industriales o pistas de aterrizaje en imagenes rotadas.
- Despliegue en navegador o edge con WebGPU/WASM: al estar en ONNX, el grafo fp16 (52 MB) puede ejecutarse en entornos web o dispositivos sin GPU dedicada mediante ONNX Runtime Web.
- Integracion en pipelines de vision en C++ o C#: el formato ONNX con pesos externos permite incrustar el detector en aplicaciones de escritorio o sistemas industriales sin dependencias de PyTorch.
- Prototipado rapido en Python: cualquier programa con ONNX Runtime puede cargar los grafos y obtener detecciones orientadas sin instalar Ultralytics, util para validar modelos en entornos ligeros.
- Evaluacion comparativa de precisiones: el repositorio incluye fp16 y fp32 con metricas de fidelidad, lo que permite elegir el compromiso entre tamano (52 MB frente a 103 MB) y velocidad (35,5 frente a 38,8 imagenes/s en GPU) segun el hardware.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad y velocidad medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Fidelidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 52 MB | GPU, CPU, WebGPU, WASM | 100,00 % (vision aerial-obb) | 35,5 imagenes/s (GPU) | 383 MB |
| fp32 | 103 MB | GPU, CPU, WebGPU, WASM | referencia | 38,8 imagenes/s (GPU) | 537 MB |

No se han publicado resultados de benchmarks estandar (mAP, COCO, DOTA) en la informacion disponible. La fidelidad se define como similitud coseno de las salidas frente al grafo float32 sobre entradas reales.

## Requisitos de hardware

- VRAM estimada: la model card reporta 383 MB de memoria de proceso para fp16 y 537 MB para fp32 en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementa el consumo.
- GPU recomendadas: los datos se midieron en una NVIDIA RTX 4070 Ti (12 GB); por el bajo consumo de memoria, cabe en practicamente cualquier GPU consumer con soporte CUDA.
- Cabe en GPU consumer: si, incluida la RTX 4070 Ti y modelos inferiores; el grafo fp16 de 52 MB es especialmente ligero.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), con soporte CUDA, CPU, WebGPU y WASM. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a un detector visual.
- Latencia y throughput: 35,5 imagenes/s en fp16 y 38,8 imagenes/s en fp32 sobre RTX 4070 Ti; no se reportan latencias por imagen ni throughput en CPU.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo pertenece a la categoria de detectores YOLO con salida OBB, pero no se han facilitado metricas de mAP ni comparativas con otras variantes (por ejemplo, otras versiones de YOLO-OBB o detectores orientados alternativos), por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y puede restringir el uso comercial cerrado; debe revisarse antes de integrar el modelo en productos propietarios.
- Riesgo de alucinacion: como detector visual, puede producir falsos positivos o cajas mal ajustadas en imagenes con oclusion, baja resolucion o dominios distintos al de entrenamiento; no se documenta el dominio de entrenamiento.
- Limitaciones de contexto o idioma: no aplican en el sentido de modelos de lenguaje, pero el rendimiento depende del dominio visual (se menciona vision aerial-obb) y puede degradarse fuera de imagenes aereas.
- No se documentan sesgos conocidos ni evaluaciones de robustez.
- La fidelidad del 100,00 % en fp16 se reporta para la tarea vision aerial-obb; no se detalla el conjunto de entradas usado ni el margen de error.
- Los pesos externos `.onnx_data` deben acompanar al grafo ONNX; cargar solo el archivo `.onnx` sin los datos asociados fallara.
- No se especifican parametros totales, arquitectura interna ni datos de entrenamiento, lo que limita la evaluacion tecnica en profundidad.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26l-obb-ONNX
- Modelo base (pesos originales): https://github.com/ultralytics/assets/releases/latest/download/yolo26l-obb.pt
- Repositorio de assets de Ultralytics: https://github.com/ultralytics/assets/releases/latest
- ONNX Runtime: https://onnxruntime.ai/
