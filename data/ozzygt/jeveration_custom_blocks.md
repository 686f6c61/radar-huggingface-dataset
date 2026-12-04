# OzzyGT/jeveration_custom_blocks

## Resumen

Jeveration es un modelo de difusion de una sola etapa que genera imagenes completas de 512 x 512 en un unico paso de inferencia, a diferencia de los modelos de difusion clasicos que requieren decenas de pasos de denoising. El modelo base, desarrollado por linlinlinlinsdada, se describe en el paper arXiv:2611.24738 y se construye sobre un backbone Qwen3.5-4B, lo que le aporta un codificador de texto y un tronco transformer de aproximadamente 4.000 millones de parametros.

El repositorio `OzzyGT/jeveration_custom_blocks` es una implementacion modular para la libreria diffusers (bloques `ModularPipelineBlocks`) que empaqueta el codigo del modelo y carga los pesos desde `OzzyGT/jeveration_diffusers`. Un solo modelo cubre text-to-image, image-to-image (mapas de bordes, mapas de profundidad, colorizacion y tres estilos artisticos) y tareas densas de vision como profundidad indoor, normales de superficie y segmentacion semantica.

Su relevancia actual radica en la eficiencia: al resolver la generacion en un solo paso, reduce drasticamente el coste computacional frente a los pipelines de difusion multi-paso, y lo hace con un unico checkpoint que unifica generacion y percepcion. La licencia Apache-2.0 facilita su adopcion comercial, aunque los pesos se distribuyen en un repositorio separado con sus propias condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion de una sola etapa sobre backbone transformer Qwen3.5-4B |
| Parametros totales | aproximadamente 4.000 millones (backbone Qwen3.5-4B; total exacto no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card solo menciona bfloat16 para el pipeline y float32 para el text encoder) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 (bloques de codigo); pesos sujetos a la licencia del repositorio `OzzyGT/jeveration_diffusers` |
| Formato de pesos | pesos cargados via diffusers desde `OzzyGT/jeveration_diffusers`; formato de fichero no especificado |

## Arquitectura y entrenamiento

Jeveration emplea un esquema de difusion de un solo paso: en lugar de iterar un proceso de denoising sobre latentes, genera la imagen completa 512 x 512 en una unica evaluacion del modelo. El backbone es Qwen3.5-4B, un transformer de aproximadamente 4.000 millones de parametros que actua como columna vertebral tanto para la codificacion del texto de condicionamiento como para la generacion. El codigo esta adaptado de Jeveration y de TA-TiTok (tokenizador 1D de ByteDance), ambos bajo Apache-2.0.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La innovacion tecnica destacable es la unificacion de tareas: el mismo modelo realiza text-to-image, image-to-image condicionado por mapas de bordes (HED) o profundidad, colorizacion, transferencia de estilo (anime, ghibli, watercolor) y prediccion densa de profundidad en metros, normales unitarios y segmentacion por pixel. La segmentacion cubre 13 clases indoor (bed, books, ceiling, chair, floor, furniture, objects, picture, sofa, table, tv, wall, window), lo que indica un entrenamiento orientado a escenas de interior.

## Capacidades

