# weihan1/tenon_checkpoints

## Resumen

TENON (Structured Co-Latents for Compositional 3D Generation) es un sistema de generación 3D composicional desarrollado por el Inception3D Lab de la Westlake University. El repositorio `weihan1/tenon_checkpoints` distribuye los pesos preentrenados oficiales del modelo, orientados a la generación de formas 3D con estructura composicional a partir de imágenes o nubes de puntos parciales. Se trata de un modelo de investigación publicado en arXiv (arXiv:2612.00147), no de un modelo de lenguaje.

El sistema se compone de varias etapas encadenadas: un VAE de forma con co-latentes estructurados a resolución 512³, un modelo de flujo (flow matching) que genera una estructura dispersa a 32³ y un modelo de flujo que genera la forma final en el espacio de co-latentes. Cada etapa dispone de checkpoints EMA independientes, con variantes condicionadas por imagen y por nube de puntos parcial. La segmentación de partes está integrada en el pipeline mediante la representación estructurada.

La relevancia del modelo radica en su enfoque composicional: en lugar de generar una malla monolítica, modela explícitamente la estructura de partes, lo que facilita tareas de segmentación y edición. El repositorio ocupa 24 GB y se distribuye bajo licencia MIT, lo que permite uso comercial, aunque depende de backbones externos (Utonia, DINOv3, RMBG-2.0) con sus propias condiciones de acceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE de forma con co-latentes estructurados + flow matching (etapa de estructura dispersa y etapa de forma) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo generativo 3D, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoints en `.pt` de PyTorch, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no aplica (generacion 3D) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (checkpoints EMA) |

Resoluciones y componentes del pipeline:

| Componente | Descripcion | Checkpoint |
|---|---|---|
| `vae_512/` | VAE de forma con co-latentes a 512³ | encoder y decoder (`ema0.9999_step0100000.pt`) |
| `ss_flow_image_stage2/` | Imagen a estructura dispersa 32³ | `denoiser_ema0.9999_step0050000.pt` |
| `shape_flow_image/` | Imagen a forma en co-latentes | `denoiser_ema0.9999_step0250000.pt` |
| `ss_flow_pointcloud/` | Nube de puntos parcial a estructura dispersa 32³ | denoiser + condition encoder (`step0040000`) |
| `shape_flow_pointcloud/` | Nube de puntos parcial a forma en co-latentes | denoiser + condition encoder (`step0040000`) |

## Arquitectura y entrenamiento

TENON se articula en torno a un VAE de forma que codifica geometría 3D en un espacio de co-latentes estructurados a resolución 512³. Sobre ese espacio opera un esquema de flow matching en dos niveles: primero se genera una estructura dispersa a 32³ (que captura la organización composicional de las partes) y después se genera la forma completa en el espacio de co-latentes. Esta jerarquía permite condicionar la generación por imagen o por nube de puntos parcial, con codificadores de condición dedicados en las variantes de point cloud.

El entrenamiento emplea checkpoints con media móvil exponencial (EMA 0.9999) en distintos pasos: 100k para el VAE, 50k para el flujo de estructura desde imagen, 250k para el flujo de forma desde imagen y 40k para las variantes de nube de puntos. La model card no detalla el número de tokens, la composición del dataset ni si se aplicaron etapas de RLHF o DPO (no aplicables en este dominio). El pipeline de generación desde imagen única y el texturizado PBR delegan en `microsoft/TRELLIS.2-4B`, y las variantes de point cloud requieren el backbone congelado Utonia de `Pointcept/utonia`.

## Capacidades

