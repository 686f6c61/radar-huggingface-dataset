# TencentARC/SCoPE

## Resumen

SCoPE (Sightline-Coordinate Positional Encoding) es un modelo de difusión para generación de vídeo a partir de una imagen (image-to-video) desarrollado por Tencent ARC Lab, con la colaboración de investigadores de la Universidad de Hong Kong y Tencent. Su aportación principal es el control explícito de la trayectoria de cámara: el modelo incorpora las líneas de visión de la cámara como coordenadas posicionales dentro de un transformer de difusión de vídeo preentrenado, de modo que, dada una primera imagen, un prompt de texto y una secuencia de poses de cámara, genera un vídeo que respeta el movimiento de cámara solicitado sin perder el prior original de image-to-video.

Técnicamente es un fine-tuning del modelo Wan2.2-I2V-A14B, un transformer de difusión de vídeo de tipo Mixture-of-Experts con 14 000 millones de parámetros activos. La liberación es autocontenida: el repositorio incluye todo lo necesario para inferencia (unos 67 GB de checkpoint, sobre un repo de 100,5 GB) y no requiere descargar por separado el checkpoint de Wan2.2. Las poses de cámara se expresan en coordenadas OpenCV camera-to-world con forma `[81, 3, 4]` o `[81, 4, 4]`, lo que implica una ventana de 81 fotogramas por generación.

Es relevante porque resuelve un problema clásico de la generación de vídeo: la falta de control geométrico preciso sobre el movimiento de cámara. Frente a enfoques que condicionan la cámara mediante texto o mediante adaptadores adicionales, SCoPE integra la información de sightline directamente en el encoding posicional, lo que permite trayectorias arbitrarias (truck, órbita, dolly, etc.) manteniendo la coherencia temporal y la fidelidad al primer fotograma. Se publica bajo licencia Apache-2.0 y con fecha de creación de agosto de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion de video (DiT) con MoE, basado en Wan2.2-I2V-A14B; encoding posicional de sightline (SCoPE) |
| Parametros totales | no disponible (el modelo base Wan2.2-I2V-A14B declara 14B activos; el total del repo no se especifica en la informacion disponible) |
| Parametros activos | 14B (heredados del modelo base Wan2.2-I2V-A14B) |
| Longitud de contexto | 81 fotogramas por generacion (forma de las poses `[81, 3, 4]` / `[81, 4, 4]`); longitud de prompt no especificada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/FP8) |
| Idiomas soportados | no disponible (el prompt de texto se procesa con el codificador de texto de Wan2.2; no se detalla cobertura linguistica) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch, libreria diffusers) |

## Arquitectura y entrenamiento

SCoPE parte de Wan2.2-I2V-A14B, un transformer de difusion para video con arquitectura Mixture-of-Experts y 14 000 millones de parametros activos. La innovacion del trabajo es el Sightline-Coordinate Positional Encoding: en lugar de inyectar la camara como un condicionamiento adicional (por ejemplo, mediante cross-attention o adaptadores), el modelo anade las lineas de vision de la camara como coordenadas posicionales dentro del propio transformer. Esto permite que el mecanismo de atencion razone sobre la geometria de la escena y la trayectoria de la camara de forma nativa, preservando el prior de image-to-video aprendido por Wan2.2.

El entrenamiento utiliza cuatro conjuntos de datos con un protocolo de camara comun: RealEstate10K, DL3DV, PanShot y OmniWorld. Las poses se expresan relativas a la primera camara y la traslacion se normaliza con la profundidad cercana de cada clip, mientras que la escala absoluta se gestiona internamente mediante una compuerta de escala aprendida (learned scale gate). No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO (poco habituales en modelos de difusion de video). Los pesos se entrenaron y evaluaron con PyTorch 2.9.1 y CUDA 12.8, y el autor advierte que cambiar la version de PyTorch puede alterar la salida numerica.

## Capacidades

- Generacion de video image-to-video: dada una primera imagen y un prompt de texto, produce una secuencia de 81 fotogramas.
- Control explicito de trayectoria de camara: acepta poses en coordenadas OpenCV camera-to-world con forma `[81, 3, 4]` o `[81, 4, 4]`, y un campo de vision horizontal (`x_fov`) en radianes para camaras pinhole (`xi=0`).
- Movimientos de camara predefinidos: el repositorio incluye casos y trayectorias de ejemplo (por ejemplo, `truck_right`).
- Preservacion del primer fotograma: mantiene la identidad visual de la imagen de entrada a lo largo de la generacion.
- Coherencia temporal: el modelo esta disenado para mantener consistencia entre fotogramas bajo movimiento de camara.
- Integracion con el ecosistema diffusers y DiffSynth-Studio.
- Soporte de prompts de texto en lenguaje natural para describir la escena y la accion.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, razonamiento multi-paso, vision adicional, audio ni modo thinking; es un modelo generativo de video, no un LLM.

## Casos de uso

