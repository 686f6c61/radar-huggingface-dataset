# Younicorn/yolo26l-cls-ONNX

## Resumen

yolo26l-cls-ONNX es una exportación a formato ONNX del modelo YOLO26L de clasificación de imágenes, publicado por el usuario Younicorn en Hugging Face. El repositorio empaqueta los grafos ONNX en varias precisiones (fp32 y fp16) junto con sus pesos externos, de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlos directamente sin necesidad de la librería original de Ultralytics. El modelo resuelve tareas de clasificación de imágenes y está pensado para despliegues ligeros en GPU, CPU y navegador (WebGPU y WASM).

La relevancia de esta ficha radica en que ofrece un artefacto listo para producción con dos precisiones verificadas por el autor, con métricas de fidelidad respecto al grafo fp32 de referencia y con tamaños muy reducidos (57 MB en fp32 y 28 MB en fp16). El repositorio ocupa 0,1 GB y se publicó en diciembre de 2026. No se dispone de información sobre arquitectura interna, número de parámetros, contexto ni idiomas, ya que la model card no los detalla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de clasificación de imágenes exportado a ONNX; origen: yolo26l-cls.pt de Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | fp32 y fp16 |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (*.onnx_data) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo en la información disponible. El artefacto es una exportación a ONNX del checkpoint `yolo26l-cls.pt` distribuido en los assets de Ultralytics, con el grafo dividido en variantes de precisión fp32 y fp16. Cada variante se publica como `onnx/{component}_{precision}.onnx` junto con sus pesos externos `*.onnx_data`.

El autor indica que las variantes que perdían calidad o no aportaban ganancias fueron eliminadas, y que el grafo fp32 se publica como referencia para construir las demás. No se detallan datos de entrenamiento, número de tokens, composición del dataset ni si hubo ajuste fino con RLHF o DPO, ya que no se trata de un modelo de lenguaje.

## Capacidades

- Clasificación de imágenes: el pipeline declarado es `image-classification`.
- Inferencia en múltiples precisiones: fp32 y fp16, con fidelidad medida respecto al grafo fp32 de referencia.
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecución en navegador mediante onnxruntime-web 1.30 o posterior, con proveedores WebGPU y WASM.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Clasificación de imágenes en servidor con GPU: cargando el grafo fp16 (28 MB) en ONNX Runtime con CUDA se obtienen 101,6 imágenes/s en una RTX 4070 Ti, adecuado para pipelines de etiquetado masivo.
- Clasificación en CPU de bajo coste: el grafo fp32 (57 MB) se ejecuta en CPU con ONNX Runtime, útil para entornos sin GPU donde el throughput no es crítico.
- Inferencia en navegador con WebGPU: usando onnxruntime-web 1.30 o posterior con `executionProviders: ["webgpu"]`, el modelo puede clasificar imágenes en el cliente sin enviar datos al servidor.
- Inferencia en navegador con WASM: alternativa cuando WebGPU no está disponible, con el mismo grafo fp32 o fp16.
- Integración en aplicaciones C++ o C#: al ser ONNX estándar, se puede incrustar en aplicaciones de escritorio o sistemas embebidos con ONNX Runtime.
- Prototipado rápido en Python con transformers.js u ONNX Runtime: permite evaluar el modelo sin instalar la librería de Ultralytics.
- Filtrado previo en pipelines de visión: usar la clasificación como etapa de criba antes de un detector más pesado, reduciendo el cómputo total.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad, velocidad y memoria medidas en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Fidelidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 57 MB | GPU, CPU, WebGPU, WASM | referencia (float32) | 89,6 imagenes/s (GPU) | 445 MB |
| fp16 | 28 MB | GPU, CPU, WebGPU, WASM | vision coco-cls: 100,00 % | 101,6 imagenes/s (GPU) | 315 MB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: 445 MB de memoria de proceso en fp32 y 315 MB en fp16 con carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: el autor midió en una NVIDIA RTX 4070 Ti (12 GB); cualquier GPU con soporte CUDA para ONNX Runtime es apta.
- Cabe en GPU de consumo: sí, con amplio margen, dado el tamaño reducido de los grafos (57 MB y 28 MB).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30 o posterior (WebGPU y WASM), transformers.js.
- Latencia y throughput: 89,6 imágenes/s en fp32 y 101,6 imágenes/s en fp16 en GPU (RTX 4070 Ti); no se han publicado cifras de CPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia cualitativa, el propio repositorio indica que el modelo deriva del checkpoint `yolo26l-cls.pt` de Ultralytics, pero no se aportan datos de otros modelos de clasificación para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso en productos propietarios o servicios en red requiere revisión legal cuidadosa.
- No se documentan sesgos conocidos ni riesgos de alucinación, al no ser un modelo de lenguaje.
- No se especifican limitaciones de idioma ni de contexto, ya que el modelo es de visión.
- La fidelidad de fp16 se midió únicamente en "vision coco-cls"; no se garantiza el mismo comportamiento en otros dominios de imagen.
- En navegador, el import `onnxruntime-web` antiguo puede producir salidas incorrectas con algunos grafos fp16; se requiere onnxruntime-web 1.30 o posterior con `onnxruntime-web/webgpu` para WebGPU.
- El consumo de memoria depende del batch y del pool de memoria de ONNX Runtime; las cifras publicadas corresponden a carga ligera.
- No se han publicado datos de arquitectura, parámetros ni entrenamiento, lo que limita la evaluación técnica independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26l-cls-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/yolo26l-cls.pt
