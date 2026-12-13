# ussoewwin/SeedVR2-VAE-TenorRT-Engine-for-Blackwell

## Resumen

SeedVR2 VAE TensorRT Engine for Blackwell no es un modelo de lenguaje, sino un paquete de motores TensorRT precompilados (ficheros `.rtxplan`) para el VAE oficial de SeedVR2 (`seedvr2_ema_vae_fp16`). Lo publica el usuario ussoewwin como complemento de su nodo personalizado para ComfyUI, y su objetivo es acelerar la codificacion y decodificacion del VAE del pipeline de upscaling de video SeedVR2 sobre GPUs NVIDIA Blackwell.

El repositorio contiene planes de ejecucion compilados especificamente para arquitecturas de Compute Capability `sm_100` y `sm_120`, lo que abarca las RTX 5090, 5080, 5070, 5060 y 5050, ademas de GPUs workstation y de centro de datos Blackwell. Al tratarse de binarios TensorRT y no de pesos en sentido estricto, el "modelo" herede la licencia Apache-2.0 del VAE original de Comfy-Org y de la base SeedVR de ByteDance.

Su relevancia es practica: elimina la necesidad de compilar los motores TensorRT en local, un paso costoso y sensible a la version de TensorRT, CUDA y driver, y ofrece variantes por numero de frames (21, 45, 1) y tamano de tile (512, 1024) para ajustar el consumo de VRAM en el upscaling de video.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE de SeedVR2 compilado como plan TensorRT (`.rtxplan`); red neuronal convolucional/transformer de autoencoder, no disponible el detalle exacto |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision/video, no de texto) |
| Tipos de cuantizacion | no disponible; los motores se compilan a partir del checkpoint `seedvr2_ema_vae_fp16.safetensors` (FP16) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache-2.0 (heredada de ByteDance-Seed/SeedVR y Comfy-Org/SeedVR2); el runtime TensorRT se rige por la NVIDIA TensorRT Software License Agreement |
| Formato de pesos | `.rtxplan` (planes TensorRT precompilados); el checkpoint base es safetensors |
| Tamano del repositorio | 27,6 GB |
| Pipeline | video-to-video |
| Hardware objetivo | NVIDIA Blackwell, Compute Capability `sm_100` / `sm_120` |
| Variantes incluidas | encoder y decoder, con `engine_frames` 21 / 45 / 1 y `engine_tile` 512 / 1024 |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: distribuye artefactos de compilacion TensorRT generados a partir del VAE oficial de SeedVR2 (`seedvr2_ema_vae_fp16`). La arquitectura subyacente es el VAE del sistema SeedVR2 de ByteDance Seed, un autoencoder orientado a restauracion y upscaling de video que opera sobre representaciones latentes por fotograma. Los planes `.rtxplan` contienen grafos optimizados y fusionados por TensorRT, con kernels seleccionados para la arquitectura Blackwell, de modo que la inferencia evita la sobrecarga de compilacion en tiempo de ejecucion.

La innovacion principal es la especializacion por hardware y por forma de entrada: existen motores separados para encoder y decoder, con dimensiones de lote temporal fijas (21 o 45 frames, o 1 frame para imagen) y tamanos de tile de 512 o 1024 pixeles. Esa especializacion permite que TensorRT aplique optimizaciones estaticas de memoria y planificacion de kernels que no serian posibles con formas dinamicas. No se documentan datos de entrenamiento, regimen de RLHF/DPO ni innovaciones de decodificacion, porque el autor no entrena el modelo.

## Capacidades

- Codificacion y decodificacion latente para upscaling de video con SeedVR2, aceleradas mediante TensorRT.
- Upscaling de video a resoluciones superiores con procesamiento por tiles de 512 o 1024 pixeles.
- Procesamiento por lotes temporales de 21 o 45 fotogramas, y modo de fotograma unico para imagen-a-imagen.
- Integracion directa en ComfyUI mediante los nodos `SeedVR2 Load TensorRT VAE Encoder` y `SeedVR2 Load TensorRT VAE Decoder`.
- Deteccion automatica de los ficheros `.rtxplan` presentes en las carpetas soportadas, que rellenan los desplegables de frames y tile.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues: es un componente de vision por computador.

## Casos de uso

- Restauracion y upscaling de metraje de archivo: el motor decoder acelera la reconstruccion de detalle en videos de baja resolucion, y las variantes de tile permiten ajustar el uso de VRAM a la GPU disponible.
- Postproduccion en ComfyUI: se conectan los nodos cargadores al nodo `SeedVR2 Video Upscaler` para sustituir el VAE estandar por la version TensorRT y reducir el tiempo por clip en flujos ya existentes.
- Escalado de clips cortos en RTX 5090/5080: con `engine_frames` 45 y tile 1024 se aprovecha el mayor ancho de banda de memoria de Blackwell para lotes temporales largos.
- Despliegue en GPUs de gama media Blackwell (5060/5050): las variantes de tile 512 y 21 frames reducen la huella de memoria y permiten ejecutar el upscaler en tarjetas con menos VRAM.
- Procesamiento de imagenes sueltas: la variante de 1 frame sirve para upscaling imagen-a-imagen dentro del mismo pipeline.
- Pipelines de restauracion automatizada por lotes: al evitar la compilacion de motores en cada arranque, el coste de inicializacion se reduce y el procesamiento por lotes resulta mas predecible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de PSNR, SSIM, LPIPS ni comparativas de velocidad (FPS) frente al VAE sin TensorRT.

