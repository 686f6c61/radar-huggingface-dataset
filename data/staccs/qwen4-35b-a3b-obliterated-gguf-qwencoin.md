# staccs/Qwen4-35B-A3B-OBLITERATED-GGUF-Qwencoin

## Resumen

Qwen4-35B-A3B-OBLITERATED-GGUF-Qwencoin es una conversión a formato GGUF del checkpoint OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, una variante "abliterated" (con el comportamiento de rechazo reducido mediante intervención sobre las direcciones de activación) del modelo Qwen4-35B-A3B de Alibaba Qwen. El artefacto lo publica el usuario staccs como parte de la "QwenCoin fleet", una iniciativa que empaqueta modelos en formato llama.cpp con metadatos de despliegue y verificación de integridad. La arquitectura subyacente es un transformer de tipo mezcla de expertos (MoE) con 35B de parámetros totales y aproximadamente 3B activos por token, según indica el nombre del modelo base.

El modelo resuelve el problema de desplegar una variante sin censura de un MoE grande en hardware de consumo o estaciones de trabajo, ofreciendo una cuantización Q4_K_M de 30,64 GiB que cabe en GPUs de 36 GB y en sistemas con memoria unificada de 128 GB como el Strix Halo. Es relevante ahora porque el ecosistema llama.cpp acaba de incorporar soporte nativo para la arquitectura Qwen4 (PR #33626), lo que permite ejecutar este tipo de checkpoints sin conversiones adicionales.

Se trata de una vista previa de investigación: el autor advierte explícitamente que es solo texto (sin visión ni MTP), que no está cualificada para producción y que las pruebas se limitan a verificación estructural, checksums, tokenizador y una inferencia de humo en CPU con 4.096 tokens de contexto. No hay evaluación de retención de calidad ni de seguridad tras la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 40 bloques, 882 tensores |
| Parametros totales | 55.518.065.792 (~55,5B según safetensors del repo; el nombre comercial indica 35B-A3B) |
| Parametros activos | ~3B por token (según nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible como valor verificado; la prueba de humo usa 4.096 tokens y la configuración de referencia del modelo base se cita con 8.192 tokens para el cálculo de KV |
| Tipos de cuantizacion | Q4_K_M (mezcla: IQ4_NL en embeddings, 304 tensores Q8_0, 120 Q4_K, 133 BF16, 324 F32; sin imatrix) |
| Idiomas soportados | No disponible |
| Licencia | other (remite a la licencia de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | GGUF dividido en 3 shards (32.897.838.880 bytes totales) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 40 bloques y 882 tensores, según la verificación estructural del GGUF. El modelo base Qwen4-35B-A3B emplea atención lineal en parte de sus capas (el autor menciona "linear-attention state" en el cálculo de memoria KV) y una configuración MoE con aproximadamente 3B de parámetros activos por token sobre un total nominal de 35B. El checkpoint del que deriva este GGUF ha sido modificado mediante técnicas de abliteration por el equipo OBLITERATUS, que interviene sobre las direcciones de activación asociadas al rechazo para reducir el comportamiento de negativa del modelo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original, más allá de lo que pueda documentar la model card de Qwen/Qwen4-35B-A3B (no incluida en la información proporcionada). La conversión se realizó con llama.cpp PR #33626 usando `--outtype bf16 --no-mtp`, partiendo del maestro BF16 y cuantizando después a Q4_K_M. No se incluyen tensores MTP (multi-token prediction) ni codificador de visión. El repo incluye además un archivo `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra, lo que el autor marca como "pending bake".

## Capacidades

- Generación de texto y conversación multi-turno en modo texto exclusivamente.
- Razonamiento y respuesta a instrucciones con plantilla de chat compatible con llama.cpp.
- Comportamiento de rechazo reducido respecto al modelo base, según reporta la model card de origen.
- Ejecución en CPU verificada (configuración `-ngl 0`, 32 hilos, contexto 4.096).
- Compatibilidad con builds de llama.cpp con soporte nativo Qwen4 (CUDA, HIP, Vulkan, Metal).
- Sin soporte de visión: el codificador visual no está incluido.
- Sin soporte de MTP (multi-token prediction): el checkpoint modificado no contiene tensores MTP.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación sobre alineación y comportamiento de rechazo: el modelo permite estudiar cómo la abliteration afecta a las respuestas en dominios sensibles, comparando con el Qwen4 original en entornos controlados y con registro de auditoría.
- Despliegue en estaciones de trabajo con 36 GB de VRAM: la cuantización Q4_K_M (30,64 GiB de pesos) cabe en GPUs como RTX A6000 o en configuraciones duales, permitiendo inferencia local de un MoE de 35B sin depender de la nube.
- Ejecución en hardware de memoria unificada: el autor valida el tier de 128 GB (Strix Halo con pool HIP medido de 107,87 GiB), lo que habilita prototipos en equipos compactos sin GPU dedicada de gran capacidad.
- Generación de texto por lotes en CPU: la configuración probada con llama.cpp en CPU permite procesar tareas de generación sin GPU, útil para pipelines de bajo coste o entornos air-gapped.
- Evaluación comparativa de cuantizaciones: al ser un artefacto con checksums y manifiesto, sirve como referencia para medir la degradación de calidad de Q4_K_M frente al BF16 de origen en tareas de texto.
- Desarrollo de guardrails y pasarelas de política: dado que el modelo reduce rechazos, es un banco de pruebas realista para validar sistemas de moderación a nivel de aplicación antes de desplegar modelos sin censura en producción.
- Estudio de la cadena de proveniencia y reproducibilidad: los archivos `SHA256SUMS`, `GGUF-MANIFEST.json` y `PROVENANCE.json` permiten auditar la conversión y replicar el pipeline con llama.cpp PR #33626.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las cifras de benchmark del modelo de origen son reportadas por la fuente y no constituyen afirmaciones sobre este GGUF, y que la retención de calidad tras la cuantización no ha sido evaluada.

## Requisitos de hardware

- VRAM estimada: 30,64 GiB de pesos en Q4_K_M; 30,79 GiB totales incluyendo KV en fp16 a 8.192 tokens (0,16 GiB), sin contar el estado de atención lineal.
- GPU de 24 GB: no cabe según la tabla de encaje del autor.
- GPU de 36 GB: cabe (tier marcado como "yes").
- Memoria unificada de 128 GB (Strix Halo): cabe, con pool HIP medido de 107,87 GiB.
- GPU recomendadas: no se especifican modelos concretos; el autor solo indica tiers de memoria. Cualquier GPU con 36 GB o más (A100 40 GB, A6000 48 GB, H100 80 GB) debería alojar los pesos.
- Cabe en GPU de consumo: no en tarjetas de 24 GB; sí en configuraciones de 36 GB o superiores.
- Opciones de despliegue: llama.cpp (build con PR #33626 o release posterior validada con soporte Qwen4), con backends CUDA, HIP, Vulkan y Metal. TensorFold (ROCm, MLX, MPS) está anunciado pero los loaders siguen en PRs abiertos y el autor confirma que no se ha generado ningún token desde ningún checkpoint con esa herramienta.
- Latencia y throughput: no disponibles. La única configuración probada es CPU con `-ngl 0`, 32 hilos, contexto 4.096 y 128 tokens de generación; no se reportan tiempos.
- La inferencia en GPU no ha sido probada por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-GGUF-Qwencoin (este) | ~55,5B totales / ~3B activos | No verificado (prueba a 4.096) | GGUF Q4_K_M | other | Vista previa de investigación, solo texto |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | ~55,5B totales / ~3B activos | No disponible | BF16 safetensors (3 shards, 111,9 GB) | other | Checkpoint de origen, sin cuantizar |
| Qwen/Qwen4-35B-A3B | 35B nominales / ~3B activos | 8.192 según config citada | Safetensors | Licencia Qwen4 | Modelo base original, con alineación estándar |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Vista previa de investigación: el autor declara explícitamente que el artefacto no está cualificado para producción ("not release-qualified").
- Solo texto: visión y MTP no están incluidos; el checkpoint modificado no contiene tensores MTP.
- Inferencia en GPU no probada: solo se validó CPU con 4.096 tokens de contexto; el comportamiento en GPU y en contextos largos está sin evaluar.
- Calidad y seguridad tras la cuantización no evaluadas: no hay medición de retención de capacidades ni de comportamiento de seguridad respecto al BF16 de origen.
- Paridad de tokenizador no verificada: la paridad token a token con el tokenizador nativo y Jinja no ha sido evaluada.
- Comportamiento de rechazo reducido: la model card de origen reporta menos negativas; el autor recomienda prompts de sistema explícitos, pasarelas de política y registro de auditoría. Los guardrails a nivel de aplicación son responsabilidad del operador.
- Licencia "other" que remite a la licencia de Qwen4: es necesario revisar los términos de uso aceptable y las restricciones comerciales del modelo upstream antes de usar o redistribuir.
- Manifiesto de circuits pendiente: el archivo `model-qwencoin-circuits.safetensors` no está cubierto por ningún manifiesto, lo que puede afectar a la reproducibilidad completa del paquete.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; se aplican los del modelo base, no evaluados aquí.
- Idiomas soportados no declarados: no hay lista oficial de idiomas para esta variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-OBLITERATED-GGUF-Qwencoin
- Modelo base de la conversión: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio QwenCoin: https://github.com/staccDOTsol/qwencoin
- Repositorio TensorFold: https://github.com/staccDOTsol/TensorFold
- PR de TensorFold para loaders ROCm/MLX/MPS: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- PR de llama.cpp con soporte nativo Qwen4: https://github.com/ggml-org/llama.cpp/pull/33626
