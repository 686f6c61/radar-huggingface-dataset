# Younicorn/yolo26l-obb-ONNX

## Resumen

yolo26l-obb-ONNX es un repositorio de grafos ONNX derivados del modelo YOLO26-L en su variante OBB (oriented bounding boxes, cajas delimitadoras orientadas), publicado por el usuario Younicorn. No se trata de un modelo entrenado desde cero, sino de una conversión y cuantización del checkpoint oficial `yolo26l-obb.pt` distribuido por Ultralytics, empaquetado en formato ONNX para su uso directo con ONNX Runtime en Python, C++, C# o transformers.js.

El repositorio agrupa varias precisiones en una misma estructura de rutas (`onnx/{component}_{precision}.onnx`, con pesos externos en ficheros `*.onnx_data`), de modo que cualquier programa compatible con ONNX Runtime puede cargar los grafos sin conversiones adicionales. La tarea declarada es detección de objetos con cajas orientadas sobre imágenes aéreas (aerial-obb), un caso típico de teledetección donde los objetos aparecen rotados respecto a los ejes de la imagen.

La relevancia de esta ficha es acotada: se publica como artefacto de despliegue, con métricas de fidelidad y rendimiento medidas en una única GPU (RTX 4070 Ti, 12 GB) y sin datos de entrenamiento, benchmarks de precisión de detección ni información sobre el dataset. La licencia AGPL-3.0 heredada de Ultralytics condiciona fuertemente su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de YOLO26-L OBB de Ultralytics; arquitectura exacta no documentada en el repositorio) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp16 (float16 pesos y computo); yd-q8mf16 (Youni Dynamic, 8,4 bits de media, computo float16) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base. Por la nomenclatura (`yolo26l-obb`) se trata de la variante grande (sufijo `l`) de YOLO26 con cabeza OBB de Ultralytics, pero el autor no aporta detalles sobre número de capas, mecanismos de atención, composición del dataset de entrenamiento, número de tokens o imágenes vistas ni si hubo fases de ajuste fino. Tampoco se indica qué dataset aéreo se empleó para medir la calidad.

La innovación técnica que sí documenta el repositorio es el proceso de exportación y cuantización: se generan grafos ONNX en dos precisiones, se descartan las variantes que pierden calidad y se mide la fidelidad de cada grafo respecto al grafo float32 de referencia mediante similitud coseno sobre entradas reales. El esquema `yd-q8mf16` (Youni Dynamic) aplica cuantización dinámica a 8,4 bits de media manteniendo el cómputo en float16, lo que reduce el tamaño del artefacto aproximadamente a la mitad (27 MB frente a 52 MB) con una pérdida de velocidad marginal.

## Capacidades

- Detección de objetos con cajas delimitadoras orientadas (OBB) sobre imágenes, orientada a escenas aéreas.
- Inferencia en GPU y WebGPU para la variante fp16; la variante yd-q8mf16 añade CPU y wasm (WebGPU solo cuando ningún MatMul está a 8 bits).
- Carga directa desde ONNX Runtime en Python, C++, C# y transformers.js.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No se documentan capacidades de segmentación, clasificación ni detección de pose; el alcance declarado es únicamente OBB.

## Casos de uso

- Teledetección y análisis de imágenes aéreas: el modelo está entrenado para la tarea aerial-obb, de modo que puede localizar vehículos, barcos, aviones o edificios con cajas rotadas, algo que las cajas alineadas a los ejes no representan bien.
- Inventario en imágenes de satélite o dron: integración del grafo ONNX en un pipeline de procesamiento por lotes que recorra mosaicos de imágenes y agregue detecciones para conteo de activos.
- Despliegue en el navegador: la variante fp16 funciona con WebGPU y la yd-q8mf16 con wasm, lo que permite ejecutar la detección en el cliente sin servidor de inferencia.
- Integración en aplicaciones de escritorio en C++ o C#: al ser ONNX Runtime un runtime multiplataforma, el grafo se puede cargar en herramientas de escritorio o plugins de software GIS sin dependencia del ecosistema Python.
- Prototipado rápido en CPU: la cuantización yd-q8mf16 (27 MB, 431 MB de VRAM) permite validar la tarea en equipos sin GPU dedicada antes de escalar a un despliegue mayor.
- Sistemas embebidos con requisitos de tamaño estrictos: el artefacto de 27 MB con pesos externos encaja en imágenes de contenedor ligeras o dispositivos con almacenamiento limitado.

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones de fidelidad y velocidad del propio autor, no métricas de precisión de detección (mAP u otras).