## Requisitos de hardware

- GPU exclusivamente NVIDIA Blackwell con Compute Capability `sm_100` o `sm_120`: RTX 5090, 5080, 5070, 5060, 5050 y equivalentes workstation o de centro de datos. Los planes no son portables a arquitecturas anteriores (Ada, Ampere, Hopper).
- VRAM estimada: no disponible de forma explicita; depende de la combinacion de `engine_frames` (21/45) y `engine_tile` (512/1024). Las variantes de tile 512 y 21 frames son las de menor huella.
- Tamano del repositorio de 27,6 GB, que incluye todas las variantes de encoder y decoder; conviene descargar solo los planes necesarios.
- Despliegue: ComfyUI con el nodo `ComfyUI-SeedVR2-VideoUpscaler-with-TensorRT`; los motores se colocan en `custom_nodes/.../tensorrt_backend/artifacts/` o en `ComfyUI/models/tensorrt/seedvr2/`.
- Runtime: NVIDIA TensorRT, sujeto a su propia licencia de software; la version de TensorRT, CUDA y driver debe ser compatible con los planes precompilados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Hardware objetivo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SeedVR2 VAE TensorRT Engine for Blackwell (este) | Planes TensorRT del VAE de SeedVR2 | Blackwell `sm_100`/`sm_120` | `.rtxplan` | Apache-2.0 (runtime TensorRT aparte) | Hugging Face, 0 descargas |
| Comfy-Org/SeedVR2 | Checkpoint VAE oficial en FP16 | Cualquier GPU compatible con PyTorch | safetensors | Apache-2.0 | Hugging Face |
| ComfyUI-SeedVR2_VideoUpscaler (NumZ) | Implementacion ComfyUI sin TensorRT | GPUs NVIDIA generales | nodo + safetensors | no disponible en la informacion | GitHub |
| VRGDG-SeedVR2-TensorRT-Studio | Inspiracion para la arquitectura TensorRT del VAE | no disponible | no disponible | no disponible | GitHub |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling; cualquier evaluacion debe hacerse como componente de vision.
- Dependencia estricta de hardware: los planes solo funcionan en GPUs Blackwell con `sm_100` o `sm_120`; en otras arquitecturas fallaran o no cargaran.
- Dependencia de version: los `.rtxplan` estan ligados a versiones concretas de TensorRT, CUDA y driver; una actualizacion incompatible puede invalidar los motores.
- Formas fijas: los motores estan compilados para combinaciones concretas de frames y tile, sin formas dinamicas; entradas fuera de esas dimensiones requieren otro plan.
- El runtime TensorRT se rige por la NVIDIA TensorRT Software License Agreement, distinta de la Apache-2.0 del repositorio; conviene revisarla para uso comercial.
- El autor publica un audit de backdoors con veredictos en su repositorio de cuantizacion; se recomienda consultarlo antes de usar los artefactos en produccion.
- Repositorio con 0 descargas y 8 likes en el momento de la consulta: ecosistema pequeno y poca validacion externa.
- Riesgo de alucinacion no aplica; el riesgo relevante es la generacion de detalle artificial en el upscaling, que puede introducir texturas inexistentes en el metraje original.

## Enlaces

- Hugging Face: https://huggingface.co/ussoewwin/SeedVR2-VAE-TenorRT-Engine-for-Blackwell
- Nodo ComfyUI con soporte TensorRT: https://github.com/ussoewwin/ComfyUI-SeedVR2-VideoUpscaler-with-TensorRT
- Workflow de ejemplo: https://github.com/ussoewwin/ComfyUI-SeedVR2-VideoUpscaler-with-TensorRT/blob/main/example_workflows/SeedVR2_tensorrt_decode.json
- SeedVR / SeedVR2 (ByteDance Seed): https://github.com/ByteDance-Seed/SeedVR
- Checkpoint VAE oficial: https://huggingface.co/Comfy-Org/SeedVR2
- Implementacion ComfyUI de NumZ: https://github.com/numz/ComfyUI-SeedVR2_VideoUpscaler
- Inspiracion TensorRT: https://github.com/vrgamegirl19/VRGDG-SeedVR2-TensorRT-Studio
- NVIDIA TensorRT: https://developer.nvidia.com/tensorrt
- Licencia TensorRT: https://docs.nvidia.com/deeplearning/tensorrt/sla/index.html
- Audit de backdoors: https://github.com/ussoewwin/Hybrid-Sensitivity-Weighted-Quantization/blob/main/md/backdoor/Backdoor_Audit_Verdicts.md
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
