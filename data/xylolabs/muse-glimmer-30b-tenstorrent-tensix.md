# Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix

## Resumen

Muse-Glimmer-30B-Tenstorrent-Tensix es una version cuantizada del modelo multimodal Muse-Glimmer-30B (desarrollado por el equipo Muse Glimmer y publicado originalmente por meta-models), adaptada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix, en concreto las arquitecturas Wormhole y Blackhole. El modelo base es un transformer multimodal de 30.000 millones de parametros orientado a tareas agenticas en dispositivo ("on-device agentic model"), segun el titulo del paper asociado (arXiv:2610.24628), con capacidad de procesar entradas de imagen y texto (pipeline image-text-to-text).

La contribucion de este repositorio no es el modelo en si, sino la cuantizacion en formatos de coma flotante por bloques (block floating point, BFP) propios del hardware Tensix: bfloat4_b y bfloat8_b, empaquetados mediante las herramientas `pack_tensix.py` y `verify_grid.py` de Xylolabs y ejecutables a traves de tt-metal, TTNN y TT-Forge. Se distribuyen dos variantes en carpetas separadas (bfp4 y bfp8) con tamanos empaquetados de 19,537 GB y 32,119 GB respectivamente.

Es relevante ahora porque demuestra la viabilidad de servir un modelo de 30B multimodal con calidad cercana a BF16 sobre NPUs de Tenstorrent en lugar de GPUs convencionales: la variante BFP4 logra una divergencia KL media de 0,03407 frente a BF16 y la BFP8 de 0,00089, medidas sobre 15.880 posiciones de texto en ingles y coreano. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 30B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atencion y MLP; resto en bf16 |
| Idiomas soportados | no disponibles (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 (con USAGE_POLICY.md del modelo base) |
| Formato de pesos | safetensors (con metadatos quant4.json, index de safetensors y scripts pack_tensix.py / verify_grid.py) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Muse-Glimmer-30B en la informacion proporcionada: no se especifica si emplea atencion completa, atencion lineal, mezcla de expertos u otra variante, ni el numero de tokens de entrenamiento, la composicion del dataset o si hubo fases de RLHF o DPO. El paper citado (arXiv:2610.24628, "Muse Glimmer 30B: An On-Device Agentic Model") es la referencia para esos detalles, pero su contenido no se incluye aqui.

Lo que si esta documentado es el proceso de cuantizacion de Xylolabs: se aplica block floating point (bfloat4_b o bfloat8_b) a las capas de atencion y MLP, dejando el resto de pesos en bf16, y se empaqueta en el formato de tile de TTNN con layout TILE_LAYOUT y memoria DRAM. El repositorio incluye un script de empaquetado (`pack_tensix.py`), un verificador de rejilla (`verify_grid.py`) y un demo de texto para tt-metal (`models/demos/muse_glimmer_30b/demo/text_demo.py`) que se ejecuta con configuraciones como dp1-tp4-b1-greedy sobre malla Tensix. La integracion con transformers es nativa: el modelo `muse_glimmer` esta incluido en transformers 5.x sin codigo remoto, cargandose mediante `AutoModelForImageTextToText` o `MuseGlimmerForConditionalGeneration`.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat (`apply_chat_template`).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), lo que habilita tareas de comprension visual.
- Orientacion agentica segun la denominacion del modelo base ("on-device agentic model"), aunque no se detallan en la informacion disponible las capacidades concretas de tool calling o razonamiento multi-paso.
- Capacidades multilingues: la evaluacion de cuantizacion cubre ingles y coreano, lo que confirma soporte al menos para esos idiomas; el resto no esta documentado.
- Ejecucion sobre aceleradores Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal, TTNN y TT-Forge.
- Carga estandar en transformers 5.22.1 o superior para prompts de solo texto.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el caso principal del repositorio es servir Muse-Glimmer-30B sobre NPUs Wormhole o Blackhole, aprovechando la cuantizacion BFP4 (19,5 GB) para reducir la huella de memoria frente a los 32,1 GB de BFP8 y el peso completo en bf16.
- Inferencia multimodal en el borde: al ser un modelo "on-device" con soporte image-text-to-text, encaja en escenarios donde se procesan imagenes y texto en hardware local sin depender de GPUs de centro de datos.
- Asistentes conversacionales con contexto visual: la plantilla de chat y el pipeline image-text-to-text permiten construir asistentes que reciben capturas, documentos escaneados o fotos junto con instrucciones en lenguaje natural.
- Evaluacion de calidad de cuantizacion: los scripts `pack_tensix.py` y `verify_grid.py` permiten a equipos de infraestructura validar el round-trip de pesos empaquetados y medir la divergencia KL frente a BF16 antes de poner el modelo en produccion.
- Investigacion en eficiencia de hardware: sirve como banco de pruebas para comparar BFP4 frente a BFP8 en terminos de calidad (KL 0,03407 frente a 0,00089) y de memoria, informando decisiones de compromiso precision/rendimiento.
- Pipelines de agentes con requisitos de licencia permisiva: la licencia Apache 2.0 facilita la integracion en productos comerciales, siempre que se respete el USAGE_POLICY.md del modelo base.
- Procesamiento de contenido en ingles y coreano: los datos de evaluacion indican que el modelo mantiene calidad en ambos idiomas tras la cuantizacion, lo que lo hace apto para aplicaciones dirigidas a esos mercados.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son las metricas de divergencia KL frente a BF16, medidas sobre 15.880 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat:

