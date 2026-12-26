# rishikiransai/Qwen-Image-Edit

## Resumen

Qwen-Image-Edit es la variante de edicion de imagenes del modelo generativo Qwen-Image, desarrollado por el equipo Qwen de Alibaba. Se distribuye como un pipeline de diffusers (`QwenImageEditPipeline`) y permite modificar imagenes existentes a partir de instrucciones en lenguaje natural, tanto en edicion de apariencia (anadir, eliminar o alterar elementos manteniendo intactas el resto de regiones) como en edicion semantica (rotacion de objetos, transferencia de estilo, creacion de IP). Sobre el repositorio de Hugging Face `rishikiransai/Qwen-Image-Edit` se publica una copia con licencia Apache 2.0, 20.430.401.088 parametros en pesos y un tamano de repositorio de 57,7 GB.

El modelo se construye sobre Qwen-Image (20B parametros) y, segun la model card, introduce la imagen de entrada simultaneamente en Qwen2.5-VL (para el control semantico visual) y en el codificador VAE (para el control de apariencia visual). Una de sus capacidades destacadas es la edicion precisa de texto en imagenes en chino e ingles, preservando fuente, tamano y estilo. La model card declara un rendimiento de estado del arte en benchmarks publicos de edicion de imagenes.

Su relevancia ahora radica en que ofrece una alternativa abierta de escala 20B para edicion de imagen condicionada por texto, con soporte oficial en diffusers y con un componente VLM (Qwen2.5-VL) acoplado al pipeline, lo que habilita edicion semantica que la mayoria de modelos de inpainting clasicos no cubren. El modelo cuenta con un informe tecnico asociado (arXiv:2508.02324).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo generativo de difusion para edicion de imagenes, continuacion de Qwen-Image (20B) con Qwen2.5-VL como componente de control semantico y codificador VAE para control de apariencia (no se detalla el tipo exacto de bloque del difusor) |
| Parametros totales | 20.430.401.088 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el snippet oficial carga en `torch.bfloat16`) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (biblioteca diffusers) |

## Arquitectura y entrenamiento

La model card indica que Qwen-Image-Edit se construye sobre el modelo Qwen-Image de 20B y que alimenta la imagen de entrada a dos ramas en paralelo: Qwen2.5-VL, que aporta control semantico visual, y el codificador VAE, que aporta control de apariencia visual. Esta doble entrada es la que permite separar la edicion de bajo nivel (mantener el resto de la imagen inalterada) de la edicion de alto nivel (permitir cambios globales de pixel preservando la coherencia semantica). No se detallan en la informacion disponible el numero de bloques del difusor, el planificador, el numero de pasos de entrenamiento ni la composicion del conjunto de datos.

Tampoco se especifican en la informacion proporcionada el numero de tokens de entrenamiento, el uso de RLHF o DPO, ni innovaciones de decodificacion especulativa. El ejemplo oficial de inferencia emplea `true_cfg_scale=4.0`, `num_inference_steps=50` y prompt negativo vacio, y carga el pipeline en `bfloat16` sobre CUDA.

## Capacidades

- Edicion de imagen condicionada por texto en modo image-to-image mediante `QwenImageEditPipeline` de diffusers.
- Edicion de apariencia de bajo nivel: anadir, eliminar o modificar elementos manteniendo sin cambios el resto de regiones de la imagen.
- Edicion semantica de alto nivel: creacion de contenido IP, rotacion de objetos (la model card muestra rotaciones de 90 y 180 grados con cambio de punto de vista) y transferencia de estilo (por ejemplo, conversion de retratos a estilos artisticos).
- Edicion precisa de texto en imagenes en chino e ingles, con adicion, borrado y modificacion de texto preservando fuente, tamano y estilo originales.
- Soporte bilingue en y zh.
- Integracion con la biblioteca diffusers y con el pipeline `QwenImageEditPipeline`.
- Control de generacion mediante `true_cfg_scale`, `negative_prompt`, `num_inference_steps` y semilla (`torch.manual_seed`).
- No se mencionan en la informacion disponible capacidades de tool calling, agentes, audio o modo de razonamiento extendido.

## Casos de uso

