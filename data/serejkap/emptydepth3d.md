# SerejkaP/EmptyDepth3D

## Resumen

EmptyDepth3D es un modelo de estimación de profundidad orientado a panoramas equirectangulares de 360° de interiores, desarrollado por Sergei Pisarenko (HSE University) y publicado en diciembre de 2026. Su tarea consiste en estimar la profundidad de una habitación vacía a partir de una panorámica de la misma habitación amueblada, de modo que un pipeline de reconstrucción 3D pueda colocar correctamente paredes y suelos conforme la cámara avanza más allá de los muebles.

El modelo parte de los pesos congelados de DAP (Depth Any Panoramas, Insta360 Research) y añade un adaptador compacto junto a tres cabezas de predicción (oclusión, bordes y visibilidad) entrenadas específicamente para inferir la geometría de fondo oculta por el mobiliario. El resultado se utiliza en reconstrucción de escenas con Gaussian Splatting: la profundidad estimada alimenta la generación de superficies que quedan al descubierto al mover la cámara.

Es relevante porque aborda un problema práctico no resuelto mediante técnicas de inpainting: en lugar de pintar la panorámica eliminando muebles y estimar profundidad sobre ella, predice directamente la geometría subyacente. En la evaluación sobre el conjunto OB3D (100 panoramas, 15.000 vistas RGB) reduce el RMSE alineado un 5,8% y aumenta la cobertura 1,16 puntos porcentuales frente al enfoque de inpainting + profundidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; adaptador y cabezas añadidas sobre la red de profundidad DAP (backbone base con módulos de atención tipo Swin); pesos combinan 1.114 tensores de SceneDAP |
| Parámetros totales | No disponible (tamaño del checkpoint completo: 1,96 GB; archivo compacto con cabezas y adaptador: 495 MB) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (entrada: imagen panorámica equirectangular 2:1) |
| Tipos de cuantización | No disponible (la model card solo menciona pesos PyTorch de precisión original) |
| Idiomas soportados | Inglés (según metadatos); la tarea es de visión, no de texto |
| Licencia | Licencia propia `emptydepth3d`; contribución de los pesos entrenados bajo CC BY-NC 4.0; términos adicionales de componentes DINOv3 |
| Formato de pesos | PyTorch state dict (`.pth`) |

## Arquitectura y entrenamiento

EmptyDepth3D se construye sobre los pesos congelados de DAP (Insta360 Research), una red de estimación de profundidad para panoramas. Sobre el backbone congelado se añade un adaptador y tres cabezas de predicción que modelan oclusión, bordes y visibilidad de la geometría de habitación vacía. El checkpoint compacto contiene 256 tensores de cabeza y adaptador, mientras que el checkpoint completo combina 1.114 tensores de SceneDAP (cabeza y adaptador más 858 tensores congelados). Cuatro tensores en `empty_adapter.neck.scratch.refinenet4.resConfUnit1` son idénticos byte a byte a sus equivalentes de DAP; esa rama solo se activa cuando el bloque recibe dos mapas de características, y en este caso recibe uno.

El entrenamiento se realizó con panoramas amueblados y vacíos del dataset Structured3D y consta de dos fases: primero se congeló DAP y se entrenaron las tres cabezas durante 10 épocas; después se inicializó el cuello del adaptador con los pesos correspondientes de las cabezas de profundidad de DAP y se entrenó únicamente el adaptador durante 30 épocas adicionales. No se documentan técnicas de RLHF, DPO ni decodificación especulativa, ni el número total de tokens de entrenamiento, al tratarse de un modelo de visión sin datos textuales.

## Capacidades

