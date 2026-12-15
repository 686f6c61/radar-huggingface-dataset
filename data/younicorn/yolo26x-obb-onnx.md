# Younicorn/yolo26x-obb-ONNX

## Resumen

Younicorn/yolo26x-obb-ONNX es un repositorio de grafos ONNX derivados del modelo YOLO26x-OBB (deteccion de objetos con cajas delimitadoras orientadas, "oriented bounding boxes") publicado por Ultralytics. El autor, Younicorn, no entrena un modelo nuevo: exporta el checkpoint oficial `yolo26x-obb.pt` a formato ONNX en dos precisiones (fp16 y fp32) para que cualquier runtime de ONNX Runtime pueda cargarlo directamente desde Python, C++, C#, transformers.js, WebGPU o WASM.

El interes practico del repositorio es la portabilidad: ofrece pesos cuantizados/optimizados con fidelidad verificada frente al grafo float32 de referencia, junto con mediciones de velocidad y memoria en hardware concreto (NVIDIA RTX 4070 Ti de 12 GB e Intel i7-8700K con ONNX Runtime 1.29). El repositorio ocupa 0,5 GB e incluye los pesos externos (`*.onnx_data`) junto a cada grafo.

Al tratarse de una exportacion de un modelo de vision por computador, no es un modelo de lenguaje: no tiene parametros de transformer generativo, ni ventana de contexto, ni capacidades multilingues. La informacion disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es escasa y se limita a lo declarado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26x-OBB (detector de objetos con cajas orientadas); grafo exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp16 (float16) y fp32 (float32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El repositorio contiene grafos ONNX exportados del checkpoint oficial `yolo26x-obb.pt` de Ultralytics, un detector de objetos de la familia YOLO con soporte para cajas delimitadoras orientadas (OBB), adecuado para objetos rotados en imagen aerea o satelital. La model card no detalla la arquitectura interna (backbone, neck, cabeza), el numero de parametros ni la composicion del dataset de entrenamiento; solo indica que los grafos son exportaciones del `.pt` oficial y que se publican en dos precisiones: `fp16` (pesos y computo en float16) y `fp32` (pesos y computo en float32, referencia).

No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de ajuste por preferencias, algo esperable en un modelo de vision. Tampoco se describen innovaciones tecnicas propias del exportador mas alla de la conversion a ONNX y la verificacion de fidelidad mediante similitud coseno de las salidas frente al grafo float32 sobre entradas reales.

## Capacidades

- Deteccion de objetos con cajas delimitadoras orientadas (OBB) sobre imagenes.
- Inferencia en GPU (CUDA), CPU, WebGPU y WASM a traves de ONNX Runtime.
- Carga directa desde multiples lenguajes y entornos: Python, C++, C#, transformers.js.
- Dos precisiones seleccionables: fp16 (menor huella y mayor velocidad) y fp32 (referencia de fidelidad).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues, al no ser un modelo de lenguaje.
- No se declaran capacidades de vision-lenguaje (VLM), audio ni modo "thinking".

## Casos de uso

- Deteccion de objetos rotados en imagenes aereas o satelitales: el modelo esta especializado en OBB, por lo que encaja en tareas de teledeteccion donde los objetos (barcos, aviones, vehiculos) aparecen con orientaciones arbitrarias y las cajas axis-aligned son insuficientes.
- Despliegue en navegador mediante WebGPU o WASM: al publicarse como ONNX, puede ejecutarse en el cliente sin backend Python, util para demos o herramientas de inspeccion visual en web.
- Integracion en pipelines C++ o C#: la disponibilidad de grafos ONNX con pesos externos permite incrustar la inferencia en aplicaciones de escritorio o sistemas embebidos con ONNX Runtime.
- Procesado por lotes en servidor con CUDA: la variante fp16 alcanza 34,8 imagenes/s en una RTX 4070 Ti segun la model card, adecuada para flujos de analisis de imagenes a escala moderada.
- Prototipado rapido de aplicaciones de vision: el par fp16/fp32 permite comparar fidelidad y rendimiento antes de fijar una precision en produccion.
- Validacion de fidelidad en entornos sin PyTorch: al incluirse el grafo fp32 de referencia, se puede verificar que una implementacion ONNX reproduce las salidas esperadas.
- Inferencia en CPU para entornos sin GPU: la model card indica que fp16 y fp32 pueden ejecutarse en CPU, aunque las metricas de velocidad publicadas corresponden a GPU.

## Benchmarks y rendimiento

La model card proporciona mediciones de fidelidad, velocidad y memoria en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = identico). No se publican resultados de benchmarks estandar (COCO mAP, etc.) en la informacion disponible.

