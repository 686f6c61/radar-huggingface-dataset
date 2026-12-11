# Voxoul/SDForcer

## Resumen

SDForcer es un conjunto de modelos para reconstruccion y generacion de geometria y textura 3D a partir de imagenes, publicado por el usuario Voxoul en Hugging Face. No es un modelo de lenguaje: se trata de un sistema de image-to-3D compuesto por un VAE de forma (SDForcer shape VAE) y un pipeline completo denominado Pixal3DSDForcerImageTo3DPipeline, que encadena varias etapas de flow matching sobre latentes de forma y textura.

El repositorio (25,5 GB) contiene los pesos en formato safetensors junto con ficheros JSON que describen la clase y los argumentos de cada componente, un `pipeline.json` que define el grafo de etapas, samplers y normalizacion de latentes, y un `MANIFEST.sha256` para verificar la integridad. Los modelos base de las etapas de estructura y decodificacion de textura provienen de Pixal3D, mientras que las etapas de shape flow y texture flow se han entrenado sobre latentes propios de SDForcer.

Es relevante para desarrolladores que trabajan en generacion 3D, reconstruccion de activos y pipelines de contenido grafico, ya que ofrece un flujo completo (imagen a malla con textura) con soporte para inferencia por linea de comandos, interfaz Gradio y nodos de ComfyUI, aunque depende de varios modelos auxiliares con licencias restrictivas para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de flow matching sobre latentes (DiT de aproximadamente 1,3B por etapa) con VAE de forma y textura; no es un LLM |
| Parametros totales | No disponible (repo de 25,5 GB con multiples modelos; cada DiT se identifica como 1_3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica; la condicion es una imagen) |
| Tipos de cuantizacion | Pesos en bf16 y fp16 segun el componente; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (modelo de vision/3D, sin interfaz de texto) |
| Licencia | MIT para los modelos del repo; componentes de terceros con licencias propias (algunas no comerciales) |
| Formato de pesos | safetensors (con JSON de configuracion por modelo) |

## Arquitectura y entrenamiento

SDForcer combina un VAE de forma (encoder y decoder `SDForcerShapeEncoder` / `SDForcerShapeDecoder`) con varias etapas de flow matching basadas en DiT de aproximadamente 1,3B parametros. El pipeline encadena: un flow de estructura dispersa (`ss_flow_img_dit_1_3B_64_bf16`) con su decoder (`ss_dec_conv3d_16l8_fp16`), dos etapas de shape flow a resoluciones 512 y 1024/1536 entrenadas sobre latentes de SDForcer, y una etapa de texture flow con observaciones. La condicion de imagen se realiza mediante DINOv3 ViT-L/16 multicapa, y se emplean modelos auxiliares para eliminacion de fondo (RMBG-2.0), estimacion de campo de vision (MoGe-2), upsampling de caracteristicas (NAF) y deteccion de caras para vistas de cabeza.

Las etapas de shape flow y texture flow se entrenaron especificamente sobre latentes de SDForcer, mientras que las etapas de estructura y el decoder de textura provienen de Pixal3D y el encoder de textura de TRELLIS.2. La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO; esa informacion no esta disponible.

## Capacidades

- Generacion de mallas 3D con textura a partir de una imagen de entrada (image-to-3D).
- Reconstruccion de forma mediante el encoder y decoder de forma (`example_recon.py`).
- Generacion de textura condicionada por observaciones de imagen, con opcion de ejecutar sin observaciones (`--no_observation`).
- Soporte de multiples resoluciones de shape flow (512 y 1024/1536).
- Deteccion de caras para vistas de cabeza, incluyendo caras anime y realistas.
- Estimacion automatica de campo de vision y eliminacion de fondo como pasos de preprocesado.
- Integracion con Gradio y ComfyUI ademas de la linea de comandos.
- No dispone de capacidades de texto, razonamiento, codigo, tool calling ni agentes.

## Casos de uso

