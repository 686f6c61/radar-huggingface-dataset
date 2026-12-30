# Xylolabs/Qwen2.5-7B-MLX-4bit

## Resumen

Xylolabs/Qwen2.5-7B-MLX-4bit es una cuantizacion en 4 bits realizada con el framework MLX de Apple del modelo Qwen/Qwen2.5-7B, publicada por el usuario Xylolabs. El objetivo es ofrecer una version del modelo de 7B parametros de Qwen que pueda ejecutarse en Apple Silicon (MacBook, Mac mini, Mac Studio) ocupando aproximadamente 4,4 GB de disco, frente a los 8,09 GB de la variante de 8 bits del mismo autor.

La cuantizacion emplea una estrategia mixta de 4, 6 y 8 bits con cuantizacion affine de grupo g=64, manteniendo normas, escalas y sesgos en BF16, y aplica una tecnica de optimizacion denominada OBS (Ollama/OBQ-style, segun la nomenclatura del autor). El modelo es de generacion de texto y conversacional, con una ventana de contexto que el autor indica como 32K en sus tablas de hardware.

Su relevancia radica en que permite desplegar localmente un modelo de 7B en equipos Apple con 16 GB de memoria unificada sin salir del ecosistema MLX, manteniendo una divergencia KL media de 0,03293 y un 91,15% de coincidencia top-1 frente a la referencia BF16 en WikiText-2, datos que el autor publica de forma transparente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (base Qwen/Qwen2.5-7B); no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | No disponible (el recuento de parametros no esta verificado en la informacion; el modelo base es Qwen2.5-7B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware del autor) |
| Tipos de cuantizacion | 4-bit, 6-bit y 8-bit mixtos con cuantizacion affine g=64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen/Qwen2.5-7B (referencia `d1497293`), por lo que hereda la arquitectura Transformer de Qwen2.5 y su entrenamiento original, del que no se proporcionan detalles en la informacion disponible (numero de tokens, composicion del dataset, fases de RLHF o DPO).

La innovacion tecnica destacable esta en el proceso de cuantizacion: el autor aplica una asignacion mixta de precisiones (4/6/8 bits) con cuantizacion affine y tamano de grupo 64, manteniendo en BF16 las normas, escalas y sesgos, y anade una optimizacion OBS que reduce el error de cuantizacion respecto a una cuantizacion uniforme de 4 bits. Como resultado, el repositorio ocupa 4,4 GB y el autor reporta frente a la referencia BF16 una divergencia KL media de 0,03293 y una coincidencia top-1 del 91,15% en WikiText-2, y 0,01531 y 93,55% respectivamente en prosa retenida (held-out).

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, uso conversacional segun las etiquetas del repositorio).
- No se documentan capacidades especificas de razonamiento, codigo, matematicas, vision ni audio en la informacion disponible; el modelo base Qwen2.5-7B las posee, pero la model card de esta cuantizacion no las detalla.
- Soporte de tool calling / function calling: no disponible en la informacion de esta ficha (depende del modelo base y del template de chat usado en mlx-lm).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no se declaran en el repositorio).
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en MacBook Air o Mac mini con 16 GB de memoria unificada: el modelo cabe con 4,4 GB de pesos y el autor indica contexto de 32K, por lo que se puede usar como asistente de escritura o chat offline sin GPU dedicada.
- Asistente de codigo en el editor ejecutado enteramente en Apple Silicon: al integrarse con mlx-lm permite completar y explicar fragmentos de codigo sin enviar datos a la nube, lo que resulta util en entornos con requisitos de privacidad.
- Procesamiento de documentos largos en local: con 32K de contexto se pueden resumir y extraer informacion de contratos, informes o articulos de decenas de miles de tokens en equipos de 24 GB o mas.
- Prototipado rapido de aplicaciones conversacionales: la instalacion con `mlx_lm.generate` permite validar prompts y flujos de chat en minutos con un script de una linea.
- Generacion de texto en lote para tareas de etiquetado o clasificacion: en Mac Studio de 64 GB o mas se pueden ejecutar lotes con menor coste energetico que en GPUs de datacenter.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas KL y top-1 frente a BF16 y frente a su version de 8 bits, por lo que este modelo sirve como referencia para medir la perdida de calidad aceptable en despliegues de 4 bits.

