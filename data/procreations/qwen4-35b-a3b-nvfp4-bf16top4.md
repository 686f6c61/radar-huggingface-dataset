# ProCreations/Qwen4-35B-A3B-NVFP4-BF16Top4

## Resumen

Qwen4-35B-A3B-NVFP4-BF16Top4 es una cuantizacion mixta del modelo Qwen4-35B-A3B (Qwen), publicada por el usuario ProCreations en Hugging Face. El checkpoint combina pesos NVFP4 (FP4 de 4 bits con escalas FP8 por bloques de 16) en 36 de las 40 capas MoE con pesos BF16 sin perdida en las 4 capas MoE mas sensibles (0, 2, 7 y 15), identificadas mediante un barrido de sensibilidad KLD capa por capa. El objetivo es reducir el coste de memoria e inferencia manteniendo una fidelidad respecto al modelo original superior a la de otras cuantizaciones NVFP4 publicadas.

El modelo base es un transformer MoE de Qwen con 41.469.122.416 parametros totales (unos 41,5 mil millones) y aproximadamente 3 mil millones de parametros activos por token (sufijo A3B). El checkpoint ocupa 51,5 GB en disco, frente a los 113,7 GB del BF16 de referencia, y esta pensado para servirse con kernels Blackwell mediante SGLang o vLLM. Incluye los pesos MTP (multi-token prediction) en BF16 y los fragmentos PLE en FP8-E4M3.

La relevancia de esta ficha es practica: es una de las pocas cuantizaciones NVFP4 con evaluacion KLD sobre kernels reales (B200) y con comparativa directa frente al FP8 oficial y frente a otras alternativas NVFP4, EXL3 y W4A8. La licencia es Apache 2.0, lo que facilita su uso comercial, aunque las capacidades y el contexto dependen del modelo base, del que esta ficha no dispone de model card completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, tag `qwen4_moe`), cuantizacion mixta NVFP4 + BF16 |
| Parametros totales | 41.469.122.416 (~41,5 B) |
| Parametros activos | ~3 B por token (sufijo A3B del modelo base) |
| Longitud de contexto | no disponible (evaluado a 8K en los benchmarks del autor) |
| Tipos de cuantizacion | NVFP4 W4A4 (block_size=16, escalas FP8, `local_hessian` + `fp8_scale_sweep`), BF16 sin perdida en 4 capas MoE, FP8-E4M3 en shards PLE, BF16 en pesos MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (51,5 GB en disco), compatible con SGLang y vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 40 capas, con atencion completa QSA en algunas capas y capas PLE (probablemente embeddings posicionales o de otro tipo, no detallado). Esta cuantizacion no reentrena el modelo: parte de los pesos BF16 originales y aplica ModelOpt NVFP4 con calibracion BF16 por capa (`input_scale = amax / 2688`), manteniendo en BF16 integro las capas 0, 2, 7 y 15, seleccionadas por su alta sensibilidad KLD (primera capa, capa posterior a PLE y capas QSA de atencion completa tempranas). El resto (36 capas MoE) usa NVFP4 con block_size=16 y escalas FP8.

