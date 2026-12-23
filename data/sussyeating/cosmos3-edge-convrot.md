# SUSSYEATING/Cosmos3-Edge-ConvRot

## Resumen

Cosmos3-Edge-ConvRot es un conjunto de checkpoints cuantizados del modelo nvidia/Cosmos3-Edge, publicado por el usuario SUSSYEATING. Se trata de una cuantización post-entrenamiento mediante la técnica ConvRot, disponible en tres niveles de precisión: INT8 (int8_tensorwise), INT6 (w6a8_int8) e INT4 (asym_w4a8_int8). El modelo base es un modelo ómnimodal de NVIDIA que combina un pipeline de difusión (generación de imagen, vídeo y dinámicas de acción) con un modelo de razonamiento multimodal tipo VLM.

La relevancia de esta ficha radica en que reduce el tamaño del transformer BF16 original (6,74 GB) hasta un 60,1% en la variante INT4 (2,69 GB), manteniendo una fidelidad alta frente al baseline en las cinco modalidades evaluadas. Cada checkpoint único en formato safetensors alimenta tanto el pipeline de generación de Diffusers como el modelo de comprensión multimodal de Transformers, y se integra en ComfyUI mediante un nodo personalizado incluido en el repositorio, sin requerir ramas de git de diffusers o transformers.

El repositorio tiene un tamaño total de 10,0 GB, con 110 descargas y 0 likes en el momento de la consulta, y se distribuye bajo la licencia openmdw1.1-license.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo ómnimodal basado en transformer MoT (Mixture of Transformers) con 336 capas lineales (168 de Understanding y 168 de Generation); combina difusión y VLM |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (int8_tensorwise), INT6 (w6a8_int8), INT4 (asym_w4a8_int8) |
| Idiomas soportados | no disponible |
| Licencia | openmdw1.1-license (other) |
| Formato de pesos | safetensors (single-file); librería diffusion-single-file |

## Arquitectura y entrenamiento

El modelo base nvidia/Cosmos3-Edge emplea una arquitectura MoT (Mixture of Transformers) con 336 capas lineales, divididas en 168 capas para la parte de Understanding (comprensión multimodal tipo VLM) y 168 capas para la parte de Generation (difusión para imagen y vídeo). La cuantización ConvRot aplicada en esta ficha es estrictamente de un solo ancho de bits en las 336 capas, sin capas de reserva en precisión mixta, lo que garantiza coherencia en el esquema de cuantización.

Cada checkpoint cuantizado conserva las funcionalidades del modelo original: pipeline de generación y dinámicas en Diffusers (Image-to-Video, Text-to-Image, Action Forward Dynamics, Action Inverse Dynamics) y modelo de razonamiento multimodal en Transformers (VLM Understanding con y sin modo de razonamiento, con etiquetas think). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La innovación técnica destacable es el método ConvRot de cuantización, que permite reducir el peso del transformer BF16 de 6,74 GB a 3,92 GB (INT8), 3,40 GB (INT6) y 2,69 GB (INT4) con degradación controlada.

## Capacidades

