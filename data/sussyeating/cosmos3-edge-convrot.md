# SUSSYEATING/Cosmos3-Edge-ConvRot

## Resumen

Cosmos3-Edge-ConvRot es un paquete de checkpoints cuantizados del modelo ómnimodal `nvidia/Cosmos3-Edge`, publicado por el usuario SUSSYEATING en Hugging Face el 17 de diciembre de 2026 y actualizado el 31 de diciembre de 2026. Se distribuye como archivos `.safetensors` únicos ("diffusion-single-file") en tres niveles de precisión —INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`) e INT4 (`asym_w4a8_int8`)— que comprimen el transformer original de 6,74 GB en BF16 a 3,92 GB, 3,40 GB y 2,69 GB, respectivamente (reducciones del 41,8 %, 49,6 % y 60,1 %).

Cada checkpoint permite ejecutar tanto el pipeline de generación y dinámica de Diffusers (Image-to-Video, Text-to-Image, Action Forward Dynamics y Action Inverse Dynamics) como el modelo multimodal de razonamiento de Transformers (comprensión VLM con y sin etiquetas think). La cuantización se aplica de forma estrictamente uniforme —un único ancho de bit— sobre las 336 capas lineales MoT del modelo (168 de Understanding y 168 de Generation), sin capas mixtas de respaldo.

La relevancia práctica reside en que habilita la ejecución del modelo base en GPU de consumo y en entornos ComfyUI sin dependencias de ramas de desarrollo de Diffusers o Transformers, mediante el paquete de nodos ComfyUI-Cosmos3 y kernels CUDA nativos de `comfy-kitchen`. El repo ocupa 10,0 GB y acumula 284 descargas y 0 «likes» en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ómnimodal con bloques MoT (Mixture of Transformers): 336 capas lineales, 168 de Understanding y 168 de Generation; base `nvidia/Cosmos3-Edge` |
| Parametros totales | no disponible (tamaño de pesos: 6,74 GB en BF16; 3,92 GB INT8; 3,40 GB INT6; 2,69 GB INT4) |
| Parametros activos | no disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`); cuantización ConvRot |
| Idiomas soportados | no disponible |
| Licencia | openmdw1.1-license (etiquetada como `other` en el repo) |
| Formato de pesos | safetensors (`diffusion-single-file`) |

## Arquitectura y entrenamiento

El modelo base es `nvidia/Cosmos3-Edge`, presentado como un modelo ómnimodal con una arquitectura de bloques MoT (Mixture of Transformers) que separa explícitamente dos conjuntos de capas: 168 capas lineales para la parte de Understanding (razonamiento multimodal tipo VLM) y 168 para la parte de Generation (difusión para imagen y vídeo). Los checkpoints aquí publicados no son un entrenamiento nuevo, sino una cuantización post-entrenamiento de esos pesos: la técnica ConvRot se aplica de forma homogénea, manteniendo un único ancho de bits en las 336 capas lineales, lo que según el autor evita «capas mixtas de respaldo».

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones de entrenamiento del modelo base. Sí se documenta que la cuantización se apoya en kernels CUDA nativos de `comfy-kitchen` y que el pipeline cubre tanto los módulos de difusión (Image-to-Video, Text-to-Image, Action Forward Dynamics, Action Inverse Dynamics) como la inferencia multimodal con etiquetas think, lo que sugiere que el modelo base integra un modo de razonamiento explícito en su rama de Understanding.

## Capacidades

