# Younicorn/yolo26l-obb-ONNX

## Resumen

yolo26l-obb-ONNX es la exportación a ONNX del modelo `yolo26l-obb.pt` de Ultralytics, orientado a detección de objetos con cajas orientadas (*oriented bounding boxes*, OBB), una variante pensada para objetos rotados como vehículos aéreos, barcos o estructuras vistas desde imagen aérea o satelital. El repositorio lo publica el usuario Younicorn e incluye todas las precisiones disponibles en un solo paquete, con grafos `onnx/{component}_{precision}.onnx` y pesos externos `*.onnx_data` al lado, de modo que cualquier programa que use ONNX Runtime (Python, C++, C#, `transformers.js`) pueda cargarlos directamente.

El modelo se distribuye en dos precisiones, `fp32` (103 MB) y `fp16` (52 MB), con métricas medidas por el autor en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29. La relevancia actual radica en que ofrece una ruta de despliegue multiplataforma (GPU CUDA, CPU, WebGPU y WASM) sin dependencia del stack de PyTorch, lo que facilita la integración en aplicaciones de navegador o en entornos de inferencia ligeros.

El repositorio ocupa 0,2 GB, tiene 95 descargas y 0 likes en el momento de la consulta, y se publica bajo licencia AGPL-3.0, heredada del modelo original de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de deteccion (familia YOLO de Ultralytics, variante OBB para cajas orientadas); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | No disponible (el identificador "l" sugiere variante grande, pero no se publica el recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | `fp32` y `fp16` (las variantes que perdian calidad o no aportaban nada fueron eliminadas segun el autor) |
| Idiomas soportados | No disponible (modelo de deteccion visual; no hay idiomas en el sentido NLP) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Datos adicionales de despliegue:

| Precision | Tamano | Ejecuta en | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp32` | 103 MB | GPU, CPU, WebGPU, WASM | Referencia | 38,8 imagenes/s (GPU) | 537 MB |
| `fp16` | 52 MB | GPU, CPU, WebGPU, WASM | 1,000 (100,00 % en vision aerial-obb) | 35,5 imagenes/s (GPU) | 383 MB |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna ni el proceso de entrenamiento; se limita a indicar que los grafos ONNX se generan a partir de `yolo26l-obb.pt`, publicado en los releases de assets de Ultralytics. La variante OBB de la familia YOLO predice cajas delimitadoras orientadas (con ángulo de rotación) además de la clase y la confianza, lo que la hace adecuada para objetos no alineados con los ejes de la imagen.

No se dispone de información sobre el conjunto de entrenamiento, el número de tokens o imágenes, la composición del dataset, ni sobre si hubo etapas de ajuste fino o alineación. Tampoco se documentan innovaciones técnicas específicas más allá de la exportación a ONNX y de las precisiones publicadas. La fidelidad declarada de `fp16` respecto a `fp32` es de 1,000 (coseno de similitud sobre entradas reales), lo que indica una pérdida numérica despreciable en la práctica.

## Capacidades

- Detección de objetos con cajas orientadas (OBB) sobre imágenes, con salida de clase, confianza y geometría rotada de cada instancia.
- Ejecución en GPU con CUDA, en CPU, en navegador con WebGPU y en WASM mediante ONNX Runtime.
- Compatibilidad con `onnxruntime-web` 1.30 o superior para los proveedores WebGPU y WASM.
- Carga directa desde Python, C++, C# y `transformers.js` sin dependencias de PyTorch.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo, al tratarse de un modelo de visión.
- No se documenta un modo "thinking" ni etiquetas think; el modelo no es de lenguaje.

## Casos de uso

- Detección de vehículos y aviones en imágenes aéreas o satelitales: la variante OBB predice cajas rotadas, lo que permite delimitar objetos con orientación arbitraria sin perder precisión por el ajuste a ejes.
- Análisis de puertos y logística: detección de barcos, contenedores o grúas en imágenes de teledetección, aprovechando la salida orientada para estimar ángulos y ocupación.
- Aplicaciones web en el navegador: integración vía `onnxruntime-web` con WebGPU (1.30 o superior) o WASM para inferencia local sin servidor, útil en herramientas de anotación o previsualización.
- Pipelines de visión en producción sobre CPU: con `fp32` o `fp16` ejecutables en CPU, se puede desplegar en servidores sin GPU para tareas de moderación o inventario visual con requisitos moderados.
- Sistemas embebidos o de borde con ONNX Runtime: el tamaño de 52 MB en `fp16` y una huella de memoria de 383 MB permiten su inclusión en dispositivos con recursos limitados.
- Procesamiento por lotes de imágenes de dron: a 35-38 imágenes/s en GPU (RTX 4070 Ti), el modelo puede procesar secuencias de vídeo o conjuntos de capturas aéreas en tiempo casi real.
- Integración en aplicaciones de escritorio en C# o C++: la disponibilidad de grafos ONNX con pesos externos facilita el uso desde aplicaciones nativas mediante ONNX Runtime.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estándar (mAP, MMLU, HumanEval, GSM8K u otros). Los únicos datos de rendimiento son las mediciones de velocidad, memoria y fidelidad incluidas en la tabla de precisiones.

| Metrica | fp32 | fp16 |
|---|---|---|
| Velocidad (GPU, RTX 4070 Ti) | 38,8 imagenes/s | 35,5 imagenes/s |
| Memoria del proceso (carga ligera) | 537 MB | 383 MB |
| Fidelidad a fp32 (coseno) | Referencia | 1,000 |
| Calidad en vision aerial-obb | Referencia | 100,00 % de fidelidad |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se publica VRAM específica; la memoria del proceso medida es de 537 MB en `fp32` y 383 MB en `fp16` en carga ligera, con la advertencia de que un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: las pruebas se realizaron en una NVIDIA RTX 4070 Ti de 12 GB; no se especifican otras GPU validadas.
- Cabe en GPU de consumo: sí, según la medición del autor en una RTX 4070 Ti; no se documenta compatibilidad con GPU de gama inferior, aunque el tamaño del grafo (52-103 MB) sugiere que cabe en tarjetas con al menos varios GB de VRAM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), `onnxruntime-web` 1.30+ con WebGPU o WASM, y `transformers.js`; no se mencionan vLLM, llama.cpp, Ollama ni TGI por no ser aplicables a un modelo de visión.
- Latencia y throughput: 38,8 imágenes/s (fp32) y 35,5 imágenes/s (fp16) en GPU con CUDA; no se publican cifras para CPU, WebGPU o WASM.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El propio repositorio referencia `yolo26l-obb.pt` como origen, pero no se ofrecen datos de otros modelos de detección OBB (por ejemplo, variantes de la familia YOLO de otros tamaños o alternativas de detección rotada) que permitan una comparación cuantitativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26l-obb-ONNX | No disponible | No aplica (visión) | 38,8 img/s (fp32), 35,5 img/s (fp16) en RTX 4070 Ti | AGPL-3.0 | Hugging Face, 95 descargas |
| Alternativas OBB | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el código que integre el modelo; el uso comercial en productos propietarios requiere evaluar el cumplimiento legal o contactar con el titular de los derechos (Ultralytics).
- Sesgos conocidos: no se documentan sesgos específicos, pero al ser un modelo de detección visual hereda los sesgos y limitaciones del dataset de entrenamiento original, no publicado.
- Riesgo de alucinación: en detección de objetos se traduce en falsos positivos o cajas mal ajustadas; no se publica información sobre umbrales de confianza recomendados ni métricas mAP.
- Limitaciones de contexto o idioma: no aplica en el sentido de NLP; no se especifica el dominio visual cubierto más allá de la referencia al escenario "vision aerial-obb".
- Restricciones de producción: las mediciones de velocidad y memoria corresponden a un único entorno (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29) y a carga ligera; el rendimiento puede degradarse con lotes mayores o con el pool de memoria predeterminado.
- Compatibilidad WebGPU: con la importación estándar de `onnxruntime-web` (no la variante `/webgpu`), algunos grafos `fp16` producen salidas incorrectas; es necesario `onnxruntime-web` 1.30 o superior e importar `onnxruntime-web/webgpu`.
- Los detalles de arquitectura, parámetros y entrenamiento no están publicados, lo que dificulta auditar el modelo o reproducir las métricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/yolo26l-obb-ONNX
- Modelo original de Ultralytics: https://github.com/ultralytics/assets/releases/latest/download/yolo26l-obb.pt
