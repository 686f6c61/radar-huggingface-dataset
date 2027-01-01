# Younicorn/rtdetr-l-ONNX

## Resumen

RT-DETR-L en formato ONNX es un paquete de grafos ONNX del detector de objetos RT-DETR variante L, exportado por el usuario Younicorn a partir de los pesos oficiales publicados por Ultralytics. RT-DETR (Real-Time DEtection TRansformer) es una familia de detectores de objetos basados en transformer, sin NMS, que combinan la precisión propia de los modelos tipo DETR con velocidades de inferencia aptas para tiempo real. El repositorio empaqueta tres precisiones (fp32, fp16 e int16 con activaciones de 16 bits y pesos de 8 bits) junto con pesos externos en disco, de modo que cualquier runtime compatible con ONNX puede cargarlos sin conversiones adicionales.

El conjunto de grafos está destinado a despliegues multiplataforma: inferencia en GPU (CUDA), CPU, WebGPU y WASM desde el navegador con onnxruntime-web 1.30 o superior, y WebNN o NPU en el caso de int16. El repositorio ocupa aproximadamente 0,5 GB e incluye tanto el grafo de referencia en float32 como las variantes optimizadas. La licencia del paquete es AGPL-3.0, heredada de los pesos originales de Ultralytics, lo que condiciona su uso en productos cerrados.

No se documentan datos de arquitectura interna, número de parámetros ni composición del dataset de entrenamiento en la información proporcionada: el autor solo describe las precisiones exportadas y sus métricas de fidelidad respecto al grafo float32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETR (Real-Time DETR), detector basado en transformer sin NMS; exportado a ONNX |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (tarea de deteccion de objetos) |
| Tipos de cuantizacion | fp32, fp16 e int16 A16W8 (activaciones int16, pesos int8) |
| Idiomas soportados | No disponible (modelo de vision, sin capa linguistica) |
| Licencia | AGPL-3.0 (heredada de los pesos originales de Ultralytics) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tarea | object-detection |
| Tamano del repositorio | ~0,5 GB |
| Runtime probado | ONNX Runtime 1.29 (CUDA en GPU, CPU en CPU); onnxruntime-web >= 1.30 para WebGPU/WASM |

Tabla de precisiones publicada por el autor:

| Precision | Tamano del grafo | Dispositivos | Calidad (COCO-val) | Fidelidad vs fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| `fp32` | 131 MB | GPU, CPU, WebGPU, WASM | F1 65,35 % | referencia | 33,8 img/s (GPU) | 541 MB |
| `fp16` | 66 MB | GPU, CPU, WebGPU, WASM | F1 65,48 %; acuerdo 98,85 % | 0,991 | 34,5 img/s (GPU) | 393 MB |
| `int16` | 106 MB | NPU, CPU, WebNN, WASM | F1 65,20 %; acuerdo 98,49 % | 0,988 | No medido | No medido |

## Arquitectura y entrenamiento

El modelo corresponde a RT-DETR-L en su implementación oficial de Ultralytics: un detector basado en transformer que predice cajas y clases directamente sin necesidad de supresión de no máximos (NMS), a diferencia de las familias YOLO. El autor no documenta detalles del entrenamiento, del dataset ni del número de parámetros; la model card se limita a describir los grafos exportados y las precisiones. Las métricas de calidad del detector sobre COCO-val se incluyen en la tabla de precisiones (F1 de 65,35 % en fp32).

La exportación se realizó conservando un grafo float32 como referencia y generando a partir de él las variantes fp16 e int16. La variante int16 emplea activaciones int16 y pesos int8 (esquema A16W8), pensada para NPU, WebNN, CPU y WASM. El autor eliminó las variantes que perdían calidad o que no aportaban ganancias medibles, de modo que el repositorio solo contiene las tres precisiones listadas. Los pesos viven en ficheros externos junto al grafo, lo que permite cargar decodificadores fusionados o separados según convenga.

## Capacidades

