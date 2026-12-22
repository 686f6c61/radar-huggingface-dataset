# shipyjy/qwen21-models-batch-01

## Resumen

`shipyjy/qwen21-models-batch-01` no es un modelo entrenado, sino un repositorio de respaldo personal que empaqueta en un único lugar los 11 archivos de pesos necesarios para ejecutar el flujo completo de generación y edición de imágenes Qwen-Image-2.1 en ComfyUI, más un modelo de segmentación (BiRefNet) para recorte. El autor, `shipyjy`, lo publica como puente entre la salida de un Kaggle Notebook y Hugging Face para sortear el límite de 20 GB por output de Kaggle; el repositorio ocupa 71,4 GB.

El conjunto incluye el backbone DiT de Qwen-Image-2.1 (en BF16 e INT8 ConvRot), el codificador de texto basado en Qwen3-VL 8B, un modelo de mejora de prompts (Qwen3.5 9B adaptado a I2I), un ControlNet union, un VAE con decodificación de canal alfa RGBA, dos LoRA de aceleración (6 y 8 pasos) y el mencionado BiRefNet. No se trata de un modelo de lenguaje: es un paquete de artefactos de difusión para inferencia de imagen.

Su relevancia es logística más que técnica: ofrece en un solo repo las dos variantes de precisión (BF16 para GPU de 24 GB o más, INT8 ConvRot para T4 de Kaggle) y documenta explícitamente qué combinación funciona en cada hardware. La licencia es "other" y remite a la del proyecto original Comfy-Org/Qwen-Image-2.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica como modelo único: conjunto de artefactos de difusión (DiT Qwen-Image-2.1, codificador de texto Qwen3-VL 8B, PE Qwen3.5 9B, ControlNet union, VAE, LoRA, BiRefNet) |
| Parametros totales | No disponible (el repo agrupa 11 archivos de 6 componentes distintos; el codificador de texto Qwen3-VL es de 8B y el PE de 9B segun los nombres de archivo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (full precision) e INT8 ConvRot (requiere torch >= 2.10 + cu130 para kernels INT8 reales); BiRefNet en FP32 |
| Idiomas soportados | No disponible |
| Licencia | other (enlace a la licencia de Comfy-Org/Qwen-Image-2.1); BiRefNet bajo MIT |
| Formato de pesos | safetensors (10 archivos) y .pth (BiRefNet) |

## Arquitectura y entrenamiento

El repositorio no documenta entrenamiento propio: redistribuye pesos de terceros. Los componentes principales proceden de Comfy-Org/Qwen-Image-2.1 y siguen una arquitectura de difusión con backbone DiT (Diffusion Transformer) para generación y edición de imágenes, acoplada a un codificador de texto Qwen3-VL 8B que actúa como text encoder y a un VAE con decodificación explícita de canal alfa RGBA. Se incluye además un ControlNet de tipo union (`qwen_image_2.1_fun_controlnet_union`) para condicionamiento estructural y un modelo de mejora de prompts basado en Qwen3.5 9B especializado en image-to-image (`pe_i2i`).

La innovación operativa del paquete es la doble oferta de precisión: BF16 completo (DiT 14,23 GB + encoder 17,53 GB) para GPU de 24 GB o más, e INT8 ConvRot (DiT 7,26 GB + encoder 9,35 GB) como la configuración más alta verificada en Kaggle T4, que dispone de tensor cores INT8 nativos. Los dos LoRA de aceleración (`6_steps` y `8_steps`, CFG 1) sustituyen el muestreo de 40 pasos por 6 u 8 pasos. El VAE debe mantenerse en BF16 porque la decodificación precisa del canal alfa depende de él. No se proporcionan datos de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de imágenes a partir de texto mediante el backbone DiT de Qwen-Image-2.1 y el text encoder Qwen3-VL 8B.
- Edición de imágenes (image-to-image) con el modelo de mejora de prompts `pe_i2i` y el ControlNet union.
- Condicionamiento estructural mediante ControlNet union (pose, profundidad, bordes u otras modalidades compatibles con el modelo original).
- Salida con canal alfa (transparencia) gracias al VAE BF16 con decodificación RGBA.
- Aceleración de muestreo a 6 u 8 pasos con CFG 1 mediante LoRA.
- Recorte/segmentación de sujetos con BiRefNet (`BiRefNet-general-epoch_244.pth`, FP32).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo propias de este repo.

## Casos de uso

- Restauración de flujos de trabajo en ComfyUI: el paquete reúne todos los nodos necesarios (text encoder, DiT, ControlNet, VAE y LoRA) en un solo repositorio, de modo que un usuario puede reconstruir el grafo completo sin rastrear archivos dispersos en varios repos.
- Inferencia en Kaggle con GPU T4: la variante INT8 ConvRot (DiT 7,26 GB + encoder 9,35 GB) está verificada como la precisión más alta que cabe en una T4, lo que permite ejecutar el pipeline en notebooks con límite de VRAM.
- Generación de imágenes en GPU de consumo con 24 GB: la variante BF16 (DiT 14,23 GB + encoder 17,53 GB) encaja en RTX 3090, 4090 o A10, ofreciendo máxima fidelidad sin cuantización.
- Producción de assets con transparencia: el VAE BF16 con decodificación alfa RGBA permite generar recortes con canal alfa listos para composición, sin post-proceso externo.
- Aceleración de pipelines de difusión: los LoRA de 6 y 8 pasos con CFG 1 reducen el número de pasos de muestreo de 40 a 6 u 8, útil en entornos con presupuesto de latencia ajustado.
- Segmentación y recorte automático de sujetos: BiRefNet general (FP32, 0,89 GB) se usa como paso previo o posterior para aislar el sujeto de una imagen generada o de una foto real.
- Edición guiada por prompt: el modelo `pe_i2i` (Qwen3.5 9B INT8 ConvRot) reescribe o enriquece prompts para tareas de image-to-image, mejorando la adherencia del resultado a la instrucción del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 requiere DiT 14,23 GB + encoder 17,53 GB, lo que excede los 14,9 GiB de una T4 y no cabe en una sola tarjeta T4; INT8 ConvRot reduce a DiT 7,26 GB + encoder 9,35 GB, verificado en Kaggle T4.
- GPU recomendadas: BF16 para 24 GB o más (RTX 3090, RTX 4090, A10); INT8 ConvRot para T4 con tensor cores INT8 nativos.
- GPU de consumo: cabe en RTX 3090 y RTX 4090 en BF16; en T4 solo en INT8 ConvRot.
- Opciones de despliegue: ComfyUI (etiquetas `comfyui`, `diffusers`), con librería `diffusers`; los archivos están organizados para copiarse a `models/<subdirectorio>/` de ComfyUI.
- Requisito de software: torch >= 2.10 + cu130 para ejecutar kernels INT8 reales en la variante ConvRot.
- Latencia y throughput: no disponible; se indica únicamente que los LoRA de 6 y 8 pasos sustituyen el muestreo de 40 pasos con CFG 1 para acelerar la generación.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shipyjy/qwen21-models-batch-01` | Paquete de artefactos de difusión (Qwen-Image-2.1) | No disponible (encoder 8B, PE 9B por nombre de archivo) | No disponible | other | Hugging Face, 71,4 GB |
| `Comfy-Org/Qwen-Image-2.1` | Proyecto original de Qwen-Image-2.1 | No disponible | No disponible | other (referenciada) | Hugging Face |
| `ZhengPeng7/BiRefNet` (release v1) | Modelo de segmentación | No disponible | No disponible | MIT | GitHub release, 844 MB |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos originales en la información proporcionada, por lo que la comparativa se limita a tipo de artefacto, licencia y disponibilidad.

## Limitaciones y advertencias

- El repositorio es un respaldo personal, no un modelo mantenido ni versionado con garantías; el autor indica que los derechos de autor pertenecen a los autores originales.
- La licencia es "other" y remite a la de Comfy-Org/Qwen-Image-2.1; conviene revisar esa licencia antes de cualquier uso comercial, ya que no se detallan aquí sus términos.
- BiRefNet se distribuye bajo MIT según la model card, pero el resto de componentes no tiene una licencia explícita más allá de la referencia.
- Los archivos están dispersos bajo prefijos de hash de cuatro notebooks de Kaggle (`youngjingyu/notebook<哈希>/models/<subdirectorio>/<archivo>`); es necesario reordenarlos manualmente a `models/<subdirectorio>/` para ComfyUI.
- La variante BF16 no cabe en una T4 ni en GPU de menos de 24 GB; usar INT8 ConvRot sin torch >= 2.10 + cu130 puede no ejecutar los kernels INT8 reales.
- El VAE no debe sustituirse por uno genérico si se necesita el canal alfa RGBA.
- No se documentan idiomas soportados, sesgos, tasas de alucinación ni límites de contexto; al tratarse de un pipeline de difusión, estos conceptos no aplican del mismo modo que en un LLM.
- El tamaño total (71,4 GB) implica costes de almacenamiento y descarga considerables; no hay garantía de que los archivos se mantengan disponibles a largo plazo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shipyjy/qwen21-models-batch-01
- Proyecto original Qwen-Image-2.1 (Comfy-Org): https://huggingface.co/Comfy-Org/Qwen-Image-2.1
- BiRefNet (release v1): https://github.com/ZhengPeng7/BiRefNet/releases/tag/v1