## Benchmarks y rendimiento

El autor solo publica metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Modelo | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 4,39 GB | 0,03293 | 91,15% | 0,01531 | 93,55% |
| Xylolabs MLX 8-bit | 8,09 GB | 0,00120 | 97,73% | 0,00087 | 97,99% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4,4 GB de pesos; con contexto de 32K se requiere margen adicional para la cache KV. El autor recomienda los siguientes equipos: MacBook Air o Mac mini con 16 GB, MacBook Pro o Mac mini con 24 GB, MacBook Pro con 36 GB, 48 GB, 64 GB, Mac Studio con 128 GB y Mac Studio Ultra con 256 GB, todos con contexto de 32K.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada de 16 GB o mas. No es un formato para GPU NVIDIA/AMD: usa MLX, no CUDA ni ROCm.
- Cabe en GPU de consumo: si, en equipos Apple de consumo; no cabe en una RTX 4090 sin conversion previa a GGUF, ya que MLX es especifico de Apple Silicon.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate` o API Python); tambien es posible el uso con servidores compatibles con MLX. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput: no disponibles; el autor no publica tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/plataforma | Licencia | Tamano |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-MLX-4bit | base 7B (recuento no verificado) | 32K | MLX (Apple Silicon) | Apache 2.0 | 4,39 GB |
| Xylolabs/Qwen2.5-7B-MLX-8bit | base 7B (recuento no verificado) | 32K | MLX (Apple Silicon) | Apache 2.0 | 8,09 GB |
| Qwen/Qwen2.5-7B (BF16 original) | 7B | 32K (segun Qwen2.5) | Safetensors (cualquier stack) | Apache 2.0 (Qwen) | no disponible en esta ficha |

El modelo de 4 bits prioriza el menor uso de memoria (4,39 GB) a costa de una perdida de fidelidad medible (KL 0,03293 frente a 0,00120 en 8 bits). Frente al BF16 original, el tamaño del repo (4,4 GB) indica una compresion de aproximadamente el doble o cuatro veces segun la precision del original. No se dispone de comparativas con cuantizaciones GGUF de terceros en la informacion aportada.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon a traves de MLX; no se puede ejecutar en GPU NVIDIA, AMD ni en CPU de otro fabricante sin reconvertir el formato.
- La cuantizacion introduce perdida de calidad: un 8,85% de falta de coincidencia top-1 en WikiText-2 frente a BF16, y una divergencia KL 27 veces mayor que la version de 8 bits del mismo autor.
- Riesgo de alucinacion: no se ha evaluado en la ficha; al ser una cuantizacion de un modelo de 7B, el riesgo persiste y puede aumentar ligeramente por el error de cuantizacion.
- Idiomas soportados no declarados en el repositorio: no se garantiza el rendimiento en castellano u otros idiomas.
- Capacidades de tool calling, agentes y modo thinking no documentadas en esta cuantizacion; deben validarse antes de usarla en produccion.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero conviene verificar las condiciones del modelo base Qwen/Qwen2.5-7B.
- El recuento de parametros no esta verificado en la informacion proporcionada; no se debe inferir el tamano del modelo a partir de los archivos.
- El repositorio tiene 368 descargas y 0 likes, creado el 3 de diciembre de 2026: es una publicacion reciente y con poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Version 8-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen2.5-7B-MLX-8bit
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-mlx-4bit/
- Libreria ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de assets y cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del autor: https://huggingface.co/Xylolabs/Qwen2.5-7B-MLX-4bit/blob/main/BENCHMARKS.md
