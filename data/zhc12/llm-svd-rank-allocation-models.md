# zhc12/llm-svd-rank-allocation-models

## Resumen

`zhc12/llm-svd-rank-allocation-models` es una coleccion de checkpoints de investigacion publicados por el usuario zhc12 que contiene versiones comprimidas mediante SVD de tres modelos base de unos 7-8 mil millones de parametros: Qwen3-8B, Llama-3-8B y Qwen2.5-7B. No es un modelo entrenado desde cero, sino un banco de experimentos sobre asignacion de rangos: a un mismo nivel de compresion (por ejemplo, eliminar el 60 % de los bytes de las proyecciones de atencion y MLP), cada carpeta aplica una estrategia distinta para decidir cuantas dimensiones de rango conservar en cada proyeccion lineal.

El paquete incluye metodos como `joint` (rangos y factores aprendidos conjuntamente), `two-stage`, `frozen-factor`, `uniform-pifa`, `lems`, `asvd-pifa` y `zs-svd-pifa`, entre otros, ademas de formatos de almacenamiento alternativos (PIFA, dos factores y denso). Es relevante para quienes investigan compresion de LLM, porque permite comparar de forma controlada distintas politicas de asignacion de rango a igual presupuesto de bytes, algo poco habitual en repositorios publicos.

El repositorio ocupa 1690,9 GB, lo que refleja que contiene decenas de variantes, semillas y checkpoints FP32 adicionales. Las embeddings, las capas de normalizacion y la cabeza LM no se comprimen; solo las proyecciones lineales de atencion y MLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de los modelos base Qwen3-8B, Llama-3-8B y Qwen2.5-7B), con proyecciones lineales comprimidas por SVD |
| Parametros totales | No disponible de forma exacta; modelos base de ~7-8B con entre el 40 % y el 80 % de los bytes de las proyecciones de atencion y MLP eliminados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base: Qwen3-8B, Llama-3-8B o Qwen2.5-7B) |
| Tipos de cuantizacion | No disponible; los pesos exportados en `model.safetensors` estan en FP16 y algunos checkpoints de entrenamiento en FP32 |
| Idiomas soportados | No disponibles |
| Licencia | per-base-model (licencia `other`; ver `LICENSE.md` del repo; las copias de Llama-3-8B heredan la licencia de Meta Llama 3) |
| Formato de pesos | safetensors (con tres esquemas internos: PIFA, dos factores y denso) y `training_checkpoint_fp32.pt` en PyTorch |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de los modelos base referenciados (Qwen3-8B, Llama-3-8B y Qwen2.5-7B), es decir, transformers decoder-only con atencion completa y bloques MLP tipo SwiGLU. Sobre esa estructura, el repositorio aplica compresion de bajo rango por descomposicion en valores singulares: cada proyeccion `W` de dimension `d x n` se aproxima por un producto de rango `r`, y la innovacion del trabajo es como se elige `r` para cada proyeccion.

Las estrategias de asignacion de rango cubiertas son: `joint` (rangos y factores optimizados conjuntamente), `two-stage` (primero se aprenden rangos con factores congelados y despues se entrenan los factores a esos rangos), `frozen-factor` (solo la primera etapa), `uniform-pifa` y `uniform-two-factor` (asignacion uniforme en dos formatos de almacenamiento), `lems` y `lems-pifa` (rangos de LEMS originales o buscados sobre el presupuesto de bytes PIFA), `asvd-pifa` y `zs-svd-pifa` (rangos de ASVD o ZS-SVD reescalados al presupuesto de bytes correspondiente) y variantes `native-*` que reproducen el pipeline original de cada metodo. Existen tambien carpetas `*_initial-lr` con el 40 % de compresion y la primera configuracion de tasa de aprendizaje.

Los tres formatos de almacenamiento son: PIFA (`rows`, `coef` y `order`, que guarda `r` filas originales y expresa el resto como combinacion lineal), dos factores (`second.weight` de `d x r` por `first.weight` de `r x n`) y denso (`weight` para modulos no factorizados). El autor incluye una funcion de Python para reconstruir el peso denso y copiarlo en el modelo base. No se proporcionan datos sobre el dataset de entrenamiento, el numero de tokens vistos ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base (Qwen3-8B, Llama-3-8B o Qwen2.5-7B).
- Razonamiento, codigo y matematicas en la medida en que lo soporte el modelo base.
- Soporte de tool calling y function calling: depende del modelo base, no documentado en el repo.
- Soporte de agentes y razonamiento multi-paso: depende del modelo base, no documentado en el repo.
- Capacidades multilingues: no disponibles (el repo no documenta idiomas).
- Capacidad especial: reconstruccion de pesos densos a partir de los formatos PIFA o de dos factores mediante la funcion `weight(f, name)` provista en la model card.

## Casos de uso