- Generación de texto a imagen (Text-to-Image), incluyendo resoluciones de 640×640 y 832×480.
- Generación de vídeo a partir de una imagen (Image-to-Video) con secuencias de hasta 121 fotogramas (evaluado también con 49 fotogramas).
- Razonamiento multimodal de tipo VLM (pipeline `any-to-any`): comprensión de imagen junto con texto.
- Modo de razonamiento con etiquetas think, evaluado en 6 sondas (probes) tanto con etiquetas think como en modo directo (plain).
- Acción y dinámica en robótica: Action Forward Dynamics sobre datos UMI (32 fotogramas) y Action Inverse Dynamics sobre conducción autónoma (vector de 9 dimensiones, 2 clips).
- Integración nativa con ComfyUI mediante el paquete de nodos ComfyUI-Cosmos3 (registrado en el ComfyUI Registry).
- Ejecución directa en Python mediante el script `cosmos3_convrot.py` con kernels CUDA de `comfy-kitchen`.
- Compatibilidad con Diffusers y Transformers, sin necesidad de ramas de desarrollo de esas librerías.
- Soporte de tool calling / function calling y de agentes: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Generación de vídeo a partir de una imagen en producción de contenidos: el checkpoint INT8 produce secuencias de 121 fotogramas a 832×480 con una similitud coseno de 0,9936 respecto al modelo BF16 y un pico de VRAM de 10,47 GB, lo que permite renderizar clips cortos en una GPU de 24 GB como la NVIDIA L4.
- Creación de prototipos de imagen fija mediante Text-to-Image: con `length=1` se obtienen imágenes de 640×640 o 832×480 con una similitud coseno media de 0,98388 (INT8) frente al baseline, en 9,7 s por imagen y 6,89 GB de VRAM.
- Investigación en robótica con Action Forward Dynamics: el checkpoint INT6 alcanza una similitud coseno de 0,99978 y un PSNR de 41,74 dB sobre 32 fotogramas UMI, suficiente para simulación y generación de rollouts de política manipulativa.
- Predicción de trayectorias en conducción autónoma: el modo Action Inverse Dynamics reconstruye vectores de acción de 9 dimensiones con un error absoluto medio de 0,00140 (INT8) y un coseno de 0,999993, lo que hace viable su uso en pipelines de planificación a partir de vídeo.
- Evaluación de modelos VLM mediante sondas de conocimiento: la rama de Understanding con etiquetas think puede ejecutarse en 4,13 GB de VRAM (INT8) con una concordancia Top-1 del 97,8 % respecto al BF16, útil para comparar respuestas cualitativas en entornos de anotación.
- Despliegue de demostraciones interactivas en ComfyUI: el paquete ComfyUI-Cosmos3 permite a artistas técnicos encadenar nodos de Text-to-Image, Image-to-Video y VQA sin modificar el entorno de Python ni instalar Diffusers desde git.
- Ajuste fino económico o pruebas de ablación: al reducir el transformer de 6,74 GB a 2,69 GB en INT4, es posible cargar el modelo completo en GPUs de gama de consumo para experimentación académica a menor coste de memoria.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan las tres cuantizaciones con el baseline BF16 en una NVIDIA L4 de 24 GB. No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible; los números corresponden a métricas de fidelidad frente al modelo en precisión completa.

Razonamiento multimodal (6 sondas, con y sin etiquetas think):

| Tier | Mean KL | Top-1 Agreement | Peak VRAM |
|---|---:|---:|---:|
| BF16 Baseline | ref | ref | 5,46 GB |
| INT8 ConvRot | 0,00308 | 97,8 % | 4,13 GB |
| INT6 ConvRot | 0,00560 | 98,1 % | 3,89 GB |
| INT4 ConvRot | 0,04436 | 92,6 % | 3,53 GB |

Image-to-Video (832×480, 121 fotogramas oficial y 49 fotogramas no vistos):

