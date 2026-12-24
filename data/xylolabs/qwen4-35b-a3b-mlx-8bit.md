# Xylolabs/Qwen4-35B-A3B-MLX-8bit

## Resumen

Xylolabs/Qwen4-35B-A3B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen/Qwen4-35B-A3B, el modelo abierto lanzado por el equipo de Qwen dentro de la serie Qwen4. El modelo base es un transformer hibrido que combina atencion lineal con atencion dispersa y n-gram embeddings, disenado para inferencia eficiente en secuencias largas con una ventana nativa de 1.000.000 de tokens. Al ser una variante MoE, solo activa una fraccion pequena de sus parametros totales por token, lo que le permite ofrecer un rendimiento de nivel medio-alto con un coste computacional reducido.

Xylolabs, que ya ha publicado versiones de 4, 6 y 8 bits de este mismo modelo, presenta en este repositorio la cuantizacion de mayor precision (60,26 GB) junto con un drafter MTP de 8 bits (`model-mtp.safetensors`, 913 MB) para decodificacion especulativa en `mlx-lm` y `oMLX`. La relevancia ahora mismo esta en que MLX ha consolidado el soporte para Qwen4 en su fork/PR #2140 y `oMLX` >= 0.8.6rc1 incorpora `mtp_enabled`, de modo que usuarios con Mac Studio pueden ejecutar un modelo de 35B MoE con contexto de 128K-256K de manera local y con cuantizacion 8 bits sin salir del ecosistema Apple Silicon.

