# Younicorn/yolo26s-cls-ONNX

## Resumen

Younicorn/yolo26s-cls-ONNX es un repositorio de grafos ONNX derivados del modelo de clasificación de imágenes YOLO26s-cls de Ultralytics, publicado por el usuario Younicorn. No es un modelo de lenguaje ni un modelo de nueva creación: se trata de una conversión a formato ONNX del checkpoint oficial `yolo26s-cls.pt`, ofreciendo dos precisiones (fp16 y fp32) en un único repositorio con pesos externos.

El problema que resuelve es el de disponer del modelo de clasificación YOLO26s en un formato portable (ONNX) cargable directamente desde cualquier runtime compatible: Python, C++, C#, transformers.js, WebGPU, WASM, etc. El repositorio agrupa todas las precisiones bajo la convención `onnx/{component}_{precision}.onnx`, con los datos de pesos externos en archivos `*.onnx_data` adyacentes.

Es relevante para desarrolladores que necesitan desplegar clasificación de imágenes en entornos sin PyTorch, con opciones de cuantización fp16 (14 MB) y fp32 (27 MB) y métricas de fidelidad y rendimiento medidas por el autor. No se proporcionan datos de arquitectura interna, parámetros ni longitud de contexto, ya que no es un modelo de secuencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de clasificación de imágenes YOLO26s-cls convertido a ONNX) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de visión) |
| Tipos de cuantización | fp16, fp32 |
| Idiomas soportados | no disponible (no aplica: modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos `*.onnx_data` |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base YOLO26s-cls ni su proceso de entrenamiento: no se indica número de parámetros, capas, datos de entrenamiento, tokens de imagen ni técnicas de regularización. Lo único que se describe es el proceso de conversión a ONNX y las dos precisiones publicadas:

- `fp16`: pesos y cómputo en float16, tamaño de 14 MB.
- `fp32`: pesos y cómputo en float32, tamaño de 27 MB, referencia de fidelidad.

El autor indica que las variantes que perdían calidad o no aportaban nada fueron eliminadas, y que el grafo float32 se publica como referencia a partir del cual se construyen las demás. Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29.

## Capacidades

- Clasificación de imágenes: el modelo base es YOLO26s-cls, orientado a clasificación de imagen completa.
- Ejecución en múltiples runtimes ONNX: Python, C++, C#, transformers.js, WebGPU y WASM.
- Inferencia en GPU (CUDA) y CPU.
- Dos precisiones seleccionables según el compromiso calidad/rendimiento/memoria.
- No se documentan capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso, visión generativa, audio ni multilingüismo.

## Casos de uso

- Clasificación de imágenes en producción sin dependencia de PyTorch: cargar el grafo ONNX fp16 (14 MB) en un servicio C++ o C# con ONNX Runtime para clasificar imágenes en tiempo real, aprovechando el rendimiento medido de 167,4 imágenes/s en GPU.
- Despliegue en navegador: usar la variante fp16 con WebGPU o WASM para clasificación de imágenes en cliente, sin backend, gracias a la compatibilidad declarada con transformers.js y WebGPU.
- Servicios de moderación de contenido por categoría: integrar el modelo en un pipeline de clasificación previa para etiquetar imágenes entrantes antes de un filtro más costoso.
- Clasificación en dispositivos de borde con CPU: emplear fp16 en CPU (compatible según la tabla) cuando no hay GPU disponible, con un consumo de memoria del proceso de 267 MB en carga ligera.
- Prototipado rápido en Python: cargar el grafo fp32 (27 MB) como referencia de fidelidad para validar resultados antes de pasar a fp16 en producción.
- Integración en pipelines de visión existentes: sustituir el checkpoint `.pt` por el grafo ONNX en un sistema que ya use ONNX Runtime para otros modelos, unificando el runtime de inferencia.
- Evaluación comparativa de precisión: usar el par fp16/fp32 para medir la pérdida de fidelidad (99,50 % de similitud coseno en fp16 respecto a float32 en coco-cls) y decidir la precisión adecuada.

## Benchmarks y rendimiento

Datos proporcionados por el autor, medidos en NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29:

| Precisión | Tamaño | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 14 MB | GPU, CPU, WebGPU, WASM | visión coco-cls: fidelidad 99,50 % | 167,4 imágenes/s (GPU) | 267 MB |
| fp32 | 27 MB | GPU, CPU, WebGPU, WASM | fidelidad a float32: referencia | 162,0 imágenes/s (GPU) | 303 MB |

La fidelidad se define como la similitud coseno de las salidas respecto al grafo float32 sobre entradas reales (1 = idéntico). La memoria corresponde al proceso en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime consumen más. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque no aplican a un modelo de clasificación de imágenes.

## Requisitos de hardware

- VRAM estimada: no se publica VRAM específica; la memoria del proceso en carga ligera es de 267 MB (fp16) y 303 MB (fp32).
- GPU recomendadas: el autor midió en una NVIDIA RTX 4070 Ti (12 GB); no se especifican otras GPU recomendadas.
- Cabe en GPU de consumo: sí, con 267-303 MB de memoria de proceso en carga ligera, es apto para GPU de consumo e incluso CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, WASM. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput: 167,4 imágenes/s en GPU para fp16 y 162,0 imágenes/s en GPU para fp32; no se proporcionan cifras de latencia ni de rendimiento en CPU.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (clasificación de imágenes YOLO en ONNX) con datos que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en servicios en red requiere analizar el cumplimiento de la licencia.
- No se documentan sesgos del modelo base ni riesgos de alucinación (no es un modelo generativo).
- No se especifican limitaciones de idioma ni de contexto (no aplican).
- No se publican datos de arquitectura, parámetros ni dataset de entrenamiento del modelo base.
- Las métricas de velocidad y memoria son mediciones del autor en un hardware concreto (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29) y pueden variar en otros entornos.
- La memoria reportada es en carga ligera; batches mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- El tamaño del repositorio figura como 0.0 GB en los metadatos, lo que puede reflejar un cálculo incompleto de los pesos externos.
- No se indica el pipeline de la tarea en los metadatos de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26s-cls-ONNX
- Checkpoint base (Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/yolo26s-cls.pt
