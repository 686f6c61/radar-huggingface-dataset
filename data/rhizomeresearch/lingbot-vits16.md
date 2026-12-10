# RhizomeResearch/lingbot-vits16

## Resumen

lingbot-vits16 es una conversión a JAX/Equinox de los pesos LingBot-Vision ViT-S/16, un backbone de Vision Transformer auto-supervisado orientado a percepción espacial densa. Lo publica RhizomeResearch dentro de su librería Meristax, una colección de modelos multimodales en JAX/Equinox, y deriva del modelo original `robbyant/lingbot-vision-vit-small`. El checkpoint contiene 21.601.152 parámetros (86,4 MB en safetensors) y se distribuye con licencia Apache 2.0.

La familia LingBot-Vision se entrena con un objetivo de modelado de fronteras enmascaradas (masked boundary modeling), una variante que fuerza a los parches a estructurarse espacialmente alrededor de contornos de objetos y escenas, manteniendo al mismo tiempo una semántica fuerte. El modelo grande de la familia es un ViT-g/16 de 1.100 millones de parámetros que actúa como profesor, y los backbones pequeños como este ViT-S/16 se obtienen por destilación.

Su relevancia práctica es doble: por un lado ofrece features densas de buena calidad espacial para tareas de segmentación, profundidad o correspondencia; por otro, es una pieza de infraestructura para quienes trabajan en JAX y quieren cargar pesos de visión sin salir del ecosistema Equinox. No es un modelo generativo ni un clasificador de cero tiro: es un extractor de características.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-S/16), auto-supervisado |
| Parametros totales | 21.601.152 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; parches de 16x16) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, precisión según carga con `dtype=`) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer con parcheado de 16x16 y tamaño "small" (ViT-S), con 21,6 millones de parámetros. Pertenece a la familia LingBot-Vision, que va desde ViT-S/16 hasta ViT-g/16 (1.100 millones). El profesor ViT-g/16 se preentrena de forma auto-supervisada con masked boundary modeling, un objetivo centrado en fronteras que produce features de parche estructuradas espacialmente sin sacrificar semántica; los backbones pequeños se destilan de ese profesor.

Los pesos de este repositorio no son el lanzamiento oficial del autor original: RhizomeResearch los ha convertido desde un archivo Equimo 2.2.0 al layout de parámetros de Meristax (JAX/Equinox) y los ha almacenado en safetensors. La conversión se valida con SHA-256 de cada fichero descargado. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un backbone auto-supervisado de visión).

## Capacidades

- Extracción de features de imagen por parche (image-feature-extraction), pensada para percepción espacial densa.
- Features espacialmente estructuradas gracias al objetivo de masked boundary modeling, útiles para tareas que dependen de contornos y límites.
- Base para cabezales aguas abajo: segmentación semántica, estimación de profundidad, correspondencia densa o detección de fronteras.
- Carga en JAX/Equinox con `pretrained=True` o vía `meristax.from_pretrained`, con soporte de `dtype=` y `device=`.
- Ejecución batcheada mediante `jax.vmap` (la API toma un ejemplo no batcheado).
- No soporta tool calling, agentes, generación de texto, visión-lenguaje ni modo thinking: es exclusivamente un encoder visual.

## Casos de uso

- Segmentación semántica aguas abajo: conectar un decodificador ligero sobre los features de parche del ViT-S/16 para segmentar imágenes; la estructura espacial inducida por el objetivo de fronteras ayuda en los límites entre clases.
- Estimación de profundidad monocular: usar los features densos como entrada de un cabezal de regresión de profundidad en pipelines de robótica o reconstrucción 3D.
- Correspondencia densa entre imágenes: calcular similitudes entre features de parche para tareas de matching, flujo óptico o alineamiento de pares estéreo.
- Preprocesado en pipelines JAX: integrar el encoder dentro de un modelo mayor entrenado de extremo a extremo en JAX/Equinox sin conversión a otro framework.
- Detección de contornos y fronteras: aprovechar el sesgo del preentrenamiento hacia límites para tareas de segmentación de bordes en imágenes médicas o de satélite.
- Prototipado rápido en investigación: al ser un ViT-S de 21,6 M de parámetros, cabe en memoria de una GPU de consumo y permite iterar sobre cabezales sin grandes recursos.
- Destilación o inicialización: usar estos pesos como punto de partida para modelos pequeños de visión en entornos con restricciones de cómputo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 21,6 M de parámetros en fp32 son unos 86 MB de pesos, más activaciones según resolución y batch. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes conviene una RTX 4090, A100 o H100, pero no es necesario para inferencia individual.
- Cabe en GPU de consumo: sí, en cualquier modelo con suficiente memoria para el tamaño de imagen de entrada.
- Opciones de despliegue: la librería nativa es Meristax (JAX/Equinox). No se documentan exportaciones a GGUF, ONNX, vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lingbot-vits16 (este) | 21,6 M | no aplica (visión) | Apache 2.0 | Hugging Face (conversión no oficial) |
| robbyant/lingbot-vision-vit-small | no disponible | no aplica (visión) | Apache 2.0 (upstream) | Hugging Face (oficial) |
| LingBot-Vision ViT-g/16 (profesor) | 1.100 M | no aplica (visión) | Apache 2.0 (upstream) | Hugging Face (oficial) |

No se dispone de datos de rendimiento para comparar contra alternativas como DINOv2 o SigLIP en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión independiente, no un lanzamiento oficial de los autores originales; no implica respaldo por su parte.
- No es un modelo generativo ni multimodal texto-imagen: solo produce features visuales.
- No hay benchmarks publicados en la información disponible, por lo que su calidad relativa frente a otros backbones no está verificada aquí.
- La licencia Apache 2.0 se hereda del upstream y puede cambiar; conviene revisar la versión vigente enlazada en el repositorio.
- Los sesgos del dataset de preentrenamiento no se documentan en la información disponible.
- La API requiere ejemplos no batcheados y `jax.vmap` para lotes, lo que puede chocar con pipelines acostumbrados a APIs batcheadas.
- Depende del ecosistema Meristax/JAX/Equinox; no hay pesos en formatos alternativos (GGUF, ONNX) en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/lingbot-vits16
- Modelo upstream: https://huggingface.co/robbyant/lingbot-vision-vit-small
- Repositorio LingBot-Vision: https://github.com/robbyant/lingbot-vision
- Paper: https://arxiv.org/abs/2607.05247
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Licencia upstream: https://github.com/robbyant/lingbot-vision/blob/main/LICENSE
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
