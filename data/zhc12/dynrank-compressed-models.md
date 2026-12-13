# zhc12/dynrank-compressed-models

## Resumen

DynRank es un repositorio de checkpoints de modelos comprimidos publicado por Huicheng Zhang (usuario zhc12) que acompaña al articulo "DynRank: Differentiable Rank Allocation with Joint SVD Factor Training for LLM Compression" (2026). No se trata de un modelo entrenado desde cero, sino de un conjunto de pesos derivados de modelos abiertos existentes (LLaMA-2-7B, LLaMA-7B, Mistral-7B, LLaMA-2-13B y Qwen3-8B) a los que se ha aplicado una compresion basada en descomposicion en valores singulares (SVD) con asignacion diferenciable de rangos por subcapa.

El problema que aborda es la compresion de LLM: en lugar de usar un rango uniforme para todas las capas, DynRank aprende un perfil de rangos por subcapa (224 rangos enteros para LLaMA-2-7B) mediante entrenamiento conjunto de los factores SVD. El repositorio incluye tanto los checkpoints comprimidos como los perfiles de rango de metodos base (ASVD, Dobi-SVD, SVD-LLM V2) y los resultados de evaluacion en perplejidad (WT2, C4, LAMBADA) y tareas zero-shot.

Es relevante para investigadores que trabajen en compresion de modelos y en la comparacion de metodos de asignacion de rangos, ya que publica perfiles multi-seed, barridos de ratio (0,2 / 0,4 / 0,8) y pruebas cruzadas entre modelos. El repositorio es muy grande (5405,7 GB) y no constituye un modelo listo para usar con `transformers` de forma directa: requiere el codigo de carga de SVD-LLM y el formato `CompressedLinear`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (derivados comprimidos via SVD de LLaMA, LLaMA-2, Mistral y Qwen3) |
| Parametros totales | No disponible (depende del checkpoint; modelos base de 7B, 8B y 13B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se almacenan en formato `CompressedLinear` con factores SVD, no cuantizados) |
| Idiomas soportados | No disponible |
| Licencia | Sujeta a las licencias de los modelos originales: Meta Community License (LLaMA/LLaMA-2), Apache 2.0 (Mistral-7B), Qwen License (Qwen3-8B) |
| Formato de pesos | `.pt` (PyTorch) con diccionario que contiene `step`, `ranks`, `state_dict` y `val_loss`; pesos en formato `CompressedLinear` (matrices B y A por subcapa) |

## Arquitectura y entrenamiento

Los checkpoints derivan de transformers decoder-only estandar. La innovacion de DynRank es el metodo de compresion: cada capa lineal se factoriza mediante SVD en dos matrices (B de dimensiones r x n y A de d x r) y el rango r se aprende de forma diferenciable por subcapa, en lugar de fijarse uniformemente. El repositorio documenta 224 rangos enteros para el caso de LLaMA-2-7B, lo que indica una asignacion granular a nivel de subcapa (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj en cada una de las capas).

El entrenamiento se realizo con calibracion sobre datos (se menciona calibracion especifica con GSM8K para el analisis de dominio) y se documentan experimentos multi-seed (semillas 42, 43, 44, 47) para el ratio 0,4 en LLaMA-2-7B, ademas de barridos de ratio (0,2 y 0,8) y pruebas cruzadas en LLaMA-7B, Mistral-7B, LLaMA-2-13B y Qwen3-8B. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO (no aplica, al ser compresion post-entrenamiento).

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base subyacente (LLaMA-2-7B, Mistral-7B, Qwen3-8B, etc.).
- Capacidades de codigo y matematicas dependientes del modelo original; el repositorio incluye evaluacion en GSM8K para LLaMA-2-7B.
- Evaluacion zero-shot en 6 tareas downstream (ficheros `downstream7_*.json`).
- No se documenta soporte de tool calling, function calling ni modo agente en la informacion disponible.
- No se documentan capacidades multimodales (vision, audio) ni modo thinking.
- Capacidades multilingues: no disponibles en la informacion proporcionada (dependen del modelo base).

## Casos de uso