| Precision | Tamano | Ejecucion | Calidad (fidelidad) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 116 MB | GPU, CPU, WebGPU, WASM | 100,00 % frente a float32 (vision aerial-obb) | 34,8 imagenes/s (GPU) | 529 MB |
| fp32 | 231 MB | GPU, CPU, WebGPU, WASM | referencia (float32) | 34,6 imagenes/s (GPU) | 827 MB |

Notas de la model card: la memoria corresponde a lo que ocupa el proceso con carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime consumen mas. El tamano indicado es el que carga un programa (un decodificador fusionado o su par dividido, no ambos). Las celdas vacias de velocidad o memoria no se midieron en las condiciones propias de esa precision. Las variantes que perdian calidad o no aportaban nada fueron eliminadas.

## Requisitos de hardware

- VRAM estimada: 529 MB en fp16 y 827 MB en fp32 segun las mediciones de la model card (carga ligera en RTX 4070 Ti).
- GPU recomendadas: la model card solo reporta pruebas en NVIDIA RTX 4070 Ti (12 GB); no se indican recomendaciones para A100, H100 u otras GPU.
- Caben en GPU de consumo: si, con amplio margen; el consumo medido (529-827 MB) esta muy por debajo de los 12 GB de la RTX 4070 Ti.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU y WASM (CUDA para GPU, CPU para las precisiones destinadas a CPU).
- Latencia y throughput: 34,8 imagenes/s (fp16, GPU) y 34,6 imagenes/s (fp32, GPU) en RTX 4070 Ti con ONNX Runtime 1.29; no se publican cifras de latencia por imagen ni throughput en CPU.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables (otros exportadores ONNX de YOLO26x-OBB, versiones de Ultralytics en otros formatos o detectores OBB alternativos). Por tanto, la comparativa se limita a las dos precisiones del propio repositorio:

| Variante | Tamano | Velocidad (GPU) | Memoria | Fidelidad |
|---|---|---|---|---|
| fp16 | 116 MB | 34,8 img/s | 529 MB | 100,00 % frente a float32 |
| fp32 | 231 MB | 34,6 img/s | 827 MB | referencia |

Comparativa con modelos de terceros: no disponible.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso en productos propietarios o servicios en red requiere evaluacion legal, ya que la AGPL exige liberar el codigo fuente en determinados escenarios de uso en red.
- Es una exportacion de un modelo de Ultralytics; los derechos y obligaciones derivan del checkpoint original `yolo26x-obb.pt`, tambien bajo AGPL-3.0 segun la model card.
- No es un modelo de lenguaje: no admite prompts de texto, razonamiento, tool calling ni conversacion; cualquier expectativa en ese sentido es erronea.
- No se publican datos de sesgos, dominios de entrenamiento ni rendimiento en benchmarks estandar (mAP, etc.); la unica metrica de calidad es la fidelidad frente al grafo float32, que no mide precision de deteccion.
- Las mediciones de velocidad y memoria corresponden a un hardware y una version concretos de ONNX Runtime (1.29); en otros entornos pueden variar.
- El repositorio ocupa 0,5 GB e incluye pesos externos (`*.onnx_data`) que deben acompanar al grafo; cargar solo el `.onnx` sin los datos fallara.
- No se indica compatibilidad con versiones antiguas de ONNX Runtime ni con aceleradores distintos de CUDA/CPU/WebGPU/WASM.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero si existe riesgo de falsos positivos y falsos negativos propios de cualquier detector de objetos, no cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26x-obb-ONNX
- Checkpoint original (Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/yolo26x-obb.pt
- Repositorio de assets de Ultralytics: https://github.com/ultralytics/assets