- Prototipado de activos 3D para videojuegos: a partir de un concepto 2D se obtiene una malla texturizada que sirve como base para retopologia y ajuste manual, reduciendo el tiempo inicial de modelado.
- Reconstruccion de objetos para comercio electronico: generar modelos 3D de productos a partir de fotografias para visores web o configuradores, usando el pipeline completo con eliminacion de fondo automatica.
- Creacion de contenido para realidad aumentada: producir mallas ligeras texturizadas que se integren en escenas AR, aprovechando las etapas de shape flow a 512 para activos de menor detalle.
- Generacion de avatares y cabezas: la deteccion de caras auxiliar permite procesar vistas de cabeza, util para prototipos de avatares en entornos de investigacion.
- Investigacion en generacion 3D: el repositorio expone cada etapa por separado con configuracion JSON, lo que facilita experimentar con samplers, normalizacion de latentes y condicionamiento.
- Automatizacion de pipelines de contenido en ComfyUI: los nodos permiten encadenar SDForcer con otros modelos de imagen dentro de flujos de trabajo existentes.
- Reconstruccion a partir de imagenes existentes: el encoder de forma permite convertir mallas o vistas en latentes para tareas de analisis o edicion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo completo ocupa 25,5 GB y cada DiT es de aproximadamente 1,3B parametros en bf16, por lo que se requiere una GPU con memoria considerable para cargar varias etapas.
- GPU recomendadas: no disponible en la documentacion; por tamano de los componentes se orienta a GPU de datacenter (A100, H100) o GPUs de gama alta con suficiente VRAM.
- Cabe en GPU de consumo: no confirmado; probablemente solo en modelos con 24 GB o mas y ejecutando etapas de forma secuencial.
- Opciones de despliegue: linea de comandos del repositorio de GitHub, aplicacion Gradio y nodos de ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDForcer | Image-to-3D (flow matching + VAE) | DiT ~1,3B por etapa | Imagen | MIT (repo); terceros restringidos | Hugging Face + GitHub |
| Pixal3D | Image-to-3D (base de varias etapas) | No disponible | Imagen | Segun licencia original (en `licenses/`) | Referenciado como origen |
| TRELLIS.2 | Image-to-3D (encoder de textura) | No disponible | Imagen | No disponible | Referenciado como origen |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencias de terceros restrictivas: RMBG-2.0 es CC BY-NC 4.0 (no comercial), y Qwen-Image-2.1 y el adaptador SUPRA-Tex son solo para investigacion; el uso comercial del pipeline completo queda condicionado.
- Los modelos DINOv3 y RMBG-2.0 estan sujetos a acceso restringido (gated) y requieren aceptar la licencia y autenticarse en Hugging Face.
- Dependencia de multiples modelos auxiliares que no se incluyen en el repositorio, lo que complica el despliegue reproducible.
- No hay informacion sobre sesgos, tasa de alucinacion geometrica ni calidad de reconstruccion en la documentacion disponible.
- El modelo no procesa texto ni idiomas; cualquier expectativa de uso como LLM es inadecuada.
- Sin benchmarks publicados, no es posible validar su calidad frente a alternativas de forma objetiva.
- El pipeline tiene varias etapas encadenadas, por lo que errores en el preprocesado (fondo, campo de vision) pueden propagarse al resultado final.

## Enlaces

- Hugging Face: https://huggingface.co/Voxoul/SDForcer
- Repositorio de inferencia: https://github.com/Voxoul/SDForcer
- Paper: https://arxiv.org/abs/2612.12775
- DINOv3 ViT-L/16: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- NAF (codigo): https://github.com/valeoai/NAF
- NAF (pesos): https://github.com/valeoai/NAF/releases/download/model/naf_release.pth
- RMBG-2.0: https://huggingface.co/briaai/RMBG-2.0
- MoGe-2: https://huggingface.co/Ruicheng/moge-2-vitl
- Qwen-Image-2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- SUPRA-Tex (material): https://huggingface.co/supra3d/supra-tex/tree/main/material
- Deteccion de caras anime: https://huggingface.co/deepghs/anime_face_detection/tree/main/face_detect_v1.4_s
