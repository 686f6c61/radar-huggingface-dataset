# Younicorn/yolo26l-ONNX

## Resumen

yolo26l-ONNX es un repositorio de grafos ONNX derivados del checkpoint `yolo26l.pt` de Ultralytics, publicado por el usuario Younicorn. No es un modelo entrenado desde cero, sino una conversión a formato ONNX de un detector de objetos YOLO de la familia 26 en su variante "large" (sufijo `l`), orientada a la detección de objetos en imágenes. El repositorio agrupa en un único espacio las distintas precisiones disponibles (`onnx/{component}_{precision}.onnx`, con pesos externos `*.onnx_data`), de modo que cualquier programa compatible con ONNX Runtime pueda cargarlas directamente en Python, C++, C#, transformers.js o en navegador.

Su relevancia práctica radica en que permite ejecutar un detector YOLO de Ultralytics sin depender del ecosistema PyTorch, con despliegue directo en ONNX Runtime 1.29 o superior y soporte de WebGPU/WASM mediante onnxruntime-web 1.30 o posterior. El autor solo publica las precisiones que conservan la calidad del grafo float32 de referencia (`fp32` y `fp16`), con métricas medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos YOLO (familia yolo26l de Ultralytics), exportado a grafo ONNX |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión para detección de objetos) |
| Tipos de cuantizacion | fp32 y fp16 (solo se publican las precisiones que no pierden calidad) |
| Idiomas soportados | No disponible (modelo de visión, sin componente de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El repositorio no contiene un entrenamiento propio: distribuye la conversión a ONNX del checkpoint `yolo26l.pt` publicado en las releases de Ultralytics, en la variante "large" de la familia YOLO 26. La arquitectura subyacente es la de un detector de objetos de una etapa propio de la familia YOLO de Ultralytics; la model card no detalla el número de parámetros, la composición del dataset de entrenamiento ni si hubo fases de ajuste fino o alineación.

La innovación relevante del repositorio es la estrategia de exportación y selección de precisiones: se publica el grafo float32 de referencia y solo se conservan las variantes (`fp16`) que no degradan la calidad, descartando las que pierden precisión o no aportan ganancia. La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales, y se reporta un acuerdo del 99,95 % para `fp16` en `coco-val-agreement`. Los grafos se empaquetan con pesos externos (`*.onnx_data`) junto al `.onnx`, y se ofrece la opción de decodificador fusionado o su pareja dividida (no ambas a la vez).

## Capacidades

- Detección de objetos en imágenes (pipeline `object-detection`), con salida evaluada en `coco-val`.
- Ejecución en GPU, CPU, WebGPU y WASM a través de ONNX Runtime.
- Soporte de precisión `fp32` y `fp16` con calidad equivalente al grafo de referencia.
- Carga directa desde Python, C++, C#, transformers.js y entornos de navegador.
- Compatibilidad con WebGPU mediante `onnxruntime-web/webgpu` (versión 1.30 o superior) y con WASM desde cualquiera de las dos importaciones.
- No se documentan capacidades de texto, tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Detección de objetos en servidor con ONNX Runtime: cargar `onnx/{component}_fp16.onnx` con `onnxruntime` en Python o C++ para procesar lotes de imágenes en un servicio de visión por computador, evitando la dependencia de PyTorch en producción.
- Inferencia en navegador con WebGPU: integrar el grafo `fp16` mediante `onnxruntime-web/webgpu` (1.30+) para detección de objetos en el cliente, con la salvedad de usar la importación WebGPU específica para evitar salidas incorrectas en `fp16`.
- Despliegue en entornos sin GPU: usar la variante `fp32` o `fp16` en CPU con ONNX Runtime para tareas de análisis de imágenes por lotes donde no hay acelerador disponible.
- Integración en aplicaciones .NET o C#: consumir los grafos ONNX desde ONNX Runtime para C# en herramientas de escritorio o servicios internos de inspección visual.
- Prototipado con transformers.js: cargar el modelo en pipelines JavaScript para demos o aplicaciones web ligeras de detección de objetos.
- Evaluación comparativa de precisión: usar el grafo `fp32` como referencia y el `fp16` para medir el impacto de la cuantización en un caso concreto antes de decidir el despliegue.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp32` | 101 MB | GPU, CPU, WebGPU, WASM | detection coco-val: f1 75,75 % | 36,3 imagenes/s (GPU) | 535 MB |
| `fp16` | 51 MB | GPU, CPU, WebGPU, WASM | detection coco-val: f1 75,78 % · coco-val-agreement: 99,95 % | 35,0 imagenes/s (GPU) | 381 MB |

Notas del autor: la memoria corresponde al proceso en carga ligera (lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más); los valores vacíos de velocidad o memoria no se midieron en las condiciones propias de esa precisión.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el autor reporta 535 MB de memoria de proceso para `fp32` y 381 MB para `fp16` en carga ligera.
- GPU recomendadas: el autor midió en una NVIDIA RTX 4070 Ti (12 GB); no se publican requisitos mínimos ni comparativas con A100, H100 u otras GPU.
- Cabe en GPU de consumo: sí, según las mediciones en RTX 4070 Ti; no se documentan pruebas en GPU de gama inferior.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, onnxruntime-web (WebGPU y WASM).
- Latencia y throughput: 36,3 imágenes/s (`fp32`) y 35,0 imágenes/s (`fp16`) en GPU con ONNX Runtime 1.29 sobre RTX 4070 Ti; no se reportan cifras en CPU.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. El propio repositorio solo compara sus dos precisiones (`fp32` y `fp16`) entre sí.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el software que la incorpore y se distribuya; es un caveat importante para uso comercial propietario.
- Al ser una conversión de `yolo26l.pt`, hereda las limitaciones del checkpoint original de Ultralytics, que no se detallan en la model card.
- El autor advierte que en el navegador la importación simple `onnxruntime-web` mantiene el proveedor WebGPU antiguo y algunos grafos `fp16` producen salidas incorrectas; es necesario usar `onnxruntime-web/webgpu` (1.30+) para WebGPU.
- La memoria reportada es en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- No se documentan sesgos, tasas de alucinación (no aplica a un detector) ni limitaciones de idioma; el modelo no procesa texto.
- La calidad se reporta solo en `coco-val`; no hay datos de generalización a otros dominios o datasets.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26l-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/yolo26l.pt