- Generacion de texto a imagen en un solo paso, a resolucion fija de 512 x 512.
- Image-to-image condicionado por mapa de bordes (task `hed`) o mapa de profundidad (task `depth`), con prompt descriptivo.
- Colorizacion de fotografias en escala de grises (task `colorize`, sin prompt).
- Transferencia de estilo a tres estilos: `anime`, `ghibli` y `watercolor` (sin prompt).
- Estimacion de profundidad indoor en metros (salida `depth`, tensor (1, H, W)).
- Prediccion de normales de superficie como vectores unitarios (salida `normal`, tensor (1, H, W, 3)).
- Segmentacion semantica por pixel con 13 clases indoor (salida `seg`, tensor (1, H, W)).
- Procesamiento de imagenes de entrada de cualquier tamano mediante redimensionado y recorte central a 512 x 512.
- Soporte de `flash-linear-attention` para acelerar la inferencia en GPUs NVIDIA cuando esta instalado.
- No se documenta soporte de tool calling, agentes, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion rapida de imagenes en produccion: al resolver la imagen en un solo paso, el modelo reduce la latencia frente a pipelines de difusion multi-paso, adecuado para prototipado y generacion masiva donde el coste por imagen es critico.
- Colorizacion de archivos fotograficos historicos: la tarea `colorize` convierte automaticamente fotografias en blanco y negro a color sin necesidad de prompt, util para digitalizacion de fondos documentales.
- Estilizado artistico de fotografias: las tareas `anime`, `ghibli` y `watercolor` permiten aplicar estilos predefinidos a fotos de usuario en aplicaciones de edicion o redes sociales.
- Reconstruccion de interiores a partir de bocetos: con la tarea `hed`, un disenador puede convertir un mapa de bordes en una imagen renderizada de una habitacion, acelerando la iteracion de diseno.
- Previsualizacion de planos de profundidad: la tarea `depth` genera imagenes a partir de mapas de profundidad, util en pipelines de vision por computador para aumentar datos o validar reconstrucciones 3D.
- Analisis de escenas indoor: las tareas densas (`seg`, `depth`, `normal`) permiten extraer simultaneamente segmentacion, profundidad metrica y normales de una foto de interior, aplicable a robotica domestica, realidad aumentada o inventariado de espacios.
- Aumento de datos para entrenamiento de modelos de vision: la generacion condicionada por bordes o profundidad permite sintetizar variaciones de una escena manteniendo su estructura geometrica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 12 GiB para el pipeline completo en bfloat16 (text encoder en float32), segun la model card.
- GPU recomendadas: no se especifican modelos concretos; 12 GiB encaja en GPUs de gama alta de consumo como RTX 4080/4090 (16-24 GiB) y en GPUs profesionales tipo A100 o H100.
- Cabe en GPU de consumo: si, en aquellas con al menos 12 GiB de VRAM (por ejemplo RTX 4080, RTX 4090); en GPUs de 8 GiB no cabe sin cuantizacion, que no esta documentada.
- Opciones de despliegue: la via documentada es diffusers (>=0.41.0) con `ModularPipelineBlocks` y `trust_remote_code=True`; requiere PyTorch, transformers>=5.14.0 y ftfy. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Aceleracion: instalar `flash-linear-attention` acelera la inferencia en NVIDIA; transformers lo usa automaticamente si esta presente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jeveration (este) | aproximadamente 4.000 M (Qwen3.5-4B) | 512 x 512, un paso | Difusion de una etapa, multitarea (T2I, I2I, depth, normals, seg) | Apache-2.0 (codigo); pesos aparte | Hugging Face, diffusers |
| Modelos de difusion multi-paso tipo SDXL | no disponible en esta ficha | resoluciones variables, decenas de pasos | Difusion latente clasica | variable | amplia |
| Modelos de difusion de un paso tipo SDXL-Turbo / LCM | no disponible en esta ficha | resoluciones variables, 1-4 pasos | destilacion para pocos pasos | variable | amplia |

No se dispone de datos de rendimiento comparativo con alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- Resolucion fija de 512 x 512: las imagenes de entrada se redimensionan y recortan al centro, lo que puede perder contenido en fotos de otras proporciones.
- Solo ingles: los prompts deben estar en ingles; no se documenta soporte multilingue.
- Segmentacion limitada a escenas indoor: las 13 clases aprendidas son de interior y el propio autor advierte que otros contenidos funcionan peor.
- Riesgo de alucinacion visual: como modelo generativo, puede producir detalles inconsistentes con el prompt o con la estructura del mapa de bordes o profundidad de entrada.
- Sesgos: no se documentan sesgos conocidos, pero al ser un modelo generativo entrenado con datos no especificados, puede heredar sesgos de representacion.
- Licencia: los bloques de codigo son Apache-2.0, pero los pesos se alojan en `OzzyGT/jeveration_diffusers` y su licencia debe verificarse antes de uso comercial.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto; conviene auditar el repositorio en entornos de produccion.
- Dependencias estrictas: diffusers>=0.41.0, transformers>=5.14.0 y ftfy; versiones anteriores pueden fallar.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validacion comunitaria practicamente inexistentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OzzyGT/jeveration_custom_blocks
- Pesos del modelo: https://huggingface.co/OzzyGT/jeveration_diffusers
- Modelo base: https://huggingface.co/linlinlinlinsdada/Jeveration
- Paper: https://arxiv.org/abs/2611.24738
- Codigo de Jeveration: https://github.com/Carol-lyh/Jeveration
- TA-TiTok: https://github.com/bytedance/1d-tokenizer
- flash-linear-attention: https://github.com/fla-org/flash-linear-attention
- Licencia: https://huggingface.co/OzzyGT/jeveration_custom_blocks/blob/main/LICENSE
- NOTICE: https://huggingface.co/OzzyGT/jeveration_custom_blocks/blob/main/NOTICE
