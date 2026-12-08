# Voxoul/SDForcer

## Resumen

SDForcer es un conjunto de modelos de generación 3D a partir de una sola imagen, publicado por el desarrollador independiente Voxoul bajo licencia MIT. El repositorio agrupa un VAE de forma propio (`SDForcerShapeEncoder` y `SDForcerShapeDecoder`) y un pipeline completo de imagen a 3D denominado Pixal3D-SDForcer (`Pixal3DSDForcerImageTo3DPipeline`), que reconstruye geometría y textura de objetos a partir de una fotografía de entrada.

Técnicamente se apoya en una arquitectura de flow matching con transformers de difusión (DiT) de aproximadamente 1.300 millones de parámetros en bf16 para cada etapa (estructura dispersa, forma a 512/1024/1536 y textura), combinada con codificadores y decodificadores convolucionales 3D y condicionamiento visual mediante DINOv3 ViT-L/16 multicapa. El modelo reutiliza componentes de Pixal3D y TRELLIS.2 y entrena las etapas de forma y textura sobre latentes propios de SDForcer.

Su relevancia radica en que ofrece un pipeline de imagen a 3D con textura y materiales empaquetado de forma reproducible (manifiesto de checksums, `pipeline.json` con todas las etapas y samplers) y con código de inferencia abierto (CLI, app Gradio y nodos de ComfyUI). No es un modelo de lenguaje: no genera texto ni código, sino mallas 3D texturizadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Flow matching con DiT (difusión transformer) para estructura, forma y textura; VAE convolucional 3D propio para forma; codificadores/decodificadores 3D para textura |
| Parámetros totales | Aproximadamente 1,3B por cada DiT de etapa (varias etapas); VAE y decodificadores adicionales de tamaño no disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo imagen a 3D, no de texto) |
| Tipos de cuantización | Pesos en bf16 (DiT) y fp16 (decodificadores y VAE); no se documentan cuantizaciones adicionales |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | MIT para los modelos del repo; componentes de terceros con licencias propias (algunas no comerciales o solo investigación) |
| Formato de pesos | safetensors (pesos) + JSON (clase y argumentos por modelo) |

## Arquitectura y entrenamiento

El pipeline se organiza en etapas encadenadas: un flujo de estructura dispersa (`ss_flow_img_dit_1_3B_64_bf16`) con su decodificador de estructura (`ss_dec_conv3d_16l8_fp16`), un flujo de forma a resolución 512 y otro a 1024/1536 (`slat_flow_img2shape_pixal3d_sdforcer_dit_1_3B_*`), un decodificador y codificador de forma propios (`SDForcerShapeDecoder`/`SDForcerShapeEncoder`, f16c32) y un flujo de textura con observaciones (`slat_flow_imgshape2tex_pixal3d_sdforcer_dit_1_3B_1024_bf16`) junto con codificador y decodificador de textura. Las etapas de forma y textura se entrenaron sobre latentes de SDForcer, mientras que la estructura y algunos decodificadores provienen de Pixal3D y TRELLIS.2.

El condicionamiento de imagen usa DINOv3 ViT-L/16 multicapa, con un mecanismo de visibilidad en cascada en la etapa de 512. El pipeline incorpora modelos auxiliares para tareas concretas: eliminación de fondo (RMBG-2.0), estimación de campo de visión (MoGE-2), detección de caras (incluida anime) y un modelo de materiales basado en Qwen-Image-2.1 con adaptador SUPRA-Tex. No se detalla en la información disponible el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO (no aplicables en este dominio).

## Capacidades

- Reconstrucción 3D de objetos a partir de una única imagen, con geometría y textura.
- Generación de forma en varias resoluciones (512, 1024 y 1536).
- Texturización con observaciones de imagen y estimación de materiales.
- Etapa de estructura dispersa previa al modelado de forma.
- Codificación y decodificación de forma propias (reconstrucción vía `example_recon.py`).
- Eliminación automática de fondo y estimación de campo de visión como preprocesado.
- Detección de caras, incluida estilización anime, para vistas de cabeza.
- Integración en flujos de trabajo: CLI, app Gradio y nodos de ComfyUI.
- No soporta tool calling, agentes ni generación de texto; no es multilingüe en sentido lingüístico.

