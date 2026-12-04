# octamap/mobilesam

## Resumen

MobileSAM es una versión ligera de Segment Anything (SAM) de Meta, publicada por Zhang, Han, Qiao, Kim, Bae, Lee y Hong en 2023 bajo el título *Faster Segment Anything: Towards Lightweight SAM for Mobile Applications*. Sustituye el codificador de imagen ViT-H de SAM (unos 632 millones de parámetros) por un TinyViT de aproximadamente 5 millones de parámetros, destilado a partir del ViT-H original, manteniendo intactos el codificador de prompts y el decodificador de máscaras de SAM.

El repositorio `octamap/mobilesam` no es el modelo original, sino una conversión de los pesos oficiales (`weights/mobile_sam.pt`, commit `f706ad9c`) a tres formatos listos para producción: un safetensors en float32 para MLX (GPU de Apple Silicon), y dos grafos ONNX (opset 17) que separan el codificador de imagen y el decodificador de prompts. Las redes no se han modificado; solo su forma.

Es relevante porque permite ejecutar segmentación de imágenes por prompts (puntos, cajas, máscaras previas) en hardware modesto, incluidos dispositivos Apple y CPU sin GPU dedicada, con la garantía de que las salidas coinciden con las de la implementación Python de referencia dentro de tolerancias numéricas muy estrechas (embeddings con error máximo de 7e-6, logits de máscara de 4e-4).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TinyViT (codificador de imagen) + codificador de prompts y decodificador de máscaras de SAM |
| Parámetros totales | no disponible (el codificador TinyViT ronda los 5 M según la model card; el total no se detalla) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 1024x1024) |
| Tipos de cuantización | float32 en MLX; ONNX opset 17 (sin cuantización publicada) |
| Idiomas soportados | no aplica (modelo de segmentación de imagen) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), ONNX (encoder y decoder), pesos originales `.pt` en el repo fuente |

## Arquitectura y entrenamiento

El modelo sigue el esquema de SAM en dos etapas. El codificador de imagen es un TinyViT de aproximadamente 5 millones de parámetros, destilado del ViT-H de SAM (unos 632 M). Recibe la imagen preparada como en `SamPredictor`: redimensionada con bilineal de Pillow para que el lado mayor mida 1024, normalizada con media `[123.675, 116.28, 103.53]` y desviación `[58.395, 57.12, 57.375]` en rango 0..255, y rellenada con ceros hasta 1024x1024. Produce un embedding de 256x64x64.

El decodificador agrupa el codificador de prompts y el decodificador de máscaras de SAM (Kirillov et al., 2023, Meta, Apache-2.0). Cada prompt es una secuencia de tokens con coordenadas en la imagen redimensionada, desplazadas al centro del píxel (+0.5) y divididas por 1024, junto con una etiqueta: -1 para padding, 0 para fondo, 1 para primer plano, 2 y 3 para las esquinas superior izquierda e inferior derecha de una caja. Opcionalmente acepta los logits de una máscara previa de 256x256. Devuelve las cuatro máscaras del decodificador (256x256 logits: la de salida simple y las tres de multimask) y sus IoU predichas; la selección y el reescalado a la imagen original quedan a cargo del llamante.

La conversión aplica transformaciones de forma: batch norm plegada en las convoluciones del codificador, bias de cada atención agrupado en (heads, N, N), codificación posicional densa del codificador de prompts precalculada (`prompt_encoder.dense_pe`, 64x64x256), convoluciones en layout `(out, kh, kw, in)` de MLX y convoluciones transpuestas como `(in, kh, kw, out)`. La validación se hizo contra la implementación Python de MobileSAM sobre tres imágenes de prueba, comparando embeddings, salidas del decodificador para cinco prompts por imagen (puntos, caja, ambos y máscara realimentada), máscaras del predictor y del generador automático de máscaras.

## Capacidades

- Segmentación de imágenes guiada por prompts: puntos positivos y negativos, cajas delimitadoras y combinaciones de ambos.
- Refinamiento iterativo de máscaras mediante realimentación de logits de una máscara previa de 256x256.
- Generación automática de máscaras (modo *everything*) a partir de las salidas del decodificador, replicando el comportamiento de SAM.
- Salida multimask: cuatro máscaras candidatas por prompt con sus puntuaciones IoU predichas para selección.
- Ejecución en GPU de Apple Silicon vía MLX y en CPU u otros aceleradores vía ONNX Runtime.
- No soporta tool calling, agentes, generación de texto, visión multimodal ni capacidades multilingües: es exclusivamente un modelo de segmentación.

## Casos de uso

