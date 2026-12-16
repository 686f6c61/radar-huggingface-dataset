# PLAN-Lab/PRIMA

## Resumen

PRIMA (PLAN-Lab/PRIMA) es un modelo vision-language multimodal desarrollado por PLAN-Lab, orientado a razonamiento segmentado sobre multiples imagenes. A diferencia de los modelos de segmentacion clasicos, PRIMA responde preguntas en lenguaje natural sobre un grupo ordenado de imagenes y acompana cada respuesta con mascaras de segmentacion a nivel de objeto y de parte, agrupadas por imagen de origen. El modelo esta construido sobre el backbone de lenguaje de Vicuna-7B inicializado desde MBZUAI/GLaMM-FullScope y suma un codificador visual EVA-CLIP-G con Q-Former guiado por instrucciones, un mecanismo de consultas relacionales SQuARE para razonamiento entre imagenes y un decodificador de grounding basado en SAM ViT-H con proyeccion texto-a-mascara.

El checkpoint publicado contiene aproximadamente 8.570 millones de parametros en formato BF16 safetensors, con las actualizaciones LoRA ya fusionadas en los pesos del modelo de lenguaje. Se distribuye como pipeline de `image-segmentation` en Hugging Face con codigo personalizado (`trust_remote_code=True`) y esta entrenado sobre el dataset M4Seg, disenado especificamente para razonamiento multimodal con grounding a nivel de pixel. Su relevancia actual radica en que cubre una tarea poco explorada: comparar objetos y partes entre varias imagenes mediante razonamiento funcional, espacial, numerico y abierto, devolviendo simultaneamente texto y mascaras.

La licencia es MIT para las contribuciones propias de PRIMA, con terminos heredados de los componentes preentrenados (GLaMM-FullScope, SAM, EVA-CLIP, Vicuna), lo que condiciona el uso comercial. El modelo esta orientado a investigacion y su unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language multimodal: Vicuna-7B (decoder) + EVA-CLIP-G con Q-Former guiado por instrucciones + SQuARE (consultas relacionales y atencion entre imagenes) + decodificador SAM ViT-H con proyeccion texto-a-mascara |
| Parametros totales | 8.576.086.960 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT con terminos heredados de componentes upstream (`mit-with-upstream-component-terms`) |
| Formato de pesos | safetensors (shards, BF16), con codigo personalizado para transformers |
| Libreria | transformers (con `trust_remote_code=True`) |
| Modelo base | MBZUAI/GLaMM-FullScope (revision `95a4ab0c9ab7e8e583df3e8adc93b5c89586612e`) |
| Tamano del repo | 17.2 GB |
| Pipeline | image-segmentation |
| Dataset de entrenamiento | PLAN-Lab/M4Seg |

## Arquitectura y entrenamiento

PRIMA combina un decodificador de lenguaje Vicuna-7B, inicializado desde GLaMM-FullScope, con un codificador visual EVA-CLIP-G que incorpora un Q-Former guiado por instrucciones para extraer representaciones visuales condicionadas por la pregunta del usuario. El razonamiento entre imagenes se realiza mediante SQuARE, un mecanismo de consultas relacionales y atencion que permite al modelo comparar objetos y partes a traves de varias imagenes de entrada. La salida de segmentacion se produce con un decodificador SAM ViT-H al que se anade una proyeccion texto-a-mascara, de modo que la respuesta textual del modelo se traduce en mascaras booleanas por imagen.

El ajuste fino se realizo sobre el dataset M4Seg aplicando LoRA al modelo de lenguaje, actualizando los parametros de consulta y atencion de SQuARE, el proyector visual, la proyeccion texto-a-mascara y el decodificador de mascaras SAM. El checkpoint de inferencia publicado ya contiene los pesos LoRA fusionados. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. El checkpoint incluye tanto el tokenizador del modelo de lenguaje como el tokenizador del Q-Former.

## Capacidades

- Generacion de texto en ingles condicionada por una o varias imagenes.
- Razonamiento multimodal entre imagenes: comparacion de objetos y partes mediante razonamiento funcional, espacial, numerico y abierto.
- Segmentacion a nivel de objeto y de parte (pixel-grounding) con mascaras devueltas agrupadas por imagen de origen.
- Explicaciones en lenguaje natural acompadas de mascaras de segmentacion coherentes con el texto generado.
- Entrada de multiples imagenes ordenadas en una misma consulta (`predict` acepta una lista de rutas de imagen).
- Capacidad de grounding a nivel de pixel mediante el decodificador SAM ViT-H.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado de forma explicita; el razonamiento entre imagenes es de un solo paso por consulta.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Modo thinking, vision adicional, audio u otras modalidades: no disponible.

## Casos de uso

