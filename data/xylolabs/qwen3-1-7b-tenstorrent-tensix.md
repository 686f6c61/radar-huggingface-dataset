# Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix

## Resumen

Qwen3-1.7B-Tenstorrent-Tensix es una cuantizacion del modelo Qwen3-1.7B de Alibaba Qwen, adaptada especificamente para su ejecucion sobre aceleradores Tenstorrent Tensix mediante el stack tt-metal y la libreria ttnn. La publica Xylolabs, que aplica su propio pipeline de cuantizacion GPTQ con formatos de coma flotante por bloques (block-floating-point, BFP) propios del hardware Tensix: bfloat4_b y bfloat8_b. El modelo base es un transformer denso de 1.700 millones de parametros con modo de razonamiento (etiquetas think) y ventana de contexto de 32.768 tokens.

El problema que resuelve es la brecha entre los pesos en bf16 estandar y el formato nativo de los tensores Tensix. En lugar de convertir en tiempo de carga, Xylolabs preempaqueta los pesos en tiles Tensix (variantes `-packed`) y publica tambien las versiones desempaquetadas compatibles con Transformers para poder validar la precision. La cuantizacion BFP4 reduce el peso del modelo a 1,77 GB empaquetado (frente a los aproximadamente 3,4 GB en bf16), y BFP8 a 2,12 GB, con perdidas de calidad medibles en terminos de divergencia KL frente al modelo original.

Es relevante ahora porque el ecosistema Tenstorrent (tarjetas Grayskull, Wormhole y Blackhole) necesita checkpoints ya preparados para su formato de tiles, y esta ficha es uno de los pocos ejemplos publicos que documenta tanto la receta de cuantizacion como las herramientas de empaquetado y verificacion. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (Qwen3) |
| Parametros totales | 1.700 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en MLP gate/up, bfloat8_b en atencion y MLP down, resto bf16); BFP8 (bfloat8_b en atencion y MLP, resto bf16); variantes empaquetadas en tiles Tensix |
| Idiomas soportados | no disponible en la model card de la cuantizacion; el modelo base Qwen3 es multilingue (mas de 100 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas `bfp4/`, `bfp8/`) y tiles Tensix empaquetados (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3-1.7B original: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA), normalizacion RMSNorm y embeddings rotatorios. El modelo base fue entrenado por Alibaba Qwen sobre un corpus multilingue extenso con etapas de preentrenamiento y ajuste por instrucciones, e incorpora un modo de razonamiento explicito que emite un bloque de etiquetas think antes de la respuesta. Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento con GPTQ sobre los pesos bf16 del checkpoint publicado.

La innovacion tecnica esta en el formato de destino. Los tensores Tensix trabajan con bloques de coma flotante compartida (BFP), donde un exponente comun se comparte por bloque de 16 valores, lo que permite precision efectiva de 4 u 8 bits de mantisa sin escalas por canal. Xylolabs publica la receta en el repositorio `tensix-bfp-gptq` y dos scripts, `pack_tensix.py` y `verify_grid.py`, que empaquetan las matrices en tiles y verifican la equivalencia tensor a tensor con los ficheros desempaquetados (salvo el signo del cero). La perdida de calidad se mide como divergencia KL frente a bf16 sobre 16.240 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano): 0,04263 para BFP4 y 0,0016 para BFP8.

## Capacidades

- Generacion de texto y dialogo multi-turno con plantilla de chat propia del modelo base.
- Razonamiento en modo thinking: emite un bloque de etiquetas think antes de la respuesta final, activable o desactivable segun el prompt.
- Razonamiento matematico y resolucion de problemas de varios pasos.
- Generacion y comprension de codigo en lenguajes habituales.
- Seguimiento de instrucciones y formato estructurado de salida.
- Capacidades multilingues heredadas del modelo base Qwen3 (la model card de la cuantizacion no detalla la lista).
- Inferencia sobre hardware Tenstorrent Tensix mediante ttnn, ademas de ejecucion estandar con Transformers en bf16.
- No soporta vision ni audio: es un modelo exclusivamente de texto.

## Casos de uso

