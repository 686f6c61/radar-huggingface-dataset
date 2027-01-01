# Younicorn/yolo26n-ONNX

## Resumen

yolo26n-ONNX es una conversión a formato ONNX del modelo de detección de objetos yolo26n de Ultralytics, publicada por el usuario Younicorn en Hugging Face. El repositorio agrupa en un único espacio los grafos ONNX de distintas precisiones numéricas, de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlos directamente, tanto en servidor como en navegador mediante WebGPU o WASM.

El modelo resuelve la tarea de detección de objetos sobre imágenes (pipeline `object-detection`) con un tamaño muy reducido: el grafo fp32 ocupa 10 MB y el fp16 unos 5 MB. Es relevante porque facilita el despliegue de un detector ligero en entornos de producción heterogéneos sin necesidad de framework de origen (PyTorch), con precisión documentada y fidelidad numérica verificada frente al grafo de referencia en float32.

La información disponible no detalla arquitectura interna, número de parámetros ni datos de entrenamiento del modelo original; los apartados correspondientes se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (grafo ONNX de un detector YOLO de la familia yolo26n) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp32 y fp16 (variantes con pérdida de calidad o sin ganancia fueron retiradas) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); ruta `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna del modelo original, el número de parámetros, los datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. El repositorio contiene únicamente los grafos ONNX exportados (uno por precisión y componente) junto con sus pesos externos, pensados para ser ejecutados por ONNX Runtime.

Sí se documenta el proceso de conversión y validación: el grafo fp32 actúa como referencia y de él se derivan las demás precisiones. La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = idénticas). Se midieron dos precisiones, fp32 y fp16, y se descartaron las variantes que perdían calidad o no aportaban ventaja, por lo que el repositorio no incluye, por ejemplo, una cuantización int8.

## Capacidades

- Detección de objetos en imágenes (pipeline `object-detection`).
- Ejecución multiplataforma vía ONNX Runtime en Python, C++, C# y transformers.js.
- Ejecución en navegador mediante WebGPU y WASM, requiriendo onnxruntime-web 1.30 o superior para WebGPU.
- Dos precisiones disponibles: fp32 (referencia) y fp16 (menor tamaño, fidelidad 1.000 respecto a fp32).
- No se documentan capacidades de generación de texto, razonamiento, tool calling, agentes ni multilingüismo.

## Casos de uso

- Detección de objetos en navegador: los grafos fp16 (5 MB) pueden ejecutarse con WebGPU o WASM desde onnxruntime-web 1.30+, lo que permite añadir detección visual a aplicaciones web sin backend.
- Servicio de inferencia ligero en servidor: con 10 MB en fp32 y 283 MB de memoria de proceso en carga ligera, el modelo encaja en contenedores pequeños y servicios con ONNX Runtime con CUDA sobre GPU modestas.
- Procesado en dispositivos de borde (edge): el tamaño reducido del grafo permite desplegarlo en hardware con pocos recursos donde no cabe un detector de mayor tamaño.
- Integración en aplicaciones C++ o C#: al ser ONNX estándar, se puede cargar directamente desde aplicaciones de escritorio o sistemas industriales sin dependencias de PyTorch.
- Pipelines de visión en tiempo real en CPU: el repo documenta ejecución en CPU para las precisiones destinadas a ella, útil en entornos sin GPU.
- Validación de modelos previa a producción: sirve como referencia para comparar fidelidad y velocidad entre fp32 y fp16 antes de elegir la precisión de despliegue.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Calidad | Fidelidad (vs fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 10 MB | coco-val: F1 64.02 % | referencia | 44.5 imagenes/s (GPU) | 283 MB |
| fp16 | 5 MB | coco-val: F1 64.76 %; coco-val-agreement: agreement 89.95 % | 1.000 | 38.8 imagenes/s (GPU) | 313 MB |

Notas: la velocidad y el uso de memoria se midieron en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más. El tamaño indicado corresponde a lo que carga un programa (el decoder fusionado o su par separado, no ambos).

## Requisitos de hardware

- VRAM y memoria: consumo de proceso de unos 283 MB en fp32 y 313 MB en fp16 medidos en carga ligera sobre RTX 4070 Ti; el uso crece con el tamaño de lote y el pool de memoria de ONNX Runtime.
- GPU: el repo solo documenta mediciones en una RTX 4070 Ti (12 GB); no se enumeran otras GPU recomendadas, aunque por tamaño (5–10 MB de pesos) cabe en cualquier GPU consumer capaz de ejecutar CUDA.
- CPU y navegador: se documenta ejecución en CPU (Intel i7-8700K) para las precisiones destinadas a ella, además de WebGPU y WASM en navegador.
- Despliegue: ONNX Runtime (Python, C++, C#, transformers.js, onnxruntime-web 1.30+ para WebGPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: 44.5 imágenes/s en GPU con fp32 y 38.8 imágenes/s con fp16 (RTX 4070 Ti, carga ligera).

## Comparativa con modelos similares

No se proporcionan datos de otros modelos comparables en la información disponible, por lo que no es posible construir una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26n-ONNX (fp32/fp16) | no disponible | no aplica | coco-val F1 64.02 % / 64.76 %; 44.5 / 38.8 imagenes/s en RTX 4070 Ti | AGPL-3.0 | Hugging Face, ONNX |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no detalla sesgos, tasa de alucinación ni comportamiento en dominios fuera del conjunto coco-val medido; los resultados F1 (~64 %) implican unos 36 puntos de error frente al 100 %, por lo que no es adecuado para aplicaciones críticas sin validación adicional.
- Las mediciones se hicieron sobre un único hardware (RTX 4070 Ti, i7-8700K) y con ONNX Runtime 1.29; el rendimiento en otros equipos puede diferir.
- En navegador, el import `onnxruntime-web` clásico mantiene el proveedor WebGPU antiguo, con el que algunos grafos fp16 dan salidas incorrectas; es necesario usar `onnxruntime-web/webgpu` 1.30 o superior con `executionProviders: ["webgpu"]`.
- La licencia AGPL-3.0 es copyleft fuerte: el uso en productos o servicios en red puede obligar a distribuir el código fuente derivado; conviene revisar la implicación legal antes de uso comercial cerrado.
- El repositorio no documenta número de parámetros, arquitectura interna ni datos de entrenamiento del modelo original, lo que dificulta evaluar su idoneidad más allá de los resultados medidos.
- Los pesos externos (`*.onnx_data`) deben acompañar al grafo ONNX; no son ficheros autocontenidos.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26n-ONNX
- Modelo original (UItralytics assets): https://github.com/ultralytics/assets/releases/latest/download/yolo26n.pt
- ONNX Runtime: https://onnxruntime.ai/
- onnxruntime-web (npm): https://www.npmjs.com/package/onnxruntime-web