La innovacion tecnica principal es el barrido de sensibilidad KLD capa por capa sobre las 40 capas MoE, que permite decidir que capas merecen BF16 y cuales toleran FP4 sin degradacion significativa. El checkpoint conserva los 31 pesos MTP en BF16 y los 128 shards PLE en FP8-E4M3. No se dispone de informacion sobre el dataset de calibracion, el numero de tokens de entrenamiento del modelo base ni si hubo RLHF/DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Razonamiento matematico y resolucion de problemas, evaluado por el autor con KLD sobre un conjunto de prompts de matematicas.
- Generacion de codigo y codificacion agentica, con KLD especifico para ambos dominios en la evaluacion del autor.
- Contexto largo: evaluado a 8K tokens en los benchmarks del autor (LongCtx 8K KLD).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible, aunque el modelo base Qwen suele incluirlo; verificar en la model card del modelo base.
- Soporte de agentes y razonamiento multi-paso: el autor reporta un KLD especifico de "Agentic Coding", lo que sugiere uso en pipelines agenticos.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia de codigo en produccion: el checkpoint esta pensado para SGLang y vLLM sobre Blackwell, con 51,5 GB de pesos, lo que permite desplegarlo en una sola GPU B200 o en varias GPUs con tensor parallelism para asistentes de codigo con baja latencia.
- Codificacion agentica: el autor mide KLD especifico en "Agentic Coding" y conserva los pesos MTP en BF16, lo que encaja en pipelines de agentes que generan multiples tokens por paso y requieren tool calling fiable.
- Razonamiento matematico asistido: util para tutoria o verificacion de problemas, aprovechando el KLD de matematicas reportado (0,02387) y el contexto de 8K evaluado.
- Procesamiento de documentos largos: con contexto de 8K verificado, sirve para resumen y extraccion de informacion de contratos, informes o articulos, aunque conviene validar el contexto real del modelo base antes de produccion.
- Despliegue en infraestructura con restricciones de memoria: al ocupar 51,5 GB frente a 113,7 GB del BF16, permite servir el modelo en GPUs de 80 GB (H100, B200) sin necesidad de multiples nodos, reduciendo coste por token.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para equipos que comparan NVFP4, FP8, EXL3 y W4A8 sobre el mismo modelo base, ya que el autor publica KLD por dominio y tasa de acierto en 48 prompts.
- Fine-tuning ligero o adaptacion con LoRA: al ser safetensors compatible con vLLM y SGLang, puede servir de base para adaptaciones posteriores, aunque el formato NVFP4 puede complicar el entrenamiento y requerir de-cuantizacion previa.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre kernels reales de SGLang en Blackwell B200. KLD mas bajo es mejor; la columna de acierto mide 48 prompts.

| Checkpoint | Formato | Tamano | Agentic KLD | Coding KLD | Math KLD | General KLD | LongCtx 8K KLD | Media 4 dominios | Acierto 48 prompts | Longitud tokens vs BF16 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B | BF16 (ref) | 113,7 GB | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 60,42% (29/48) | 1,000x |
| Qwen4-35B-A3B-FP8 | FP8 oficial | 60,2 GB | 0,01487 | 0,01617 | 0,01253 | 0,04396 | 0,01056 | 0,02188 | 58,33% (28/48) | 1,048x |
| RadixArk NVFP4 | NVFP4 W4A4 | 46,9 GB | 0,02920 | 0,03105 | 0,02366 | 0,08090 | 0,02084 | 0,04120 | 58,33% (28/48) | 1,042x |
| ProCreations NVFP4 | NVFP4 W4A4 | 46,9 GB | 0,02797 | 0,02855 | 0,02324 | 0,07763 | 0,01948 | 0,03935 | 58,33% (28/48) | 0,997x |
| **ProCreations NVFP4-BF16Top4 (este)** | **NVFP4 + 4 capas BF16** | **51,5 GB** | **0,02677** | **0,02710** | **0,02387** | **0,07598** | **0,01896** | **0,03843** | 56,25% (27/48) | 1,063x |
| ProCreations NVFP4-W4A8 | W4A8 NVFP4/FP8 | 46,9 GB | 0,01865 | 0,01902 | 0,01552 | 0,06633 | 0,01284 | 0,02988 | verificado en disco | ver notas |
| ProCreations EXL3 3,05 bpw | EXL3 | 33,0 GB | 0,02018 | 0,02207 | 0,01749 | 0,08008 | 0,01451 | 0,03495 | 58,33% (28/48) | 1,010x |
| ProCreations EXL3 4,5 bpw | EXL3 | 39,0 GB | 0,01220 | 0,01355 | 0,01043 | 0,05079 | 0,00881 | 0,02174 | 64,58% (31/48) | 1,087x |
| ProCreations EXL3 5,05 bpw | EXL3 | 46,3 GB | 0,01125 | 0,01202 | 0,00959 | 0,04637 | 0,00758 | 0,01981 | 56,25% (27/48) | 1,026x |
| ProCreations EXL3 6,05 bpw | EXL3 | 50,3 GB | 0,01018 | 0,01050 | 0,00892 | 0,04103 | 0,00719 | 0,01766 | 58,33% (28/48) | 1,051x |