La ficha se centra en la cuantizacion de Xylolabs, pero incluye contexto del modelo base Qwen4-35B-A3B para entender arquitectura, licencia y casos de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE hibrida (atencion lineal + atencion dispersa + n-gram embeddings) |
| Parametros totales | 35B (segun nombre del modelo; "alcance del recuento de parametros sin verificar" en HF) |
| Parametros activos | 3B (segun nombre A3B) |
| Longitud de contexto | 1.000.000 tokens nativa en Qwen4; en esta cuantizacion MLX 8-bit se indica 128K con 128 GB y 256K con 256 GB unificados |
| Tipos de cuantizacion | 8-bit MLX (repositorio hermano con 6-bit, 4-bit y 3-bit de Xylolabs) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) + drafter MTP `model-mtp.safetensors` (913 MB, 8 bits, 76 tensores `mtp.*`) |
| Libreria | mlx (`mlx-lm` con soporte Qwen4, PR #2140; `mlx >= 0.32.5`) |
| Pipeline HF | image-text-to-text (declarado en la caratula, aunque la cuantizacion se anuncia como text-only) |
| Tamano del repositorio | 60,3 GB |
| Autor de la cuantizacion | Xylolabs |
| Modelo base | Qwen/Qwen4-35B-A3B (revision `e45bb9529f`) |
| Fecha de creacion / actualizacion | 2026-12-04 / 2026-12-23 |
| Descargas / likes | 2.397 / 1 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B se construye sobre la arquitectura Qwen4, un transformer hibrido que combina capas de atencion lineal con atencion dispersa y anade n-gram embeddings. La combinacion reduce drasticamente la huella de cache KV y acelera la inferencia en longitudes de contexto muy elevadas, permitiendo una ventana nativa de 1.000.000 de tokens sin que el coste de memoria explote. El componente MoE activa 3B de los 35B parametros totales por token, lo que equilibra calidad y coste computacional en despliegues locales.

El modelo base ha sido post-entrenado por Qwen; la model card indica que estos pesos son los del modelo post-entrenado en formato Hugging Face Transformers y que son compatibles con Transformers, vLLM, SGLang y TokenSpeed, pero no detalla en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Xylolabs, por su parte, ha convertido los pesos de texto a MLX y los ha cuantizado a 8 bits, y ha anadido un drafter MTP de 8 bits (`model-mtp.safetensors`, 913 MB) para decodificacion especulativa compatible con `oMLX`. Esta cuantizacion se compara contra una referencia BF16 midiendo divergencia KL y coincidencia top-1 en WikiText-2, chat y un conjunto held-out con coreano, codigo y prosa.

## Capacidades

- Generacion de texto conversacional multi-turno en el pipeline `conversational`, con soporte nativo de contexto largo (hasta 1M tokens en el modelo base).
- Razonamiento de largo horizonte y tareas agente de multiples pasos, segun los objetivos declarados para la serie Qwen4 (asistente de trabajo, agentes autonomos).
- Generacion de codigo con enfasis en entregables visuales y creativos (frontend, modelado 3D, desarrollo de videojuegos con software profesional), segun la model card del modelo base.
- Capacidades multimodales implicitamente indicadas por el pipeline `image-text-to-text` del repositorio, aunque la cuantizacion se describe en la model card como text-only y no se detallan pesos de vision en la informacion proporcionada.
- Decodificacion especulativa mediante el drafter MTP de 8 bits (76 tensores `mtp.*`), activable con `mtp_enabled = true` en `oMLX >= 0.8.6rc1`.
- Soporte de cuantizacion en 8-bit con una divergencia KL media de 0,026875 en WikiText-2 y coincidencia top-1 del 93,37%, segun la tabla publicada.
- Capacidades multilingues: no disponibles en la informacion proporcionada (el modelo base se evalua con un held-out que incluye coreano, pero no se declara la lista de idiomas).

## Casos de uso

- Atencion al cliente automatizada de contexto largo: los hasta 1M tokens nativos de Qwen4 permiten mantener historiales extensos de conversaciones multi-turno sin truncar, y la cuantizacion 8-bit mantiene la fidelidad de la respuesta conversacional (KL de 0,012320 en chat) frente al BF16.
- Agentes de codigo en Mac Studio: con 256 GB de memoria unificada y contexto de 256K, se pueden encadenar tareas de edicion de repositorios, generacion de tests y refactors en un unico proceso `oMLX` sin servidor externo, usando el drafter MTP para reducir la latencia de cada turno.
- Asistente de desarrollo frontend con entregables visuales: la model card del base menciona mejoras en frontend, 3D y videojuegos; en local, la cuantizacion 8-bit permite iteraciones rapidas sobre maquetas HTML/CSS o escenas 3D con el modelo ya cargado en memoria.
- Analisis de documentos y codigo extremadamente largos: la combinacion de atencion lineal y dispersa reduce la cache KV, por lo que auditar un monorepo o una base de documentacion completa en una sola pasada es factible en un Mac Studio M5 Ultra de 256 GB.
- Despliegue de investigacion reproducible en Apple Silicon: investigadores que necesitan comparar Qwen4-35B-A3B contra otros modelos en MLX pueden usar la cuantizacion de 8 bits como referencia casi fiel (93,37% top-1 en WikiText-2) reservando 60,3 GB de disco y 128 GB de RAM unificada.
- Generacion asistida con decodificacion especulativa en produccion interna: activando `mtp_enabled = true`, el drafter MTP de 913 MB reduce el coste por token sin reentrenar ni cambiar el modelo principal, algo util en pipelines batch con presupuesto de latencia ajustado.
- Chat local con privacidad estricta: al ejecutarse sobre `mlx-lm` en un MacBook/Mac Studio, todo el procesamiento permanece en el dispositivo, lo que es adecuado para entornos con datos sensibles donde el uso de API en la nube no es posible.

## Benchmarks y rendimiento

La model card publica una comparativa de divergencia KL y coincidencia top-1 entre cuantizaciones Xylolabs medidas con `mlx-lm` frente a la referencia BF16. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Held-out top-1 | Check 7-Q |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit (este repo) | 60,26 GB | 0,026875 | 93,37% | 0,012320 | 0,027814 | 94,05% | 7/7 |
| Xylolabs MLX-6bit | 47,09 GB | 0,029675 | 93,21% | 0,015203 | 0,033112 | 93,65% | 7/7 |
| Xylolabs MLX-4bit | 35,73 GB | 0,053613 | 90,36% | 0,031849 | 0,063852 | 91,72% | 6/7 |
| Xylolabs MLX-3bit | 28,67 GB | 0,116015 | 86,54% | 0,066542 | 0,156930 | 86,83% | 6/7 |

Los datos provienen de WikiText-2 (80 chunks), Chat (40 chunks) y un conjunto held-out con coreano, codigo y prosa (40 chunks). La tabla confirma un salto claro de fidelidad entre 4 y 8 bits: la divergencia KL se reduce aproximadamente a la mitad en todos los dominios y el check cualitativo pasa de 6/7 a 7/7.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 60,3 GB; los pesos en MLX deben residir en memoria unificada junto con la cache KV y el drafter MTP (913 MB). Con 48 GB o 64 GB el modelo no cabe (segun la propia tabla del autor).
- GPU/hardware recomendado: Mac Studio M5 Max (128 GB unificados) para contexto 128K; Mac Studio M5 Ultra (256 GB unificados) para contexto 256K. En la informacion proporcionada no se listan GPUs NVIDIA ni requisitos para CUDA.
- Compatibilidad con hardware de consumo: si, en Apple Silicon de gama alta; MacBook Pro/Mac mini y MacBook Pro/Mac Studio con 48 o 64 GB unificados no pueden cargar el archivo de 60,3 GB.
- Opciones de despliegue: `mlx-lm` (pip, con PR #2140 para soporte Qwen4) y `oMLX >= 0.8.6rc1` (con `mtp_enabled = true`). El modelo base Qwen/Qwen4-35B-A3B original es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput: no disponibles de forma cuantitativa en la informacion proporcionada; la model card solo cita que el drafter MTP reduce la latencia al activar `mtp_enabled`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Comentario |
|---|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-MLX-8bit | 35B totales / 3B activos | 1M nativo (128K-256K en tabla de memoria) | MLX safetensors 8-bit | Apache-2.0 | Cuantizacion 8-bit para `mlx-lm` y `oMLX`; 60,3 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M nativo | HF Transformers (BF16) | Apache-2.0 | Referencia BF16; compatible con Transformers, vLLM, SGLang, TokenSpeed |
| Xylolabs MLX-6bit | 35B totales / 3B activos | Igual que 8-bit | MLX safetensors 6-bit | Apache-2.0 | 47,09 GB; KL ligeramente peor (0,029675 en WikiText-2) |
| Xylolabs MLX-4bit | 35B totales / 3B activos | Igual que 8-bit | MLX safetensors 4-bit | Apache-2.0 | 35,73 GB; clasifica 6/7 en el check cualitativo |

No se dispone de comparativas con modelos de otros laboratorios del mismo tamano o categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredarse del modelo base Qwen4-35B-A3B, conviene evaluar sesgos sobre los dominios objetivo antes de produccion.
- Riesgo de alucinacion: no se han publicado metricas especificas de alucinacion; las cifras de KL y top-1 respecto a BF16 solo miden fidelidad de la cuantizacion, no veracidad.
- Contexto e idioma: la tarjeta indica hasta 1M tokens nativos en el modelo base, pero la propia tabla del autor limita a 128K o 256K en funcion de la memoria unificada disponible; no se declara la lista de idiomas soportados en esta cuantizacion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar el aviso de Apache en `LICENSE` y las condiciones del modelo base Qwen4-35B-A3B.
- Compatibilidad: requiere `mlx >= 0.32.5` y una version de `mlx-lm` con el soporte Qwen4 (PR #2140). Con versiones anteriores el modelo no se carga.
- Formato: la cuantizacion es MLX, por lo que no se puede ejecutar directamente en vLLM, SGLang, TokenSpeed ni en CPU Linux/Windows sin pasar por el modelo base BF16.
- Tamano: 60,3 GB no caben en Mac con 48 o 64 GB de memoria unificada; el uso seguro requiere 128 GB o mas.
- Multimodalidad: la caratula del repositorio declara `image-text-to-text`, pero la model card describe esta variante como text-only y no menciona pesos de vision, por lo que no se debe asumir soporte multimodal sin verificarlo.
- Fecha: los pesos se actualizaron por ultima vez el 2026-12-23, apenas un dia antes de esta ficha; conviene revalidar integraciones si se usa en produccion.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de ejecucion Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-mlx-8bit/
- `ml-explore/mlx-lm`: https://github.com/ml-explore/mlx-lm
- PR de soporte Qwen4 en `mlx-lm`: https://github.com/ml-explore/mlx-lm/pull/2140
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio gestionado Qwen Cloud para Qwen4-35B-A3B: https://www.qwencloud.com/models/qwen4-35b-a3b
- Repositorio de referencia de tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Metricas detalladas (BENCHMARKS.md) y CSV de precision: incluidos en el propio repositorio de Hugging Face del modelo (archivos `BENCHMARKS.md` y `accuracy-by-size.csv`)