- Segmentación interactiva en aplicaciones móviles o de escritorio: el usuario toca un punto o dibuja una caja sobre la imagen y el modelo devuelve la máscara del objeto; el tamaño reducido del codificador (TinyViT de 5 M) lo hace viable en dispositivos con recursos limitados.
- Edición fotográfica con selección asistida: integrar el decodificador ONNX en un editor para sustituir fondos o aplicar ajustes locales a partir de una caja o unos pocos clics, con refinamiento iterativo usando la máscara previa como entrada.
- Anonimización y censura automática: generar máscaras de rostros, matrículas u objetos sensibles en lotes de imágenes, ejecutando el codificador ONNX en CPU en servidores sin GPU.
- Preetiquetado para pipelines de anotación: el generador automático de máscaras produce candidatos que un humano revisa, reduciendo el coste de construir datasets de segmentación.
- Visión por computador en el borde: despliegue en Macs con Apple Silicon mediante MLX para tareas de robótica o inspección donde no se dispone de GPU dedicada.
- Extracción de regiones para análisis posterior: segmentar objetos y pasar las máscaras a etapas de medición, conteo o clasificación en flujos de control de calidad industrial.
- Prototipado rápido en Rust: el crate `mobilesam` expone tanto el motor MLX como ONNX Runtime, lo que permite incrustar segmentación en servicios backend escritos en Rust sin dependencias de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta la verificación numérica de la conversión frente a la implementación Python de referencia: embeddings con discrepancia máxima de 7e-6, logits de máscara de 4e-4 y puntuaciones IoU de 5e-6, medidas en ONNX Runtime y en MLX (float32, GPU Apple M5).

## Requisitos de hardware

- VRAM estimada: el safetensors MLX ocupa 48.296.872 bytes (unos 46 MiB) en float32; el codificador ONNX 28.016.135 bytes (unos 27 MiB) y el decodificador 16.493.124 bytes (unos 16 MiB). El consumo en ejecución supera el tamaño de los pesos por las activaciones de la imagen 1024x1024 y el embedding 256x64x64, pero se mantiene en el orden de cientos de MiB.
- GPU recomendadas: cualquier GPU de Apple Silicon (MLX); en el lado ONNX, CPU moderna es suficiente y se puede usar CUDA o CoreML como ejecutores alternativos de ONNX Runtime.
- Cabe en GPU de consumo: sí, con amplio margen; incluso en iGPU y CPU. No requiere A100 ni H100.
- Opciones de despliegue: MLX a través del crate `mobilesam` (motor Swift), ONNX Runtime (CPU u otros execution providers), y los pesos originales `.pt` con la implementación Python de MobileSAM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Codificador de imagen | Parámetros del codificador | Entrada | Licencia | Formatos |
|---|---|---|---|---|---|
| MobileSAM (esta conversión) | TinyViT | ~5 M | 1024x1024 | Apache-2.0 | safetensors MLX, ONNX, `.pt` |
| SAM (ViT-H, Meta) | ViT-H | ~632 M | 1024x1024 | Apache-2.0 | `.pth` |
| SAM (ViT-B, Meta) | ViT-B | ~91 M | 1024x1024 | Apache-2.0 | `.pth` |
| FastSAM | YOLOv8-seg | no disponible | no disponible | GPL-3.0 (según su repositorio) | `.pt` |

La ventaja de MobileSAM frente a SAM ViT-H y ViT-B es el tamaño del codificador, que reduce drásticamente los requisitos de cómputo y memoria a costa de cierta precisión en las máscaras. Frente a FastSAM, MobileSAM conserva la interfaz de prompts de SAM (puntos, cajas, máscara previa) y su licencia Apache-2.0 es más permisiva para uso comercial. Los datos de rendimiento comparativo no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La calidad de las máscaras es inferior a la de SAM con ViT-H por la destilación a un codificador TinyViT; en objetos pequeños o con bordes ambiguos puede requerir más prompts o refinamiento iterativo.
- El modelo solo segmenta: no clasifica, no describe ni razona sobre el contenido de la imagen.
- La entrada debe prepararse exactamente como `SamPredictor` (redimensionado a lado mayor 1024, normalización con media y desviación concretas, padding a 1024x1024); cualquier desviación altera las máscaras.
- La selección de la máscara final y el reescalado a la resolución original no los hace el modelo; el llamante debe implementarlos y puede introducir errores.
- No hay información sobre sesgos; al ser un modelo de segmentación genérica, hereda los sesgos del dataset SA-1B usado para entrenar SAM, no documentados aquí.
- Riesgo de alucinación en el sentido de máscaras espurias: el generador automático puede producir segmentaciones de regiones sin objeto real, por lo que conviene filtrar por IoU predicha.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; es una conversión reciente sin validación comunitaria amplia.
- La licencia Apache-2.0 cubre los pesos y la conversión, pero conviene verificar las obligaciones de atribución al redistribuir, dado que el decodificador procede de SAM (Meta) y el codificador de MobileSAM (autores del paper).

## Enlaces

- Hugging Face: https://huggingface.co/octamap/mobilesam
- Repositorio original de MobileSAM: https://github.com/ChaoningZhang/MobileSAM
- Paper de MobileSAM: Zhang, Han, Qiao, Kim, Bae, Lee, Hong, *Faster Segment Anything: Towards Lightweight SAM for Mobile Applications*, 2023
- Paper de SAM: Kirillov et al., *Segment Anything*, Meta, 2023