- Generación de formas 3D composicionales a partir de una imagen única.
- Generación de formas 3D a partir de nubes de puntos parciales (completado condicionado).
- Segmentación de partes integrada mediante la representación de estructura dispersa y co-latentes.
- Modelado explícito de estructura composicional a 32³ antes de la forma final a 512³.
- Texturizado PBR a través del pipeline externo `microsoft/TRELLIS.2-4B`.
- Extracción de malla y segmentación con un subconjunto de checkpoints (VAE + flujos desde imagen).
- No soporta tool calling, agentes ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Prototipado de assets 3D desde bocetos o fotos: dado un render o una imagen de referencia, el pipeline imagen a estructura a forma produce una malla composicional utilizable en previsualización de videojuegos o animación.
- Completado de escaneos parciales: con `shape_flow_pointcloud` y `ss_flow_pointcloud` se puede reconstruir la geometría completa a partir de una nube de puntos incompleta capturada por un sensor RGB-D o LiDAR.
- Segmentación automática de partes para edición: la estructura dispersa y los co-latentes permiten aislar componentes de un objeto, útil en pipelines de retexturizado o rigging.
- Generación de datasets sintéticos 3D: el modelo puede producir mallas etiquetadas por partes para entrenar otros modelos de visión o robótica.
- Investigación en generación composicional: sirve como baseline reproducible (licencia MIT, checkpoints públicos) para comparar esquemas de flow matching jerárquico frente a difusión monolítica.
- Reconstrucción asistida en diseño industrial: a partir de fotos de un producto se obtiene una forma 3D segmentada que puede importarse en CAD para iteración temprana.
- Texturizado PBR de mallas generadas: combinando la salida de forma con `microsoft/TRELLIS.2-4B` se obtienen assets listos para renderizado con materiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card referencia tablas del paper (Tabla 1, Tabla 2 y Figura 7) para el VAE y los flujos, pero no incluye los valores numéricos en el repositorio.

## Requisitos de hardware

- El repositorio completo ocupa 24 GB; el VAE a 512³ y los flujos requieren VRAM considerable, aunque la model card no especifica cifras exactas (no disponible).
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del pipeline y la resolución 512³, se espera necesidad de GPUs de datacenter (A100/H100) para inferencia cómoda, si bien no está confirmado.
- No se confirma que quepa en GPU de consumo; la resolución 512³ y la dependencia de TRELLIS.2-4B sugieren que una RTX 4090 podría ser insuficiente para el pipeline completo (no confirmado).
- Opciones de despliegue: scripts del repositorio TENON con PyTorch; descarga vía `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este dominio).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TENON | Generacion 3D composicional (VAE + flow matching) | no disponible | 512³ forma, 32³ estructura | MIT | Checkpoints en HF |
| TRELLIS.2-4B | Generacion 3D (usado como dependencia para texturizado) | 4B (segun nombre) | no disponible | no disponible | `microsoft/TRELLIS.2-4B` (gated) |
| Utonia | Backbone de point cloud (dependencia) | no disponible | no disponible | no disponible | `Pointcept/utonia` |

No se dispone de datos de rendimiento comparativo entre TENON y alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: la model card no documenta evaluación de sesgos ni robustez en producción.
- Riesgo de geometrías implausibles o artefactos en objetos muy alejados de la distribución de entrenamiento (dataset no documentado).
- Dependencia de repositorios gated: `facebook/dinov3-vitl16-pretrain-lvd1689m` y `briaai/RMBG-2.0` requieren aceptar términos y autenticarse; sin ello, la inferencia desde imagen y el texturizado no funcionan.
- Las variantes de nube de puntos requieren ejecutar `setup.sh --utonia` para descargar el backbone Utonia congelado.
- La licencia MIT cubre los checkpoints de TENON, pero no necesariamente los modelos de terceros que carga el pipeline (TRELLIS.2-4B, DINOv3, RMBG-2.0, Utonia), cuyas condiciones deben revisarse por separado.
- No es un modelo de lenguaje: no admite prompts textuales, tool calling ni razonamiento multi-paso.
- El repositorio no incluye versiones cuantizadas ni formatos ligeros; el despliegue exige PyTorch y gestión manual de checkpoints.

## Enlaces

- Hugging Face: https://huggingface.co/weihan1/tenon_checkpoints
- Project page: https://weihanluo.ca/tenon/
- Paper: https://arxiv.org/abs/2612.00147
- Backbone Utonia: https://huggingface.co/Pointcept/utonia
- Dependencia TRELLIS.2-4B: https://huggingface.co/microsoft/TRELLIS.2-4B
- DINOv3 (gated): https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- RMBG-2.0 (gated): https://huggingface.co/briaai/RMBG-2.0