## Casos de uso

- Prototipado de assets 3D para videojuegos: a partir de un concepto 2D se obtiene una malla texturizada que sirve como base para retopología y ajuste manual, gracias a las etapas de forma a 1024/1536.
- Escaneo y digitalización de productos: una foto de catálogo se convierte en modelo 3D con textura para visores web o configuradores, usando el flujo de textura con observaciones.
- Realidad aumentada y comercio electrónico: generación de modelos 3D ligeros para previsualización de productos en el móvil, con eliminación de fondo automática como preprocesado.
- Reconstrucción de cabezas y avatares: la detección de caras (realistas y anime) permite encuadrar y procesar retratos para crear avatares 3D.
- Creación de contenido para impresión 3D: obtención de geometría a partir de una imagen de referencia, revisando después la malla con el codificador/decodificador de forma.
- Investigación en generación 3D: el pipeline reproducible con `pipeline.json`, checksums y latentes propios facilita experimentos de ablación sobre forma y textura.
- Integración en pipelines de artistas técnicos: los nodos de ComfyUI permiten encadenar SDForcer con otros modelos dentro de un flujo de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 64,4 GB, por lo que se necesita espacio en disco suficiente para los pesos y los modelos de terceros (DINOv3, RMBG-2.0, MoGE-2, Qwen-Image-2.1, SUPRA-Tex, NAF).
- VRAM estimada: no disponible en la información proporcionada; los DiT de 1,3B en bf16 y los modelos auxiliares (incluido Qwen-Image-2.1 para materiales) sugieren requisitos elevados, pero no se confirma cifra.
- GPU recomendadas: no disponible; por el tamaño de los componentes, se espera el uso de GPU de datacenter (A100/H100) o consumer de gama alta, sin dato oficial.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: código propio con CLI, app Gradio y nodos de ComfyUI; descarga vía `hf download`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDForcer | Imagen a 3D (flow matching DiT + VAE propio) | ~1,3B por DiT de etapa | No aplica | MIT (con componentes de terceros restringidos) | Hugging Face + GitHub |
| Pixal3D | Imagen a 3D (origen de varias etapas) | No disponible | No aplica | No disponible | Referenciado en el repo |
| TRELLIS.2 | Imagen a 3D (origen del codificador de textura) | No disponible | No aplica | No disponible | Referenciado en el repo |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni mantiene conversaciones; cualquier uso en ese sentido no es válido.
- Depende de modelos de terceros con licencias restrictivas: RMBG-2.0 es CC BY-NC 4.0 (no comercial), y Qwen-Image-2.1 y el adaptador SUPRA-Tex son solo para investigación; esto limita el uso comercial del pipeline completo salvo que se sustituyan o se ejecute con `--no_observation`.
- DINOv3 y RMBG-2.0 son modelos con acceso restringido (gated): requieren aceptar la licencia y autenticarse en Hugging Face.
- La calidad de la reconstrucción depende de la imagen de entrada; no se documentan métricas de fidelidad ni tasas de error.
- Riesgo de geometrías o texturas incorrectas en objetos oclusionados o con iluminación atípica, inherente a la reconstrucción desde una sola vista.
- No se documentan sesgos ni evaluaciones de robustez.
- El repositorio no incluye los modelos de terceros; hay que descargarlos por separado siguiendo las rutas de `pipeline.json`.
- No se especifican requisitos mínimos de hardware ni tiempos de inferencia, lo que dificulta planificar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Voxoul/SDForcer
- Código de inferencia (CLI, Gradio, ComfyUI): https://github.com/Voxoul/SDForcer
- DINOv3 ViT-L/16: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- NAF (código): https://github.com/valeoai/NAF
- NAF (pesos): https://github.com/valeoai/NAF/releases/download/model/naf_release.pth
- RMBG-2.0: https://huggingface.co/briaai/RMBG-2.0
- MoGE-2 ViT-L: https://huggingface.co/Ruicheng/moge-2-vitl
- Qwen-Image-2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- SUPRA-Tex (adaptador de material): https://huggingface.co/supra3d/supra-tex/tree/main/material
- Detección de caras anime: https://huggingface.co/deepghs/anime_face_detection/tree/main/face_detect_v1.4_s