| Tier | 121f Cos / SSIM / PSNR / LPIPS | 49f Cos / SSIM / PSNR / LPIPS | Tiempo (121f / 49f) | Peak VRAM |
|---|---|---|---|---:|
| BF16 Baseline | ref | ref | 119,8 s / 44,3 s | 13,28 GB |
| INT8 ConvRot | 0,99360 / 0,7819 / 24,92 dB / 0,0775 | 0,99789 / 0,9271 / 29,39 dB / 0,0186 | 111,0 s / 41,2 s | 10,47 GB |
| INT6 ConvRot | 0,99431 / 0,8143 / 25,43 dB / 0,0731 | 0,99762 / 0,9227 / 28,86 dB / 0,0195 | 111,8 s / 41,7 s | 10,02 GB |
| INT4 ConvRot | 0,98535 / 0,6700 / 21,29 dB / 0,1464 | 0,99699 / 0,9075 / 27,85 dB / 0,0234 | 111,7 s / 41,7 s | 9,29 GB |

Text-to-Image (3 escenas, 640×640 y 832×480):

| Tier | Cosine Mean | SSIM Mean | PSNR Mean | LPIPS Mean | Tiempo | Peak VRAM |
|---|---:|---:|---:|---:|---:|---:|
| BF16 Baseline | ref | ref | ref | ref | 7,6 s | 9,70 GB |
| INT8 ConvRot | 0,98388 | 0,90768 | 23,06 dB | 0,0599 | 9,7 s | 6,89 GB |
| INT6 ConvRot | 0,97052 | 0,84342 | 20,04 dB | 0,1191 | 10,7 s | 6,43 GB |
| INT4 ConvRot | 0,94692 | 0,70972 | 16,58 dB | 0,2294 | 10,7 s | 5,70 GB |

Action Forward Dynamics (UMI, 32 fotogramas) y Action Inverse Dynamics (AV, 9 dimensiones × 2 clips):

| Tier | AFD Cos / SSIM / PSNR / LPIPS | AID Trajectory Cos / MAE / RMSE | Tiempo AID |
|---|---|---|---:|
| BF16 Baseline | ref | ref | 42,6 s |
| INT8 ConvRot | 0,99994 / 0,9968 / 46,46 dB / 0,0012 | 0,999993 / 0,00140 / 0,00193 | 39,1 s |
| INT6 ConvRot | 0,99978 / 0,9904 / 41,74 dB / 0,0032 | 0,999992 / 0,00154 / 0,00211 | 39,3 s |
| INT4 ConvRot | 0,99643 / 0,9215 / 30,37 dB / 0,0312 | 0,999976 / 0,00287 / 0,00396 | 39,3 s |

## Requisitos de hardware