Segun el autor, este checkpoint mejora el KLD de codificacion agentica un 8,3% y el de codificacion un 12,7% frente a RadixArk NVFP4, a costa de 4,6 GB adicionales (51,5 frente a 46,9 GB) y de un acierto en 48 prompts ligeramente inferior (56,25% frente a 58,33%). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 51,5 GB; con cache KV y overhead de runtime, se recomienda al menos 60-64 GB de VRAM para contexto corto y 70-80 GB para contexto de 8K o superior.
- GPU recomendadas: Blackwell B200 (validado por el autor con kernels SGLang), H100 80 GB, y configuraciones multi-GPU con tensor parallelism en A100 80 GB o H200.
- Cabe en GPU consumer: no de forma holgada; una RTX 4090 (24 GB) no puede alojar los pesos completos. Seria necesario repartir en varias consumer GPU o recurrir a cuantizaciones mas agresivas (EXL3 3,05 bpw, 33 GB, aun fuera de una sola 4090).
- Opciones de despliegue: SGLang y vLLM (soportados de forma nativa segun el autor), con soporte de kernels NVFP4 en Blackwell; llama.cpp, Ollama y TGI no estan confirmados para este formato NVFP4.
- Latencia y throughput: no disponible. El autor solo reporta KLD y longitud de tokens relativa a BF16 (1,063x), no tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Media KLD 4 dominios | Licencia |
|---|---|---|---|---:|---|
| ProCreations NVFP4-BF16Top4 (este) | 41,5 B totales, ~3 B activos | 8K evaluado | NVFP4 + BF16, 51,5 GB | 0,03843 | Apache 2.0 |
| ProCreations NVFP4 | 41,5 B totales, ~3 B activos | 8K evaluado | NVFP4, 46,9 GB | 0,03935 | Apache 2.0 |
| RadixArk NVFP4 | 41,5 B totales, ~3 B activos | 8K evaluado | NVFP4, 46,9 GB | 0,04120 | no disponible |
| Qwen4-35B-A3B-FP8 oficial | 41,5 B totales, ~3 B activos | 8K evaluado | FP8, 60,2 GB | 0,02188 | Apache 2.0 (heredada) |
| ProCreations EXL3 4,5 bpw | 41,5 B totales, ~3 B activos | 8K evaluado | EXL3, 39,0 GB | 0,02174 | Apache 2.0 |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de informacion sobre modelos de otras familias con los que comparar de forma justa. Frente al FP8 oficial, este checkpoint ocupa un 14% menos de disco pero presenta un KLD medio un 76% superior; frente a EXL3 4,5 bpw, ocupa 12,5 GB mas y tiene un KLD medio peor, aunque EXL3 requiere un runtime distinto (ExLlamaV3) y no es compatible con SGLang/vLLM de forma nativa.

## Limitaciones y advertencias

- El checkpoint es una cuantizacion, no un modelo nuevo: hereda todos los sesgos y limitaciones del modelo base Qwen4-35B-A3B, del que no se dispone de model card completa en la informacion proporcionada.
- Riesgo de alucinacion: la cuantizacion NVFP4 introduce degradacion medible (KLD medio 0,03843 frente a 0 en BF16), lo que puede aumentar el riesgo de respuestas incorrectas en dominios sensibles; el autor reporta un acierto en 48 prompts del 56,25%, inferior al 60,42% del BF16.
- El acierto en 48 prompts es menor que el de otras variantes (RadixArk NVFP4 y EXL3 4,5 bpw obtienen 58,33% y 64,58% respectivamente), por lo que la mejora en KLD no se traduce necesariamente en mejor precision en tareas concretas.
- Limitaciones de contexto e idioma: no se dispone de informacion sobre la longitud de contexto real del modelo base ni sobre los idiomas soportados; la evaluacion del autor solo cubre 8K tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B y de los pesos MTP/PLE incluidos.
- Compatibilidad: el formato NVFP4 requiere kernels especificos (Blackwell con SGLang o vLLM); en GPUs sin soporte NVFP4 (por ejemplo, A100 o RTX 4090) el checkpoint puede no ser utilizable directamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de los resultados publicados por el autor.
- La fecha de creacion (2026-12-04) y la existencia de un modelo Qwen4 no verificable en fuentes publicas aconsejan contrastar la informacion antes de usarlo en produccion.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/ProCreations/Qwen4-35B-A3B-NVFP4-BF16Top4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4 del mismo autor: https://huggingface.co/ProCreations/Qwen4-35B-A3B-NVFP4
- Variante NVFP4-W4A8: https://huggingface.co/ProCreations/Qwen4-35B-A3B-NVFP4-W4A8
- Variante EXL3 3,05 bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-3.05bpw
- Variante EXL3 4,5 bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-4.5bpw
- Variante EXL3 5,05 bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-5.05bpw
- Variante EXL3 6,05 bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-6.05bpw
- Cuantizacion NVFP4 de referencia (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