- Estimación de profundidad densa sobre panorámicas equirectangulares 360° 2:1 de interiores.
- Inferencia de la profundidad de una habitación vacía a partir de una panorámica amueblada, mediante las cabezas de oclusión, bordes y visibilidad.
- Exportación a nubes de puntos en formato `.ply`, con opción `--finite-scales` para reparar anchos gaussianos inválidos en los polos.
- Integración en pipelines de reconstrucción 3D con Gaussian Splatting para colocar paredes y suelos revelados por el movimiento de la cámara.
- Uso combinado con modelos auxiliares del pipeline (OneFormer para segmentación ADE20K y Big LaMa para inpainting) en el flujo de reconstrucción de referencia.
- Capacidad multilingüe no aplicable: el modelo procesa imágenes y no texto.

## Casos de uso

- Reconstrucción de interiores con Gaussian Splatting: el modelo suministra la profundidad del fondo oculto para que el pipeline coloque paredes y suelos cuando la cámara se desplaza más allá de los muebles, evitando geometrías inconsistentes detectables al orbitar la escena.
- Arquitectura virtual e interiorismo: a partir de una panorámica de una vivienda amueblada se obtiene la geometría vacía para evaluar reformas, redistribución de mobiliario o visualizaciones de espacios limpios sin tener que retirar físicamente los objetos.
- Creación de recorridos libres de obstáculos: al disponer de la profundidad de la habitación vacía, un recorrido de cámara puede atravesar zonas antes ocupadas por muebles sin generar huecos en la reconstrucción.
- Digitalización de viviendas para inventarios inmobiliarios: en lugar de realizar dos capturas (una con y otra sin muebles), se infiere la geometría del espacio completo desde una sola panorámica, reduciendo el coste de captura.
- Generación de datos sintéticos de entrenamiento: la profundidad de habitación vacía permite renderizar vistas novedosas que sirvan como aumentación para modelos de navegación interior o segmentación de espacios.
- Investigación en estimación de profundidad y oclusión: las tres cabezas y el adaptador permiten estudiar cómo varía la calidad de la geometría latente en función de la densidad de mobiliario, con la métrica de cobertura y RMSE como referencia.

## Benchmarks y rendimiento

Evaluación sobre el conjunto OB3D (100 panoramas de entrada, 15.000 vistas RGB; se retuvieron 14.955 vistas para métricas de profundidad tras excluir errores alineados indefinidos). Ambos variantes usan OneFormer y LaMa; el control estima la profundidad del fondo a partir de una panorámica con inpainting, mientras que EmptyDepth3D la predice directamente de la escena amueblada.

| Geometría de fondo | LPIPS ↓ | RMSE alineado ↓ | Cobertura ↑ |
|---|---:|---:|---:|
| Inpainting + profundidad (control) | 0,4620 | 0,6570 | 95,82% |
| EmptyDepth3D | 0,4584 | 0,6187 | 96,98% |

Reducción media del RMSE alineado en profundidad: 5,8%. Aumento de cobertura: 1,16 puntos porcentuales. Las métricas se calculan sobre vistas completas, no únicamente sobre las superficies reveladas, y la escala de profundidad se alinea con la referencia, por lo que estos resultados no acreditan precisión de escala absoluta.

## Requisitos de hardware

