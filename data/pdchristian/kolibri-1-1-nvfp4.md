# pdchristian/Kolibri-1.1-NVFP4

## Resumen

Kolibri-1.1-NVFP4 es una cuantizacion comunitaria en formato NVFP4 (4 bits en coma flotante) del modelo Bienenelfe-1.1 de Aleph Alpha, un transformer de mezcla de expertos (MoE) orientado a razonamiento en aleman e ingles. Lo publica el usuario pdchristian en Hugging Face bajo licencia Apache 2.0, empleando NVIDIA Model Optimizer 0.48.0 sobre los pesos originales en FP8. El objetivo es claro: reducir el checkpoint de 78 GB a unos 41 GB para que quepa en una unica estacion NVIDIA DGX Spark (GB10, 128 GB de memoria unificada) dejando espacio para la cache KV.

El modelo conserva los 75.000 millones de parametros totales del original, con 3.440 millones activos por token gracias a su enrutado MoE, y mantiene la ventana de contexto nativa de 262.144 tokens. La cuantizacion afecta a todas las capas lineales (expertos enrutados, expertos compartidos, MLP densos y proyecciones de atencion q/k/v/o), mientras que el `lm_head`, los embeddings, las puertas del router, las normas y la `q_proj` de las capas con KV compartida permanecen en BF16.

Su relevancia actual radica en que demuestra que un modelo de razonamiento de 75B puede servirse en hardware de escritorio de gama alta con memoria unificada, a costa de una perdida de precision no medida todavia. Es una cuantizacion no oficial, no afiliada a Aleph Alpha, y sin evaluacion de benchmarks publicada, por lo que debe tratarse como experimental para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con atencion de ventana deslizante y capas con KV compartida |
| Parametros totales | 75.000 millones (74,3B en FP4 + 0,8B en BF16; el Hub muestra 37,9B por el empaquetado U8) |
| Parametros activos | 3.440 millones por token |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | NVFP4 W4A4 (E2M1, grupo 16, escalas de bloque FP8 E4M3 y escala global FP32); pesos en BF16 para lm_head, embeddings, router, normas y q_proj de capas KV compartidas |
| Idiomas soportados | Aleman (de) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4 empaquetado, compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo base Bienenelfe-1.1 es un transformer de mezcla de expertos con 75.000 millones de parametros totales y 3.440 millones activos por token. Incorpora atencion de ventana deslizante y capas con KV compartida (las capas 9, 14, 34, 39, 44 y 49 comparten claves y valores), lo que reduce el coste de la cache KV en contextos largos. La cuantizacion NVFP4 se aplico con NVIDIA ModelOpt 0.48.0 sobre los pesos FP8 originales, usando 512 muestras de `cnn_dailymail` con longitud de secuencia 512 para la calibracion. Todas las capas lineales se cuantizaron, incluidas las proyecciones de atencion, salvo la `q_proj` de las capas con KV compartida, que se mantiene en BF16 porque el plugin de vLLM de Aleph Alpha solo calcula esas proyecciones de consulta con pesos BF16 o FP8 por bloques.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo original en la informacion proporcionada. La cuantizacion no es una conversion sin perdidas: los pesos FP8 se descomprimieron y recuantizaron a NVFP4, con una similitud coseno de al menos 0,99 y un error relativo del 9-10 % frente a los pesos originales, valor tipico para NVFP4. El checkpoint conserva los nombres de tensor del lanzamiento original, por lo que carga con el mismo codigo de modelo.

## Capacidades

- Generacion de texto conversacional en aleman e ingles con modo de razonamiento configurable (`reasoning_effort`: `low`, `medium`, `high`, `none`).
- Razonamiento multi-paso y cadenas de pensamiento explicitas mediante etiquetas think.
- Llamada a herramientas y funciones (tool calling / function calling), verificado en las pruebas de humo del autor.
- Recuperacion de informacion en contextos largos: las pruebas recuperan una contrasena oculta en un prompt de 16.000 tokens.
- Soporte de agentes y razonamiento multi-paso gracias a la ventana de 262.144 tokens.
- Capacidades multilingues limitadas a aleman e ingles.
- No se ha documentado soporte de vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada en aleman e ingles: el modelo gestiona conversaciones multi-turno con contexto largo gracias a sus 262.144 tokens de ventana, adecuado para historiales extensos de tickets o chats.
- Generacion de codigo y asistencia tecnica: el soporte de tool calling permite integrarlo en pipelines que consulten APIs o ejecuten funciones, con razonamiento configurable segun la complejidad de la tarea.
- Agentes autonomos de investigacion: la ventana de contexto nativa y el razonamiento multi-paso permiten encadenar busquedas, lecturas de documentos y sintesis en una sola sesion.
- Analisis de documentos legales o tecnicos en aleman: la recuperacion verificada en prompts de 16k tokens lo hace apto para resumir y extraer datos de contratos o manuales extensos.
- Despliegue en estaciones DGX Spark para prototipado: al caber en 128 GB de memoria unificada, permite ejecutar un modelo de 75B en local sin infraestructura de centro de datos.
- Traduccion y generacion bilingue aleman-ingles: util para equipos que operan en ambos idiomas y necesitan un unico modelo para redaccion y traduccion.
- Razonamiento con esfuerzo ajustable: el parametro `reasoning_effort` permite equilibrar latencia y calidad en tareas de clasificacion rapida frente a analisis complejos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ha ejecutado ninguna evaluacion de benchmarks y que la perdida de precision frente al modelo original es desconocida. Las unicas metricas disponibles son:

| Metrica | Valor |
|---|---|
| Similitud coseno frente a pesos originales | >= 0,99 |
| Error relativo de reconstruccion | 9-10 % |
| Throughput de decodificacion en DGX Spark | ~60 tokens/s por peticion |
| Tiempo de compilacion JIT de FlashInfer (primer arranque) | ~20 minutos |

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa unos 41 GB; con cache KV BF16 y contexto de 32.768 tokens se sirvio con `--gpu-memory-utilization 0.70` en un DGX Spark de 128 GB unificados.
- GPU recomendadas: NVIDIA DGX Spark (GB10, SM121) es el objetivo principal; B200 (SM100) e H100 (SM90) son los soportes oficiales del plugin de vLLM de Aleph Alpha.
- Cabe en GPU de consumo: no en tarjetas con 24 GB o menos; requiere al menos 48 GB de memoria para el checkpoint solo, por lo que no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) sin offloading.
- Opciones de despliegue: vLLM 0.33.0 con el plugin `aleph-alpha-inference==2.0.0`; en DGX Spark se necesita el parche `sitecustomize.py` incluido en el repositorio, que omite la comprobacion de GPU del plugin, sirve las capas de ventana deslizante con FlashAttention 2 y desactiva dos funciones que requieren FlashAttention 4.
- Latencia y throughput: aproximadamente 60 tokens/s de decodificacion por peticion en DGX Spark; el prefill de prompts largos es probablemente mas lento que en el hardware objetivo del plugin debido a la desactivacion del staging de prefill por union-tile.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Kolibri-1.1-NVFP4 | 75B | 3,44B | 262.144 | Apache 2.0 | NVFP4 safetensors | Hugging Face |
| Bienenelfe-1.1 (original) | 75B | 3,44B | 262.144 | Apache 2.0 | FP8 / BF16 | Hugging Face |
| Modelos MoE de 70-80B comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con otros modelos de la misma categoria no esta disponible en la informacion proporcionada. El unico punto de referencia solido es el modelo original Bienenelfe-1.1, del que esta cuantizacion reduce el tamano de 78 GB a 41 GB a cambio de una perdida de precision no cuantificada.

## Limitaciones y advertencias

- No se ha ejecutado ninguna evaluacion de benchmarks: la degradacion de calidad frente al modelo original es desconocida y podria afectar a tareas de razonamiento complejo.
- La cuantizacion no es sin perdidas: el error relativo de reconstruccion es del 9-10 %, tipico de NVFP4 pero no despreciable.
- Es una cuantizacion no oficial de la comunidad, no afiliada ni respaldada por Aleph Alpha.
- Solo soporta aleman e ingles; no hay capacidades multilingues mas alla de esos dos idiomas.
- El soporte en GPUs distintas de DGX Spark (GB10) no ha sido probado; en B200 se espera que funcione sin el parche pero no esta verificado.
- El plugin de vLLM requiere una version concreta (`vllm==0.33.0`) y `aleph-alpha-inference==2.0.0`; Bienenelfe 1.1 no esta en una release de Transformers, por lo que se necesita `main` en un commit concreto.
- En DGX Spark se desactivan funciones del plugin que dependen de FlashAttention 4, lo que puede ralentizar el prefill de prompts largos.
- El primer arranque requiere compilacion JIT de kernels FP4 de FlashInfer (unos 20 minutos) y puede agotar la memoria unificada si se aumentan los trabajos de compilacion en paralelo.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no mitigado ni evaluado en esta cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero al ser una cuantizacion derivada conviene revisar las condiciones del modelo base y el archivo RESPONSIBLE_USE.md.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pdchristian/Kolibri-1.1-NVFP4
- Modelo base Bienenelfe-1.1: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Script de servicio en DGX Spark: https://huggingface.co/pdchristian/Kolibri-1.1-NVFP4/tree/main/dgx-spark
- Pruebas de humo: https://huggingface.co/pdchristian/Kolibri-1.1-NVFP4/blob/main/dgx-spark/smoke_test.py
- Parche de vLLM para GB10: https://huggingface.co/pdchristian/Kolibri-1.1-NVFP4/blob/main/dgx-spark/vllm_patch/sitecustomize.py
- Guia de uso responsable: https://huggingface.co/pdchristian/Kolibri-1.1-NVFP4/blob/main/RESPONSIBLE_USE.md
