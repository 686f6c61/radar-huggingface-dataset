# Younicorn/yolo26x-sem-ONNX

## Resumen

Younicorn/yolo26x-sem-ONNX es un repositorio de grafos ONNX derivados del modelo YOLO26x-sem (segmentacion semantica) de Ultralytics, publicado por el usuario Younicorn. El repositorio empaqueta el modelo en dos precisiones (fp32 y fp16) junto con sus pesos externos (`*.onnx_data`), de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js, onnxruntime-web) puede cargarlos directamente sin conversion adicional.

El modelo resuelve el problema de segmentacion de imagenes (pipeline `image-segmentation`) en entornos donde no se desea depender de PyTorch, como navegadores mediante WebGPU/WASM o aplicaciones nativas ligeras. Su relevancia practica radica en que ofrece una version fp16 de 75 MB con una fidelidad del 99,93 % respecto al grafo fp32 de referencia, lo que permite desplegar segmentacion semantica en GPU de consumo (46,5 imagenes/s en una RTX 4070 Ti) o incluso en el navegador con onnxruntime-web 1.30 o superior.

El repositorio ocupa 0,3 GB y no incluye informacion sobre parametros, contexto ni idiomas, ya que se trata de un modelo de vision puro empaquetado para inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26x-sem (segmentacion semantica, red neuronal convolucional de Ultralytics); no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | fp32 y fp16 (grafos ONNX con pesos externos `*.onnx_data`) |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (con pesos externos `.onnx_data`) |

## Arquitectura y entrenamiento

La informacion disponible indica que los grafos ONNX se generan a partir de `yolo26x-sem.pt`, el checkpoint de segmentacion semantica de la familia YOLO26 de Ultralytics. El repositorio publica dos precisiones: `fp32` (150 MB, pesos y computo en float32) y `fp16` (75 MB, pesos y computo en float16). Segun la model card, las variantes que perdian calidad o no aportaban ganancia fueron eliminadas, y el grafo float32 se publica como referencia de la que se derivan las demas.

No se proporcionan datos sobre el dataset de entrenamiento, numero de tokens o imagenes, composicion, ni sobre tecnicas de ajuste como RLHF o DPO, ya que se trata de un modelo de vision supervisado y la model card solo documenta el empaquetado ONNX, no el entrenamiento. Como innovacion tecnica destacable, la model card menciona la compatibilidad con el proveedor WebGPU de ONNX Runtime (importando `onnxruntime-web/webgpu` en version 1.30 o superior) y advierte de que la importacion simple de `onnxruntime-web` usa un proveedor WebGPU antiguo que puede producir salidas incorrectas en algunos grafos fp16.

## Capacidades

- Segmentacion semantica de imagenes (pipeline `image-segmentation`).
- Inferencia en GPU, CPU, WebGPU y WASM segun la precision.
- Ejecucion en navegador mediante onnxruntime-web 1.30 o superior (WebGPU y WASM).
- Carga directa desde cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues, al ser un modelo de vision puro.

## Casos de uso

- Segmentacion semantica en navegador: cargando el grafo fp16 (75 MB) con onnxruntime-web 1.30+ y el proveedor WebGPU, se puede segmentar imagenes directamente en el cliente sin servidor, util para editores de imagen web o herramientas de recorte automatico.
- Procesamiento en aplicaciones nativas ligeras: un programa en C++ o C# que use ONNX Runtime puede cargar los grafos sin dependencia de PyTorch, adecuado para sistemas embebidos o escritorio con recursos limitados.
- Analisis de imagenes por lotes en GPU de consumo: con 46,5 imagenes/s en una RTX 4070 Ti en fp16, es viable procesar lotes de imagenes para segmentacion en pipelines de vision por computador.
- Prototipado rapido de segmentacion: al publicar fp32 como referencia y fp16 con fidelidad del 99,93 %, permite validar resultados antes de integrar en produccion.
- Integracion en pipelines de CI/CD de vision: al ser un artefacto ONNX versionado, se puede incluir en pruebas automatizadas de modelos de segmentacion sin instalar frameworks pesados.
- Despliegue en entornos con CPU: la model card indica que fp32 y fp16 pueden ejecutarse en CPU, lo que permite segmentacion en servidores sin GPU aunque la velocidad no se detalla para CPU.

## Benchmarks y rendimiento

La model card proporciona datos de fidelidad y velocidad medidos en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Calidad (fidelidad a fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 150 MB | GPU, CPU, WebGPU, WASM | referencia | 38,0 imagenes/s (GPU) | 757 MB |
| fp16 | 75 MB | GPU, CPU, WebGPU, WASM | 99,93 % (vision coco-sem) | 46,5 imagenes/s (GPU) | 543 MB |

No se han publicado resultados de benchmarks adicionales (mAP, IoU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la model card reporta 757 MB de memoria de proceso en fp32 y 543 MB en fp16 con carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime consume mas.
- GPU recomendadas: los datos se midieron en una NVIDIA RTX 4070 Ti (12 GB); no se especifican otras GPU.
- Cabe en GPU de consumo: si, con 543-757 MB de memoria de proceso es compatible con GPU de consumo como la RTX 4070 Ti medida.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), onnxruntime-web 1.30+ para WebGPU y WASM en navegador.
- Latencia y throughput: 38,0 imagenes/s en fp32 y 46,5 imagenes/s en fp16 en GPU (RTX 4070 Ti); no se detalla throughput en CPU.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Como referencia, el propio repositorio deriva del checkpoint `yolo26x-sem.pt` de Ultralytics, pero no se incluyen datos de otros modelos de segmentacion para comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial o la distribucion de software que integre el modelo puede requerir liberar el codigo fuente bajo la misma licencia. Verificar antes de usar en produccion.
- La model card advierte de que la importacion simple de `onnxruntime-web` usa un proveedor WebGPU antiguo que puede dar salidas incorrectas en algunos grafos fp16; es necesario importar `onnxruntime-web/webgpu` en version 1.30 o superior.
- Los datos de memoria corresponden a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de idioma porque es un modelo de vision sin capacidades linguisticas.
- No se dispone de informacion sobre el dataset de entrenamiento ni sobre el rendimiento en dominios distintos al de validacion (coco-sem).
- El repositorio tiene 83 descargas y 0 likes, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26x-sem-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/yolo26x-sem.pt
