# Younicorn/yolo26n-sem-ONNX

## Resumen

YOLO26n-sem-ONNX es un paquete de grafos ONNX exportados a partir del modelo Ultralytics `yolo26n-sem.pt`, un modelo de segmentacion de instancias de la gama pequeña (variante "n") de la familia YOLO26 con cabecera semantica ("sem"). Lo publica el usuario Younicorn en Hugging Face como repositorio de artefactos ONNX listos para inferencia en cualquier programa compatible con ONNX Runtime, sin dependencia del framework de entrenamiento original.

El repositorio empaqueta dos precisiones (`fp32` y `fp16`) con sus pesos externos (`*.onnx_data`), con el objetivo de cubrir tanto despliegue en servidor con CUDA como ejecucion en navegador via onnxruntime-web (WebGPU y WASM). Resuelve un problema practico habitual: disponer de versiones convertidas, verificadas y de baja fidelidad perdida sin tener que exportar y validar uno mismo cada grafo.

Es relevante para quienes necesitan segmentacion de imagen en entornos ligeros (navegador, edge, CPU) con un modelo de pocos megabytes y una licencia copyleft fuerte (AGPL-3.0). El tamano de los grafos (7 MB en `fp32`, 4 MB en `fp16`) y los ~50-54 imagenes/s medidos en GPU lo situan en el rango de inferencia en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de deteccion/segmentacion YOLO (familia YOLO26, variante n con cabecera semantica); grafo ONNX exportado |
| Parametros totales | No disponible (tamano de pesos: 7 MB en fp32, 4 MB en fp16) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision) |
| Tipos de cuantizacion | fp32 y fp16 (unicas precisiones publicadas; las variantes que perdian calidad se eliminaron) |
| Idiomas soportados | No disponible (el modelo no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); rutas `onnx/{componente}_{precision}.onnx` |

## Arquitectura y entrenamiento

El modelo subyacente es `yolo26n-sem.pt`, de la serie YOLO26 de Ultralytics, en su variante `n` (la mas pequeña) con cabecera semantica para segmentacion. El repositorio no publica detalles del entrenamiento (datos, numero de tokens o iteraciones, composicion del dataset, uso de tecnicas como RLHF/DPO —no aplicables— ni innovaciones concretas de la arquitectura interna).

La contribucion del repositorio se centra en la exportacion: dos grafos ONNX (`fp32` y `fp16`) generados a partir del punto de control original. El autor indica que las precisiones que perdian calidad o no aportaban nada fueron retiradas, y que el grafo float32 se conserva como referencia. Para el `fp16`, la fidelidad frente al grafo float32 se mide con similitud coseno de las salidas, reportando 0.999 (99.85 % de fidelidad en el ajuste coco-sem). En navegador, se recomienda `onnxruntime-web/webgpu` 1.30 o superior; el import plano de `onnxruntime-web` utiliza un proveedor WebGPU antiguo que puede producir salidas incorrectas con algunos grafos `fp16`.

## Capacidades

- Segmentacion de imagenes (pipeline `image-segmentation`) con salida de instancias y, segun la nomenclatura "sem", cabecera semantica.
- Inferencia mediante ONNX Runtime en Python, C++, C#, transformers.js y entornos de navegador.
- Ejecucion en GPU (CUDA / WebGPU) y en CPU (WASM), con los mismos grafos.
- Soporte de precision `fp32` (referencia, maxima fidelidad) y `fp16` (mayor velocidad y menor huella de memoria).
- No dispone de generacion de texto, tool calling, agentes, capacidades multilingues ni modos de razonamiento: es un modelo estrictamente de vision.
- No se documentan capacidades de deteccion de texto, audio, video continuo ni clasificacion por clases especificas en la informacion disponible.

## Casos de uso