| Precision | Tamano | Calidad (aerial-obb) | Velocidad | VRAM |
|---|---|---|---|---|
| fp16 | 52 MB | fidelidad 100,00 % respecto a float32 | 36,9 items/s | 453 MB |
| yd-q8mf16 | 27 MB | fidelidad 100,00 % respecto a float32 | 35,2 items/s | 431 MB |

Medido en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA. La "calidad" es similitud coseno de las salidas frente al grafo float32 sobre entradas reales, no precisión de detección. No se han publicado resultados de benchmarks estándar (mAP, COCO, DOTA) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 453 MB para fp16 y 431 MB para yd-q8mf16, según medición del autor en RTX 4070 Ti.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 1 GB de VRAM libre; el autor midió en una RTX 4070 Ti de 12 GB, pero el consumo observado deja margen amplio en tarjetas de gama media.
- Cabe en GPU de consumo: sí, con holgura; los 431-453 MB medidos permiten ejecución incluso en iGPU con memoria compartida, aunque no se aportan datos de rendimiento en ese escenario.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js); WebGPU para fp16; CPU y wasm para yd-q8mf16. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión.
- Latencia y throughput: 36,9 items/s (fp16) y 35,2 items/s (yd-q8mf16) en RTX 4070 Ti; la cuantización reduce el rendimiento un 4,6 % aproximadamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26l-obb-ONNX (este) | no disponible | no aplica | 36,9 items/s en RTX 4070 Ti (fp16) | AGPL-3.0 | Hugging Face, ONNX |
| yolo26l-obb.pt (Ultralytics) | no disponible | no aplica | no disponible | AGPL-3.0 | GitHub Ultralytics |
| Otras variantes YOLO-OBB de Ultralytics | no disponible | no aplica | no disponible | AGPL-3.0 | GitHub Ultralytics |

No se dispone de datos de benchmarks comparables con otras familias (por ejemplo, RT-DETR o DINO-based detectors) en la información proporcionada; la comparativa se limita al checkpoint original del que deriva.

## Limitaciones y advertencias

- No se documentan sesgos del modelo base; al ser un detector entrenado sobre datos aéreos, es previsible un rendimiento degradado fuera de ese dominio (imágenes terrestres, ángulos muy distintos), aunque el autor no lo cuantifica.
- Riesgo de alucinación en el sentido de falsos positivos y detecciones espurias: no se aportan métricas de precisión o recall que permitan acotarlo.
- No hay información sobre el dataset de evaluación ni sobre el número de clases soportadas.
- El repositorio no publica los grafos float32 de referencia, por lo que la afirmación de "fidelidad 100,00 %" no es verificable de forma independiente.
- La licencia AGPL-3.0 es heredada de Ultralytics y es copyleft fuerte: el uso comercial en servicios en red exige liberar el código fuente derivado, lo que puede ser incompatible con productos propietarios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (2026-12-12); no hay evidencia de uso en producción ni mantenimiento.
- La model card no especifica la versión exacta de ONNX Runtime ni las versiones de CUDA empleadas más allá de ORT 1.29, lo que puede afectar a la reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/yolo26l-obb-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/yolo26l-obb.pt
- Repositorio de Ultralytics: https://github.com/ultralytics/ultralytics
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
