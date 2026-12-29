# peonist-ai/pixal3d-loom

## Resumen
Pixal3D Loom es un paquete listo para ejecutar del modelo TencentARC/Pixal3D, un generador image-to-3D de un solo uso que convierte una imagen sin postura (sin camara ni pose explicitas) en una malla 3D cerrada con mapeo UV y materiales PBR en formato `.glb`. Lo publica el usuario peonist-ai bajo el formato "Loom" de su proyecto textiles, y esta preconfigurado para ejecutarse en GPUs integradas AMD Strix Halo (gfx1151) mediante el servidor halogen-flash-server.

El paquete empaqueta los pesos originales de Pixal3D (con backbone TRELLIS.2), BiRefNet para segmentacion, MoGe v1 para estimacion de FOV de camara y NAF para upsampling guiado, todo con pesos ya preparados en formato safetensors (algunos convertidos a layout channels-last para Loom). El repositorio ocupa 16,4 GB.

Su relevancia radica en ofrecer inferencia local de image-to-3D de calidad PBR directamente sobre hardware AMD integrado sin pasos de conversion ni PyTorch, algo poco habitual en esta categoria de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone TRELLIS.2 (image-to-3D); incluye DINOv3-ViT-L/16, MoGe v1, BiRefNet y NAF como componentes auxiliares |
| Parametros totales | No disponible (repo de 16,4 GB; el paquete incluye TRELLIS.2-4B y TRELLIS-image-large entre otros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (modelo de vision/3D, no texto) |
| Tipos de cuantizacion | No disponible (pesos safetensors BF16/canales-last preparados para Loom) |
| Idiomas soportados | No disponibles (modelo de imagen a 3D, no linguistico) |
| Licencia | Meta DINOv3 License (por los pesos de DINOv3); componentes MIT/Apache-2.0 y programa Loom Apache-2.0 |
| Formato de pesos | safetensors (weights/, parameter/) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura de Pixal3D de TencentARC construida sobre el backbone TRELLIS.2, orientada a generar mallas 3D cerradas con coordenadas UV y texturas PBR a partir de una sola imagen sin pose previa. El pipeline integra el modelo principal Pixal3D/TRELLIS.2 junto con componentes auxiliares: DINOv3-ViT-L/16 como extractor visual, MoGe v1 para estimar el FOV de camara, BiRefNet para segmentacion del objeto y NAF para upsampling guiado. Las resoluciones de salida soportadas son 512 y 1024.

Los pesos principales (`weights/pixal3d/*`, `weights/trellis2/ckpts/*`, `weights/dinov3/model.safetensors`) se mantienen sin cambios respecto a las revisiones upstream fijadas. Los `parameter/*.safetensors` (birefnet_cl, moge_v1_cl, naf_cl, ss_dec_cl, t3d_meta) se han reprocesado en layout channels-last para ser consumibles por Loom. No se dispone de informacion sobre datasets de entrenamiento, numero de tokens ni uso de RLHF/DPO en el paquete publicado; deberia consultarse la model card original de TencentARC/Pixal3D.

## Capacidades
- Generacion de mallas 3D cerradas (watertight) con mapeo UV y materiales PBR exportables a `.glb`
- Reconstruccion image-to-3D a partir de una unica imagen sin pose ni camara conocidas
- Salida configurable en resolucion 512 y 1024
- Estimacion automatica de FOV mediante MoGe v1
- Segmentacion del objeto mediante BiRefNet
- Uso de decodificacion y upsampling guiado (NAF) para texturas
- No incluye generacion de texto, tool calling, agentes ni capacidades linguisticas

## Casos de uso
- Prototipado 3D en estudios de videojuego: convertir conceptos de props a `.glb` cerrados con UV y PBR listos para importar en motores como Godot o Unity, gracias a la salida watertight y a la resolucion 512/1024.
- Catalogos e-commerce con vista 3D: transformar fotos de producto (un solo plano) en mallas PBR para visores web, usando la segmentacion de BiRefNet para aislar el objeto.
- Diseno de producto y fabricacion aditiva: obtener mallas cerradas (watertight) aptas para impresion 3D a partir de una fotografia, con el beneficio de que la topologia cerrada evita reparaciones manuales.
- Escenarios AR/VR: generar assets PBR ligeros en local sobre Strix Halo para experiencias WebXR sin depender de servicios en la nube.
- Preservacion y digitalizacion: reconstruir piezas o modelos fisicos sencillos a partir de una imagen, en entornos sin GPU NVIDIA disponibles.
- Pipelines de investigacion en vision 3D: usar el paquete como baseline reproducible de image-to-3D (con seeds, steps y resolucion configurables) en estudios academicos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (PSNR, Chamfer, F-score, MMLU, HumanEval, etc.) en la informacion disponible. Solo se reportan mediciones de tiempo de inferencia:

| Metrica | Valor (AMD Strix Halo, gfx1151) |
|---|---|
| Tiempo de generacion `.glb` 512 (steps=12) | 52,9 s (~2,0x mas rapido que PyTorch ROCm BF16) |
| Tiempo de generacion `.glb` 1024 | 260,8 s (~2,9x mas rapido que PyTorch ROCm BF16) |

## Requisitos de hardware
- GPU objetivo: AMD Strix Halo (gfx1151) con el servidor halogen-flash-server ≥ 0.25.0
- Requiere podman con acceso a `/dev/kfd` y `/dev/dri` y `--group-add keep-groups`
- Repositorio de 16,4 GB; la memoria unificada de Strix Halo se usa como VRAM efectiva
- No se documenta soporte para GPU NVIDIA ni para GPUs consumer de NVIDIA/AMD convencionales
- No se documentan opciones vLLM, llama.cpp, Ollama ni TGI; el despliegue es exclusivamente mediante halogen-flash-server
- Latencia: 52,9 s por `.glb` 512 y 260,8 s por `.glb` 1024 (medidos en gfx1151 con steps=12)
- Throughput concurrente: no disponible

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pixal3D Loom (este) | Image-to-3D single view | No disponible (repo 16,4 GB) | No aplica | DINOv3 License + MIT/Apache-2.0 | Loom / AMD Strix Halo |
| TencentARC/Pixal3D | Image-to-3D | No disponible | No aplica | MIT (upstream) | Hugging Face / PyTorch ROCm-CUDA |
| microsoft/TRELLIS.2-4B | Image-to-3D | ~4B (nombre del checkpoint) | No aplica | MIT | Hugging Face |
| microsoft/TRELLIS-image-large | Image-to-3D | No disponible | No aplica | MIT | Hugging Face |

## Limitaciones y advertencias
- El acceso al paquete esta restringido por la Meta DINOv3 License (gating automatico); es necesario aceptar la licencia en Hugging Face para descargar los pesos.
- Solo consume imagenes sin pose; imagenes con objetos muy ocluidos o texturas transparentes pueden producir reconstrucciones deficientes.
- No se han publicado evaluaciones cuantitativas de calidad geometrica o de texturas en el material disponible.
- No se ha documentado el conjunto de datos de entrenamiento, por lo que los sesgos del modelo upstream Pixal3D o del extractor DINOv3 se heredan sin analisis.
- Las condiciones de uso comercial dependen de cada componente (MIT/Apache-2.0 mayoritarios, pero DINOv3 bajo su propia licencia); debe revisarse DINOv3-LICENSE.md antes de uso comercial.
- Dependencia estricta de hardware y software especificos: AMD Strix Halo (gfx1151) y halogen-flash-server ≥ 0.25.0; no hay ruta documentada para otras GPU.
- El paquete es un envoltorio Loom, no un modelo nuevo; los pesos provienen de TencentARC/Pixal3D y microsoft/TRELLIS.
- Las etiquetas de gating y el cumplimiento de la licencia son responsabilidad del usuario.

## Enlaces
- Repositorio del paquete: https://huggingface.co/peonist-ai/pixal3d-loom
- Licencia DINOv3: https://huggingface.co/peonist-ai/pixal3d-loom/blob/main/DINOv3-LICENSE.md
- Licencia Loom: https://huggingface.co/peonist-ai/pixal3d-loom/blob/main/ROCM-LOOM-LICENSE
- Modelo base upstream: https://huggingface.co/TencentARC/Pixal3D
- Repositorio GitHub del modelo base: https://github.com/TencentARC/Pixal3D
- Programa Loom de origen: https://github.com/peonist-ai/textiles/tree/main/programs/wenis/pixal3d
- Imagen del servidor: ghcr.io/peonist-ai/halogen-flash-server:0.25.0
- Backbone TRELLIS.2: https://huggingface.co/microsoft/TRELLIS.2-4B
- Backbone TRELLIS-image-large: https://huggingface.co/microsoft/TRELLIS-image-large
- DINOv3 base: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- MoGe v1: https://huggingface.co/Ruicheng/moge-vitl
- NAF: https://huggingface.co/valeoai/NAF
- BiRefNet: https://huggingface.co/ZhengPeng7/BiRefNet
