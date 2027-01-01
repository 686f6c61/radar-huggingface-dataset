# Younicorn/yolo26m-obb-ONNX

## Resumen

`yolo26m-obb-ONNX` es un repositorio de grafos ONNX exportados a partir de los pesos `yolo26m-obb.pt` de Ultralytics, un modelo de deteccion de objetos orientada (oriented bounding boxes, OBB) de la familia YOLO de tamano medio. Lo publica el usuario Younicorn en Hugging Face con el objetivo de ofrecer una unica fuente de artefactos ONNX listos para ejecutarse en cualquier runtime compatible (ONNX Runtime en Python, C++, C#, transformers.js o navegador).

El valor practico del repositorio es que unifica todas las precisiones disponibles —`fp32` y `fp16`— con sus pesos externos (`*.onnx_data`) junto al grafo de referencia en float32. Incluye ademas mediciones de fidelidad respecto a float32, tamano, velocidad y memoria obtenidas en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29, lo que facilita la eleccion de la variante segun el presupuesto de hardware.

Es relevante para desarrolladores que necesiten desplegar deteccion orientada de objetos (cajas giradas, tipicas en teledeteccion aerea) fuera del ecosistema PyTorch, por ejemplo en aplicaciones web con WebGPU/WASM o en pipelines nativos con ONNX Runtime. El repositorio ocupa 0,2 GB y se publica bajo licencia AGPL-3.0, heredada de los pesos originales de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (detector one-stage) con cabeza OBB (oriented bounding boxes); exportacion a grafo ONNX |
| Parametros totales | No disponible (la nomenclatura "m" sugiere tamano medio, sin cifra concreta en la informacion) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision) |
| Tipos de cuantizacion | fp32 y fp16 (variantes ONNX); las precisiones que perdian calidad o no aportaban nada fueron eliminadas |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos en ficheros `*.onnx_data`, organizados como `onnx/{component}_{precision}.onnx` |
| Pipeline | object-detection |
| Biblioteca | onnx (ONNX Runtime 1.29 para las mediciones; onnxruntime-web 1.30 o superior para WebGPU y WASM) |
| Tamano del repositorio | 0,2 GB |
| Fecha de publicacion | 2026-12-12 (creado); ultima actualizacion 2026-12-31 |
| Descargas / likes | 96 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo base es `yolo26m-obb.pt`, un detector YOLO de Ultralytics equipado con cabeza de deteccion orientada (OBB), que predice cajas delimitadoras giradas en lugar de rectangulares. Esta variante se disena para objetos con orientacion arbitraria, frecuentes en imagenes aereas y de satelite. La informacion disponible no detalla la arquitectura interna exacta (bloques, mecanismos de atencion o parametros por capa), el numero de parametros ni el proceso de entrenamiento, por lo que esos datos deben considerarse no disponibles.

El repositorio no contiene un modelo reentrenado, sino la exportacion del checkpoint original de Ultralytics a grafos ONNX. Cada grafo se acompania de sus pesos externos (`*.onnx_data`) y se han conservado unicamente las precisiones `fp32` y `fp16`: las variantes que perdian calidad o no aportaban ventajas fueron descartadas. Las mediciones publicadas en la model card reportan fidelidad de `fp16` respecto a `fp32` del 99,89 % en una tarea de vision aerea OBB (similitud coseno de las salidas sobre entradas reales), lo que indica que la exportacion a media precision no degrada de forma apreciable los resultados.

## Capacidades

- Deteccion de objetos con cajas delimitadoras orientadas (OBB) en imagenes.
- Ejecucion en ONNX Runtime en Python, C++ y C#, ademas de `transformers.js`.
- Ejecucion en navegador mediante `onnxruntime-web` 1.30 o superior, con proveedor WebGPU (`executionProviders: ["webgpu"]`) o WASM.
- Variantes en `fp32` (85 MB, 44,9 imagenes/s en RTX 4070 Ti) y `fp16` (43 MB, 40,3 imagenes/s en RTX 4070 Ti) con fidelidad casi identica a float32.
- Sin capacidades linguisticas, de tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un modelo de vision puro.
- No se documentan capacidades multilingues ni modo de pensamiento.

## Casos de uso

- Deteccion de objetos en imagenes aereas y de satelite: el uso natural de la variante OBB es localizar vehiculos, barcos, aviones o edificios con orientacion arbitraria, donde las cajas alineadas a los ejes picarian precision. El modelo en `fp32` con 44,9 imagenes/s en una RTX 4070 Ti permite procesar flujos de imagenes en tiempo casi de tiempo real.
- Analisis de flotas y logistica portuaria desde imagen aerea: detectar contenedores o embarcaciones con su rumbo para estimar ocupacion y movimientos; el formato ONNX permite integrar la inferencia en servicios C# o C++ existentes sin dependencia de PyTorch.
- Vision en navegador para aplicaciones de inspeccion: el grafo `fp16` de 43 MB se ejecuta con WebGPU en `onnxruntime-web` 1.30+, lo que permite hacer inferencia cliente sin enviar imagenes al servidor. Conviene importar `onnxruntime-web/webgpu` (no el import generico) para evitar salidas incorrectas en algunos grafos `fp16`.
- Procesado en dispositivos sin GPU: la variante `fp32` (y presumiblemente `fp16`) corre sobre CPU con WASM u ONNX Runtime nativo; con un consumo de memoria del proceso en torno a 557 MB (`fp32`) o 385 MB (`fp16`) en carga ligera, encaja en estaciones de trabajo modestas.
- Integracion en pipelines de video o imagenes con batch pequeno: la velocidad medida (44,9 imagenes/s en `fp32` GPU) permite configurar un detector OBB en un pipeline de analisis de trafico, vigilancia o inventario con camaras fijas.
- Evaluacion comparativa de precisiones en produccion: al publicarse el grafo `fp32` de referencia junto a `fp16` y sus metricas de fidelidad, el repositorio sirve para decidir en produccion si la perdida de 0,11 % de fidelidad de `fp16` compensa el ahorro de 42 MB y de memoria (385 MB frente a 557 MB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay datos de mAP, MMLU, HumanEval, GSM8K ni similares). Si se publican metricas operativas de la model card:

| Precision | Tamano del grafo | Plataformas | Fidelidad a float32 | Velocidad (RTX 4070 Ti, ORT 1.29) | Memoria del proceso |
|---|---|---|---|---|---|
| `fp32` | 85 MB | GPU, CPU, WebGPU, WASM | Referencia | 44,9 imagenes/s (GPU) | 557 MB |
| `fp16` | 43 MB | GPU, CPU, WebGPU, WASM | 1.000 (99,89 % en tarea aerea OBB) | 40,3 imagenes/s (GPU) | 385 MB |

Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) con CUDA y en un Intel i7-8700K para las precisiones orientadas a CPU. La memoria corresponde a lo que ocupa el proceso en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime consumen mas. Las celdas vacias en la model card corresponden a precisiones no medidas en sus propias condiciones y no se han incluido.

## Requisitos de hardware

- VRAM/GPU: la model card reporta 557 MB de memoria de proceso en `fp32` y 385 MB en `fp16` con carga ligera, medidos en una RTX 4070 Ti (12 GB). Estos valores indican que el modelo cabe ampliamente en GPU consumer.
- GPU recomendadas: NVIDIA RTX 4070 Ti como referencia medida; al ser un modelo de ~85 MB en `fp32`, es razonable esperar que quepa en GPU consumer con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060), aunque solo se publican medidas para la RTX 4070 Ti.
- CPU: medido en Intel i7-8700K para las variantes destinadas a CPU; el modelo funciona via ONNX Runtime en CPU con latencia mayor que en GPU.
- Navegador: ejecucion con `onnxruntime-web` 1.30 o superior (WebGPU) o WASM; el proveedor WebGPU se selecciona con `executionProviders: ["webgpu"]` importando `onnxruntime-web/webgpu`.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), `transformers.js` y `onnxruntime-web` (navegador). No se documenta soporte especifico de vLLM, llama.cpp u Ollama (no aplica a un detector de vision).
- Latencia y throughput: 44,9 imagenes/s (`fp32`, GPU) y 40,3 imagenes/s (`fp16`, GPU) en RTX 4070 Ti con ONNX Runtime 1.29. No se publican datos de latencia por imagen ni throughput en CPU.

## Comparativa con modelos similares

| Modelo | Formato | Precisiones | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| `yolo26m-obb-ONNX` (este repo) | ONNX + pesos externos | `fp32`, `fp16` | 85 MB (`fp32`), 43 MB (`fp16`) | AGPL-3.0 | Grafos ONNX listos para ORT, WebGPU y WASM; 44,9 imagenes/s en RTX 4070 Ti |
| `yolo26m-obb.pt` (Ultralytics) | PyTorch | No disponible | No disponible | AGPL-3.0 | Checkpoint original del que se derivan los grafos ONNX |
| Otros detectores OBB de Ultralytics (no se detalla en la informacion) | PyTorch/ONNX | No disponible | No disponible | AGPL-3.0 | No disponible en la informacion proporcionada |
| Detectores ONNX genericos de la comunidad | ONNX | No disponible | No disponible | Variable | No disponible en la informacion proporcionada |

La informacion proporcionada no permite comparar rendimiento (mAP) frente a alternativas porque no se han publicado datos de benchmarks; la comparativa se limita a formato, tamano y licencia.

## Limitaciones y advertencias

- Licencia AGPL-3.0: implica obligaciones de copyleft para obras derivadas y para el uso en red; es un caveat importante para uso comercial cerrado o SaaS sin revisar con el area legal.
- Modelo derivado: cualquier condicion de la licencia de Ultralytics aplicable a `yolo26m-obb.pt` se hereda; el autor explicitamente indica que la licencia del repo es la del checkpoint original.
- Sin datos de entrenamiento ni evaluacion de precisión: no se publican mAP, composicion del dataset ni sesgos conocidos; no es posible verificar la calidad de la deteccion mas alla de la fidelidad de la exportacion.
- Fidelidad de `fp16`: aunque la fidelidad reportada es 99,89 % en tarea aerea OBB, hay diferencia respecto a `fp32`; para tareas sensibles conviene usar `fp32`.
- Ejecucion en navegador: la model card advierte que el import generico `onnxruntime-web` incluye un proveedor WebGPU antiguo con el que algunos grafos `fp16` producen salidas incorrectas; debe importarse `onnxruntime-web/webgpu` (version 1.30 o superior).
- Memoria: las cifras de 557 MB y 385 MB corresponden a carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- Idiomas: no aplica al modelo, pero tampoco se documentan capacidades linguisticas, por lo que no debe usarse en tareas de texto.
- Riesgo de alucinacion: no cuantificado; como detector de vision, los fallos se manifiestan como falsos positivos, falsos negativos o cajas con orientacion incorrecta. No hay datos publicados para estimar estos riesgos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/yolo26m-obb-ONNX
- Pesos originales de Ultralytics (yolo26m-obb.pt): https://github.com/ultralytics/assets/releases/latest/download/yolo26m-obb.pt
- Repositorio de assets de Ultralytics: https://github.com/ultralytics/assets
- ONNX Runtime Web (importacion WebGPU): https://www.npmjs.com/package/onnxruntime-web
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