- Investigacion en compresion de LLM: comparar politicas de asignacion de rango (uniforme, LEMS, ASVD, ZS-SVD, joint, two-stage) manteniendo fijo el presupuesto de bytes; es el proposito principal del repositorio.
- Estudio de la relacion entre rango, rendimiento y almacenamiento: el archivo `models.tsv` lista cada variante con metodo, formato, tamano y sha256, lo que permite correlacionar tamano de archivo con calidad medida en validacion.
- Integracion en pipelines de evaluacion: cargar una variante, reconstruir los pesos densos con la funcion provista y sustituirlos en el modelo base (config y tokenizer del base) para medir perplejidad o benchmarks.
- Prototipado de modelos de ~7B en entornos con VRAM limitada: las variantes comprimidas al 60 % o 80 % reducen el tamano de las proyecciones y pueden caber en GPUs de consumo, aunque el autor no publica cifras de VRAM.
- Reentrenamiento de factores: usar `training_checkpoint_fp32.pt` (19 carpetas, incluidos 15 modelos `joint` y los `lems-pifa`/`two-stage` de Qwen2.5-7B al 80 % con semillas 47 y 48) como punto de partida para ajustar los factores de bajo rango con datos propios.
- Analisis de robustez de metodos SVD: comparar la salida `native-*` de ASVD, ZS-SVD y LEMS frente a las versiones reescaladas al mismo presupuesto de bytes (PIFA o dos factores), para aislar el efecto de la normalizacion del presupuesto.
- Replicacion academica: usar las semillas y variantes `*_initial-lr` para estudiar sensibilidad a hiperparametros (tasa de aprendizaje) y reproducir resultados de un paper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no documentada en el repositorio. Como referencia, un modelo base de ~7-8B en FP16 requiere aproximadamente 15-16 GB de VRAM; las variantes comprimidas reducen esa cifra en proporcion al porcentaje de bytes eliminados en las proyecciones (40 %, 60 % u 80 % de atencion y MLP), aunque el autor no publica medidas.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano del modelo base, serian razonables A100 40/80 GB, H100 80 GB o RTX 4090 24 GB para FP16 sin comprimir.
- ¿Cabe en consumer GPU?: previsiblemente si, en el modelo base en cuantizacion de 8 o 4 bits o en variantes fuertemente comprimidas, pero no hay datos confirmados en el repo.
- Opciones de despliegue: vLLM, llama.cpp, Ollama o TGI no estan documentados. Los pesos se exportan como `model.safetensors` con esquemas PIFA o dos factores, por lo que requieren una reconstruccion previa a denso (funcion `weight` de la model card) antes de cargarlos con un runtime estandar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zhc12/llm-svd-rank-allocation-models` (variantes) | ~7-8B comprimidos (40-80 % de bytes eliminados en atencion y MLP) | No disponible | Sin benchmarks publicados | per-base-model | Hugging Face (repo de 1690,9 GB) |
| Qwen/Qwen2.5-7B | ~7,6B | Depende de la version (no documentado aqui) | Referencia de la familia Qwen2.5 | Depende del repo base | Hugging Face |
| meta-llama/Meta-Llama-3-8B | ~8B | 8192 tokens en la version base | Referencia de Llama 3 | Llama 3 Community License | Hugging Face (con gating) |
| Qwen/Qwen3-8B | ~8B | No disponible aqui | Referencia de la familia Qwen3 | Depende del repo base | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en el repo; los modelos heredan los sesgos de sus bases (Llama-3-8B, Qwen2.5-7B, Qwen3-8B).
- Riesgo de alucinacion: no evaluado; la compresion SVD puede degradar la calidad de generacion, pero no hay cifras de perplejidad ni de tasas de error.
- Limitaciones de contexto e idioma: no disponibles; dependen del modelo base y el repo no documenta ni contexto ni idiomas.
- Restricciones de licencia: la licencia es `per-base-model` y las copias de Llama-3-8B heredan la Meta Llama 3 Community License, con sus restricciones de uso comercial; revisar `LICENSE.md` antes de cualquier despliegue productivo.
- Caveat importante: los pesos en `model.safetensors` no son directamente cargables por un runtime estandar, porque usan formatos PIFA o de dos factores; hay que reconstruir el peso denso con la funcion `weight()` proporcionada y copiarlo en el modelo base.
- Los checkpoints `training_checkpoint_fp32.pt` no incluyen estado del optimizador y estan en FP32, lo que incrementa sustancialmente el espacio en disco.
- El repositorio tiene 0 descargas y 0 likes y fue creado hace pocos dias (22 de diciembre de 2026), por lo que no hay validacion comunitaria ni informes independientes de calidad.
- El pipeline no esta definido y no hay demos ni aplicaciones asociadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhc12/llm-svd-rank-allocation-models
- Modelo base Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base meta-llama/Meta-Llama-3-8B: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Modelo base Qwen/Qwen2.5-7B: https://huggingface.co/Qwen/Qwen2.5-7B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
