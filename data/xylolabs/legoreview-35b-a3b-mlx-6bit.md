# Xylolabs/LegoReview-35B-A3B-MLX-6bit

## Resumen

LegoReview-35B-A3B-MLX-6bit es una cuantizacion en 6 bits del modelo de revision de codigo LegoReview-35B-A3B, publicada por Xylolabs en formato MLX para su ejecucion en Apple Silicon. El modelo base, desarrollado por Lego-X, es un fine-tune de Qwen3.5-35B-A3B-Base orientado a revision de codigo a nivel de repositorio: analiza cambios en pull requests y produce hallazgos priorizados junto con una decision de revision estructurada.

El modelo original se entreno sobre 168.000 tareas procedentes de 12.891 repositorios y ocho lenguajes de programacion, de las cuales 60.000 son trayectorias verificadas a nivel de hallazgo gracias al historial de PR. Segun los datos del autor, alcanza 56,1 F1 en LegoReview-Bench frente a 5,7 del modelo base, con una tasa de limpios del 90,9 %.

Esta variante cuantizada en 6 bits reduce el peso del repositorio a 29,38 GB frente a los 37,72 GB de la version de 8 bits, con una divergencia KL media de 0,0085 y un 96,03 % de acuerdo top-1 frente al modelo BF16, segun las mediciones publicadas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen3_5_moe`), con torre de vision; fine-tune de Qwen3.5-35B-A3B-Base |
| Parametros totales | 35B (según la denominación del modelo; recuento no verificado) |
| Parametros activos | 3B (según la denominación del modelo; recuento no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits en grupos de 64 pesos (modelo de lenguaje); torre de vision en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), librería `mlx` |
| Tamaño del repositorio | 29,38 GB |
| Modelo base | Lego-X/LegoReview-35B-A3B |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del checkpoint base Qwen3.5-35B-A3B-Base, de tipo transformer con mezcla de expertos (MoE), aproximadamente 35B parametros totales y 3B activos por token, e incluye una torre de vision que en esta cuantizacion se mantiene en BF16. La cuantizacion solo afecta al modelo de lenguaje, que se comprime a 6 bits en grupos de 64 pesos. La model card no detalla el numero de capas, cabezas de atencion ni mecanismos de atencion especificos.

El entrenamiento del modelo base consistio en un fine-tune de Qwen3.5-35B-A3B-Base sobre trayectorias verificadas de revision de codigo derivadas del historial de pull requests, con verificacion a nivel de cada hallazgo reportado. El conjunto abarca 168.000 tareas en 12.891 repositorios y ocho lenguajes, y las 60.000 trayectorias verificadas se usaron para entrenar al revisor. Segun el autor, escalar los datos verificados de 1.000 a 60.000 trayectorias eleva el F1 de 43,1 a 56,1. No se mencionan detalles sobre RLHF, DPO ni otras tecnicas de alineamiento.

## Capacidades

- Revision de codigo a nivel de repositorio con produccion de hallazgos priorizados y una decision de revision estructurada.
- Uso de herramientas sobre el repositorio para recopilar el contexto necesario antes de emitir el analisis.
- Generacion de texto conversacional y soporte de dialogos multi-turno (pipeline `text-generation`).
- Analisis de codigo en ocho lenguajes, segun la composicion del dataset de entrenamiento del modelo base.
- Capacidades de vision heredadas del checkpoint base, con la torre de vision en BF16.
- Codigo y tareas de programacion en general, aunque el foco principal del ajuste es la revision.
- El modelo base procede de Qwen3.5, por lo que se heredan sus capacidades generales, si bien no se detallan en la informacion disponible.

## Casos de uso

- Revision automatizada de pull requests en CI/CD: el modelo se integra en un pipeline que le pasa el diff y el contexto del repositorio y devuelve hallazgos priorizados y una decision de revision, aprovechando su entrenamiento especifico sobre trayectorias de revision verificadas.
- Pre-revision local en equipos de desarrollo: un desarrollador ejecuta el modelo en un Mac con Apple Silicon mediante MLX para detectar problemas antes de abrir un PR, sin enviar codigo a servicios externos.
- Triaje de incidencias en codebases grandes: con 12.891 repositorios en datos de entrenamiento y herramientas de exploracion, el modelo puede orientar sobre donde se concentran los defectos en un cambio extenso.
- Evaluacion de contribuciones de terceros en proyectos open source: revision de PRs externos con decision estructurada (aprobar, comentar, solicitar cambios) como primera pasada antes de la revision humana.
- Auditoria de cambios en entornos con privacidad estricta: al ejecutarse localmente sobre MLX, el codigo no sale del equipo, lo que encaja en entornos regulados.
- Generacion de comentarios de revision formativos: el modelo puede explicar los defectos encontrados y su localizacion, util para formacion de desarrolladores junior.
- Estudio y reproducibilidad de sistemas de revision: el codigo del proyecto permite construir tareas, generar trayectorias y evaluar revisores, por lo que el checkpoint sirve como implementacion de referencia de la metodologia descrita en el paper.

## Benchmarks y rendimiento

Benchmarks de revision del modelo base LegoReview-35B-A3B publicados por Lego-X:

| Metrica | LegoReview-35B-A3B | Modelo base sin ajuste |
|---|---|---|
| F1 en LegoReview-Bench | 56,1 | 5,7 |
| Clean Rate | 90,9 % | No disponible |
| F1 con 1k trayectorias verificadas | 43,1 | No disponible |

Comparacion de cuantizaciones MLX publicada por Xylolabs:

| Cuantizacion | Tamaño | KL media | Top-1 vs BF16 | Respuestas correctas |
|---|---|---|---|---|
| 8 bits | 37,72 GB | 0,0058 | 96,80 % | 7/7 |
| 6 bits (este repo) | 29,38 GB | 0,0085 | 96,03 % | 7/7 |
| BF16 (referencia) | No disponible | 0 | 100 % | 6/7 |

No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Inferencia con MLX en Apple Silicon: la libreria MLX requiere un Mac con chip de la serie M. El repositorio pesa 29,38 GB, por lo que se necesita memoria unificada suficiente para los pesos mas estado de ejecucion; el tamaño minimo exacto no se detalla en la informacion disponible.
- GPU NVIDIA: el formato MLX no esta pensado para CUDA; para NVIDIA habria que usar el modelo base en otro formato (el repositorio no distribuye GGUF ni safetensors compatibles con transformers en esta variante).
- Opciones de despliegue: `mlx-lm` version 0.32.2 (`mlx_lm.chat --model Xylolabs/LegoReview-35B-A3B-MLX-6bit`), o servido localmente siguiendo la guia de evaluacion del proyecto LegoReview. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.
- La cuantizacion de 6 bits se eligio, segun los datos del autor, para reducir el peso a 29,38 GB manteniendo un 96,03 % de acuerdo top-1 con el modelo BF16, lo que permite ejecutarlo en equipos con menos memoria que la version de 8 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LegoReview-35B-A3B-MLX-6bit | 35B totales / 3B activos | No disponible | 56,1 F1 en LegoReview-Bench (modelo base) | Apache-2.0 | MLX en Hugging Face |
| LegoReview-35B-A3B-MLX-8bit | 35B totales / 3B activos | No disponible | KL 0,0058, Top-1 96,80 %, 37,72 GB | Apache-2.0 | MLX en Hugging Face |
| LegoReview-35B-A3B (base) | 35B totales / 3B activos | No disponible | 56,1 F1 en LegoReview-Bench | Apache-2.0 | Hugging Face, formato BF16 |

No se dispone de datos sobre otros modelos comparables de revision de codigo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se distribuye en formato MLX: no es utilizable directamente en GPU NVIDIA ni en entornos de servidor Linux con CUDA sin conversion previa.
- No se detallan los idiomas soportados; los datos de entrenamiento cubren ocho lenguajes de programacion, pero los idiomas naturales del modelo no estan documentados.
- Como todo modelo de lenguaje, puede alucinar hallazgos o incumplimientos inexistentes; la revision humana sigue siendo necesaria en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El contexto maximo no esta documentado, lo que impide planificar revisar repositorios completos sin control externo del contexto.
- La cuantizacion introduce degradacion medible (KL media de 0,0085, top-1 del 96,03 %), aceptable segun el autor pero no identica al modelo BF16.
- Uso comercial permitido bajo Apache-2.0, con atribucion y conservacion del NOTICE; el copyright corresponde a Jiyong Youn (hletrd) y Xylolabs Inc.
- La model card indica que el modelo puede ejecutarse como agente a traves de una instruccion de prompt; conviene revisar el texto citado en NOTICE sobre cambios respecto al original antes de desplegarlo en pipelines automatizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LegoReview-35B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/Lego-X/LegoReview-35B-A3B
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen3.5-35B-A3B-Base
- Paper: https://arxiv.org/abs/2612.00862
- Codigo del proyecto: https://github.com/LegoX/LegoReview
- Guia de evaluacion local: https://github.com/LegoX/LegoReview/blob/main/docs/evaluation.md#evaluate-a-local-checkpoint
- Blog del proyecto: https://intellegox.net
- Coleccion de modelos y datos: https://huggingface.co/collections/Lego-X/legoreview-6ae3817be62c45404407dfdb
- Version en 8 bits: https://huggingface.co/Xylolabs/LegoReview-35B-A3B-MLX-8bit
- Detalle de benchmarks por texto: https://huggingface.co/Xylolabs/LegoReview-35B-A3B-MLX-6bit/blob/main/BENCHMARKS.md
- Graficos de precision: https://huggingface.co/Xylolabs/LegoReview-35B-A3B-MLX-6bit/resolve/main/accuracy-mean-kl-dark.png y https://huggingface.co/Xylolabs/LegoReview-35B-A3B-MLX-6bit/resolve/main/accuracy-top1-dark.png
