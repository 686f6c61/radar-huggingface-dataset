# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-8bit

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (formato MLX) del modelo nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, publicada por Xylolabs. El modelo base es un modelo de lenguaje de tipo mixto (arquitectura declarada como `nemotron_h`, con mezcla de expertos segun la nomenclatura A3B) de 30.000 millones de parametros totales, de los que aproximadamente 3.000 millones se activan por token.

Esta version concreta es una cuantizacion afina de 8 bits con grupo g=64 y normas, escalas y sesgos mantenidos en BF16, orientada a ejecucion local en equipos con Apple Silicon mediante la libreria MLX y `mlx-lm`. Su relevancia practica es que permite desplegar un modelo de 30B en Macs con 48 GB o 64 GB de memoria unificada manteniendo una divergencia KL media de 0,0169 frente a la referencia BF16 en WikiText-2 y un 95,45 % de acuerdo en el token top-1.

El repositorio ocupa 33,56 GB y se publica bajo licencia "other", heredada del modelo base de NVIDIA. No se dispone de datos de idiomas, de parametros exactos verificados ni de benchmarks estandar de tareas en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `nemotron_h` (transformer con mezcla de expertos, segun la nomenclatura 30B-A3B); no se detallan capas ni configuracion exacta |
| Parametros totales | 30B (segun el identificador del modelo; recuento no verificado) |
| Parametros activos | ~3B (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 32K segun el modelo base; en la tabla de hardware del autor se indica 8K con 48 GB y 32K con 64 GB o mas |
| Tipos de cuantizacion | 8 bits afinado, grupo g=64, con normas, escalas y sesgos en BF16; el autor publica tambien una version 4 bits (OBS) |
| Idiomas soportados | No disponible |
| Licencia | Other (heredada del modelo base; no se detallan terminos) |
| Formato de pesos | Safetensors en formato MLX (`mlx`), con `custom_code` |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura identificada como `nemotron_h`, un diseno de mezcla de expertos con 30.000 millones de parametros totales y unos 3.000 millones activos por token. Esta ficha describe la conversion a MLX realizada por Xylolabs, que aplica una cuantizacion afina de 8 bits con tamano de grupo 64 y mantiene normas, escalas y sesgos en BF16 para reducir la degradacion numerica. La model card no detalla la configuracion interna de capas, el numero de expertos ni los mecanismos de atencion del modelo base.

No se proporciona informacion sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni las etapas de ajuste (RLHF, DPO u otras). La validacion de la cuantizacion se realiza midiendo la divergencia KL media y el acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada, lo que documenta la fidelidad de la conversion respecto al original pero no el rendimiento absoluto del modelo.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tags `conversational`).
- Razonamiento y generacion de codigo segun la naturaleza del modelo base; no se documentan resultados que lo cuantifiquen.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo de razonamiento con etiquetas think, vision, audio): no disponible.
- Ejecucion local en Apple Silicon mediante MLX y `mlx-lm` como capacidad diferencial de esta ficha respecto al modelo BF16 original.

## Casos de uso

- Inferencia local en MacBook Pro o Mac mini con 48 GB de memoria unificada: la cuantizacion ocupa 33,56 GB, lo que permite cargar el modelo en memoria unificada y ejecutar ventanas de hasta 8K tokens sin GPU dedicada.
- Despliegue en Mac Studio de 64 GB o 128 GB: con memoria suficiente el autor indica soporte de contexto de hasta 32K tokens, util para procesamiento de documentos largos en local.
- Asistente de programacion en puesto de trabajo: la combinacion de un modelo de 30B con solo 3B activos reduce el coste por token y permite generacion de codigo interactiva sobre MLX, aunque sin datos de benchmark que lo confirmen.
- Prototipado de agentes conversacionales: el formato conversacional y la ventana de 32K admiten cadenas de dialogo largas, siempre que se valide el soporte de tool calling en el modelo base.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas de divergencia KL frente a BF16, por lo que sirve como punto de referencia para medir el impacto de cuantizar a 8 bits frente a 4 bits en tareas de generacion.
- Procesamiento de texto por lotes en entornos sin GPU NVIDIA: al ser un formato MLX y no depender de CUDA, encaja en flujos de trabajo sobre macOS con privacidad de datos en local.
- Investigacion reproducible sobre cuantizacion de modelos MoE: la existencia de una variante 4 bits con el mismo esquema de evaluacion permite estudiar la relacion entre bits, tamano (18,87 GB frente a 33,56 GB) y fidelidad.

