# wushuang98/Direct3D-V3-1.1

## Resumen

Direct3D-V3 1.1 es un modelo de difusion para generacion de mallas 3D (image-to-3D) desarrollado por investigadores de la Universidad de Nanjing, DreamTech, la Universidad de Hong Kong y la Universidad de Oxford, presentado en ACM Transactions on Graphics (SIGGRAPH Asia 2026). Modela directamente rejillas de vóxeles SDF (campos de distancia con signo) mediante diffusion transformers sin espacio latente, eliminando el cuello de botella del VAE que introduce la mayoria de pipelines de difusion latente para 3D.

La version 1.1 reentrena las tres etapas de la cascada (512, 1024 y 1536) con 22 bloques de transformer en lugar de 17 y un decoder de tamano oculto 4 en lugar de 8, e incorpora un modelo opcional de albedo que genera textura de color base a partir de la imagen de entrada. El pipeline combina VecShape (generador de malla gruesa de la etapa 1) con la cascada Direct3D-V3 y usa caracteristicas de cuatro capas de DINOv3 ViT-H+ como condicionamiento de imagen.

Es relevante ahora porque demuestra que la difusion directa en dominio voxel nativo es viable a resoluciones de hasta 1536, con detalle geometrico mas fino que el reportado en el articulo, y porque libera pesos, codigo de inferencia y el modelo de albedo bajo licencia MIT, aunque el repo ocupa 24,9 GB y depende de acceso aprobado a DINOv3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer en dominio voxel nativo (SDF), sin VAE latente; cascada de tres etapas (512, 1024, 1536) de 22 bloques de transformer |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de difusion sobre rejillas de vóxeles) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo multimodal imagen-a-3D, sin interfaz de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 24,9 GB; subcarpeta `texture_transformers_1024` para el modelo de albedo) |

## Arquitectura y entrenamiento

Direct3D-V3 es un diffusion transformer que opera directamente sobre rejillas de vóxeles SDF en lugar de sobre un espacio latente comprimido por un VAE. La generacion se organiza en una cascada de tres resoluciones (512, 1024 y 1536); a la resolucion por defecto de 1024 se ejecutan las etapas 512 y 1024 en orden, y la etapa 1536 es opcional. En la version 1.1 cada etapa tiene 22 bloques de transformer (frente a 17 en la version evaluada en el articulo) y un decoder de tamano oculto 4 (frente a 8).

El condicionamiento de imagen combina caracteristicas de cuatro capas de DINOv3 ViT-H+ (requiere solicitar acceso al checkpoint `facebook/dinov3-vith16plus-pretrain-lvd1689m`). El entrenamiento utiliza el optimizador Muon, que segun la model card acelero la convergencia y mejoro la calidad de las mallas. La malla gruesa de partida la genera VecShape (etapa 1), aunque puede sustituirse por una malla propia alineada en OBJ, GLB o PLY, en cuyo caso se omite VecShape y el uso de Qwen. No se documentan el numero de tokens, la composicion del dataset ni si se aplicaron RLHF o DPO (no aplicables a un modelo de difusion de este tipo).

## Capacidades

- Generacion de mallas 3D de alta fidelidad a partir de una imagen de referencia (image-to-3D), con detalle de superficie mas fino que en la version del articulo.
- Generacion directa en dominio voxel nativo con campos SDF, sin cuantizacion latente intermedia.
- Cascada progresiva de resolucion (512, 1024, 1536) para controlar el nivel de detalle geometrico.
- Refinamiento de mallas propias: acepta una malla alineada (OBJ, GLB, PLY) mediante `--coarse-mesh` y omite VecShape.
- Generacion de malla gruesa integrada mediante VecShape cuando no se aporta malla propia.
- Generacion opcional de textura de albedo (color base) a partir de la imagen de entrada con el modelo `texture_transformers_1024`.
- Condicionamiento mejorado con mapas de normales o imagenes de arcilla blanca alineadas con la imagen RGB.
- No dispone de capacidades de texto, codigo, razonamiento, tool calling, agentes ni audio.

## Casos de uso

