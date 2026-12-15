# sensenova/MT-Forcing

## Resumen

MT-Forcing es un modelo de edicion de imagen multi-turno desarrollado por SenseNova (repositorio publicado bajo el usuario `houyuanchen`). Su objetivo es resolver un problema concreto de los editores de imagen actuales: la degradacion acumulativa tras varias ediciones sucesivas, donde aparecen artefactos, se pierden detalles finos y se modifican regiones que el usuario no habia pedido cambiar.

El metodo entrena un editor de imagen sobre secuencias de sus propias salidas. En cada turno, un profesor aplica todas las instrucciones acumuladas a la imagen original en una sola pasada, generando una referencia de calidad visual, y el modelo tambien aprende de secuencias de edicion de referencia para preservar cambios anteriores. Esta version aplica el metodo sobre la arquitectura **SenseNova U1.5 8B MoT** (Mixture of Transformers), con pesos en formato BF16 safetensors de 35,07 GB por checkpoint.

La relevancia actual radica en que la edicion iterativa de imagenes es un caso de uso creciente en herramientas creativas y de diseno, y MT-Forcing aborda explicitamente la deriva acumulativa en lugar de tratar cada edicion como una operacion aislada. El modelo se distribuye con licencia Apache 2.0 e integracion con diffusers y ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SenseNova U1.5 8B MoT (Mixture of Transformers) |
| Parametros totales | 8B (segun el nombre del checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint publicado); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (instrucciones de edicion en ingles segun los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 35,07 GB por checkpoint) |

## Arquitectura y entrenamiento

MT-Forcing se construye sobre **SenseNova U1.5 8B MoT**, una arquitectura de tipo Mixture of Transformers. El metodo de entrenamiento es el elemento diferenciador: en lugar de entrenar el editor con pares imagen-instruccion aislados, se entrena sobre secuencias de ediciones encadenadas. En cada turno, un modelo profesor aplica el conjunto completo de instrucciones acumuladas hasta ese momento sobre la imagen original en una unica pasada, produciendo una referencia de calidad visual que sirve como objetivo de supervision. Adicionalmente, el modelo aprende de secuencias de edicion de referencia para conservar los cambios aplicados en turnos previos.

El repositorio incluye ademas un componente auxiliar, **MT-Forcing-Prompt-Enhancer**, basado en `Qwen3_5ForConditionalGeneration` (transformers), que expande instrucciones breves del usuario en prompts de edicion detallados en ingles, indicando que cambiar y que detalles preservar. El checkpoint recomendado es la version BF16 v0.1 (SGF step 1000). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Edicion de imagen multi-turno: aplica secuencias de instrucciones sucesivas sobre una misma imagen manteniendo coherencia entre turnos.
- Preservacion de ediciones previas: disenado para no alterar ni perder cambios aplicados en turnos anteriores.
- Preservacion de regiones no editadas: reduce la modificacion de areas fuera de la instruccion solicitada.
- Edicion guiada por instrucciones en lenguaje natural (los ejemplos de la model card usan ingles).
- Soporte de edicion tipo "camera orbit": el prompt enhancer describe cambios de punto de vista, encuadre y oclusiones manteniendo elevacion y distancia focal.
- Integracion con diffusers (pipeline `image-to-image`) y con ComfyUI mediante checkpoint especifico.
- Componente de expansion de prompts (MT-Forcing-Prompt-Enhancer) para mejorar instrucciones cortas.
- No se documentan capacidades de generacion de texto, codigo, tool calling ni agentes; es un modelo de edicion de imagen.

## Casos de uso

- **Edicion iterativa en herramientas creativas**: un usuario parte de una foto y aplica refinamientos sucesivos ("cambia la taza a azul", "anade rayas blancas finas") sin reiniciar el proceso; MT-Forcing esta disenado precisamente para evitar la deriva acumulativa en cadenas largas de ediciones.
- **Retoque de producto en comercio electronico**: modificar color, materiales o detalles de un producto en varias pasadas manteniendo intacto el fondo y la iluminacion, gracias al entrenamiento para preservar regiones no editadas.
- **Flujos de trabajo en ComfyUI**: el checkpoint especifico para ComfyUI permite integrar el editor en grafos de nodos junto a otros modelos de difusion, colocando el archivo en `ComfyUI/models/checkpoints/`.
- **Generacion de variaciones de punto de vista**: el prompt enhancer soporta instrucciones de orbita de camara, util para obtener vistas alternativas de una escena manteniendo la identidad de los objetos.
- **Prototipado rapido con Python y diffusers**: el pipeline `image-to-image` y el repositorio de inferencia permiten ejecutar sesiones de edicion por lotes desde scripts, guardando la imagen resultante de cada turno (`round_000`, `round_001`, etc.).
- **Asistencia a disenadores con instrucciones breves**: combinando MT-Forcing-Prompt-Enhancer con el editor, una instruccion corta se expande a un prompt detallado que especifica que cambiar y que conservar, reduciendo la necesidad de prompts tecnicos por parte del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint BF16 pesa 35,07 GB, por lo que se requiere al menos una GPU con 40 GB de VRAM (A100 40GB, A100 80GB, H100) para cargarlo en BF16 sin cuantizacion adicional.
- GPU recomendadas: NVIDIA A100 o H100 para inferencia en BF16; el repositorio de inferencia indica explicitamente GPU NVIDIA con CUDA.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB (RTX 4090) en BF16 sin tecnicas de descarga o cuantizacion no documentadas.
- Opciones de despliegue: repositorio de inferencia en Python (Python 3.11.13, configuracion YAML), diffusers (pipeline `image-to-image`) y ComfyUI (checkpoint dedicado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Cabe senalar que MT-Forcing se posiciona especificamente en edicion de imagen multi-turno sobre la base SenseNova U1.5 8B MoT, una categoria distinta de los modelos de generacion de imagen de un solo turno.

## Limitaciones y advertencias

- El modelo esta especializado en edicion de imagen; no es un modelo de lenguaje ni soporta tareas de texto, codigo o agentes.
- Los ejemplos y el prompt enhancer trabajan en ingles; el soporte multilingue de instrucciones no esta documentado.
- El checkpoint BF16 de 35,07 GB exige hardware de gama alta (40 GB+ de VRAM); no se documentan versiones cuantizadas para GPUs de consumo.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos de la arquitectura base SenseNova U1.5 y del tokenizer extendido que el usuario debe proporcionar por separado.
- El modelo requiere configurar rutas externas (`model_path`, `tokenizer_path`) a la arquitectura U1.5 y al tokenizer extendido, lo que anade complejidad de despliegue.
- No hay datos publicados de benchmarks que permitan estimar la calidad objetiva frente a alternativas.
- Como todo modelo generativo de imagen, puede producir artefactos o resultados no fieles a la instruccion; el diseno mitiga la deriva multi-turno, pero no se documentan tasas de fallo.

## Enlaces

- Hugging Face: https://huggingface.co/sensenova/MT-Forcing
- Pesos (repositorio del autor): https://huggingface.co/houyuanchen/MT-Forcing/tree/main
- Paper: https://arxiv.org/abs/2610.25404
- GitHub (repositorio de inferencia): https://github.com/houyuanchen111/MT-Forcing
- Galeria del proyecto: https://houyuanchen111.github.io/mt-forcing.github.io/
- Demo (Space): https://huggingface.co/spaces/houyuanchen/MT-Forcing
- Guia de configuracion del checkpoint: https://github.com/houyuanchen111/MT-Forcing/blob/main/docs/INFERENCE.md