- Edicion de texto en material grafico: cambiar titulares, precios o etiquetas en carteles e imagenes manteniendo la tipografia y el estilo originales, aprovechando la capacidad de edicion de texto bilingue (en/zh) que la model card destaca.
- Creacion y expansion de IP: generar variaciones consistentes de un personaje (la model card muestra la mascota Capybara en una serie tematica MBTI) para packs de emojis, stickers o merchandising, gracias a la consistencia de personaje en edicion semantica.
- Transferencia de estilo para avatares: convertir retratos en estilos artisticos concretos para perfiles, comunidades o videojuegos, un caso que la model card ilustra explicitamente con estilo Studio Ghibli.
- Retoque de producto en comercio electronico: eliminar objetos no deseados, cambiar el color de un producto o limpiar fondos manteniendo el resto de la imagen intacta, usando la rama VAE de control de apariencia.
- Sintesis de nuevas vistas: rotar objetos 90 o 180 grados para obtener el reverso de un producto o de una figura sin necesidad de fotografias adicionales, segun los ejemplos de la model card.
- Prototipado creativo en estudios de diseno: iterar variantes de una imagen base con prompts en ingles o chino, con control de semilla y de `true_cfg_scale` para reproducir resultados.
- Automatizacion de pipelines de imagen en Python: integracion directa en scripts o servicios mediante `diffusers`, al cargar el pipeline con `from_pretrained` y ejecutarlo en CUDA en `bfloat16`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma de forma cualitativa que Qwen-Image-Edit alcanza rendimiento de estado del arte en tareas de edicion de imagenes en varios benchmarks publicos, pero no incluye tablas ni cifras concretas en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 20.430.401.088 parametros en `bfloat16` (2 bytes por parametro) los pesos del difusor rondan los 41 GB, a lo que hay que sumar el componente Qwen2.5-VL y el VAE del pipeline; el repositorio completo ocupa 57,7 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el volumen de pesos en `bfloat16`, el despliegue completo no cabe en GPUs de consumo de 24 GB sin cuantizacion, y requiere aceleradores de gama alta (por ejemplo, A100/H100 de 80 GB) o estrategias de descarga a CPU.
- GPU de consumo: no disponible; no se documenta en la informacion proporcionada ningun formato cuantizado que permita ejecutarlo en GPUs de consumo.
- Opciones de despliegue: diffusers (flujo oficial mostrado en la model card con `QwenImageEditPipeline`, `torch.bfloat16` y `cuda`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo oficial usa 50 pasos de inferencia y `true_cfg_scale=4.0`, pero no se publican tiempos medidos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de edicion de imagenes (ni parametros, ni contexto, ni resultados de benchmarks) con los que establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La model card de la copia en `rishikiransai/Qwen-Image-Edit` esta truncada: la descripcion de la edicion de apariencia se corta a mitad de parrafo, por lo que pueden faltar advertencias del autor original.
- El repositorio es una copia de terceros (autor `rishikiransai`) de `Qwen/Qwen-Image-Edit`, con 0 descargas y 1 like en el momento de la consulta; conviene verificar la integridad frente al repositorio oficial antes de usarlo en produccion.
- Idiomas de la edicion de texto limitados a ingles y chino; el comportamiento en otros idiomas, incluido el castellano, no esta documentado.
- No se documentan sesgos conocidos, tasa de alucinacion ni evaluaciones de fidelidad de la edicion en la informacion disponible.
- No se documenta el regimen de licencia de los componentes Qwen2.5-VL y VAE mas alla de la licencia Apache 2.0 declarada en la cabecera del repositorio; conviene revisar las licencias de cada submodelo antes de un uso comercial.
- Requisitos de memoria elevados (repo de 57,7 GB y pesos en `bfloat16`), lo que condiciona el despliegue en infraestructura propia.
- No se especifican longitudes maximas de prompt ni resoluciones recomendadas de imagen en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face (copia): https://huggingface.co/rishikiransai/Qwen-Image-Edit
- Repositorio oficial en Hugging Face: https://huggingface.co/Qwen/Qwen-Image-Edit
- ModelScope: https://modelscope.cn/models/Qwen/Qwen-Image-Edit
- Informe tecnico (PDF): https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen-Image/Qwen_Image.pdf
- Blog: https://qwenlm.github.io/blog/qwen-image-edit/
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Qwen/Qwen-Image-Edit
- Repositorio GitHub: https://github.com/QwenLM/Qwen-Image
- Qwen Chat: https://chat.qwen.ai/
- Discord: https://discord.gg/CV4E9rpNSD
- WeChat: https://github.com/QwenLM/Qwen-Image/blob/main/assets/wechat.png
- arXiv: https://arxiv.org/abs/2508.02324