- Generación de texto a imagen (Text-to-Image) en resoluciones como 640x640 y 832x480.
- Generación de vídeo a partir de imagen (Image-to-Video) con secuencias de hasta 121 fotogramas.
- Generación de texto a vídeo (Text-to-Video) mediante el pipeline de difusión.
- Comprensión multimodal (VLM Understanding) con razonamiento en modo think y sin él.
- Respuesta a preguntas visuales (VQA).
- Dinámicas de acción para robótica: Action Forward Dynamics (UMI) y Action Inverse Dynamics (conducción autónoma).
- Pipeline any-to-any: entrada y salida en múltiples modalidades.
- Integración en ComfyUI mediante nodo personalizado ComfyUI-Cosmos3, sin dependencias de ramas git de diffusers o transformers.
- Ejecución en Python directo mediante cosmos3_convrot.py con kernels CUDA nativos de comfy-kitchen.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Generación de vídeo a partir de imagen en producción creativa: el modelo puede animar una imagen fija en secuencias de hasta 121 fotogramas (por ejemplo, escenas costeras o urbanas) con una fidelidad de coseno de 0,9936 (INT8) frente al baseline BF16, lo que permite integrarlo en pipelines de creación de contenido sin GPU de gama alta.
- Generación de imágenes para prototipado rápido: con Text-to-Image en 640x640 y 832x480, la variante INT8 alcanza un SSIM medio de 0,9077 y un PSNR de 23,06 dB en 9,7 s, adecuado para iteración de conceptos visuales en herramientas de diseño.
- Robótica y planificación de acciones: las modalidades Action Forward Dynamics (UMI, 32 fotogramas) y Action Inverse Dynamics (conducción autónoma, trayectorias de 9 dimensiones) permiten simular y predecir dinámicas de acción con un error MAE de 0,00140 en INT8, útil en entornos de investigación en robótica.
- Asistente multimodal con razonamiento: el modo VLM Understanding con etiquetas think permite responder preguntas visuales complejas con un acuerdo top-1 del 97,8% en INT8, adecuado para sistemas de análisis de imágenes con explicación del razonamiento.
- Despliegue en ComfyUI para flujos de trabajo creativos: el nodo personalizado ComfyUI-Cosmos3 permite usar los checkpoints en flujos estándar de ComfyUI sin instalar ramas de desarrollo de diffusers o transformers, lo que simplifica la adopción en estudios pequeños.
- Inferencia en GPU de consumo: la variante INT4 reduce el pico de VRAM a 9,29 GB en Image-to-Video de 121 fotogramas y a 5,70 GB en Text-to-Image, lo que permite ejecutar el modelo en GPUs consumer de 12-16 GB como la RTX 4080 o RTX 4090.
- Evaluación comparativa de cuantizaciones: los tres niveles (INT8, INT6, INT4) permiten a investigadores medir el compromiso entre tamaño, VRAM y fidelidad en las cinco modalidades evaluadas, con métricas publicadas en metrics/cosmos3_edge_eval_summary.json.

## Benchmarks y rendimiento

Los resultados se obtuvieron en una NVIDIA L4 de 24 GB, comparando cada nivel de cuantización frente al baseline BF16 en cinco modalidades.

### Razonamiento multimodal / VLM Understanding (6 sondas: think y plano)

| Tier | Mean KL | Top-1 Agreement | Peak VRAM |
|---|---|---|---|
| BF16 Baseline | ref | ref | 5,46 GB |
| INT8 ConvRot | 0,00308 | 97,8% | 4,13 GB |
| INT6 ConvRot | 0,00560 | 98,1% | 3,89 GB |
| INT4 ConvRot | 0,04436 | 92,6% | 3,53 GB |

### Image-to-Video (832x480, 121f oficial y 49f no vista)

| Tier | Oficial 121f Cos / SSIM / PSNR / LPIPS | No vista 49f Cos / SSIM / PSNR / LPIPS | Tiempo (121f / 49f) | Peak VRAM |
|---|---|---|---|---|
| BF16 Baseline | ref | ref | 119,8 s / 44,3 s | 13,28 GB |
| INT8 ConvRot | 0,99360 / 0,7819 / 24,92 dB / 0,0775 | 0,99789 / 0,9271 / 29,39 dB / 0,0186 | 111,0 s / 41,2 s | 10,47 GB |
| INT6 ConvRot | 0,99431 / 0,8143 / 25,43 dB / 0,0731 | 0,99762 / 0,9227 / 28,86 dB / 0,0195 | 111,8 s / 41,7 s | 10,02 GB |
| INT4 ConvRot | 0,98535 / 0,6700 / 21,29 dB / 0,1464 | 0,99699 / 0,9075 / 27,85 dB / 0,0234 | 111,7 s / 41,7 s | 9,29 GB |

### Text-to-Image (3 escenas: 640x640 y 832x480)

| Tier | Cosine Mean | SSIM Mean | PSNR Mean | LPIPS Mean | Tiempo | Peak VRAM |
|---|---|---|---|---|---|---|
| BF16 Baseline | ref | ref | ref | ref | 7,6 s | 9,70 GB |
| INT8 ConvRot | 0,98388 | 0,90768 | 23,06 dB | 0,0599 | 9,7 s | 6,89 GB |
| INT6 ConvRot | 0,97052 | 0,84342 | 20,04 dB | 0,1191 | 10,7 s | 6,43 GB |
| INT4 ConvRot | 0,94692 | 0,70972 | 16,58 dB | 0,2294 | 10,7 s | 5,70 GB |

### Action Forward Dynamics (UMI, 32f) y Action Inverse Dynamics (AV, 9-dim x 2 clips)