- Despliegue en tarjetas Tenstorrent: el checkpoint `bfp4-packed/` carga directamente en Tensix con tensix-runner, lo que permite servir el modelo en aceleradores Wormhole o Blackhole sin conversion previa en produccion.
- Prototipado en estaciones de trabajo con GPU modesta: la variante `bfp4/` en bf16 ocupa unos 3,4 GB en memoria, por lo que cabe en GPUs de consumo de 8 GB y permite validar prompts antes de pasar al hardware Tensix.
- Asistentes de codigo en local: con 1.700 millones de parametros y contexto de 32.768 tokens, el modelo puede autocompletar funciones y explicar fragmentos de codigo dentro de un IDE sin salir de la maquina.
- Clasificacion y extraccion de informacion en lotes: al ser un modelo pequeno y con licencia Apache 2.0, es adecuado para tareas de etiquetado, resumen de documentos cortos y extraccion de campos en pipelines de datos a gran escala.
- Razonamiento ligero en el borde: la variante BFP4 de 1,77 GB empaquetada encaja en despliegues con memoria limitada donde no es viable un modelo de 7B o superior.
- Evaluacion comparativa de cuantizacion: los scripts de empaquetado y verificacion permiten medir el impacto de BFP4 frente a BFP8 en una tarea concreta antes de comprometerse con un formato en produccion.
- Educacion e investigacion: sirve como caso de estudio reproducible de cuantizacion GPTQ con formatos de exponente compartido y de integracion con el stack tt-metal.

## Benchmarks y rendimiento

La model card solo publica divergencia KL frente al modelo en bf16, no resultados en tareas estandar como MMLU, HumanEval o GSM8K.

| Variante | Tamano empaquetado (GB) | KL media frente a bf16 |
|---|---|---|
| BFP4 (`bfp4/`) | 1,768 | 0,04263 |
| BFP4 empaquetado (`bfp4-packed/`) | 2,402 | 0,04263 |
| BFP8 (`bfp8/`) | 2,120 | 0,0016 |
| BFP8 empaquetado (`bfp8-packed/`) | 2,758 | 0,0016 |

La KL se calcula sobre 16.240 posiciones de WikiText-2 test y Wikipedia en coreano. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria para la variante `bfp4/` en bf16 con Transformers: aproximadamente 3,4 GB de pesos mas overhead de activaciones y cache KV; viable en GPUs de 8 GB.
- Memoria para la variante `bfp8/`: similar a la anterior en ejecucion con Transformers, ya que la mayor parte del modelo sigue en bf16; la reduccion de tamano solo se materializa al cargar en Tensix.
- Hardware objetivo: aceleradores Tenstorrent Tensix (Grayskull, Wormhole, Blackhole) mediante tt-metal y ttnn; las variantes `-packed` requieren tensix-runner en el commit 1cd8d64 o posterior.
- GPUs de consumo: cualquier GPU con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070) puede ejecutar la variante desempaquetada en bf16.
- GPUs de centro de datos: A100, H100 o L40S son sobredimensionadas para este tamano, pero utiles para servir muchas instancias concurrentes.
- Opciones de despliegue: Transformers (referencia), ttnn sobre Tensix (objetivo principal); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Destino |
|---|---|---|---|---|
| Qwen3-1.7B-Tenstorrent-Tensix (esta ficha) | 1,7B | 32.768 | Apache 2.0 | Tensix (BFP4/BFP8) y Transformers |
| Qwen/Qwen3-1.7B (base) | 1,7B | 32.768 | Apache 2.0 | GPU/CPU en bf16 |
| Qwen3-0.6B | 0,6B | 32.768 | Apache 2.0 | GPU/CPU en bf16 |
| Llama 3.2 1B | 1,2B | 128.000 | Llama 3.2 Community License | GPU/CPU |

La comparativa se limita a parametros, contexto y licencia porque no hay resultados de benchmarks publicados para esta cuantizacion. Frente al Qwen3-1.7B original, la diferencia practica es el formato de pesos y el hardware de destino; frente a Llama 3.2 1B, la ventaja es la licencia Apache 2.0 y la desventaja el contexto mas corto.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL de 0,04263 frente a bf16, notablemente superior a la de BFP8 (0,0016); para tareas sensibles a la precision conviene usar BFP8 o el modelo original.
- Las variantes empaquetadas solo cargan con tensix-runner en el commit indicado o posterior; no son compatibles con Transformers directamente.
- El modelo base es de 1,7B parametros: su capacidad de razonamiento complejo y de conocimiento factual es limitada en comparacion con modelos de 7B o superiores, y el riesgo de alucinacion es alto en dominios especializados.
- La model card de la cuantizacion no documenta sesgos especificos; los sesgos del modelo base Qwen3 no estan detallados en la informacion disponible.
- La lista de idiomas soportados no se detalla en la model card de la cuantizacion; la cobertura multilingue depende del modelo base y no esta verificada para esta version.
- El modo thinking emite un bloque de etiquetas think por defecto, lo que incrementa los tokens generados y la latencia si no se desactiva.
- Aunque la licencia es Apache 2.0, el fichero NOTICE recoge los cambios respecto al modelo base; conviene revisarlo antes de redistribuir.
- El repositorio ocupa 10,2 GB porque incluye las cuatro variantes; descargar solo la carpeta necesaria con el filtro `--include`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Paper de referencia Qwen3 (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-1.7B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
