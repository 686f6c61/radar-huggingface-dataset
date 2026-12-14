# risorc/risorc-Bilge-9B-MLX-5bit

## Resumen

risorc-Bilge-9B-MLX-5bit es una cuantización no oficial en 5 bits del modelo base Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM (Turquía). La conversión y cuantización la ha realizado el usuario risorc mediante `mlx_lm convert -q` con mlx-lm 0.32.2, y está optimizada para ejecutarse en Apple Silicon a través del framework MLX. No se ha realizado ningún entrenamiento ni fine-tuning sobre los pesos originales: únicamente conversión de formato y cuantización.

El modelo es un modelo base (no instruct), por lo que no dispone de plantilla de chat y su función es la continuación de texto. Está orientado a un público que necesita ejecutar un modelo de aproximadamente 9B de parámetros en Macs con memoria unificada limitada (mínimo 16 GB), manteniendo un equilibrio entre calidad y velocidad de generación (17,3 tokens/s en un Mac mini M4). Su relevancia radica en ofrecer una alternativa local y ligera para modelos turcos-ingleses en hardware de consumo Apple.

La licencia es la TÜBİTAK Bilge Community License (`bilge-community-1.0`), que parte de Apache-2.0 con términos adicionales de uso aceptable y marca registrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, segun tag `qwen3`; no se detalla en la model card) |
| Parametros totales | ~9B (indicado en el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5-bit (MLX); variantes disponibles en 3, 4, 6, 8 bits y mixed-4-6 |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (Apache-2.0 con terminos adicionales) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base Bilge-9B-base. El tag `qwen3` sugiere que deriva de la familia Qwen3, pero no se confirma en la documentacion disponible. Tampoco se especifican datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

Esta variante concreta es una cuantizacion de 5 bits realizada con mlx-lm 0.32.2 sobre el modelo base original. No se ha entrenado ni ajustado: los pesos han sido unicamente convertidos y cuantizados. El repositorio ocupa 6,2 GB y el pico de memoria durante la inferencia es de 6,3 GB en un Mac mini M4 con 16 GB. Los tokens especiales son `<|im_start|>` como BOS (id 0) y `<|im_end|>` como end-of-text (id 1).

## Capacidades

- Generacion de texto y continuacion de texto (modelo base, sin plantilla de chat).
- Razonamiento y matematicas basicas: se reportan resultados en GSM8K-TR (53,33 en subconjunto de 150 items).
- Comprension lectora y sentido comun: resultados en ARC-TR (66,00), HellaSwag-TR (70,00) y PIQA-TR (78,00).
- Capacidades multilingues limitadas a turco e ingles.
- No soporta tool calling ni function calling de forma nativa (modelo base sin instruct).
- No soporta modo agente ni razonamiento multi-paso estructurado.
- No dispone de vision, audio ni modo thinking.
- Para tareas de pregunta-respuesta requiere few-shot en el prompt.

## Casos de uso

- Continuacion de texto en turco para generacion de articulos, descripciones o borradores: el modelo esta disenado como base para continuar texto, por lo que se le pasa un prefijo y completa de forma coherente en turco o ingles.
- Prototipado local en Mac con Apple Silicon: con 6,3 GB de pico de memoria y 17,3 tokens/s en un Mac mini M4, permite experimentar con un modelo de ~9B sin GPU dedicada.
- Evaluacion comparativa de cuantizaciones: el autor publica benchmarks por variante (3, 4, 5, 6, 8 bits y mixed-4-6), lo que facilita elegir el punto de equilibrio calidad/velocidad para un hardware concreto.
- Generacion few-shot de respuestas a preguntas en turco: introduciendo varios ejemplos en el prompt se puede usar para Q&A sin plantilla de chat.
- Fine-tuning posterior como base: al ser un modelo base cuantizado en MLX, puede servir como punto de partida para adaptaciones ligeras en turco sobre Apple Silicon.
- Investigacion academica sobre cuantizacion en MLX: los scripts y datos brutos de benchmarks estan publicados en el dataset del autor, lo que permite reproducir y extender el analisis.
- Despliegue en entornos con memoria unificada de 16 GB: el modelo cabe en Macs con 16 GB de RAM, habilitando inferencia local sin servicios en la nube.

## Benchmarks y rendimiento

Resultados reportados por el autor en un subconjunto de 150 items por tarea (Mac mini M4, 16 GB). El autor advierte que no deben compararse con numeros de conjuntos completos de otros formatos, solo entre variantes MLX.

| Metrica | Valor (MLX-5bit) |
|---|---|
| ARC-TR | 66,00 |
| HellaSwag-TR | 70,00 |
| PIQA-TR | 78,00 |
| GSM8K-TR | 53,33 |
| PPL tr | 19,27 |
| Velocidad de generacion | 17,3 tok/s |
| Pico de memoria | 6,3 GB |
| Tamano en disco | 6,22 GB |

Comparativa entre variantes MLX del mismo autor (mismo subconjunto de 150 items):

| Variante | Tamano (GB) | Tok/s | Pico (GB) | ARC-TR | HellaSwag-TR | PIQA-TR | GSM8K-TR | PPL tr |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-3bit | 3,96 | 26,4 | 4,0 | n/m | n/m | n/m | n/m | n/m |
| MLX-4bit | 5,09 | 20,7 | 5,1 | 68,00 | 67,33 | 76,67 | 56,00 | 23,81 |
| MLX-5bit | 6,22 | 17,3 | 6,3 | 66,00 | 70,00 | 78,00 | 53,33 | 19,27 |
| MLX-6bit | 7,35 | 14,9 | 7,4 | 67,33 | 68,00 | 80,67 | 55,33 | 18,57 |
| MLX-8bit | 9,61 | 11,3 | 9,6 | 65,33 | 70,67 | 79,33 | 57,33 | 18,35 |
| MLX-mixed-4-6 | 5,52 | 19,1 | 5,6 | 65,33 | 70,00 | 78,00 | 52,67 | 18,85 |

## Requisitos de hardware

- Memoria minima recomendada: 16 GB de memoria unificada en Mac (Apple Silicon).
- Pico de memoria en inferencia: 6,3 GB en Mac mini M4.
- Tamano en disco: 6,22 GB.
- GPU compatibles: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No es compatible con CUDA ni con GPU NVIDIA/AMD.
- Cabe en Macs consumer con 16 GB o mas de memoria unificada.
- Framework de despliegue: mlx-lm (instalacion via `pip install mlx-lm`).
- Velocidad estimada: 17,3 tokens/s en Mac mini M4 con 16 GB.
- Latencia no disponible de forma explicita.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| risorc-Bilge-9B-MLX-5bit | ~9B | no disponible | bilge-community-1.0 | Hugging Face (MLX) | Cuantizacion no oficial, solo Apple Silicon |
| risorc-Bilge-9B-MLX-4bit | ~9B | no disponible | bilge-community-1.0 | Hugging Face (MLX) | Mas rapido (20,7 tok/s), menor calidad en PPL (23,81) |
| risorc-Bilge-9B-MLX-8bit | ~9B | no disponible | bilge-community-1.0 | Hugging Face (MLX) | Mayor calidad (PPL 18,35), mas lento (11,3 tok/s) |
| BILGEM-AI/Bilge-9B-base | ~9B | no disponible | bilge-community-1.0 | Hugging Face | Modelo base original sin cuantizar en MLX |

## Limitaciones y advertencias

- Es un modelo base: no mantiene conversaciones ni dispone de plantilla de chat. Para Q&A hay que usar few-shot.
- Cuantizacion no oficial: no ha sido creada, probada ni respaldada por TÜBİTAK ni TÜBİTAK BİLGEM.
- Los benchmarks se han medido en subconjuntos de 150 items, no en conjuntos completos; los numeros no son comparables con los de otros formatos publicados.
- El autor advierte que aplicar `repetition_penalty` de 1,1 en tareas numericas o de codigo degrada drasticamente el rendimiento (GSM8K-TR cae de 57,5 a menos de 1).
- Riesgo de alucinacion inherente a modelos base sin ajuste de instrucciones.
- Idiomas limitados a turco e ingles; no se garantiza calidad en castellano.
- Licencia `bilge-community-1.0` con terminos de uso aceptable adicionales a Apache-2.0; revisar LICENSE, NOTICE y TRADEMARK.md antes de uso comercial.
- "Tübitak Bilge" es marca registrada de TÜBİTAK BİLGEM; su uso en este repo es solo para identificar el origen.
- Compatible unicamente con Apple Silicon via MLX; no se puede ejecutar en GPU NVIDIA ni en CPU convencional con este formato.
- El recuento de parametros (~9B) procede del nombre del modelo y no esta verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-5bit
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Dataset de benchmarks de cuantizacion: https://huggingface.co/datasets/risorc/risorc-Bilge-9B-quantization-benchmarks
- Coleccion de cuantizaciones del autor: https://huggingface.co/risorc
- Variante MLX-3bit: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-3bit
- Variante MLX-4bit: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-4bit
- Variante MLX-6bit: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-6bit
- Variante MLX-8bit: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-8bit
- Variante MLX-mixed-4-6: https://huggingface.co/risorc/risorc-Bilge-9B-MLX-mixed-4-6
- Web del cuantizador: https://risorc.com
- Licencia Bilge: https://bilge.gov.tr/license