- Detección de objetos sobre imágenes: predicción directa de cajas delimitadoras y clases sin paso NMS.
- Inferencia en múltiples backends: CUDA en GPU, CPU, WebGPU y WASM en navegador (con onnxruntime-web 1.30 o posterior), y WebNN/NPU en la variante int16.
- Ejecución en entornos con lenguajes diversos: cualquier programa que use ONNX Runtime (Python, C++, C#, transformers.js).
- Selección de precisión según presupuesto: fp32 como referencia, fp16 para GPU/WebGPU con la mitad de tamaño, int16 para CPU/NPU/WASM.
- Sin capacidades de texto, visión generativa, tool calling, agentes ni multilingüismo.

## Casos de uso

- Vigilancia y videovigilancia en servidor: cargando el grafo fp16 en GPU con ONNX Runtime (33,8 img/s en una RTX 4070 Ti) se puede procesar vídeo en tiempo real sin NMS, lo que reduce latencia de postprocesado.
- Detección en aplicaciones de navegador: el grafo fp16 o WASM funciona con onnxruntime-web 1.30 o posterior, permitiendo detección en cliente sin enviar imágenes al servidor.
- Despliegue en dispositivos embebidos con NPU: la variante int16 (A16W8) está pensada para NPU y WebNN, con 106 MB de grafo, adecuada para dispositivos con memoria contenida y aceleradores de cómputo.
- Sistemas de control de calidad industrial: con 33,8 img/s en GPU consumer y 393 MB de memoria en fp16, se puede integrar en líneas de inspección con hardware modesto (RTX 4070 o equivalentes).
- Procesado de imágenes en CPU en entornos sin GPU: la variante int16 o fp16 sobre CPU permite ejecutar detección en servidores sin acelerador, aunque el autor no documenta velocidad en CPU.
- Pipelines de análisis de imágenes en aplicaciones de escritorio multiplataforma: ONNX Runtime ofrece bindings en Python, C++, C# y JavaScript, lo que permite reutilizar el mismo grafo en frontend y backend.
- Evaluación y prototipado académico: el grafo fp32 de 131 MB sirve como referencia de fidelidad para comparar cuantizaciones o exportaciones propias.

## Benchmarks y rendimiento

El autor publica métricas de calidad y velocidad medidas en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 (CUDA) y en un Intel i7-8700K (CPU, solo para las precisiones en CPU):

| Precision | F1 COCO-val | Acuerdo con fp32 | Fidelidad coseno | Velocidad GPU | Memoria proceso |
|---|---|---|---|---|---|
| fp32 | 65,35 % | — | 1,000 | 33,8 img/s | 541 MB |
| fp16 | 65,48 % | 98,85 % | 0,991 | 34,5 img/s | 393 MB |
| int16 | 65,20 % | 98,49 % | 0,988 | No medido | No medido |

No se publican resultados de benchmarks adicionales (por ejemplo, mAP detallada, latencias en CPU o en WebGPU) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: el proceso ronda 541 MB en fp32 y 393 MB en fp16 sobre GPU (según medición del autor con carga ligera); el grafo int16 ocupa 106 MB.
- GPU probada: NVIDIA RTX 4070 Ti (12 GB) con CUDA y ONNX Runtime 1.29; el modelo cabe sobradamente en GPU consumer de gama media.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y al menos ~1 GB de VRAM libre; no se documentan pruebas con A100, H100 ni otras tarjetas.
- Cabe en GPU consumer: sí, en tarjetas con al menos ~1 GB de VRAM (fp32 y fp16), incluida la RTX 4070 Ti usada como referencia.
- CPU: se probó en Intel i7-8700K para las precisiones destinadas a CPU; no se publican cifras de velocidad.
- WebGPU y WASM: requiere onnxruntime-web 1.30 o posterior y el import `onnxruntime-web/webgpu`; el import antiguo `onnxruntime-web` puede producir salidas erróneas con algunos grafos fp16.
- Despliegue: cualquier runtime compatible con ONNX (ONNX Runtime nativo, onnxruntime-web, transformers.js que lo envuelve); no se mencionan integraciones específicas con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de detección.
- Latencia/throughput conocidos: 33,8 img/s en fp32 y 34,5 img/s en fp16 sobre RTX 4070 Ti.

## Comparativa con modelos similares

No se documentan en la información proporcionada modelos comparables concretos (por ejemplo otras variantes de RT-DETR o YOLO) con los que el autor haga comparaciones. Los datos disponibles se limitan a las precisiones dentro del propio repositorio:

| Modelo / precision | Tamaño | Dispositivos | Calidad | Licencia |
|---|---|---|---|---|
| RT-DETR-L fp32 (este repo) | 131 MB | GPU, CPU, WebGPU, WASM | F1 65,35 % | AGPL-3.0 |
| RT-DETR-L fp16 (este repo) | 66 MB | GPU, CPU, WebGPU, WASM | F1 65,48 % | AGPL-3.0 |
| RT-DETR-L int16 (este repo) | 106 MB | NPU, CPU, WebNN, WASM | F1 65,20 % | AGPL-3.0 |
| RT-DETR-L Ultralytics (.pt) | No disponible | Python/Ultralytics | No disponible | AGPL-3.0 |

No disponible para otros comparables externos.

## Limitaciones y advertencias

- Licencia AGPL-3.0: obliga a publicar el código fuente de las aplicaciones que integren el modelo distribuido o expuesto por red; puede no ser compatible con productos propietarios cerrados.
- El repo solo exporta el grafo; no documenta el entrenamiento, la arquitectura interna, el número de parámetros ni el dataset, por lo que no se puede evaluar el origen de los datos y sus posibles sesgos.
- Es un detector de objetos: carece de capacidades generativas, de razonamiento, tool calling o multilingüismo.
- El grafo int16 no tiene velocidad ni memoria medidas por el autor, lo que dificulta prever su rendimiento en producción.
- En navegador, el uso del import antiguo `onnxruntime-web` puede producir salidas incorrectas con algunos grafos fp16; se requiere onnxruntime-web 1.30 o posterior con `executionProviders: ["webgpu"]` y el import `onnxruntime-web/webgpu`.
- La fidelidad de las cuantizaciones fp16 (0,991) e int16 (0,988) respecto a fp32 implica pequeñas diferencias de detección; pueden aparecer desviaciones puntuales en cajas o clases en casos límite.
- La memoria indicada (541 MB / 393 MB) corresponde a una carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.
- No se documentan advertencias de sesgos específicos distintos de los inherentes a los datos de entrenamiento del modelo original.

## Enlaces

- Repositorio: https://huggingface.co/Younicorn/rtdetr-l-ONNX
- Pesos originales de Ultralytics: https://github.com/ultralytics/assets/releases/latest/download/rtdetr-l.pt
- ONNX Runtime Web (referencia para WebGPU/WASM en navegador): https://www.npmjs.com/package/onnxruntime-web