- Previsualizacion cinematografica y storyboards: a partir de un frame conceptual y una trayectoria de camara definida en un software de animatica, generar un clip de 81 fotogramas que valide el movimiento antes de rodar. La precision geometrica del encoding de sightline lo hace adecuado para planes con dolly, truck u orbitas.
- Efectos visuales y postproduccion: generar plates de camara en movimiento sobre una imagen fija (por ejemplo, un matte painting) para integrarlos en composiciones, controlando exactamente la trayectoria para que coincida con la camara del plano real.
- Publicidad y contenido para redes: crear videos cortos a partir de una fotografia de producto con un movimiento de camara atractivo (acercamiento, orbita), manteniendo el producto consistente gracias al anclaje al primer fotograma.
- Visualizacion arquitectonica e inmobiliaria: dado un render o una fotografia de un espacio, generar un recorrido de camara virtual. El entrenamiento con RealEstate10K esta alineado con este dominio.
- Investigacion en generacion de video controlable: servir como baseline reproducible para estudiar condicionamiento geometrico en DiT de video, con pesos y codigo abiertos bajo Apache-2.0.
- Prototipado de videojuegos y entornos virtuales: generar cinemáticas o transiciones de camara sobre arte conceptual para comunicar direccion artistica antes de implementar en motor.
- Datos sinteticos para percepcion: producir secuencias con poses de camara conocidas y ground truth geometrico para entrenar o evaluar modelos de odometria visual y SLAM, siempre que la calidad visual sea suficiente para el dominio objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El checkpoint ocupa aproximadamente 67 GB y el repositorio 100,5 GB; con precision de 16 bits el modelo base de 14B activos requiere del orden de 28 GB solo en pesos, mas activaciones y cache de atencion para 81 fotogramas, por lo que se recomienda un margen amplio por encima de esa cifra.
- GPU recomendadas: no se especifican en la model card. Por el tamano del modelo y la tarea, son razonables A100 80 GB, H100 80 GB o GPUs profesionales con 48-80 GB de VRAM; la viabilidad en GPUs de consumo (RTX 4090 de 24 GB) no esta documentada y requeriria cuantizacion u offloading no incluidos en la liberacion.
- Cabe en GPU de consumo: no confirmado; no se publican variantes cuantizadas ni instrucciones de offloading.
- Opciones de despliegue: inferencia mediante el script `inference.py` del repositorio oficial, sobre PyTorch 2.9.1 y CUDA 12.8, con gestion de entorno mediante `uv`. Integracion con DiffSynth-Studio y ecosistema diffusers. No se documentan soportes de vLLM, llama.cpp, Ollama o TGI (no aplicables a difusion de video en esta liberacion).
- Latencia y throughput: no disponibles.
- Almacenamiento: se recomienda mantener el checkpoint y la cache de Hugging Face en almacenamiento local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / fotogramas | Control de camara | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SCoPE (TencentARC) | 14B activos (MoE, base Wan2.2) | 81 fotogramas | Explicito, poses `[81,3,4]` + FOV | Apache-2.0 | Pesos abiertos en HF, demo en Space |
| Wan2.2-I2V-A14B (Wan-AI) | 14B activos (MoE) | no disponible en esta ficha | No nativo | no disponible en esta ficha | Pesos abiertos en HF |
| Otros modelos de image-to-video con control de camara | no disponible | no disponible | Variable (texto o adaptadores) | no disponible | no disponible |

La comparacion cuantitativa de rendimiento con alternativas no esta disponible en la informacion proporcionada; no se han publicado metricas en la model card.

## Limitaciones y advertencias

- Hereda los sesgos visuales, las limitaciones de seguridad y los requisitos computacionales de Wan2.2; no se detallan sesgos especificos en la informacion disponible.
- Riesgo de degradacion con poses de camara o intrinsecos inexactos: la calidad depende de la precision de `camera_path` y de `x_fov`.
- Degradacion con trayectorias fuera de la distribucion de entrenamiento, oclusiones grandes o movimientos de camara inusualmente rapidos.
- Ventana fija de 81 fotogramas; no se documenta extension a videos mas largos.
- Cobertura linguistica de los prompts no especificada; puede haber sesgo hacia el ingles por el codificador de texto del modelo base.
- Uso previsto declarado como investigacion en generacion image-to-video y movimiento de camara controlable; para produccion comercial conviene validar resultados y cumplimiento de las licencias de los datasets de entrenamiento (RealEstate10K, DL3DV, PanShot, OmniWorld), cuya responsabilidad recae en el usuario.
- Licencia Apache-2.0 para el modelo, pero las condiciones de los datos de entrenamiento y del modelo base deben verificarse por separado.
- Sensibilidad a la version de PyTorch: cambiar de 2.9.1 puede alterar la salida numerica, lo que complica la reproducibilidad exacta.
- Sin resultados de benchmarks publicados, la evaluacion comparativa debe hacerse de forma empirica por el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TencentARC/SCoPE
- Pagina del proyecto: https://visual-ai.github.io/scope/
- Paper (arXiv): https://arxiv.org/abs/2606.27345
- Repositorio GitHub: https://github.com/TencentARC/SCoPE
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/TencentARC/scope-camera-video-generation
- Licencia: https://github.com/TencentARC/SCoPE/blob/main/LICENSE.txt
- Modelo base Wan2.2: https://github.com/Wan-Video/Wan2.2
- DiffSynth-Studio: https://github.com/modelscope/DiffSynth-Studio
