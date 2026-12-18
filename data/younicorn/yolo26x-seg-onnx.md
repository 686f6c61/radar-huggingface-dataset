# Younicorn/yolo26x-seg-ONNX

## Resumen

yolo26x-seg-ONNX es la exportación a formato ONNX del modelo de segmentación de instancias yolo26x-seg de Ultralytics, publicada por el usuario Younicorn. El repositorio reúne en un solo lugar los grafos ONNX en dos precisiones (fp32 y fp16) junto con sus pesos externos, de modo que cualquier programa compatible con ONNX Runtime puede cargarlos directamente sin necesidad de disponer del archivo `.pt` original ni del framework de entrenamiento.

El modelo resuelve tareas de segmentación de imágenes (detección de objetos con máscara por instancia) y está pensado para despliegue multiplataforma: Python, C++, C#, transformers.js y navegador mediante onnxruntime-web. La relevancia actual radica en que empaqueta todas las precisiones útiles en un único repositorio con métricas de fidelidad y rendimiento medidas, lo que simplifica la integración en producción y en entornos web con WebGPU o WASM.

El tamaño total del repositorio es de 0,4 GB, con un grafo fp32 de 252 MB y un grafo fp16 de 127 MB. No se dispone de información sobre parámetros, arquitectura interna detallada ni longitud de contexto, ya que se trata de un modelo de visión y no de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de segmentación de instancias basado en YOLO, exportado a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | fp32 y fp16 |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna del modelo en la información disponible. Se trata de la exportación ONNX del checkpoint `yolo26x-seg.pt` de Ultralytics, un modelo de segmentación de instancias de la familia YOLO. El repositorio incluye dos grafos: `fp32` (pesos y cómputo en float32, 252 MB) y `fp16` (pesos y cómputo en float16, 127 MB), cada uno acompañado de sus pesos externos `*.onnx_data`.

No se detallan datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO u otras técnicas), ya que no aplican a un modelo de visión y no se mencionan en la model card. Como innovación técnica destacable, el autor indica que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas, y que el grafo fp32 se publica como referencia para construir las demás precisiones. La fidelidad se mide como similitud coseno de las salidas respecto al grafo fp32 sobre entradas reales.

## Capacidades

- Segmentación de instancias en imágenes: genera máscaras por objeto detectado.
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecución en navegador con onnxruntime-web 1.30 o superior, usando WebGPU o WASM.
- Dos precisiones disponibles: fp32 (referencia) y fp16 (mayor velocidad y menor memoria con fidelidad del 99,86 % respecto a fp32 en coco-seg).
- No se documentan capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Segmentación de objetos en pipelines de visión por computador: el grafo fp16 permite procesar imágenes a 27,3 imágenes/s en GPU (RTX 4070 Ti) con 617 MB de memoria, adecuado para aplicaciones de conteo, seguimiento o análisis de escenas.
- Despliegue en navegador sin backend: mediante onnxruntime-web con WebGPU o WASM, el modelo puede ejecutarse íntegramente en el cliente para herramientas de anotación, edición de imágenes o demos interactivas.
- Integración en aplicaciones de escritorio en C++ o C#: al ser un grafo ONNX estándar, se carga directamente en programas nativos sin dependencias de Python ni del framework de Ultralytics.
- Procesamiento en CPU para entornos sin GPU: la precisión fp32 y fp16 están pensadas para ejecutarse también en CPU (medidas en un Intel i7-8700K), útil en dispositivos edge o servidores sin acelerador.
- Sistemas de control de calidad industrial: la segmentación por instancia permite medir áreas, contar piezas o detectar defectos con máscaras precisas, con un coste de memoria inferior a 1 GB.
- Investigación y prototipado reproducible: el grafo fp32 sirve como referencia para validar exportaciones, comparar precisiones o reproducir resultados en entornos heterogéneos.

## Benchmarks y rendimiento

Los datos de rendimiento publicados en la model card se midieron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 252 MB | GPU, CPU, WebGPU, WASM | fidelidad a float32: referencia | 24,5 imagenes/s (GPU) | 935 MB |
| fp16 | 127 MB | GPU, CPU, WebGPU, WASM | vision coco-seg: fidelidad 99,86 % | 27,3 imagenes/s (GPU) | 617 MB |

No se han publicado resultados de benchmarks estándar (mAP, mask mAP, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 935 MB en fp32 y 617 MB en fp16 en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: medida en una RTX 4070 Ti (12 GB); por tamaño y consumo, cabe en cualquier GPU consumer con al menos 1-2 GB de VRAM libre.
- Cabe en GPU consumer: sí, en tarjetas como RTX 4070 Ti y similares; también se ha medido ejecución en CPU (Intel i7-8700K).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30 o superior para navegador (WebGPU o WASM), transformers.js.
- Latencia y throughput estimados: 24,5 imágenes/s en fp32 y 27,3 imágenes/s en fp16 en GPU (RTX 4070 Ti); no se publican cifras de latencia ni de rendimiento en CPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia, el propio repositorio menciona el checkpoint original `yolo26x-seg.pt` de Ultralytics como origen del grafo, pero no se ofrecen datos comparativos de parámetros, contexto, rendimiento ni licencia de alternativas.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft que afectan al uso comercial y a la distribución de software que incorpore el modelo; conviene revisar el cumplimiento antes de usarlo en producción.
- La model card advierte de que, en el import `onnxruntime-web` antiguo, algunos grafos fp16 dan salidas incorrectas; es necesario usar `onnxruntime-web/webgpu` 1.30 o superior para WebGPU.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de idioma, al no ser un modelo de lenguaje.
- No se especifican métricas de calidad absoluta (mAP, mask mAP) más allá de la fidelidad relativa al grafo fp32.
- El consumo de memoria depende del batch y del pool de memoria de ONNX Runtime; las cifras publicadas corresponden a carga ligera.
- No se dispone de información sobre la arquitectura interna, parámetros ni datos de entrenamiento, lo que limita la evaluación técnica en profundidad.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26x-seg-ONNX
- Checkpoint original de Ultralytics: https://github.com/ultralytics/assets/releases/latest/download/yolo26x-seg.pt