- Prototipado rapido de assets 3D para videojuegos: a partir de un concepto 2D se obtiene una malla con detalle de superficie utilizable como base en DCC (Blender, Maya) antes de retopologia, usando la etapa 1024 por defecto o 1536 para primeros planos.
- Refinamiento de mallas existentes: pasar una malla propia en OBJ/GLB/PLY con `--coarse-mesh` para que Direct3D-V3 anada detalle geometrico conservando la topologia gruesa de partida, util en pipelines de escaneo o modelado previo.
- Generacion de personajes y props con grabados y patrones: la version 1.1 produce patrones de superficie mas definidos (por ejemplo, grabados en armaduras), adecuado para previsualizacion de vestuario y armas en produccion de animacion.
- Texturizado base automatizado: el modelo de albedo genera una textura de color base a partir de la imagen de entrada, reduciendo el trabajo manual de UV y pintura inicial antes del look-dev.
- E-commerce y visualizacion de producto: convertir fotos de producto en mallas 3D para visores web, configuradores o renders turntable, con condicionamiento por mapa de normales para mayor fidelidad.
- Investigacion en generacion 3D: referencia reproducible (licencia MIT, articulo SIGGRAPH Asia 2026 y codigo publico) para comparar difusion latente frente a difusion en dominio voxel nativo.
- Creacion de contenido para impresion 3D: la salida en malla con relleno de huecos (`fill_holes`) permite obtener geometria cerrada a partir de una sola imagen de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Repo de pesos de 24,9 GB; el espacio en disco y en VRAM debe contemplar las tres etapas de la cascada (512, 1024 y 1536) mas el modelo de albedo y el codificador DINOv3 ViT-H+.
- VRAM estimada: no disponible de forma explicita en la model card; por el tamano del repo y el uso de FlashAttention 2 con cascada hasta 1536, se requiere una GPU de gama alta (no se especifica un minimo oficial).
- Entorno de referencia: Linux, Python 3.12, PyTorch 2.14.1 y CUDA 13.0, con compilador C++20 para compilar FlashAttention 2 y las extensiones de voxelizacion y relleno de huecos.
- GPU recomendadas: no disponibles en la informacion proporcionada; la configuracion (CUDA 13.0, FlashAttention 2, tres etapas) apunta a GPUs de centro de datos tipo A100/H100, sin dato confirmado.
- Cabe en GPU de consumo: no disponible; la model card no documenta ejecucion en RTX 4090 ni similares.
- Opciones de despliegue: inferencia CLI con `infer.py` y demo Gradio con `app.py` del repositorio GitHub; tambien existe un Space en Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion 3D).
- Latencia y throughput: no disponibles.
- Dependencias adicionales para albedo: `xatlas`, `opencv-python-headless`, `nvdiffrast` y la extension `texture_voxelization`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Direct3D-V3 1.1 | no disponible | Cascada 512/1024/1536 en voxeles SDF | Sin benchmarks publicados en la informacion | MIT | Pesos en Hugging Face, codigo en GitHub, demo en Space |
| VecShape (etapa 1 del mismo pipeline) | no disponible | Malla gruesa | no disponible | no disponible | GitHub DreamTechAI/VecShape |
| Alternativas de image-to-3D | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion geometrica: al ser un modelo generativo de difusion, puede inventar detalle de superficie no presente en la imagen de referencia.
- Dependencia de la imagen de condicionamiento: la calidad del resultado depende mucho de la imagen; la model card recomienda mapas de normales o imagenes de arcilla blanca alineadas y advierte de preservar punto de vista, silueta y proporciones.
- Dependencia externa con acceso restringido: requiere solicitar acceso a DINOv3 ViT-H+ (`facebook/dinov3-vith16plus-pretrain-lvd1689m`) y autenticarse con `hf auth login`; sin aprobacion no se puede ejecutar.
- Requisitos de entorno estrictos: CUDA 13.0, PyTorch 2.14.1, FlashAttention 2 compilado con C++20 y extensiones nativas; no hay ruedas precompiladas documentadas.
- Sin cuantizaciones ni formatos ligeros publicados: el repo de 24,9 GB y la ausencia de GGUF/ONNX limitan el despliegue en equipos modestos.
- Modelo de material aun no liberado: el TODO de la model card indica que el modelo de generacion de materiales latent-free y el codigo de entrenamiento estan pendientes.
- Sin datos de benchmarks, latencia, VRAM minima ni idiomas; no se pueden hacer afirmaciones de rendimiento cuantitativo.
- Licencia MIT: permite uso comercial, pero debe respetarse tambien la licencia de los componentes externos (DINOv3, VecShape, dependencias).

## Enlaces

- Hugging Face: https://huggingface.co/wushuang98/Direct3D-V3-1.1
- Demo (Space): https://huggingface.co/spaces/wushuang98/Direct3D-V3
- Pagina del proyecto: https://dreamtechai.github.io/Direct3D-V3
- GitHub: https://github.com/DreamTechAI/Direct3D-V3
- Articulo (ACM TOG): https://dl.acm.org/doi/10.1145/3842524
- arXiv: https://arxiv.org/abs/2611.26511
- VecShape: https://github.com/DreamTechAI/VecShape
- Lotus-2 (mapas de normales): https://github.com/EnVision-Research/Lotus-2
- DINOv3 ViT-H+: https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m
