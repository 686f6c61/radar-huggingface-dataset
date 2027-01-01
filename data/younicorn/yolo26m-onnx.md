# Younicorn/yolo26m-ONNX

## Resumen

YOLO26m-ONNX es la exportación a formato ONNX del modelo de detección de objetos yolo26m publicada por el usuario Younicorn en Hugging Face. El modelo original procede del repositorio de assets de Ultralytics, que distribuye el artefacto `yolo26m.pt` con licencia AGPL-3.0. El repositorio agrupa en un mismo lugar las distintas precisiones del grafo en la ruta `onnx/{component}_{precision}.onnx`, junto con los pesos externos (`*.onnx_data`) que las acompañan.

El problema que resuelve es el de la portabilidad: al estar en ONNX, cualquier programa de ONNX Runtime (Python, C++, C#, o transformers.js en navegador) puede cargar los grafos sin depender del ecosistema PyTorch de Ultralytics. Está pensado para despliegues en producción donde se prioriza una inferencia ligera y multiplataforma.

El repositorio ocupa 0,1 GB e incluye dos precisiones activas, fp32 (82 MB) y fp16 (41 MB), con métricas medidas en una RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29. No se proporcionan ficha técnica con arquitectura detallada ni datos de entrenamiento en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos YOLO (familia yolo26m de Ultralytics); detalles internos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32 y fp16 (variantes que no aportaban calidad o no mejoraban prestaciones fueron retiradas) |
| Idiomas soportados | No disponible (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (grafo principal + pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo más allá de que se trata de un detector YOLO de la familia yolo26m del repositorio de assets de Ultralytics. El repositorio redistribuye los grafos ONNX derivados del archivo `yolo26m.pt` original; no se documentan datos de entrenamiento, composición del dataset, técnicas de ajuste (RLHF/DPO no aplican a un detector), ni innovaciones concretas del modelo base.

Lo que sí se documenta es la conversión a ONNX: se publican el grafo de referencia en fp32 (pesos y cómputo en float32) y una variante en fp16 (pesos y cómputo en float16). La fidelidad se mide como similitud coseno frente a las salidas del grafo fp32 sobre entradas reales, con valor 1.000 para fp16.

## Capacidades

- Detección de objetos en imágenes (tarea declarada: `object-detection`).
- Ejecución multiplataforma vía ONNX Runtime en Python, C++, C# y transformers.js.
- Ejecución en navegador mediante WebGPU y WASM con onnxruntime-web 1.30 o superior.
- Inferencia en GPU (CUDA) y en CPU para las precisiones habilitadas para ello.
- No se documentan tool calling, agentes, capacidades multilingües ni modos de razonamiento, por ser un modelo de visión.

## Casos de uso

- Detección de objetos en aplicaciones de navegador: cargando el grafo fp16 con onnxruntime-web (`executionProviders: ["webgpu"]`) desde la versión 1.30, se puede ejecutar detección directamente en el cliente sin backend, aprovechando que el modelo pesa 41 MB en fp16.
- Pipelines de visión en producción con integración en C++ o C#: los grafos ONNX se cargan directamente desde ONNX Runtime en aplicaciones de escritorio o embebidos, evitando la dependencia de PyTorch.
- Control de calidad industrial en línea de producción: el modelo fp32 ofrece una precisión de detección medida en COCO-val con f1 de 73,14 % a 47,6 imágenes/s en GPU (RTX 4070 Ti), adecuada para inspección en tiempo real.
- Vigilancia y conteo de personas u objetos en vídeo: al procesar entre 37 y 48 imágenes por segundo en GPU, soporta flujos de vídeo en tiempo real con carga de memoria moderada (385 MB en fp16).
- Prototipado rápido en entornos sin GPU: la versión fp16 o fp32 puede ejecutarse en CPU con ONNX Runtime, permitiendo validar el modelo antes de desplegar en acelerador.
- Despliegue en dispositivos de borde con restricciones de memoria: la variante fp16 ocupa 41 MB de pesos y 385 MB de memoria en carga ligera, compatible con plataformas con presupuesto de memoria acotado.
- Inferencia en web progresiva (PWA) con WASM como respaldo: cuando WebGPU no está disponible, WASM permite ejecutar el grafo desde el mismo import de onnxruntime-web.

## Benchmarks y rendimiento

Métricas publicadas por el autor, medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precisión | Tamaño | Ejecución | Calidad (COCO-val) | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp32 | 82 MB | GPU, CPU, WebGPU, WASM | detection f1 73,14 % | referencia | 47,6 imágenes/s (GPU) | 557 MB |
| fp16 | 41 MB | GPU, CPU, WebGPU, WASM | detection f1 74,58 % · coco-val-agreement 92,70 % | 1.000 | 37,3 imágenes/s (GPU) | 385 MB |

No se publican resultados de benchmarks adicionales (como latencias por lote, throughput en CPU, ni comparaciones con otros detectores) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica consumo de VRAM directo; el proceso consume 557 MB en fp32 y 385 MB en fp16 con carga ligera, medido con ONNX Runtime 1.29.
- GPU recomendadas: los resultados de referencia se obtuvieron en una NVIDIA RTX 4070 Ti (12 GB); no se documentan otras GPU.
- Cabe en GPU de consumo: sí; el tamaño del modelo (82 MB en fp32) y el consumo de memoria lo sitúan al alcance de tarjetas como la RTX 4070 Ti empleada por el autor.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web (WebGPU y WASM, versión 1.30 o superior), y transformers.js. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: en la RTX 4070 Ti, 47,6 imágenes/s en fp32 y 37,3 imágenes/s en fp16; no hay mediciones de CPU publicadas.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros detectores en la información proporcionada. En la información disponible no se listan modelos de referencia (por ejemplo, otras versiones de YOLO u otros detectores ONNX) con parámetros, contexto, rendimiento o licencia comparables. Se puede indicar como dato objetivo que el modelo original es `yolo26m.pt` de Ultralytics, bajo la misma licencia AGPL-3.0, pero la comparativa numérica con alternativas no está disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentación proporcionada; al ser un detector entrenado presumiblemente sobre COCO, podría heredar los sesgos de ese dataset, pero esto no se detalla en la ficha.
- Riesgo de alucinación: no aplica como tal a un detector, pero la precisión está sujeta al f1 de detección en COCO-val (73,14 % fp32, 74,58 % fp16), con falsos positivos y falsos negativos implícitos en esa métrica.
- Limitaciones de contexto o idioma: no aplica, el modelo opera sobre imágenes.
- En navegador, con onnxruntime-web: la importación estándar `onnxruntime-web` utiliza el proveedor WebGPU antiguo, con el que algunos grafos fp16 producen salidas erróneas; es necesario usar `onnxruntime-web/webgpu` 1.30 o posterior y crear la sesión con `executionProviders: ["webgpu"]`. WASM funciona con cualquiera de las dos importaciones.
- Restricciones de licencia: AGPL-3.0 impide el uso comercial sin cumplir las obligaciones de copyleft del código derivado; conviene revisar con más detalle antes de integrarlo en productos propietarios.
- Memoria: las cifras de memoria corresponden a una carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime consumen más.
- El repositorio solo contiene dos precisiones (fp32 y fp16); otras variantes fueron descartadas por pérdida de calidad o por no aportar mejoras.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26m-ONNX
- Modelo original Ultralytics (referenciado en la model card): https://github.com/ultralytics/assets/releases/latest/download/yolo26m.pt
- ONNX Runtime: no incluido en la ficha; la model card solo menciona onnxruntime-web 1.30 y ONNX Runtime 1.29 sin URL explícita.