## Benchmarks y rendimiento

Los unicos datos publicados son de fidelidad de cuantizacion frente a la referencia BF16, no de tareas estandar como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Prosa reservada KL | Prosa reservada top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 33,56 GB | 0,016924 | 95,45 % | 0,008020 | 96,11 % |
| Xylolabs MLX 4-bit (OBS) | 18,87 GB | 0,029054 | 93,01 % | 0,030982 | 92,62 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: el repositorio pesa 33,56 GB, de modo que la inferencia requiere al menos esa cantidad de memoria unificada en Apple Silicon.
- Mac con 48 GB de memoria unificada (MacBook Pro, Mac mini): cabe la version 8 bits con contexto de hasta 8K tokens segun el autor.
- Mac con 64 GB (MacBook Pro, Mac Studio): cabe con contexto de hasta 32K tokens.
- Mac Studio de 128 GB y Mac Studio Ultra de 256 GB: cabe con contexto de hasta 32K tokens.
- No esta pensado para GPU NVIDIA o AMD: el formato MLX solo se ejecuta de forma nativa en Apple Silicon. En consumer GPU NVIDIA habria que recurrir al modelo base en otro formato.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`) y la guia de ejecucion del Model Zoo de Xylolabs. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para esta conversion.
- Latencia y throughput: no disponibles.
- Alternativa de menor huella: la version 4 bits de Xylolabs ocupa 18,87 GB y podria encajar en Macs de 32 GB, a costa de mayor divergencia KL (0,029054 en WikiText-2).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-8bit | 30B totales / ~3B activos | 32K (8K con 48 GB) | KL 0,016924 y top-1 95,45 % frente a BF16 en WikiText-2 | Other | MLX 8 bits |
| Xylolabs NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit | 30B totales / ~3B activos | no disponible | KL 0,029054 y top-1 93,01 % frente a BF16 en WikiText-2 | Other | MLX 4 bits |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B totales / ~3B activos | 32K | Referencia BF16 de las metricas anteriores | Other | Safetensors BF16 |

No se dispone de datos para comparar con otros modelos de la misma categoria de tamano o tarea fuera de la familia Nemotron 3 Nano.

## Limitaciones y advertencias

- La licencia es "other" y no se detallan sus terminos en la informacion disponible; es imprescindible revisar la licencia del modelo base de NVIDIA antes de cualquier uso comercial.
- El formato MLX solo es ejecutable en Apple Silicon; no es portable a GPUs NVIDIA sin reconvertir al modelo base u otro formato.
- No se han publicado resultados de benchmarks de tareas, por lo que el rendimiento real en razonamiento, codigo o matematicas no esta cuantificado.
- No se documentan los idiomas soportados; el comportamiento en castellano no esta verificado.
- No se confirma soporte de tool calling, agentes ni modo de razonamiento, lo que limita su uso en pipelines que dependan de estas capacidades sin validacion previa.
- La cuantizacion introduce divergencia respecto a BF16 (KL media 0,016924 en WikiText-2, con un 4,55 % de desacuerdo en el token top-1), relevante en tareas sensibles a la precision.
- El recuento de parametros no esta verificado y el tamano de pesos no debe inferirse de el; el dato fiable de huella es el tamano del repositorio (33,56 GB).
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- El contexto maximo practico depende de la memoria disponible: con 48 GB el autor limita a 8K tokens.
- El modelo usa `custom_code`, por lo que puede requerir versiones concretas de `mlx-lm` compatibles con la arquitectura `nemotron_h`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Variante 4 bits: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3-nano-30b-a3b-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de utilidades de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-8bit/blob/main/BENCHMARKS.md
