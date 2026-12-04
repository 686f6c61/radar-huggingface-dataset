# wushuang98/Direct3D-V3

## Resumen

Direct3D-V3 es un modelo de generación de mallas 3D a partir de una imagen, desarrollado por Shuang Wu y colaboradores de la Universidad de Nanjing, DreamTech, la Universidad de Hong Kong y la Universidad de Oxford. Se presentó en ACM Transactions on Graphics (SIGGRAPH Asia 2026) y su propuesta central es prescindir del codificador VAE que emplean las canalizaciones de difusión latente: en lugar de difundir en un espacio latente comprimido, el modelo opera directamente sobre rejillas de vóxeles SDF nativas mediante transformers de difusión, lo que elimina el cuello de botella del VAE y permite reconstruir detalles de superficie más finos.

El sistema se organiza como una cascada de tres etapas (512, 1024 y 1536 de resolución) que refina progresivamente una malla gruesa generada por VecShape, su generador de malla gruesa de etapa 1. La condimentación por imagen proviene de un codificador DINOv3 del que se combinan características de cuatro capas, y el modelo se entrenó con el optimizador Muon, que según los autores aceleró la convergencia y mejoró la calidad de las mallas.

El repositorio ocupa 15,3 GB, acumula 1828 descargas y se publica bajo licencia MIT, lo que lo hace atractivo para integrarlo en herramientas de autoría 3D, pipelines de activos para videojuegos o flujos de diseño de producto. Es relevante ahora porque demuestra que la difusión sin VAE es viable en el dominio de vóxeles nativos a resoluciones de hasta 1536, un punto que hasta hace poco se consideraba prohibitivo por coste computacional y de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión sin espacio latente (latent-free) sobre rejillas de vóxeles SDF nativas, en cascada de tres etapas (512, 1024, 1536) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen a 3D) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin variantes cuantizadas) |
| Idiomas soportados | no disponible (la entrada es una imagen, no texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (un `model.safetensors` por etapa: `shape_transformers_512/`, `shape_transformers_1024/`, `shape_transformers_1536/`) |

## Arquitectura y entrenamiento

Direct3D-V3 es un transformer de difusión que modela directamente rejillas de vóxeles SDF (campos de distancia con signo) en su dominio nativo, sin pasar por un VAE que comprima la geometría a un espacio latente. La generación se estructura como una cascada de tres denoisers independientes a resoluciones de 512, 1024 y 1536, cada uno con su propio `config.json` y `model.safetensors`; en inferencia, `from_pretrained` lee el `model_index` del `config.json` raíz y carga cada denoiser con su arquitectura y ajustes de muestreo. La condimentación por imagen se obtiene de un codificador DINOv3 (`image_encoder` en `model_index.json`, que acepta un ID de Hugging Face o un directorio local), combinando características de cuatro capas para enriquecer la señal geométrica.

Respecto al entrenamiento, la model card indica que el modelo liberado genera mallas con un detalle de superficie sustancialmente más fino que la versión evaluada en el artículo, y que el cambio al optimizador Muon aceleró la convergencia y mejoró la calidad. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un modelo de imagen a 3D). La malla gruesa de partida la produce VecShape, el generador de etapa 1 liberado aparte; el usuario puede sustituirlo por una malla propia alineada en OBJ, GLB o PLY mediante `--coarse-mesh`, en cuyo caso el modelo usa directamente la imagen de referencia y omite VecShape y Qwen.

## Capacidades

- Generación de mallas 3D de alta fidelidad a partir de una única imagen de referencia, con detalle de superficie fino (surcos, bordes afilados, estructuras delgadas).
- Refinamiento jerárquico en cascada: etapas de 512, 1024 y 1536 de resolución, activables según la resolución objetivo.
- Condimentación geométrica enriquecida: acepta mapas de normales de superficie o renders de arcilla blanca para mejorar el detalle geométrico.
- Refinamiento de mallas propias: admite una malla gruesa alineada en OBJ, GLB o PLY como punto de partida.
- Integración con VecShape como generador de malla gruesa por defecto.
- Generación de geometría en el dominio nativo de vóxeles SDF, sin dependencia de un VAE.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: la entrada es visual, no textual.
- No incluye generación de texturas en esta release (anunciada como pendiente en el roadmap).

## Casos de uso

