# rabischof/diffusion-prior-anchoring

## Resumen

Diffusion Prior Anchoring (DPA) es una técnica de regularización desarrollada por Rafael Bischof y colaboradores (Universidad de Tecnología de Graz, ETH Zúrich y otros) para ajustar el VAE de un modelo de difusión latente a una nueva modalidad. La idea central es mantener los latentes del VAE ajustado sobre la variedad (manifold) en la que el modelo de difusión congelado denoisa con precisión, mediante una actualización de destilación de score. Después, el modelo de difusión se ajusta sobre los latentes del nuevo VAE.

Este repositorio de Hugging Face (rabischof/diffusion-prior-anchoring) contiene los modelos de FLUX 3 derivados del paper arXiv:2611.31651. Cada predictor es un LoRA de rango 128 sobre FLUX 3 Image Klein Base en modo edición, acompañado de su VAE DPA (cuyo decodificador se ajustó conjuntamente con el LoRA). Se publican cuatro variantes: estimación de profundidad relativa (`flux3-depth`), normales de superficie (`flux3-normals`), ambas tareas desde un latente de cuatro canales (`flux3-depth-normals`) y un VAE DPA para resonancia magnética de rodilla (`flux3-mri-vae`).

El interés reside en que demuestra que se puede reutilizar el prior de un modelo de difusión de imágenes para tareas de regresión geométrica (profundidad, normales) y reconstrucción médica sin entrenar un modelo específico desde cero, alcanzando AbsRel del 4,39 % en profundidad y error angular medio de 17,84° en normales. El repositorio ocupa 4,9 GB y se distribuye bajo la licencia comunitaria de FLUX, que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 128 sobre DiT de FLUX 3 Image Klein Base (modo edicion) + VAE DPA |
| Parametros totales | No disponible (pesos del LoRA en fp32; tamano del repo 4,9 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusion por pasos; procesa imagenes a su resolucion redondeada a multiplos de 16) |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32) |
| Idiomas soportados | No disponible (el codificador de texto no es necesario; se usa un estado de texto fijo) |
| Licencia | FLUX Kommunity License (solo uso no comercial); codigo en GitHub bajo Apache 2.0 |
| Formato de pesos | safetensors (`transformer_lora.safetensors`, `text_state.safetensors`, `vae/`) |

## Arquitectura y entrenamiento

DPA ajusta el VAE de un modelo de difusión latente a una nueva modalidad mediante una actualización de destilación de score desde el modelo de difusión congelado, que actúa como regularizador para mantener los latentes en la variedad donde el denoiser opera con precisión. Posteriormente se ajusta el modelo de difusión sobre los latentes del nuevo VAE. En este repositorio, cada predictor combina un LoRA de rango 128 sobre FLUX 3 Image Klein Base en modo edición con el VAE DPA; el decodificador de ese VAE se entrenó de forma conjunta con el LoRA. El latente de la imagen RGB obtenido con el VAE original de FLUX 3 sirve de referencia, y el latente objetivo se genera en dos pasos Euler a partir de ruido con semilla.

Los datos de entrenamiento varían por variante: `flux3-depth` usó 90 000 imágenes de Hypersim y Virtual KITTI 2; `flux3-normals`, 61 000; `flux3-depth-normals`, 60 000; y `flux3-mri-vae` se entrenó con 14 escaneos de rodilla de mridata.org. En cuanto a la verificación, los archivos publicados reproducen exactamente las predicciones con semilla 0 del paper para `flux3-normals` y `flux3-depth-normals`; para `flux3-depth`, el AbsRel por benchmark coincide con un margen de 0,01 % cuando se reproduce el ruido de la GPU usada en el paper, con variaciones de hasta 0,07 puntos de AbsRel entre modelos de GPU debido a cómo PyTorch genera el ruido según el número de multiprocesadores.

## Capacidades

- Estimación de profundidad relativa monocular (salida como función afín de la profundidad logarítmica, aproximadamente -1 cerca y 1 lejos).
- Estimación de normales de superficie en el marco de la cámara (ejes x derecha, y arriba, z hacia la cámara).
- Predicción conjunta de profundidad y normales desde un único latente de cuatro canales (`flux3-depth-normals`).
- Reconstrucción de resonancia magnética de rodilla mediante el VAE DPA (`flux3-mri-vae`), con slices codificados como (real, imaginario, 0).
- Procesamiento de imágenes a su resolución nativa, redondeada a múltiplos de 16.
- No requiere el codificador de texto: `text_state.safetensors` fija la entrada de texto de los bloques conjuntos.
- Sin soporte de tool calling, agentes ni capacidades multilingües (no son aplicables a este modelo de difusión).

## Casos de uso

- Reconstrucción 3D asistida por monoculares: usar `flux3-depth` para obtener mapas de profundidad relativa de fotografías individuales y combinarlos con la cámara intrínseca en pipelines de fotogrametría o generación de mallas.
- Reconstrucción de superficies en robótica y conducción autónoma: `flux3-normals` proporciona normales por píxel en el marco de la cámara, útiles para estimar orientación de superficies en escenas de KITTI o Virtual KITTI 2.
- Captura de geometría combinada: `flux3-depth-normals` entrega profundidad y normales simultáneamente desde un solo latente, reduciendo el coste de inferencia frente a ejecutar dos predictores separados.
- Realidad aumentada y superposición de objetos virtuales: la profundidad relativa y las normales permiten colocar y orientar objetos sintéticos de forma coherente con la escena capturada.
- Reconstrucción acelerada de resonancia magnética: `flux3-mri-vae` codifica y decodifica slices de rodilla con PSNR de ida y vuelta de 28,98 dB, aplicable a pipelines de submuestreo (12x en el paper) donde la reconstrucción final requiere un DiT de FLUX 3 ajustado (no publicado).
- Investigación en modelos de difusión multimodal: el código DPA permite replicar el ajuste de VAEs sobre nuevas modalidades y evaluar la fidelidad geométrica de codificadores latentes.
- Generación de mapas de normales para shaders y renderizado: las normales por píxel pueden alimentar materiales en motores de renderizado o herramientas de arte digital.