- Comparacion de imagenes medicas o biologicas: dadas dos o mas imagenes de un mismo paciente o muestra, PRIMA puede identificar y segmentar estructuras compartidas o divergentes, devolviendo mascaras alineadas con la explicacion textual. Es adecuado por su grounding a nivel de objeto y parte y por el soporte nativo de grupos de imagenes.
- Analisis de productos en comercio electronico: comparar fotografias de un mismo producto desde distintos angulos o entre variantes para detectar diferencias de partes o componentes, generando mascaras de las zonas relevantes. El modelo soporta preguntas abiertas y razonamiento espacial entre imagenes.
- Control de calidad industrial: comparar imagenes de inspeccion de una pieza frente a una referencia para localizar y segmentar defectos o componentes ausentes, con explicacion textual asociada. La combinacion de razonamiento numerico y espacial permite consultas del tipo "que partes faltan respecto a la referencia".
- Anotacion asistida de datasets de segmentacion: usar PRIMA para generar mascaras iniciales a partir de preguntas en lenguaje natural sobre pares de imagenes, acelerando el etiquetado en pipelines de vision por computador. El modelo devuelve tensores booleanos por imagen listos para post-procesado.
- Investigacion en vision-language: evaluar y reproducir experimentos sobre razonamiento multi-imagen con grounding, usando el driver de generacion y el scorer incluidos en el repositorio. Es adecuado como baseline de investigacion por su licencia MIT en las contribuciones propias y por el dataset M4Seg publico.
- Sistemas de accesibilidad o asistencia visual: responder preguntas del usuario sobre varias fotografias (por ejemplo, comparar dos escenas o localizar objetos concretos) con respuesta textual y mascaras que pueden superponerse en la interfaz. La salida estructurada de mascaras facilita el renderizado.
- Analisis de imagenes satelitales o de teledeteccion: comparar dos capturas de la misma zona en momentos distintos para segmentar cambios o elementos comunes, apoyandose en el razonamiento espacial y en la segmentacion por imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card menciona un conjunto de siete metricas evaluadas sobre el split de test de M4Seg (incluyendo similitud coseno con `sentence-transformers/all-MiniLM-L6-v2` y METEOR), pero no se incluyen los valores obtenidos en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 17-18 GB solo para los pesos (8.576 millones de parametros a 2 bytes), mas el overhead de activaciones, el codificador EVA-CLIP-G y el decodificador SAM ViT-H, por lo que se recomienda al menos 24 GB de VRAM para una ejecucion comoda.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para inferencia en BF16 con margen limitado.
- Cabe en GPU de consumo: si en RTX 4090 (24 GB) en BF16 con una sola imagen o grupo pequeno; en GPUs de 16 GB requeriria cuantizacion, que no esta documentada oficialmente.
- Opciones de despliegue: el modelo se carga con `transformers` y `trust_remote_code=True` (no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma estandar, ya que usa codigo personalizado y un pipeline multimodal con decodificador SAM).
- Entorno recomendado por el autor: Python 3.10, PyTorch 1.13.1 con CUDA 11.7 y Transformers 4.42.3.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PRIMA (PLAN-Lab) | 8.576 M | no disponible | Razonamiento multi-imagen con segmentacion | MIT con terminos upstream | Hugging Face, codigo personalizado |
| GLaMM-FullScope (MBZUAI) | no disponible | no disponible | Grounding y segmentacion en una imagen | no disponible | Hugging Face (modelo base de PRIMA) |
| LLaVA-1.5-7B | ~7.000 M | no disponible | Vision-language general (sin segmentacion) | no disponible | Hugging Face |
| SAM ViT-H | no disponible | no disponible | Segmentacion de imagenes (sin lenguaje) | no disponible | Meta AI / Hugging Face |

PRIMA se diferencia de GLaMM-FullScope por anadir razonamiento entre multiples imagenes mediante SQuARE y por estar ajustado especificamente sobre M4Seg. Frente a modelos vision-language generales como LLaVA, PRIMA anade grounding a nivel de pixel y salida de mascaras. Frente a SAM, PRIMA incorpora comprension y generacion de lenguaje para guiar la segmentacion con preguntas abiertas. Los datos de parametros, contexto y licencia de los modelos comparables no estan disponibles en la informacion proporcionada, por lo que la comparativa se limita a los aspectos documentados.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al estar entrenado sobre M4Seg y en ingles, puede heredar sesgos del dataset y de los modelos base (Vicuna, GLaMM-FullScope).
- Riesgo de alucinacion: como modelo generativo de lenguaje, puede producir explicaciones no respaldadas por las imagenes; las mascaras devueltas deben validarse en produccion.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles; la longitud de contexto no esta documentada. El rendimiento con grupos de imagenes muy grandes o preguntas muy largas no esta caracterizado.
- Restricciones de licencia: la licencia es MIT para las contribuciones de PRIMA, pero se heredan terminos de los componentes preentrenados (GLaMM-FullScope, Vicuna, SAM, EVA-CLIP). Es necesario revisar `LICENSE.md` y el directorio `LICENSES` antes de un uso comercial.
- Dependencia de codigo personalizado: requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar el codigo antes de desplegarlo en produccion.
- Entorno de ejecucion anticuado: el autor recomienda PyTorch 1.13.1 con CUDA 11.7 y Transformers 4.42.3, lo que puede complicar la integracion en stacks modernos.
- Evaluacion limitada: no se publican cifras de benchmarks en la informacion disponible, por lo que el rendimiento real frente a alternativas no puede verificarse sin ejecutar la evaluacion sobre M4Seg.
- Uso previsto de investigacion: la model card indica que el modelo esta pensado para investigacion sobre razonamiento entre imagenes con grounding; no se documenta su robustez en escenarios de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PLAN-Lab/PRIMA
- Codigo y evaluador: https://huggingface.co/PLAN-Lab/PRIMA/tree/main/code
- Paper (arXiv:2412.15209): https://arxiv.org/abs/2412.15209
- Proyecto: https://plan-lab.github.io/projects/prima/
- Dataset M4Seg: https://huggingface.co/datasets/PLAN-Lab/M4Seg
- Guia de preparacion de M4Seg: https://huggingface.co/datasets/PLAN-Lab/M4Seg/blob/main/PREPARATION.md
- Modelo base GLaMM-FullScope: https://huggingface.co/MBZUAI/GLaMM-FullScope/tree/95a4ab0c9ab7e8e583df3e8adc93b5c89586612e
- Modelo de embeddings para evaluacion: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Licencias heredadas: https://huggingface.co/PLAN-Lab/PRIMA/tree/main/LICENSES
- Guia de evaluacion: https://huggingface.co/PLAN-Lab/PRIMA/blob/main/code/docs/evaluation.md