- Prototipado rápido de activos 3D para videojuegos: a partir de un concepto 2D o una foto de referencia, el modelo produce una malla con detalle de superficie suficiente para usarla como base de un activo que luego se retoca en Blender o Maya, reduciendo el tiempo de modelado inicial.
- Diseño de producto y joyería: partiendo de un render o una foto del objeto, se genera una malla SDF de alta resolución que preserva surcos y bordes afilados, adecuada para revisiones de forma antes de pasar a CAD.
- Escaneo y reconstrucción asistida: con un mapa de normales o un render de arcilla blanca como condimentación, el modelo reconstruye geometría fina a partir de una sola vista, útil en flujos de fotogrametría simplificada donde no se dispone de múltiples imágenes.
- Creación de contenido para impresión 3D: la salida en malla a resolución 1536 permite obtener piezas con detalle superficial apto para fabricación aditiva tras el correspondiente reparado de malla.
- Refinamiento de mallas existentes: mediante `--coarse-mesh`, un estudio puede introducir su propia malla gruesa alineada y usar Direct3D-V3 como etapa de detallado, integrándolo en una cadena de producción ya existente.
- Investigación en generación 3D: al ser latent-free y de código abierto bajo MIT, sirve como base para experimentar con difusión en el dominio nativo de vóxeles, comparar con enfoques basados en VAE o extender la cascada a resoluciones mayores.
- Automatización de pipelines de activos: el script `infer.py` y la app Gradio permiten procesar lotes de imágenes de referencia de forma programática, encajando en herramientas internas de generación de catálogos 3D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 15,3 GB y `infer.py` coloca los tres denoisers en la misma GPU con `.to("cuda")`, por lo que se recomienda una GPU con al menos 24 GB de VRAM para la cascada completa; la etapa de 1536 exige más memoria que las de 512 y 1024.
- GPU recomendadas: A100 o H100 para la cascada completa a 1536; RTX 4090 (24 GB) como opción de gama alta de consumo para las etapas de 512 y 1024.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 y modelos con 24 GB o más; en GPUs de 16 GB o menos probablemente solo sea viable ejecutar etapas individuales, extremo no confirmado en la documentación.
- Opciones de despliegue: inferencia oficial con `infer.py` y app Gradio (`app.py`); requiere Python 3.12, PyTorch 2.14.1, CUDA 13.0, FlashAttention 2 compilado con C++20 y las extensiones `voxelization` y `fill_holes`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Resolución de salida | Condimentación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Direct3D-V3 | Difusión sin VAE en vóxeles SDF nativos, cascada de 3 etapas | Hasta 1536 | Imagen + mapa de normales/arcilla + malla gruesa opcional | MIT | Pesos y código en HF y GitHub |
| Modelos de difusión latente image-to-3D (categoría general) | Difusión en espacio latente con VAE | Típicamente menor detalle superficial por el cuello de botella del VAE | Imagen | Varía | Varía |
| VecShape (etapa 1 del mismo sistema) | Generador de malla gruesa | Gruesa | Imagen | No disponible en la información | GitHub y HF |

No se dispone de datos de benchmarks ni de especificaciones detalladas de competidores directos en la información proporcionada, por lo que la comparación cuantitativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- La generación de texturas no está incluida en esta release: solo se generan mallas; la textura llega en un modelo anunciado como pendiente.
- El código de entrenamiento tampoco está liberado todavía, lo que limita la reproducibilidad y el ajuste fino por parte de terceros.
- Dependencia de la calidad de la condimentación: la model card recomienda mapas de normales o renders de arcilla blanca para obtener detalle fino; con una imagen RGB ruidosa o de baja calidad el resultado puede degradarse.
- Requiere una malla gruesa de partida (VecShape por defecto) o una malla propia alineada; una malla mal alineada puede producir artefactos.
- Riesgo de alucinación geométrica: como modelo generativo, puede inventar detalles no presentes en la referencia, especialmente en zonas ocluidas.
- Sesgos: no documentados en la información disponible; al entrenarse con datasets de objetos 3D, puede estar sesgado hacia categorías y estilos sobrerrepresentados.
- Limitaciones de idioma: no aplica, pero tampoco hay soporte de texto; la interfaz es exclusivamente visual.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las licencias de las dependencias (VecShape, DINOv3, FlashAttention) antes de un despliegue en producción.
- Requisitos de entorno exigentes: CUDA 13.0, PyTorch 2.14.1, compilador C++20 y compilación de extensiones GPU, lo que complica el despliegue en entornos gestionados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wushuang98/Direct3D-V3
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/wushuang98/Direct3D-V3
- Página del proyecto: https://dreamtechai.github.io/Direct3D-V3
- Repositorio GitHub: https://github.com/DreamTechAI/Direct3D-V3
- Artículo en ACM DL: https://dl.acm.org/doi/10.1145/3842524
- Preprint en arXiv: https://arxiv.org/abs/2611.26511
- VecShape (etapa 1): https://github.com/DreamTechAI/VecShape
- Lotus-2 (predicción de mapas de normales): https://github.com/EnVision-Research/Lotus-2
