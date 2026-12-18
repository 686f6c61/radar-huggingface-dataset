# Younicorn/yolo26n-obb-ONNX

## Resumen

Younicorn/yolo26n-obb-ONNX es un repositorio que publica los grafos ONNX del modelo Ultralytics yolo26n-obb (variante "n" reducida, tarea de deteccion de objetos orientados, OBB). El autor es Younicorn, que actua como empaquetador del modelo original de Ultralytics; no desarrolla la red neuronal, sino que la exporta a formato ONNX para su uso en cualquier runtime compatible (ONNX Runtime en Python, C++, C#, o en navegador via onnxruntime-web). El repositorio incluye dos precisiones, fp32 y fp16, con pesos externos en ficheros `*.onnx_data` junto a cada grafo.

El modelo resuelve deteccion de objetos con cajas delimitadoras orientadas (oriented bounding boxes), util en escenarios donde los objetos aparecen rotados (imagenes aereas, satelitales, documentos, industrial). Su relevancia practica radica en la portabilidad del formato ONNX: permite ejecucion en GPU, CPU, WebGPU y WASM sin depender del stack de PyTorch. El repositorio ocupa 0.0 GB segun los metadatos, es de diciembre de 2026 y cuenta con 86 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de deteccion Ultralytics yolo26n-obb, familia YOLO; detalles de capas no publicados en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32 y fp16 (grafos ONNX con pesos externos `*.onnx_data`) |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (grafo `.onnx` + pesos externos `.onnx_data`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento del modelo original. Se indica unicamente que los grafos ONNX se generan a partir del fichero `yolo26n-obb.pt` publicado en las releases de Ultralytics, y que la variante "n" corresponde al tamano reducido de la familia yolo26. La tarea es deteccion de objetos orientados (OBB), es decir, prediccion de cajas rotadas en lugar de cajas alineadas a los ejes.

No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de aumento de datos, ni si hubo etapas de ajuste fino. Tampoco se documentan innovaciones tecnicas especificas de la arquitectura. La unica informacion tecnica adicional es operativa: los grafos se exportan con pesos externos y se validan con ONNX Runtime 1.29, y para WebGPU se requiere onnxruntime-web 1.30 o superior (la importacion `onnxruntime-web/webgpu`); con la importacion `onnxruntime-web` clasica algunos grafos fp16 producen salidas incorrectas.

## Capacidades

- Deteccion de objetos con cajas delimitadoras orientadas (OBB) sobre imagenes.
- Inferencia en GPU (CUDA), CPU, WebGPU y WASM mediante ONNX Runtime.
- Ejecucion en navegador con onnxruntime-web 1.30+ usando el proveedor WebGPU.
- Integracion en programas Python, C++, C# y transformers.js sin dependencia de PyTorch.
- Dos niveles de precision: fp32 (referencia) y fp16 (menor tamano, fidelidad del 92.63 % respecto a fp32 en la tarea "vision aerial-obb").
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Deteccion de objetos en imagenes aereas o satelitales: la tarea OBB permite localizar vehiculos, barcos o edificios con orientacion arbitraria, algo que las cajas axis-aligned no representan bien. El grafo fp16 (6 MB) es adecuado para despliegue en dispositivos con recursos limitados.
- Inspeccion industrial en linea de produccion: ejecutar el grafo ONNX en C++ o C# con ONNX Runtime sobre CPU o GPU permite integrar la deteccion en sistemas de control ya existentes sin anadir el stack de PyTorch.
- Analisis de documentos escaneados: la deteccion orientada sirve para localizar regiones de texto o sellos rotados; el modelo fp32 (10 MB) ofrece la referencia de maxima fidelidad.
- Aplicaciones web en el navegador: con onnxruntime-web 1.30+ y el proveedor WebGPU, el modelo puede ejecutarse en cliente sin servidor, util para herramientas de anotacion o previsualizacion.
- Prototipado rapido de pipelines de vision: al ser un ONNX autocontenido con pesos externos, se carga directamente en cualquier runtime y facilita pruebas de concepto y comparativas de precision (fp32 frente a fp16).
- Despliegue en dispositivos edge con memoria limitada: el grafo fp16 ocupa 6 MB y el proceso completo ronda los 313 MB de memoria en carga ligera, lo que permite ejecutarlo en equipos modestos.
- Benchmarking de fidelidad de cuantizacion: el repositorio publica la similitud coseno de fp16 frente a fp32 (92.63 % en aerial-obb), lo que lo hace util como caso de estudio para evaluar perdida de calidad al reducir precision.

## Benchmarks y rendimiento

La model card no incluye benchmarks clasicos (MMLU, HumanEval, GSM8K, etc.), ya que no es un modelo de lenguaje. Los unicos datos de rendimiento publicados son mediciones de inferencia y fidelidad realizadas por el autor en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Fidelidad (coseno vs fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 10 MB | GPU, CPU, WebGPU, WASM | referencia | 46.0 imagenes/s (GPU) | 283 MB |
| fp16 | 6 MB | GPU, CPU, WebGPU, WASM | 92.63 % (vision aerial-obb) | 45.6 imagenes/s (GPU) | 313 MB |

Notas del autor: la memoria corresponde a la carga ligera del proceso; un batch mayor o el pool de memoria por defecto de ONNX Runtime consumen mas. El tamano es lo que carga un programa (un decoder combinado o su par dividido, no ambos). Las celdas vacias de velocidad o memoria no se midieron en las condiciones de esa precision.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica un requisito minimo de VRAM; las mediciones se hicieron en una RTX 4070 Ti de 12 GB. El consumo de memoria del proceso en carga ligera es de 283 MB (fp32) y 313 MB (fp16).
- GPU recomendadas: cualquier GPU compatible con CUDA para ONNX Runtime; el autor midio en RTX 4070 Ti. No se documentan pruebas en A100, H100 ni otras GPU.
- Cabe en GPU consumer: si, los grafos son de 6-10 MB y el proceso ronda los 300 MB de memoria, por lo que caben en practicamente cualquier GPU consumer moderna con CUDA.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web (WebGPU y WASM, version 1.30+ para WebGPU), transformers.js. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision ONNX).
- Latencia y throughput: 46.0 imagenes/s en GPU para fp32 y 45.6 imagenes/s en GPU para fp16, medidos en RTX 4070 Ti con ONNX Runtime 1.29. No se publican cifras de CPU ni de WebGPU/WASM.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia estructural, el modelo pertenece a la familia Ultralytics yolo26 en su variante "n" y tarea OBB, pero no se aportan cifras de otros modelos (por ejemplo, variantes "s", "m" o "l" de la misma familia, ni modelos OBB de otras librerias) que permitan una comparacion cuantitativa. Los unicos datos comparables dentro del propio repositorio son fp32 frente a fp16 (ver tabla de benchmarks).

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso en productos o servicios en red puede requerir la publicacion del codigo fuente. Es una restriccion importante para uso comercial propietario.
- Modelo de vision: no procesa texto, no tiene capacidades de lenguaje, razonamiento ni tool calling; no debe evaluarse con benchmarks de LLM.
- La model card no documenta sesgos, dominio de entrenamiento, composicion del dataset ni tasas de error por clase; el riesgo de falsos positivos o negativos en dominios distintos al de entrenamiento no esta cuantificado.
- La fidelidad de fp16 frente a fp32 es del 92.63 % en la tarea "vision aerial-obb"; en otros dominios la perdida de calidad puede ser distinta y no se ha medido.
- En navegador, la importacion clasica `onnxruntime-web` puede producir salidas incorrectas con algunos grafos fp16; es obligatorio usar `onnxruntime-web/webgpu` 1.30+ para el proveedor WebGPU.
- Los pesos externos (`*.onnx_data`) deben acompanar al grafo `.onnx`; cargar solo el fichero `.onnx` sin los datos fallara.
- El repositorio tiene 0 likes y 86 descargas en el momento de la consulta; no hay evidencia de validacion comunitaria amplia.
- No se publican resultados de benchmarks estandar ni comparativas con modelos alternativos, lo que dificulta evaluar su rendimiento relativo.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26n-obb-ONNX
- Pesos originales (Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/yolo26n-obb.pt
- Repositorio Ultralytics: https://github.com/ultralytics/assets
- ONNX Runtime: https://onnxruntime.ai/
- onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
