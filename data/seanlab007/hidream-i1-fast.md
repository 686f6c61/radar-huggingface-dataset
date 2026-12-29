# seanlab007/HiDream-I1-Fast

## Resumen
HiDream-I1 es un modelo fundacional generativo de imagenes de codigo abierto con 17.000 millones de parametros, desarrollado por HiDream.ai y publicado bajo licencia MIT. La variante Fast que aqui se documenta es una version destilada orientada a la generacion en pocos pasos, disenada para producir imagenes de alta calidad en segundos. Emplea un Diffusion Transformer disperso (sparse DiT) con un transformer de texto congelado (Llama 3.1 8B Instruct) como codificador de prompts.

El modelo esta pensado para text-to-image y se distribuye como pesos safetensors integrables en el pipeline `HiDreamImagePipeline` de la libreria `diffusers`. Su relevancia actual estriba en que combina calidad de estado del arte en los benchmarks publicados por el autor (DPG-Bench, GenEval y HPSv2.1) con una licencia permisiva y uso comercial libre de las imagenes generadas, algo poco habitual en modelos comparables como Flux.1-dev o SD3. El repositorio ocupa 47,2 GB e incluye pesos en precision completa; el modelo solo soporta instrucciones en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer disperso (sparse DiT) con codificador de texto Llama-3.1-8B-Instruct congelado |
| Parametros totales | 17.105.733.184 (aproximadamente 17,1 B) |
| Parametros activos | No disponible (el autor describe la variante como sparse, pero no publica el numero de parametros activos por paso) |
| Longitud de contexto | No disponible (no aplica en el sentido de ventana de tokens; el limite viene dado por la longitud del prompt del codificador de texto) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos safetensors en precision completa) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con `diffusers:HiDreamImagePipeline`) |

## Arquitectura y entrenamiento
El modelo se basa en un Diffusion Transformer disperso, una variante de DiT en la que parte de la computacion se ejecuta de forma condicional para reducir coste manteniendo calidad. Para codificar el texto emplea Llama 3.1 8B Instruct congelado, cuyo modelo `meta-llama/Meta-Llama-3.1-8B-Instruct` se descarga automaticamente durante la inferencia. El autoreporte tecnico se publico el 28 de mayo de 2025 en el paper "HiDream-I1: A High-Efficient Image Generative Foundation Model with Sparse Diffusion Transformer" (arXiv:2505.22705). La variante Fast es una version destilada que reduce el numero de pasos de denoising para acelerar la generacion.

No se dispone en la informacion proporcionada de detalles sobre el numero de imagenes o tokens de entrenamiento, la composicion del dataset ni sobre el uso de tecnicas de alineacion como RLHF o DPO. Si se indica que el modelo requiere Flash Attention y recomienda CUDA 12.4 para la instalacion manual. La familia incluye ademas una variante Full, una Dev destilada y un modelo independiente de edicion de imagen por instrucciones, HiDream-E1-Full, publicado el 28 de abril de 2025.

## Capacidades
- Generacion text-to-image de alta fidelidad en estilos fotorealista, dibujo animado, artistico y otros.
- Seguimiento de prompts complejos: el benchmark GenEval evalua objetos singulares, dobles, conteo, colores, posicion y atribucion de color.
- Rendimiento destacado en DPG-Bench, que mide la adherencia del prompt a traves de entidades, atributos, relaciones y otros elementos.
- Alineacion con preferencias humanas segun HPSv2.1, con mejor media que modelos comparados en categorias de animacion, concept-art, pintura y fotografia.
- Ejecucion en segundos en la variante Fast gracias a la destilacion en pasos.
- Integracion directa con `diffusers` y con una demo Gradio incluida.
- Uso comercial de las imagenes generadas permitido por la licencia MIT.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; no es un modelo multimodal de vision, audio o lenguaje, sino un generador de imagenes condicionado por texto en ingles.

