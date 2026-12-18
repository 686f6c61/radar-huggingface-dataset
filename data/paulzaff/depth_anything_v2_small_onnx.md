# PaulZaff/depth_anything_v2_small_onnx

## Resumen

Depth Anything V2 Small ONNX es una exportación a formato ONNX del modelo de estimación monocular de profundidad Depth Anything V2 en su variante Small (encoder ViT-S), desarrollado originalmente por el equipo de Depth Anything y redistribuido aquí por el usuario PaulZaff como artefacto fijo para su uso en un visor de miniaturas de Windows. El repositorio contiene únicamente el grafo `depth-anything-v2-small.onnx` (opset 17, unos 99 MB) junto con un `MANIFEST.json` que documenta origen, contrato de entrada/salida y hashes SHA-256; no incluye los pesos `.pth` originales ni el código Python de exportación.

El modelo resuelve la tarea de estimación de profundidad monocular densa: dada una imagen RGB, produce un mapa de un valor por píxel donde un valor mayor indica mayor cercanía a la cámara. Su relevancia práctica radica en que es un grafo ONNX autocontenido, con dimensiones espaciales dinámicas (múltiplos de 14), licencia Apache-2.0 y un contrato de E/S estricto, lo que permite integrarlo en aplicaciones nativas sin dependencias de Python ni de PyTorch en tiempo de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (encoder ViT-S) para profundidad monocular densa; grafo ONNX opset 17 |
| Parametros totales | No disponible de forma explícita; el checkpoint de origen `depth_anything_v2_vits.pth` ocupa 99 218 434 bytes y el grafo ONNX 98 993 223 bytes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión); entrada `[1,3,H,W]` con H/W dinámicos múltiplos de 14 |
| Tipos de cuantizacion | No disponible; el grafo distribuido es float |
| Idiomas soportados | No aplica (modelo de visión, sin componente textual) |
| Licencia | Apache-2.0 (pesos y grafo) |
| Formato de pesos | ONNX (`depth-anything-v2-small.onnx`, opset 17) |

## Arquitectura y entrenamiento

El modelo subyacente es Depth Anything V2 en su variante Small, que emplea un encoder ViT-S (Vision Transformer Small) acoplado a un decodificador de profundidad densa que produce un mapa de un valor por píxel. La exportación a ONNX se realizó de forma offline con `torch 2.15.0+cpu`, `onnx 1.23.2` y CPython 3.12, aplicando dos overrides para dejar las dimensiones H y W dinámicas (restringidas a múltiplos de 14). El grafo resultante tiene opset 17 y un contrato de entrada/salida fijo: entrada float `[1,3,H,W]` normalizada con media y desviación estándar de ImageNet, y salida float `[1,H,W]` con un valor por píxel donde un valor mayor indica mayor cercanía.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un modelo de profundidad). La innovación técnica destacable en esta redistribución es la congelación del grafo como artefacto verificable mediante SHA-256 (`8f17c106...`), con la herramienta de exportación y la arquitectura vendorizada eliminadas del repositorio principal por la política sin Python del proyecto.

## Capacidades

- Estimación de profundidad monocular densa a partir de una imagen RGB.
- Salida de un valor de profundidad por píxel con orientación "mayor = más cerca".
- Resolución de entrada flexible: H y W dinámicos en múltiplos de 14, o dimensiones fijas cuadradas.
- Integración en aplicaciones nativas mediante ONNX Runtime sin dependencias de Python.
- Compatibilidad de contrato con otros grafos de la misma familia (Depth Anything V2 base/large) mediante configuración.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).

## Casos de uso

- Visor de miniaturas con efecto de profundidad: el grafo se integra en el panel `Plugins > Depth` del visor `DdsThumbnailViewer` para generar mapas de profundidad por píxel y aplicar efectos de paralaje o desenfoque selectivo sobre miniaturas de imagen, sin requerir Python en tiempo de ejecución.
- Generación de mapas de profundidad para pipelines de visión por computador: se usa como paso previo en tareas de segmentación, detección de obstáculos o reconstrucción 2.5D, aprovechando la salida densa `[1,H,W]` y las dimensiones dinámicas para adaptarse a distintas resoluciones.
- Efectos de post-procesado fotográfico: el mapa de profundidad permite aplicar desenfoque de fondo sintético (bokeh) o reenfoque en aplicaciones de edición de imagen nativas.
- Realce de escenas en videojuegos o visores 3D: el grafo puede alimentar técnicas de parallax mapping o desplazamiento de capas a partir de una única imagen, con latencia baja al ser un modelo Small de ~99 MB.
- Procesamiento por lotes en servidores sin GPU: al ser un grafo ONNX float de ~99 MB, puede ejecutarse en CPU con ONNX Runtime para generar mapas de profundidad de catálogos de imágenes.
- Sustitución de modelos incompatibles por licencia: el contrato rechaza entradas escalares extra, mapas de puntos o máscaras (extensiones de MoGe-2, con pesos CC BY-NC-SA 4.0), por lo que este grafo Apache-2.0 sirve como alternativa de uso comercial en productos que no pueden incorporar modelos no comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el grafo ocupa ~99 MB en float, por lo que la huella de memoria es reducida y depende de la resolución de entrada (H×W).
- GPU recomendadas: no disponible; al ser un modelo Small de ~99 MB, es apto para GPU consumer (RTX 3060, RTX 4090, etc.) y para ejecución en CPU.
- Cabe en GPU consumer: sí, por el tamaño reducido del grafo.
- Opciones de despliegue: ONNX Runtime (integración nativa en el visor `DdsThumbnailViewer`); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión ONNX).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Depth Anything V2 Small ONNX (este) | ~99 MB (grafo) | H/W dinámicos múltiplos de 14 | No disponible | Apache-2.0 | Hugging Face (PaulZaff) |
| Depth Anything V2 Small (original) | ~99 MB (`.pth`) | H/W flexibles | No disponible | Apache-2.0 | Hugging Face (depth-anything) |
| Depth Anything V2 Base / Large | No disponible | H/W flexibles | No disponible | Apache-2.0 | Hugging Face (depth-anything) |
| MoGe-2 | No disponible | Entrada con extensiones (escalar, puntos, máscara) | No disponible | CC BY-NC-SA 4.0 | No disponible |

## Limitaciones y advertencias

- El repositorio no incluye el checkpoint `.pth` original ni el código de exportación; el grafo es un artefacto fijo que no se regenera en el build.
- El contrato de E/S es estricto: rechaza entradas que no sean float 4-D, lados fijos no cuadrados o salidas sin un valor por píxel; no acepta entrada escalar extra, mapas de puntos ni máscara.
- Al ser un modelo de visión, no tiene capacidades de texto, tool calling ni multilingües.
- Riesgo de sesgo y alucinación en la estimación de profundidad no documentado en la información disponible; como todo modelo monocular, la precisión depende de la escena y de la resolución de entrada.
- La licencia Apache-2.0 permite uso comercial, pero el autor advierte que modelos de la misma familia con licencias no comerciales (como MoGe-2, CC BY-NC-SA 4.0) no pueden incorporarse al producto.
- No se han publicado benchmarks ni métricas de latencia en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/PaulZaff/depth_anything_v2_small_onnx
- Modelo original Depth Anything V2 Small: https://huggingface.co/depth-anything/Depth-Anything-V2-Small
- Repositorio Depth Anything V2: https://github.com/DepthAnything/Depth-Anything-V2