## Benchmarks y rendimiento

| Tarea / variante | Metrica | Valor | Datos de evaluacion |
|---|---|---|---|
| `flux3-depth` | AbsRel medio | 4,39 % | NYUv2, KITTI, ETH3D, ScanNet, DIODE |
| `flux3-normals` | Error angular medio | 17,84° | NYUv2, ScanNet, iBims-1, Sintel |
| `flux3-depth-normals` | AbsRel medio / error angular | 4,89 % / 17,61° | Mismos conjuntos que las variantes individuales |
| `flux3-mri-vae` | PSNR ida y vuelta | 28,98 dB | 96 slices de test, submuestreo 12x |
| `flux3-mri-vae` | PSNR de reconstruccion | 29,52 dB | 96 slices de test, submuestreo 12x |

Las cifras del paper son medias sobre cuatro semillas con una muestra por semilla. La reconstrucción MRI usa un DiT de FLUX 3 ajustado sobre los latentes de este VAE que no está publicado. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- Inferencia de un predictor: unos 12,5 GB de VRAM para una imagen de 480 × 640, con un tiempo de aproximadamente 1,2 s.
- GPU recomendadas: no se indican modelos concretos en la información disponible; por el consumo de VRAM, se requiere al menos una GPU con 16 GB o más (RTX 4080/4090, A100, H100).
- Cabe en GPUs de consumo de gama alta (RTX 4080/4090) para resoluciones moderadas; resoluciones mayores aumentan el consumo.
- El repositorio completo ocupa 4,9 GB en disco.
- Opciones de despliegue: el código oficial `dpa.predict` (paquete Python instalable con `pip install -e .`) y `dpa.vae.load_vae` para el VAE MRI. El repositorio usa la librería `diffusers`; no se documentan despliegues con vLLM, llama.cpp ni Ollama (no aplicables a un modelo de difusión).
- Latencia y throughput: ~1,2 s por imagen de 480 × 640 en la GPU usada en el paper; no se detalla el modelo de GPU ni el throughput por lotes.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DPA FLUX 3 (`flux3-depth`, `flux3-normals`) | LoRA + VAE DPA sobre DiT | LoRA rango 128 | Resolucion nativa redondeada a 16 | AbsRel 4,39 %; error angular 17,84° | FLUX Kommunity (no comercial) | Hugging Face, requiere aceptar licencia de FLUX 3 gated |
| Depth Anything / MiDaS | Modelo monocular de profundidad | No disponible | No disponible | No disponible | No disponible | No disponible |
| Modelos DPA sobre LTX-Video y Wan2.2 | LoRA + VAE DPA (video) | No disponible | No disponible | No disponible | No disponible | rabischof/windinet |

No se dispone de datos de benchmarks en la información proporcionada para comparar directamente con otros estimadores de profundidad o normales; la comparativa se limita a la categoría y disponibilidad de las variantes DPA.

## Limitaciones y advertencias

- Licencia FLUX Kommunity: los pesos son derivados de FLUX 3 Image Klein Base y solo permiten uso no comercial. El código de GitHub es Apache 2.0.
- FLUX 3 Image Klein Base está restringido (gated): es necesario aceptar su licencia en Hugging Face antes de usar los pesos.
- Los datos de entrenamiento incluyen Virtual KITTI 2 (CC BY-NC-SA 3.0, no comercial), lo que refuerza la restricción de uso comercial.
- La reconstrucción MRI del paper requiere un DiT de FLUX 3 ajustado que no se ha publicado, por lo que el VAE por sí solo no reproduce los resultados de reconstrucción completos.
- La generación de ruido de PyTorch varía según el número de multiprocesadores de la GPU, lo que provoca diferencias de hasta 0,07 puntos de AbsRel entre modelos de GPU en resultados de una sola muestra.
- La profundidad se entrega como profundidad logarítmica relativa (función afín), no como profundidad métrica absoluta; se necesita calibración para aplicaciones que requieran metros.
- No hay información sobre sesgos, alucinaciones ni cobertura idiomática; el modelo no usa texto libre.
- El procesamiento a resoluciones altas aumenta el consumo de VRAM por encima de los 12,5 GB medidos para 480 × 640.
- No se indican garantías de robustez fuera de los dominios de entrenamiento (Hypersim, Virtual KITTI 2, mridata.org).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rabischof/diffusion-prior-anchoring
- Modelo base (gated): https://huggingface.co/black-forest-labs/flux-3-image-klein-base
- Paper: https://arxiv.org/abs/2611.31651
- Código: https://github.com/rbischof/diffusion-prior-anchoring
- Pagina del proyecto: https://rbischof.github.io/diffusion-prior-anchoring/
- Modelos de flujo de viento (LTX-Video y Wan2.2): https://huggingface.co/rabischof/windinet
- Hipersim: https://github.com/apple/ml-hypersim
- Virtual KITTI 2: https://europe.naverlabs.com/proxy-virtual-worlds-vkitti-2/
- mridata.org: http://mridata.org