- VRAM estimada para inferencia, según los datos medidos en NVIDIA L4 (24 GB): Text-to-Image 6,89 GB (INT8), 6,43 GB (INT6) y 5,70 GB (INT4) frente a 9,70 GB en BF16; Image-to-Video 10,47 GB (INT8), 10,02 GB (INT6) y 9,29 GB (INT4) frente a 13,28 GB en BF16; VLM Understanding 4,13 GB (INT8), 3,89 GB (INT6) y 3,53 GB (INT4) frente a 5,46 GB en BF16.
- GPU recomendadas: NVIDIA L4 para los números publicados; el perfil de VRAM (por debajo de 11 GB en todos los modos) es compatible con tarjetas de consumo de 12–16 GB (por ejemplo, RTX 3060 de 12 GB, RTX 4070 Ti de 12 GB o RTX 4080 de 16 GB) en el modo INT8, y con tarjetas de 8–10 GB en INT4 para T2I y Understanding. No se han publicado mediciones en A100, H100 ni RTX 4090.
- Opciones de despliegue: ComfyUI mediante el paquete de nodos ComfyUI-Cosmos3 (disponible en el ComfyUI Registry), script Python `cosmos3_convrot.py` con kernels CUDA de `comfy-kitchen`, integración con Diffusers y Transformers, y uso del formato safetensors de archivo único. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: en la L4, 111,0 s para 121 fotogramas y 41,2 s para 49 fotogramas en Image-to-Video INT8; 9,7 s por imagen en Text-to-Image INT8; 39,1 s para 32 fotogramas de AFD o 2 clips de AID en INT8. El throughput de tokens para el modo Understanding no está publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SUSSYEATING/Cosmos3-Edge-ConvRot | no disponible (6,74 GB BF16 / 2,69–3,92 GB cuantizado) | no disponible | Fidelidad frente a BF16: Top-1 Agreement 97,8 % (INT8), 98,1 % (INT6), 92,6 % (INT4); I2V Cos 0,9936 (INT8) | openmdw1.1-license | Hugging Face, 284 descargas, 0 likes |
| nvidia/Cosmos3-Edge (base BF16) | no disponible (6,74 GB de transformer BF16) | no disponible | Referencia para todas las métricas de esta ficha (Peak VRAM 13,28 GB en I2V) | licencia del modelo base (no detallada aquí) | Hugging Face, mantenido por NVIDIA |
| Cosmos3-Edge en otros formatos cuantizados (INT8/INT6/INT4 alternativos) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la información disponible otros modelos de la misma categoría (ómnimodal con generación de vídeo y razonamiento VLM) con cifras comparables; la única referencia directa es su modelo base BF16.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: en INT4, la similitud coseno de Text-to-Image baja a 0,94692, el PSNR a 16,58 dB y el LPIPS sube a 0,2294, y el Top-1 Agreement en Understanding cae al 92,6 % (Mean KL de 0,04436). En contextos que requieran alta fidelidad visual o de razonamiento conviene preferir INT8 o INT6.
- Los benchmarks publicados son de fidelidad frente al BF16, no métricas de calidad intrínseca; no hay evidencia en la información disponible sobre rendimiento en tareas de usuario final ni comparación con modelos alternativos.
- No se dispone de datos sobre sesgos, cobertura idiomática, longitud de contexto ni alucinación del modelo base en la información proporcionada.
- La licencia `openmdw1.1-license` (enlace https://openmdw.ai/license/1-1/) está etiquetada como `other` en el repositorio; antes de un uso comercial debe verificarse el texto completo de la licencia y, en su caso, la del modelo base `nvidia/Cosmos3-Edge`.
- La integración con ComfyUI requiere instalar el paquete de nodos ComfyUI-Cosmos3 o disponer de los kernels CUDA de `comfy-kitchen`; no se han publicado resultados en otras plataformas (A100, H100, RTX 4090) ni en entornos sin GPU CUDA.
- El repositorio está gestionado por un usuario individual (SUSSYEATING), no por NVIDIA; la trazabilidad de los pesos conviene validarla frente al modelo base oficial.
- El tamaño total del repositorio (10,0 GB) frente al tamaño de cada checkpoint individual (2,69–3,92 GB) implica que la descarga completa incluye los tres niveles y los archivos de comparación, lo que hay que tener en cuenta en el almacenamiento.
- El modelo está fechado en diciembre de 2026 y se ha actualizado recientemente (31 de diciembre de 2026); pueden producirse cambios no contemplados en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SUSSYEATING/Cosmos3-Edge-ConvRot
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Paquete de nodos ComfyUI: https://github.com/SUSSYEATING/ComfyUI-Cosmos3
- Registro de ComfyUI: https://registry.comfy.org/nodes/comfyui-cosmos3
- Script de inferencia: https://huggingface.co/SUSSYEATING/Cosmos3-Edge-ConvRot/blob/main/cosmos3_convrot.py
- Métricas completas: https://huggingface.co/SUSSYEATING/Cosmos3-Edge-ConvRot/blob/main/metrics/cosmos3_edge_eval_summary.json
- Checkpoint INT8: https://huggingface.co/SUSSYEATING/Cosmos3-Edge-ConvRot/blob/main/cosmos3-edge-int8-convrot.safetensors
- Checkpoint INT6: https://huggingface.co/SUSSYEATING/Cosmos3-Edge-ConvRot/blob/main/cosmos3-edge-int6-convrot.safetensors
- Checkpoint INT4: https://huggingface.co/SUSSYEATING/Cosmos3-Edge-ConvRot/blob/main/cosmos3-edge-int4-convrot.safetensors