| Tier | AFD Cos / SSIM / PSNR / LPIPS | AID Trajectory Cos / MAE / RMSE | AID Time |
|---|---|---|---|
| BF16 Baseline | ref | ref | 42,6 s |
| INT8 ConvRot | 0,99994 / 0,9968 / 46,46 dB / 0,0012 | 0,999993 / 0,00140 / 0,00193 | 39,1 s |
| INT6 ConvRot | 0,99978 / 0,9904 / 41,74 dB / 0,0032 | 0,999992 / 0,00154 / 0,00211 | 39,3 s |
| INT4 ConvRot | 0,99643 / 0,9215 / 30,37 dB / 0,0312 | 0,999976 / 0,00287 / 0,00396 | 39,3 s |

## Requisitos de hardware

- VRAM estimada en inferencia (medida en NVIDIA L4 de 24 GB):
  - VLM Understanding: 3,53 GB (INT4) a 4,13 GB (INT8), frente a 5,46 GB del BF16.
  - Image-to-Video 121f: 9,29 GB (INT4) a 10,47 GB (INT8), frente a 13,28 GB del BF16.
  - Text-to-Image: 5,70 GB (INT4) a 6,89 GB (INT8), frente a 9,70 GB del BF16.
- GPU recomendadas: NVIDIA L4 (24 GB) es la referencia de evaluación; por VRAM, la variante INT4 cabe en GPUs consumer de 12 GB o superiores (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) para todas las modalidades, y la INT8 requiere al menos ~11 GB para Image-to-Video.
- Cabe en GPU consumer: sí, especialmente las variantes INT6 e INT4 en tarjetas de 12-16 GB; la INT8 en tarjetas de 12 GB con margen ajustado para vídeo de 121 fotogramas.
- Opciones de despliegue: ComfyUI con el nodo personalizado ComfyUI-Cosmos3 (sin ramas git de diffusers o transformers), Python directo mediante cosmos3_convrot.py con kernels CUDA de comfy-kitchen, y los pipelines estándar de Diffusers y Transformers para el modelo base.
- Latencia y throughput: en L4, Image-to-Video 121f tarda 111,0 s (INT8) / 111,8 s (INT6) / 111,7 s (INT4) frente a 119,8 s del BF16; 49f tarda 41,2-41,7 s frente a 44,3 s del BF16. Text-to-Image tarda 9,7-10,7 s frente a 7,6 s del BF16. AID tarda 39,1-39,3 s frente a 42,6 s del BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Edge-ConvRot (INT8/INT6/INT4) | no disponible (transformer BF16 de 6,74 GB) | no disponible | Fidelidad alta frente a BF16 (Cos > 0,98 en T2I INT8) | openmdw1.1-license | Hugging Face, 110 descargas |
| nvidia/Cosmos3-Edge (BF16) | no disponible (6,74 GB el transformer) | no disponible | Referencia baseline | openmdw1.1-license | Hugging Face (modelo base) |
| Otras cuantizaciones de Cosmos3-Edge | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada; la comparativa se limita al modelo base BF16 del que derivan estos checkpoints.

## Limitaciones y advertencias

- La cuantización INT4 introduce una degradación notable en Text-to-Image (SSIM medio 0,70972 frente a 0,90768 en INT8) y en Image-to-Video oficial 121f (PSNR 21,29 dB frente a 24,92 dB en INT8), por lo que no es recomendable para producción cuando la fidelidad visual es crítica.
- El modo VLM Understanding en INT4 reduce el acuerdo top-1 al 92,6% frente al 97,8% en INT8, lo que puede afectar a tareas de razonamiento sensibles.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación ni limitaciones de idioma del modelo base.
- La licencia openmdw1.1-license (other) debe revisarse antes de uso comercial; no se detallan en la información disponible las restricciones específicas de uso comercial.
- El repositorio tiene 110 descargas y 0 likes, con fecha de creación en diciembre de 2026, lo que indica una adopción muy limitada y ausencia de validación comunitaria extensa.
- La integración en ComfyUI depende del nodo personalizado incluido; no se garantiza compatibilidad con versiones futuras de ComfyUI ni con flujos que requieran ramas de desarrollo de diffusers o transformers.
- El tamaño del repo (10,0 GB) incluye los tres checkpoints y material de comparación; el despliegue en producción debe seleccionar un único checkpoint según el compromiso tamaño/fidelidad.

## Enlaces

- Hugging Face: https://huggingface.co/SUSSYEATING/Cosmos3-Edge-ConvRot
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge
- Licencia: https://openmdw.ai/license/1-1/
- Métricas completas: metrics/cosmos3_edge_eval_summary.json (en el repositorio)
- Nodo ComfyUI: ComfyUI-Cosmos3/ (en el repositorio)
- Script Python: cosmos3_convrot.py (en el repositorio)