## Casos de uso
- Generacion rapida de concept art en produccion audiovisual: la variante Fast reduce el coste por imagen, lo que permite iterar sobre decenas de variantes de un mismo prompt en cuestion de segundos y seleccionar las mejores.
- Creacion de imagenes para marketing y redes sociales: al estar bajo licencia MIT, las imagenes generadas pueden usarse comercialmente sin restricciones, lo que simplifica el cumplimiento legal frente a modelos con licencias de uso restringido.
- Prototipado de interfaces y assets para videojuegos: sirve para generar ilustraciones, fondos y sprites preliminares con un prompt en ingles y validar el arte direccional antes de produccion final.
- Enriquecimiento de datasets sinteticos: para investigadores que necesitan pares imagen-texto, el modelo genera muestras controladas por prompt con buena adherencia (GenEval 0,83), lo que facilita la expansion de datasets de vision.
- Generacion de ilustraciones editoriales y de libros: la evaluacion HPSv2.1 (33,82 de media) y el uso de un transformer de texto de 8B parametros permiten redactar prompts largos y matizados para estilos concretos.
- Automatizacion de catalogos de producto: un pipeline Batch con `diffusers` y `HiDreamImagePipeline` puede generar imagenes de producto estilizadas a partir de descripciones textuales, aprovechando el soporte de atributos y relaciones del modelo.
- Investigacion academica y benchmarks: como modelo abierto y reproducible, es util para comparar tecnicas de sparse DiT y destilacion frente a arquitecturas de difusion densas.

## Benchmarks y rendimiento

El autor publica resultados en tres benchmarks. Se muestran a continuacion.

DPG-Bench:

| Modelo | Overall | Global | Entity | Attribute | Relation | Other |
|---|---|---|---|---|---|---|
| SDXL | 74,65 | 83,27 | 82,43 | 80,91 | 86,76 | 80,41 |
| Flux.1-dev | 83,79 | 85,80 | 86,79 | 89,98 | 90,04 | 89,90 |
| SD3-Medium | 84,08 | 87,90 | 91,01 | 88,83 | 80,70 | 88,68 |
| Janus-Pro-7B | 84,19 | 86,90 | 88,90 | 89,40 | 89,32 | 89,48 |
| CogView4-6B | 85,13 | 83,85 | 90,35 | 91,17 | 91,14 | 87,29 |
| HiDream-I1 | 85,89 | 76,44 | 90,22 | 89,48 | 93,74 | 91,83 |

GenEval:

| Modelo | Overall | Single Obj. | Two Obj. | Counting | Colors | Position | Color attribution |
|---|---|---|---|---|---|---|---|
| SDXL | 0,55 | 0,98 | 0,74 | 0,39 | 0,85 | 0,15 | 0,23 |
| Flux.1-dev | 0,66 | 0,98 | 0,79 | 0,73 | 0,77 | 0,22 | 0,45 |
| SD3-Medium | 0,74 | 0,99 | 0,94 | 0,72 | 0,89 | 0,33 | 0,60 |
| Janus-Pro-7B | 0,80 | 0,99 | 0,89 | 0,59 | 0,90 | 0,79 | 0,66 |
| CogView4-6B | 0,73 | 0,99 | 0,86 | 0,66 | 0,79 | 0,48 | 0,58 |
| HiDream-I1 | 0,83 | 1,00 | 0,98 | 0,79 | 0,91 | 0,60 | 0,72 |

HPSv2.1:

| Modelo | Averaged | Animation | Concept-art | Painting | Photo |
|---|---|---|---|---|---|
| Stable Diffusion v2.0 | 26,38 | 27,09 | 26,02 | 25,68 | 26,73 |
| SDXL | 30,64 | 32,84 | 31,36 | 30,86 | 27,48 |
| Flux.1-dev | 32,47 | 33,87 | 32,27 | 32,62 | 31,11 |
| CogView4-6B | 32,31 | 33,23 | 32,60 | 32,89 | 30,52 |
| stable cascade | 32,95 | 34,58 | 33,13 | 33,29 | 30,78 |
| HiDream-I1 | 33,82 | 35,05 | 33,74 | 33,88 | 32,61 |