- Investigacion en compresion de LLM: comparar el perfil de rangos aprendido por DynRank con los perfiles estaticos de ASVD, Dobi-SVD y SVD-LLM V2 usando los JSON incluidos en `baselines/`.
- Reproducibilidad de experimentos: los checkpoints multi-seed (42, 43, 44, 47) permiten validar la estabilidad del metodo de asignacion de rangos en LLaMA-2-7B con ratio 0,4.
- Analisis de escalado: los checkpoints de LLaMA-2-13B y Qwen3-8B permiten estudiar como se comporta la asignacion de rangos al aumentar el tamano o cambiar de familia de modelo.
- Estudio de dominio: el checkpoint `gsm8k_dynrank_r04` permite analizar si la calibracion con datos de un dominio concreto (matematicas) mejora la retencion de capacidad en ese dominio.
- Despliegue de modelos comprimidos en entornos con VRAM limitada: los checkpoints con ratio 0,2 o 0,4 reducen el numero de parametros efectivos de LLaMA-2-7B, lo que puede facilitar la inferencia en GPUs de gama consumer tras aplicar el codigo de carga adecuado.
- Benchmarking de perplejidad: los ficheros `cross_eval_*.json` con resultados en WT2, C4 y LAMBADA sirven como referencia para validar nuevas tecnicas de compresion frente a DynRank.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye ficheros JSON de evaluacion (`cross_eval_*.json` para perplejidad en WT2, C4 y LAMBADA; `downstream7_*.json` para precision zero-shot en 6 tareas), pero los valores numericos no se han proporcionado en la informacion consultada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Al derivar de modelos de 7B, 8B y 13B con ratios de compresion de 0,2 a 0,8, el ahorro de memoria depende del ratio y del perfil de rangos por capa.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU consumer: no confirmado; los checkpoints de menor ratio (0,2) sobre LLaMA-2-7B podrian reducir requisitos, pero no se documenta.
- Opciones de despliegue: el repositorio requiere el codigo de carga de SVD-LLM (`CompressedLinear`) y PyTorch (`torch.load`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros base | Metodo de compresion | Ratio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DynRank (este repo) | LLaMA-2-7B / LLaMA-7B / Mistral-7B / LLaMA-2-13B / Qwen3-8B | SVD con asignacion diferenciable de rangos | 0,2 / 0,4 / 0,8 | Sujeta a modelos originales | Hugging Face (zhc12/dynrank-compressed-models) |
| SVD-LLM V2 | LLaMA-2-7B (perfil incluido) | SVD con perfil de rangos | 0,4 | No disponible | Referenciado en `baselines/` |
| ASVD (ASVD-STRS) | LLaMA-2-7B (perfil incluido) | SVD con perfil estatico | 0,4 | No disponible | Referenciado en `baselines/` |
| Dobi-SVD | LLaMA-2-7B (perfil incluido) | SVD con perfil proxy | 0,4 | No disponible | Referenciado en `baselines/` |

Los tres metodos base se incluyen como perfiles de rango JSON en el repositorio para comparacion directa, pero no se han proporcionado resultados numericos de rendimiento en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo listo para usar: requiere el codigo de carga de SVD-LLM y el formato `CompressedLinear`; no funciona directamente con `transformers`.
- Licencia: los pesos son derivados de LLaMA/LLaMA-2 (Meta Community License), Mistral-7B (Apache 2.0) y Qwen3-8B (Qwen License); el uso comercial esta sujeto a las restricciones de cada licencia original.
- El repositorio ocupa 5405,7 GB, lo que implica requisitos de almacenamiento muy elevados para descargar el conjunto completo.
- Riesgo de degradacion de capacidad: al ser modelos comprimidos, la perdida de rendimiento frente al modelo original depende del ratio; no se han publicado numeros que cuantifiquen esa perdida en la informacion disponible.
- No se documentan sesgos especificos del metodo de compresion; los sesgos heredados son los de los modelos base.
- Riesgo de alucinacion: heredado del modelo base, potencialmente amplificado por la compresion.
- Idiomas soportados y contexto: no documentados en la informacion proporcionada.
- Fecha de creacion del repositorio (2026-05-09) y publicacion del articulo (2026): verificar disponibilidad y vigencia del paper.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zhc12/dynrank-compressed-models
- Repositorio de codigo SVD-LLM (referenciado en la model card): https://github.com/zhc1212/SVD-LLM
- Articulo: "DynRank: Differentiable Rank Allocation with Joint SVD Factor Training for LLM Compression", Zhang, Huicheng (2026); sin enlace directo disponible en la informacion proporcionada.