- El ejemplo oficial (`examples/reconstruct.py`) se ejecuta con CUDA y descarga OneFormer y Big LaMa en el primer uso.
- Tamaño de pesos: 495 MB para el archivo compacto de cabezas y adaptador; 1,96 GB para el checkpoint completo con todos los tensores de SceneDAP; 2,5 GB de tamaño total del repositorio.
- VRAM estimada: no disponible de forma explícita. El modelo se carga en CPU para verificación de SHA-256 y requiere GPU CUDA para inferencia según el ejemplo; por tamaño del checkpoint (1,96 GB en `float32`/`float16`) es previsible que quepa en GPUs de consumo de 16-24 GB, aunque no hay datos oficiales que lo confirmen.
- GPUs recomendadas: no disponible. Cualquier GPU NVIDIA con CUDA es compatible por diseño; no hay recomendaciones oficiales de modelo concreto.
- Opciones de despliegue: ejecución con PyTorch 2.9.1 y `huggingface_hub` 0.36.2 (versiones probadas) desde el repositorio de GitHub (`scripts/download_weights.py`, `examples/reconstruct.py`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base / paradigma | Contexto / entrada | Rendimiento OB3D (LPIPS / RMSE / Cobertura) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmptyDepth3D | DAP + adaptador y 3 cabezas | Panorámica equirectangular 2:1 | 0,4584 / 0,6187 / 96,98% | `emptydepth3d` (CC BY-NC 4.0 para los pesos entrenados) | Hugging Face + GitHub |
| Inpainting + profundidad (control) | OneFormer + LaMa + estimación de profundidad sobre panorámica con inpainting | Panorámica equirectangular 2:1 | 0,4620 / 0,6570 / 95,82% | Depende de los componentes (LaMa, OneFormer) | Código público |
| DAP (Depth Any Panoramas) | Red de profundidad para panoramas | Panorámica equirectangular | No disponible en la información proporcionada | No disponible | Hugging Face (`Insta360-Research/DAP-weights`) |

No se dispone de datos comparativos publicados con otros estimadores de profundidad panorámica (p. ej. modelos genéricos de profundidad monoculares) en la información proporcionada.

## Limitaciones y advertencias

- Una sola observación no puede determinar toda la geometría oculta; las estructuras finas, el desorden, las traslaciones grandes de cámara y las regiones muy alejadas detrás de muebles pueden producir huecos o superficies estiradas.
- El resultado debe tratarse como una reconstrucción plausible, no como una medición métrica fiable: la escala de profundidad se alinea con la referencia en la evaluación y no se acredita precisión de escala absoluta.
- Persisten artefactos (estrías) cerca de particiones y bordes, como se observa en la propia demo con el borde de una puerta y el suelo.
- Los resultados de la tesis se obtuvieron con la exportación histórica sin `--finite-scales`; usar ese flag puede alterar ligeramente la salida respecto a las cifras reportadas.
- Restricciones de licencia: los pesos entrenados se publican bajo CC BY-NC 4.0, lo que impide el uso comercial sin permiso adicional; los componentes upstream (DINOv3) tienen sus propios términos recogidos en `licenses/DINOv3-LICENSE.md`.
- El checkpoint no incluye el estado del optimizador ni la configuración de entrenamiento, lo que dificulta la reproducción exacta del entrenamiento.
- Los ejemplos oficiales dependen de descargas externas (OneFormer de `shi-labs/oneformer_ade20k_swin_large` y Big LaMa) con sus propias condiciones de uso.
- No se documentan datos sobre sesgos, idiomas de texto ni límites de contexto, porque el modelo es exclusivamente de visión.

## Enlaces

- Hugging Face: https://huggingface.co/SerejkaP/EmptyDepth3D
- Licencia: https://huggingface.co/SerejkaP/EmptyDepth3D/blob/main/LICENSE
- Checksums: https://huggingface.co/SerejkaP/EmptyDepth3D/blob/main/SHA256SUMS
- Licencia DINOv3: https://huggingface.co/SerejkaP/EmptyDepth3D/blob/main/licenses/DINOv3-LICENSE.md
- Repositorio GitHub y benchmark: https://github.com/SerejkaP/EmptyDepth3D
- Informe técnico (PDF): https://github.com/SerejkaP/EmptyDepth3D/blob/main/docs/EmptyDepth3D-Technical-Report.pdf
- Modelo base DAP: https://huggingface.co/Insta360-Research/DAP-weights
- Repositorio DAP: https://github.com/Insta360-Research-Team/DAP
- Dataset Structured3D: https://structured3d-dataset.org/
- OneFormer: https://huggingface.co/shi-labs/oneformer_ade20k_swin_large
- Big LaMa: https://github.com/Sanster/models/releases/tag/add_big_lama