Cabe senalar que en DPG-Bench la puntuacion global de HiDream-I1 (76,44) es inferior a la de varios modelos comparados, aunque la puntuacion Overall ponderada es la mas alta de la tabla. No se han publicado resultados de esta variante Fast en concreto; las cifras corresponden a HiDream-I1 segun el autor.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita en la model card. Con 17,1 B de parametros en precision completa (fp16/bf16) mas los componentes de difusion y el codificador de texto Llama 3.1 8B, se necesita un entorno con al menos 40-48 GB de VRAM en precision completa; no hay conversiones GGUF u 8-bit documentadas en el repositorio.
- GPU recomendadas: no las especifica el autor. Por tamano, encaja en A100 40/80 GB, H100 80 GB y tarjetas con mas de 48 GB (por ejemplo RTX A6000 48 GB o RTX 6000 Ada).
- Cabe en GPU consumer: no de forma holgada. Una RTX 4090 con 24 GB no es suficiente para inferencia en precision completa sin tecnicas de offloading no documentadas en esta model card.
- Opciones de despliegue: `diffusers` con `HiDreamImagePipeline` y Flash Attention (CUDA 12.4 recomendado), scripts `inference.py` del repositorio GitHub (`--model_type fast`) y una demo Gradio (`gradio_demo.py`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a un modulo de difusion en este formato.
- Latencia y throughput: el autor afirma generacion "en segundos" para la variante Fast y define a HiDream-I1 como de alta eficiencia; no se aportan numeros de tiempo por imagen ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de texto | Benchmark destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HiDream-I1 Fast | 17,1 B | No disponible | GenEval 0,83; HPSv2.1 33,82 | MIT | Hugging Face (diffusers) |
| Flux.1-dev | No disponible en la info | No disponible | GenEval 0,66; HPSv2.1 32,47 | No disponible en la info | Hugging Face |
| SD3-Medium | No disponible en la info | No disponible | GenEval 0,74; DPG-Bench 84,08 | No disponible en la info | Hugging Face |
| CogView4-6B | 6 B | No disponible | GenEval 0,73; DPG-Bench 85,13 | No disponible en la info | Hugging Face |
| Janus-Pro-7B | 7 B | No disponible | GenEval 0,80; DPG-Bench 84,19 | No disponible en la info | Hugging Face |

La principal ventaja declarada de HiDream-I1 frente a sus competidores es la licencia MIT, junto con las mejores medias en GenEval y HPSv2.1 de la tabla. Su desventaja es el tamano (17,1 B frente a 6-7 B de CogView4 y Janus-Pro), que implica mas VRAM. Los datos de licencia y tamano de los modelos de la comparativa que no aparezcan en la informacion proporcionada se marcan como no disponibles.

## Limitaciones y advertencias
- El modelo solo entiende ingles; los prompts en castellano no estan soportados de forma declarada.
- Al ser un generador de imagenes, hereda sesgos de sus datos de entrenamiento: representacion estereotipada de personas, profesiones, genero o etnia segun los prompts.
- Riesgo de alucinacion visual: puede generar detalles, textos o composiciones inexistentes en el prompt, especialmente con atributos de color, posicion o conteo (GenEval Position 0,60 y Counting 0,79 son sus peores subpuntuaciones).
- La variante Fast puede sacrificar fidelidad frente a Full o Dev segun el numero de pasos; el autor no publica metricas especificas para Fast.
- Requiere descargar y aceptar la licencia de `meta-llama/Meta-Llama-3.1-8B-Instruct` del codificador de texto, con sus propias condiciones, aunque el modelo HiDream se distribuya bajo MIT.
- El repositorio `seanlab007/HiDream-I1-Fast` tiene 0 descargas y 0 likes y se creo el 2026-12-29, por lo que es una copia no oficial del modelo original; conviene verificar integridad y procedencia antes de uso en produccion y consultar el repositorio oficial de HiDream-ai.
- La model card queda truncada en la seccion "License Agreement", de modo que no se puede confirmar el texto completo de los terminos de uso.
- No hay soporte documentado de cuantizacion ni de despliegue en consumer GPUs, lo que limita su uso en entornos sin grandes tarjetas.
- Las imagenes generadas pueden reproducir estilos o personajes reconocibles; no hay un filtro de seguridad documentado en la model card.

## Enlaces
- Hugging Face (copia): https://huggingface.co/seanlab007/HiDream-I1-Fast
- Paper tecnico: https://arxiv.org/abs/2505.22705
- Repositorio GitHub HiDream-I1: https://github.com/HiDream-ai/HiDream-I1
- Repositorio GitHub HiDream-E1: https://github.com/HiDream-ai/HiDream-E1
- Demo HiDream-E1-Full: https://huggingface.co/spaces/HiDream-ai/HiDream-E1-Full
- Producto comercial: https://vivago.ai/
- Modelo base del codificador de texto: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct
- Flash Attention: https://github.com/Dao-AILab/flash-attention