| Variante | Formatos | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|---|
| Xylolabs BFP4 | Atencion y MLP en bfloat4_b; resto bf16 | 19,537 | 0,03407 |
| Xylolabs BFP8 | Atencion y MLP en bfloat8_b; resto bf16 | 32,119 | 0,00089 |

El limite de aceptacion declarado es una KL media de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; el autor remite a BENCHMARKS.md para la comparacion completa, cuyo contenido no se incluye aqui.

## Requisitos de hardware

- VRAM/memoria: la variante BFP4 ocupa 19,537 GB empaquetados y la BFP8 32,119 GB; el repositorio completo suma 109,9 GB, por lo que conviene descargar solo la carpeta necesaria con `--include "bfp4/*"`.
- Hardware objetivo: NPUs Tenstorrent Tensix, arquitecturas Wormhole y Blackhole, con tt-metal v0.81.1 compilado segun su INSTALLING.md.
- GPUs convencionales: no es el destino del repositorio; la carga en transformers con `device_map="auto"` y `dtype="bfloat16"` es posible para pruebas, pero no hay datos publicados sobre si cabe en GPUs de consumo como la RTX 4090 (24 GB) en la variante BFP4.
- Opciones de despliegue: tt-metal con TTNN y TT-Forge para Tensix; transformers 5.22.1 o superior para carga estandar; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El demo de referencia usa la configuracion dp1-tp4-b1-greedy (data parallel 1, tensor parallel 4, batch 1, decodificacion greedy) sobre malla Tensix.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-Tenstorrent-Tensix (este) | 30B | no disponible | BFP4 / BFP8 para Tensix | Apache 2.0 | Hugging Face, 117 descargas |
| Muse-Glimmer-30B (base) | 30B | no disponible | bf16 original | Apache 2.0 | Hugging Face (meta-models) |
| Alternativas de 30B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de tareas que permitan comparar el rendimiento de este modelo con alternativas de la misma categoria; la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia medible frente a BF16 (KL media 0,03407), superior a la de BFP8 (0,00089); para tareas sensibles a la precision conviene evaluar BFP8 o el modelo base.
- El repositorio esta especializado en hardware Tenstorrent Tensix; fuera de esa plataforma, la ejecucion se limita a la carga estandar en transformers y no se documenta su rendimiento.
- No se especifican sesgos conocidos, tasas de alucinacion ni limitaciones de contexto o idioma en la informacion disponible; la evaluacion linguistica solo cubre ingles y coreano.
- La licencia Apache 2.0 se hereda del modelo base, pero se anade un USAGE_POLICY.md que debe revisarse antes de un uso comercial; los cambios respecto al original se detallan en NOTICE.
- El modelo base es un modelo agentico "on-device" cuyo paper (arXiv:2610.24628) no se incluye en la informacion disponible, por lo que las capacidades agenticas concretas no pueden verificarse aqui.
- El repositorio tiene un volumen de 109,9 GB y solo 117 descargas, con 0 likes; la validacion comunitaria es practicamente inexistente.
- Requiere transformers 5.22.1 o superior y cargarse con `AutoModelForImageTextToText` o `MuseGlimmerForConditionalGeneration`, no con `AutoModelForCausalLM`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Paper: https://arxiv.org/abs/2610.24628
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Comparativa completa de benchmarks (referenciada en la model card): BENCHMARKS.md dentro del repositorio de Hugging Face
- Scripts incluidos: pack_tensix.py y verify_grid.py en la carpeta de cada formato (bfp4/, bfp8/)
- Demo de tt-metal: models/demos/muse_glimmer_30b/demo/text_demo.py en tt-metal v0.81.1
