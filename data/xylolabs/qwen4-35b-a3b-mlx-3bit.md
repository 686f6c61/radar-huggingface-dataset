# Xylolabs/Qwen4-35B-A3B-MLX-3bit

## Resumen

Xylolabs/Qwen4-35B-A3B-MLX-3bit es una cuantizacion a 3 bits en formato MLX del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollado por Xylolabs sobre el modelo base de Qwen. El objetivo es reducir el peso de los pesos de aproximadamente 60 GB en BF16 a unos 28,7 GB para permitir su ejecucion en hardware Apple Silicon con memoria unificada de 48 GB o superior, manteniendo un pipeline declarado de image-text-to-text (aunque la propia model card lo describe como cuantizacion "text-only" de los pesos de texto).

El modelo base Qwen4-35B-A3B pertenece a la serie Qwen4, que segun la documentacion de Qwen emplea una arquitectura hibrida de atencion lineal y atencion dispersa (sparse attention), con embeddings n-gram, disenada para reducir la huella de cache y habilitar una ventana de contexto nativa de 1.000.000 de tokens. El nombre indica una configuracion MoE con 35.000 millones de parametros totales y 3.000 millones activos, aunque el recuento de parametros del repositorio no esta verificado.

La relevancia de esta ficha radica en que permite ejecutar localmente en Mac un modelo de la clase 35B-A3B con cuantizacion agresiva de 3 bits, acompanado de un drafter MTP de 8 bits (913 MB) para decodificacion especulativa en oMLX, con metricas de degradacion medidas frente a la referencia BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida de atencion lineal y atencion dispersa (segun documentacion de Qwen4); MoE segun el nombre del modelo |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun el nombre del modelo; no verificado) |
| Longitud de contexto | 1.000.000 de tokens nativa en el modelo base; en esta cuantizacion se documenta uso practico de 32K (48-64 GB), 128K (128 GB) y 256K (256 GB) |
| Tipos de cuantizacion | 3 bits (MLX); el autor publica tambien variantes de 4, 6 y 8 bits |
| Idiomas soportados | No disponible (la model card menciona evaluacion en coreano, codigo y prosa, pero no lista idiomas oficiales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX; incluye `model-mtp.safetensors` (913 MB) para el drafter MTP de 8 bits |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea, segun la documentacion de Qwen, una arquitectura hibrida que combina atencion lineal con atencion dispersa, lo que reduce el coste de inferencia y el tamano de la cache KV en secuencias largas. La documentacion tambien menciona embeddings n-gram como mecanismo para mejorar la calidad sin aumentar el coste computacional ni la memoria del acelerador. El sufijo A3B del nombre indica un diseno de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, aunque estos datos no estan verificados en el repositorio.

Xylolabs ha realizado la conversion de los pesos de texto a formato MLX y su cuantizacion a 3 bits, y anade un drafter MTP de 8 bits (`model-mtp.safetensors`, 913 MB, 76 tensores `mtp.*` extraidos de la revision `e45bb9529f`) para decodificacion especulativa en oMLX. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno, con el pipeline declarado como image-text-to-text en el modelo base.
- Razonamiento y tareas de conocimiento general segun la serie Qwen4.
- Generacion de codigo, incluido codigo para entregables visuales y creativos (frontend) segun la documentacion de Qwen4.
- Capacidades agenticas de largo horizonte, destacadas como punto fuerte de la arquitectura Qwen4.
- Ventana de contexto nativa de hasta 1.000.000 de tokens en el modelo base, con uso practico documentado de hasta 256K en esta cuantizacion segun la memoria disponible.
- Decodificacion especulativa mediante drafter MTP de 8 bits en oMLX (activando `mtp_enabled = true`).
- Soporte multilingue: no disponible de forma explicita; la evaluacion del autor incluye coreano, codigo y prosa.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para esta cuantizacion.

## Casos de uso

- Asistente local en Mac: ejecutar un modelo de la clase 35B-A3B en un MacBook Pro o Mac Studio con 48-64 GB de memoria unificada usando `mlx-lm` u oMLX, sin depender de la nube, con contexto de 32K tokens.
- Procesamiento de documentos largos en Mac Studio de 128 GB: aprovechar la ventana de 128K tokens para resumir o consultar contratos, informes o bases de codigo extensas en local.
- Generacion de codigo en local: usar el modelo en flujos de desarrollo con `mlx-lm` para autocompletado, explicacion y refactorizacion de codigo, con la ventaja de no enviar codigo propietario a servicios externos.
- Agentes de largo horizonte: la documentacion de Qwen4 destaca capacidades agenticas sostenidas, adecuadas para tareas de varios pasos como investigacion y edicion de entregables.
- Evaluacion e investigacion de cuantizacion: el repositorio publica metricas KL frente a BF16 en WikiText-2, Chat y un conjunto held-out, lo que lo convierte en un caso de estudio para medir el impacto de 3 bits en modelos MoE.
- Despliegue en oMLX con decodificacion especulativa: activar el drafter MTP de 8 bits para reducir la latencia en generacion interactiva en Apple Silicon.
- Prototipado multimodal: el pipeline image-text-to-text del modelo base permite experimentar con entrada de imagen y texto, aunque la cuantizacion se describe como text-only para los pesos de texto.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente a la referencia BF16 medidas en `mlx-lm` sobre WikiText-2 (80 chunks), Chat (40 chunks) y un conjunto held-out de coreano, codigo y prosa (40 chunks):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | 7-Q check |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | 60,26 GB | 0,026875 | 93,37% | 0,012320 | 0,027814 | 94,05% | 7/7 |
| Xylolabs MLX-6bit | 47,09 GB | 0,029675 | 93,21% | 0,015203 | 0,033112 | 93,65% | 7/7 |
| Xylolabs MLX-4bit | 35,73 GB | 0,053613 | 90,36% | 0,031849 | 0,063852 | 91,72% | 6/7 |
| Xylolabs MLX-3bit | 28,67 GB | 0,116015 | 86,54% | 0,066542 | 0,156930 | 86,83% | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada por el autor: 48 GB (contexto 32K), 64 GB (32K), 128 GB (128K) y 256 GB (256K) en Apple Silicon M4/M5 Max y Ultra.
- El repositorio ocupa 28,7 GB en disco para la cuantizacion de 3 bits, mas 913 MB del drafter MTP.
- No cabe en GPU consumer con VRAM dedicada convencional (por ejemplo, RTX 4090 de 24 GB) en este formato MLX; esta cuantizacion esta orientada a Apple Silicon.
- Opciones de despliegue: `mlx-lm` (requiere `mlx >= 0.32.5` y soporte Qwen4, PR #2140) y oMLX >= 0.8.6rc1 con `mtp_enabled = true`.
- Latencia y throughput estimados: no disponibles; el autor menciona metricas de aceptacion MTP en `BENCHMARKS.md`, pero no se proporcionan cifras concretas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-MLX-3bit | 35B totales / 3B activos (segun nombre, sin verificar) | 1M nativo en base; 32K-256K practico segun memoria | Apache 2.0 | MLX, Apple Silicon |
| Xylolabs MLX-4bit (misma familia) | 35B / 3B | Igual | Apache 2.0 | 35,73 GB, mejor fidelidad (KL 0,054 vs 0,116) |
| Xylolabs MLX-6bit / 8bit | 35B / 3B | Igual | Apache 2.0 | 47,09 GB / 60,26 GB, fidelidad cercana a BF16 |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | 1M | Apache 2.0 | Transformers, vLLM, SGLang, TokenSpeed |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada notablemente la fidelidad frente a BF16: KL de 0,116 en WikiText-2 y 0,157 en held-out, frente a 0,027 en 8 bits; el top-1 baja al 86,5%.
- El recuento de parametros (35B totales, 3B activos) no esta verificado y no debe usarse para inferir VRAM ni tamano de pesos.
- La model card describe la cuantizacion como "text-only", aunque el pipeline declarado es image-text-to-text; no hay confirmacion de que las capacidades de vision se conserven tras la conversion.
- No se listan idiomas soportados oficialmente; el rendimiento multilingue no esta garantizado fuera de los conjuntos evaluados.
- Riesgo de alucinacion inherente a modelos de lenguaje; con cuantizacion agresiva el riesgo puede aumentar en tareas que requieren precision.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen4-35B-A3B y las dependencias (`mlx-lm` en PR, oMLX en release candidate).
- Requiere versiones especificas de software (`mlx >= 0.32.5`, `mlx-lm` con soporte Qwen4, `oMLX >= 0.8.6rc1`), lo que puede limitar la reproducibilidad en entornos estandar.
- El drafter MTP solo funciona en oMLX y no en `mlx-lm`; su beneficio de latencia no esta cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- PR de soporte Qwen4 en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com/models/qwen4-35b-a3b
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-3bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-3bit/blob/main/accuracy-by-size.csv
