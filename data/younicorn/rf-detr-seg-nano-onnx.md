# Younicorn/rf-detr-seg-nano-ONNX

## Resumen

`rf-detr-seg-nano-ONNX` es una coleccion de grafos ONNX cuantizados del modelo de segmentacion de instancias `Roboflow/rf-detr-seg-nano`, publicada por el usuario Younicorn. El proposito del repositorio es ofrecer el mismo modelo base en varias precisiones (fp32, fp16, int16, int8 y q8) para que cualquier programa que use ONNX Runtime —Python, C++, C#, transformers.js, ONNX Runtime Web— pueda cargarlo directamente sin conversion previa. El modelo base es un detector-segmentador de la familia RF-DETR de Roboflow, orientado a segmentacion de instancias en imagenes.

La relevancia practica esta en la matriz de compromisos precision/rendimiento/memoria: el grafo fp32 ocupa 123 MB y alcanza 65,6 ejecuciones por segundo en una RTX 4070 Ti, mientras que las variantes int8 y q8 bajan a 38 MB y 33 MB respectivamente, a costa de una fidelidad coseno frente a fp32 de 0,919 y 0,948. Esto permite desplegar segmentacion de instancias en CPU, WASM o WebGPU con requisitos de memoria muy reducidos (98-104 MB en las variantes de 8 bits).

El repositorio incluye tambien los pesos externos (`*.onnx_data`) junto a cada grafo y advierte de que, en navegador, las variantes fp16 requieren onnxruntime-web 1.30 o superior con el proveedor WebGPU correcto. Los detalles sobre arquitectura interna, numero de parametros o datos de entrenamiento del modelo base no se recogen en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Roboflow/rf-detr-seg-nano; familia RF-DETR orientada a segmentacion de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision) |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), int8 estatico (W8A8), q8 dinamico |
| Idiomas soportados | no disponible (no aplica a un modelo de imagen) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo, solo indica que contiene grafos ONNX (`onnx/{component}_{precision}.onnx`) derivados de `Roboflow/rf-detr-seg-nano`, con los pesos externos almacenados en ficheros `*.onnx_data` adyacentes. Se trata, por tanto, de una publicacion de artefactos de despliegue y no de una model card de arquitectura: no se detallan el numero de capas, la atencion, el mecanismo de matching de consultas ni el tipo de decodificador de mascaras empleado por RF-DETR.

Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF/DPO (no aplicables a un modelo de vision). Lo unico observable es la metodologia de cuantizacion: se mantienen unicamente las variantes que no degradan la calidad o que aportan ganancia, y se compara cada una frente al grafo fp32 con una metrica de fidelidad coseno sobre entradas reales. Las variantes medidas incluyen fp32 (referencia), fp16 (0,991), int16 (0,959), int8 (0,919) y q8 (0,948); las que perdian calidad o no ganaban nada se eliminaron y no se listan.

## Capacidades

- Segmentacion de instancias en imagenes (pipeline `image-segmentation`, tag `instance-segmentation`).
- Deteccion y segmentacion en una sola pasada, propaganda directo del modelo base `Roboflow/rf-detr-seg-nano`.
- Ejecucion multiplataforma via ONNX Runtime en Python, C++, C#, transformers.js, WebGPU y WASM.
- Soporte de WebGPU en navegador con `onnxruntime-web/webgpu` 1.30 o superior; WASM disponible desde cualquier import de `onnxruntime-web`.
- Ejecucion en CPU con las variantes int8 (5,6 ejecuciones/s) y q8 (3,1 ejecuciones/s) segun las mediciones del autor.
- Ejecucion en NPU / WebNN / TensorRT con las variantes int16 e int8.
- No se documentan capacidades de tool calling, agentes, generacion de texto, codigo o matematicas, que no aplican a este modelo.

## Casos de uso

- Segmentacion de instancias en produccion sobre GPU: usar `fp32` o `fp16` para obtener 65,6-72,5 ejecuciones por segundo en una RTX 4070 Ti (12 GB), adecuado en pipelines de vision por lotes donde la latencia es critica y la fidelidad debe ser maxima (0,991 para fp16).
- Inferencia en navegador con WebGPU: cargar `onnxruntime-web/webgpu` (1.30+) y usar el grafo `fp16` con `executionProviders: ["webgpu"]`, para aplicaciones de recorte o analisis de imagen que deben funcionar sin servidor y sin enviar datos fuera del dispositivo.
- Despliegue en CPU con memoria limitada: emplear `int8` (104 MB de memoria, 5,6 ejecuciones/s en i7-8700K) o `q8` (98 MB, 3,1 ejecuciones/s) en entornos sin GPU como contenedores pequenos o edge devices.
- Automatizacion con frameworks .NET o C++: los grafos ONNX se cargan desde aplicaciones C# o C++ directamente, lo que permite integrar segmentacion de instancias en herramientas de escritorio o backends corporativos sin dependencias de Python.
- Aceleracion en NPU o TensorRT: las variantes `int16` (A16W8) e `int8` (W8A8 estatico) estan disenadas para NPU, WebNN y TensorRT, utiles en dispositivos con acelerador dedicado de bajo consumo.
- Punto de partida para pipelines propios: el grafo fp32 de referencia (123 MB) esta publicado, de modo que un equipo puede re-cuantizar o re-empaquetar para su propio runtime sin partir del modelo base original.
- Evaluacion comparativa de precisiones: el repositorio ofrece cuatro precisiones con metricas de fidelidad medidas (0,991 / 0,959 / 0,919 / 0,948), util para elegir el punto de operacion optimo en funcion del presupuesto de fidelidad y memoria de cada aplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor si reporta metricas internas de cuantizacion medidas en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29:

| Precision | Tamano | Plataformas | Fidelidad (coseno a fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 123 MB | GPU, CPU, WebGPU, WASM | referencia | 65,6 runs/s (GPU) | 425 MB |
| fp16 | 62 MB | GPU, CPU, WebGPU, WASM | 0,991 | 72,5 runs/s (GPU) | 303 MB |
| int16 | 38 MB | NPU, CPU, WebNN, WASM | 0,959 | no disponible | no disponible |
| int8 | 38 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,919 | 5,6 runs/s (CPU) | 104 MB |
| q8 | 33 MB | CPU, WASM | 0,948 | 3,1 runs/s | 98 MB |

Nota: "una ejecucion" es una llamada de todos los componentes sobre las mismas entradas grabadas. La memoria es la del proceso con carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime consumen mas. El tamano corresponde a un programa (decodificador unificado o par dividido, no ambos).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la medicion de memoria reportada es RSS del proceso (425 MB fp32, 303 MB fp16, 104 MB int8, 98 MB q8) y la velocidad GPU se midio en una RTX 4070 Ti de 12 GB.
- GPU recomendadas: no se listan modelos concretos; el autor midio en NVIDIA RTX 4070 Ti (12 GB) con CUDA. Cualquier GPU compatible con ONNX Runtime CUDA deberia servir, pero no hay validaciones publicadas de otros modelos.
- Cabe en GPU de consumo: si, segun las medidas del autor en una RTX 4070 Ti; los grafos de 33-62 MB son ligeros para tarjetas de consumo, aunque no se ha validado en modelos inferiores.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, ONNX Runtime Web con WebGPU o WASM), TensorRT, WebNN, NPU. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, lo cual es esperable al no ser un modelo de lenguaje.
- Latencia y throughput estimados: 65,6 ejecuciones/s en fp32 y 72,5 en fp16 en GPU CUDA; 5,6 en int8 y 3,1 en q8 en CPU (i7-8700K). No hay latencia en milisegundos publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/rf-detr-seg-nano-ONNX` (este) | no disponible | no disponible (vision) | 65,6-72,5 runs/s GPU; fidelidad 0,919-0,991 frente a fp32 | apache-2.0 | Hugging Face, repo de 0,7 GB |
| `Roboflow/rf-detr-seg-nano` | no disponible | no disponible (vision) | no disponible en la informacion | apache-2.0 | Hugging Face (modelo base) |
| Otros segmentadores ONNX cuantizados | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable con datos verificables en la informacion proporcionada es el propio modelo base `Roboflow/rf-detr-seg-nano`, del cual este repositorio es un derivado en formatos ONNX y precisiones mixtas. No hay datos para comparar con alternativas de la misma categoria (por ejemplo, otros segmentadores de instancias ligeros) sin recurrir a informacion externa.

## Limitaciones y advertencias

- El modelo esta orientado a vision; no procesa texto ni idiomas, por lo que no tiene multilingue ni contexto de tokens.
- No se documentan sesgos, dominios de aplicacion, composicion del dataset ni casos de fallo del modelo base.
- La fidelidad coseno de las variantes cuantizadas no es 1: int8 (0,919) y q8 (0,948) pueden inducir cambios en mascaras y puntuaciones frente al modelo fp32; para aplicaciones que exigen exactitud conviene validar con el propio conjunto de datos.
- En navegador, usar `onnxruntime-web/webgpu` 1.30 o superior: con el import plano `onnxruntime-web` (proveedor WebGPU antiguo) algunos grafos fp16 dan salidas incorrectas.
- Los pesos externos (`*.onnx_data`) deben distribuirse junto a cada grafo; si se carga el decodificador unificado no debe cargarse ademas el par dividido, para no duplicar memoria.
- La licencia apache-2.0 proviene del modelo base y permite uso comercial sin restricciones documentadas, aunque conviene verificar las condiciones de Roboflow para el modelo original.
- El repositorio ocupa 0,7 GB; en despliegues embebidos hay que recortar a la precision necesaria en lugar de descargar el conjunto completo.
- No hay validacion publicada fuera del hardware del autor (RTX 4070 Ti + i7-8700K, ONNX Runtime 1.29), por lo que el rendimiento en otros equipos es incierto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/rf-detr-seg-nano-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-seg-nano
- Repositorio de ONNX Runtime Web (mencionado en la model card): no disponible como enlace
- Paper, blog o demo del modelo base: no disponibles en la informacion proporcionada