- Segmentacion en el navegador: el grafo `fp16` de 4 MB puede cargarse con `onnxruntime-web` (WebGPU o WASM) para segmentar fotos subidas por el usuario sin enviar imagenes al servidor, gracias al bajo tamano y a la compatibilidad declarada con WebGPU 1.30+.
- Automatizacion de linea de produccion en edge: con ~50 imagenes/s en una RTX 4070 Ti y ~4 MB de pesos, puede integrarse en procesos de inspeccion visual en tiempo real en hardware intermedio.
- Analisis de imagenes medicas o satelitales en pipelines locales: al ejecutarse con ONNX Runtime en Python/C++, se inserta en flujos de preprocesado existentes sin requerir el stack de entrenamiento de Ultralytics.
- Aplicaciones interactivas de recorte y edicion de imagen: la segmentacion de instancias permite generar mascaras automaticas para herramientas de edicion (fondo, objetos) en tiempo real con latencia baja en GPU.
- Procesamiento en movil o CPU: la compatibilidad con WASM y la precision `fp16`/`fp32` permiten inferencia en CPU (i7-8700K probado) para flujos de bajo volumen o prototipado.
- Integracion en aplicaciones .NET o C#: el formato ONNX se carga directamente en programas C# mediante ONNX Runtime, lo que facilita escenarios de escritorio o servicios Windows con segmentacion de imagenes.
- Deteccion de objetos para conteo y seguimiento en video: la salida de segmentacion puede combinarse con un rastreador externo para conteo de personas o vehiculos en camaras de bajo coste.

## Benchmarks y rendimiento

El autor reporta metricas de rendimiento y fidelidad medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Plataformas | Fidelidad a fp32 | Velocidad (GPU) | Memoria |
|---|---|---|---|---|---|
| fp32 | 7 MB | GPU, CPU, WebGPU, WASM | Referencia (1.0) | 54.4 imagenes/s | 385 MB |
| fp16 | 4 MB | GPU, CPU, WebGPU, WASM | 0.999 (99.85 % coco-sem) | 50.9 imagenes/s | 389 MB |

No se han publicado resultados de benchmarks de precision (mAP, IoU) en la informacion disponible. Las cifras de velocidad y memoria corresponden a una carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.

## Requisitos de hardware

- VRAM estimada: ~385-389 MB de memoria de proceso en carga ligera con ONNX Runtime (medido en RTX 4070 Ti); el aumento de lote o del pool de memoria incrementa el consumo.
- GPU recomendadas: cualquier GPU con CUDA para inferencia con ONNX Runtime; el autor valido en NVIDIA RTX 4070 Ti (12 GB). No se reportan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo con unos cientos de MB libres (p. ej. RTX 3060 en adelante); tambien en CPU (i7-8700K medido).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), `onnxruntime-web` (WebGPU y WASM, version 1.30 o superior para WebGPU), transformers.js y cualquier runtime compatible con ONNX.
- Latencia y throughput: 54.4 imagenes/s en `fp32` y 50.9 imagenes/s en `fp16` sobre RTX 4070 Ti en carga ligera; no se reportan latencias por imagen ni medidas en CPU.

## Comparativa con modelos similares

No se han publicado datos comparativos con otros modelos en la informacion disponible. Como referencia estructural, el propio repositorio deriva del checkpoint `yolo26n-sem.pt` de Ultralytics (misma arquitectura base, formato PyTorch), y frente a el anade la conversion a ONNX con fidelidad verificada. No hay informacion suficiente para comparar con YOLOv8/YOLO11 en precision o velocidad.

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso que implique distribucion del software o exposicion del servicio por red exige liberar el codigo fuente bajo la misma licencia; puede ser restrictiva para uso comercial cerrado.
- No se publican metricas de precision (mAP, IoU) sobre datasets estandar, por lo que el rendimiento real en tareas concretas no esta garantizado.
- La fidelidad `fp16` es de 0.999 respecto a `fp32` en inputs reales; pequenas diferencias numericas pueden afectar a mascaras de baja confianza.
- En navegador con `onnxruntime-web` antiguo (import plano) algunos grafos `fp16` producen salidas incorrectas; es obligatorio `onnxruntime-web/webgpu` 1.30+.
- El repositorio no documenta sesgos, clases entrenadas, resolucion de entrada soportada ni idiomas (no aplica texto).
- El tamano del repo se indica como 0.0 GB y el modelo tiene 94 descargas y 0 likes, por lo que no hay validacion comunitaria significativa.
- Al ser un modelo `n` (pequeno) con cabecera semantica, la precision en escenas complejas puede ser inferior a variantes mayores de YOLO26 o modelos dedicados de segmentacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/yolo26n-sem-ONNX
- Punto de control original (Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/yolo26n-sem.pt
- Repositorio de Ultralytics (mencionado por la licencia): https://github.com/ultralytics
- ONNX Runtime: https://onnxruntime.ai/
- onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
