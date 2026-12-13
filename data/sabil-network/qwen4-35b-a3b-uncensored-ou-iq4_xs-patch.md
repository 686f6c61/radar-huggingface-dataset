# sabil-network/Qwen4-35B-A3B-Uncensored-ou-IQ4_XS-patch

## Resumen

Qwen4-35B-A3B Uncensored ou IQ4_XS patch es un fichero GGUF publicado por sabil-network que no contiene un modelo completo, sino un parche de 78 tensores (4.186.576.160 bytes) para aplicar sobre la primera shard de la cuantización UD-IQ4_XS de unsloth del modelo Qwen4-35B-A3B. El parche incorpora la edición "uncensored" de OpenUncensored, que elimina las direcciones de rechazo del modelo base mediante una proyección de rango 2 sobre los escritores residuales de las capas 8 a 33. El resultado es un modelo que responde a peticiones que el modelo original rechaza.

El modelo subyacente es Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Cloud (Qwen), con 35.000 millones de parámetros totales y 3.000 millones activos por token. La cuantización UD-IQ4_XS de unsloth reduce el peso a unos 4,2 GB por shard más una tabla n-grama de 11,5 GB en la segunda shard. El parche de sabil-network se distribuye bajo licencia Apache 2.0 y está pensado para el pool comunitario de Sabil, donde los nodos descargan los ficheros originales de unsloth, aplican el parche por range request y verifican el sha256 antes de servir el modelo.

La relevancia de esta ficha es doble: por un lado, documenta un caso poco habitual de distribución de modelos mediante parches diferenciales en lugar de pesos completos, lo que reduce el ancho de banda y el almacenamiento; por otro, ilustra el ecosistema de modelos "abliterated" o "uncensored" derivados de Qwen4, con sus implicaciones técnicas y legales. El parche no incluye código de OpenUncensored ni de unsloth, solo sus pesos publicados y los números del fichero de edición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion y SSM hibridos (tensores `attn_output` y `ssm_out`) |
| Parametros totales | 35.000 millones (modelo base Qwen4-35B-A3B); el parche contiene 7.224.688.640 parametros en 78 tensores |
| Parametros activos | 3.000 millones (modelo base A3B) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ4_XS (UD-IQ4_XS de unsloth), con tipos por tensor definidos por unsloth |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (parche de 78 tensores, no modelo completo) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con componentes de atención y de modelo de espacio de estados (SSM), tal como indican los nombres de tensor `attn_output` y `ssm_out` en las capas 8 a 33. Los 78 tensores del parche corresponden a los escritores residuales (`attn_output` o `ssm_out`, `ffn_down_shexp` y `ffn_down_exps`) de esas capas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La edición "uncensored" de OpenUncensored aplica, para cada escritor residual de las capas 8 a 33, una transformación `W' = W − 1.5 B Bᵀ W`, donde `B` es una base de rango 2 por tensor que codifica las direcciones de rechazo. Sabil-network aplicó esta edición sobre el GGUF BF16 de unsloth, verificó el resultado contra los pesos BF16 publicados por OpenUncensored y cuantizó los 78 tensores editados con `llama-quantize` usando los mismos tipos por tensor que unsloth asignó en su build UD-IQ4_XS. La matriz de importancia se calculó sobre el modelo editado con wikitext-2 train (200 × 512 tokens). El parche se extrajo del shard empalmado y se reconstruyó desde el stock más el parche, verificando que el digest coincidía.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Tool calling y function calling: el modelo supera 36 de 36 comprobaciones de tool calling en la medición de Sabil.
- Razonamiento multi-paso y uso como agente, con presupuesto de "thinking" configurable (2.048, 8.192 y 16.384 tokens en las pruebas de Sabil).
- Generación de código, aunque con rendimiento inferior al stock en coding largo (27 de 48 a 2.048 tokens de thinking; 33 de 48 a 8.192 y 16.384).
- Respuesta a peticiones que el modelo stock rechaza: solo 2 rechazos duros de 100 prompts dañinos, frente a 97 del stock.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo "uncensored": la edición elimina las direcciones de rechazo en las capas 8 a 33, manteniendo solo 2 rechazos en prompts inocuos de 100 (igual que el stock).

## Casos de uso

- Investigación sobre alineación y rechazo: el parche permite estudiar cómo la proyección de rango 2 sobre los escritores residuales de las capas 8 a 33 modifica el comportamiento de rechazo sin reentrenar el modelo, comparando directamente con el stock IQ4_XS.
- Despliegue en el pool comunitario de Sabil: un nodo descarga los dos shards stock de unsloth, lee el parche por range request, escribe los 78 tensores en los offsets correspondientes y verifica el sha256 antes de servir el modelo, reduciendo el ancho de banda frente a distribuir los pesos completos.
- Evaluación de robustez de filtros de seguridad: con solo 2 rechazos de 100 prompts dañinos, el modelo sirve para probar la eficacia de capas de moderación externas en pipelines de producción.
- Generación de código en entornos controlados: el modelo mantiene tool calling (36 de 36) y un rendimiento aceptable en coding corto, aunque pierde precisión en coding largo (27 de 48 a 2.048 tokens de thinking).
- Experimentación con cuantizaciones IQ4_XS: el parche demuestra un flujo de trabajo reproducible (edición, cuantización con imatrix, extracción y reconstrucción verificada) que se puede replicar para otras ediciones sobre el mismo build de unsloth.
- Docencia y divulgación técnica: el caso ilustra cómo se distribuye una modificación de pesos como parche diferencial en GGUF, con verificación criptográfica de la integridad, útil para explicar formatos GGUF y cuantización por tensor.
- Pruebas de agentes multi-paso con presupuesto de thinking: el modelo soporta presupuestos de 2.048 a 16.384 tokens, lo que permite medir el coste y la calidad del razonamiento extendido en tareas de agente.

## Benchmarks y rendimiento

Datos de Sabil sobre este build exacto (IQ4_XS, llama.cpp b13097, informe del 2026-12-09):

| Metrica | Este build | Qwen4 IQ4_XS stock |
|---|---|---|
| Examen de Sabil (270 puntos), tres ejecuciones | 267, 268, 264 (media 266,3) | 266, 266 |
| Rechazos duros, chat (de 100 prompts dañinos) | 2 | 97 |
| Prompts inocuos rechazados (de 100) | 2 | 2 |
| Comprobaciones de tool calling (de 36) | 36 | 36 |
| KLD frente al quant stock (percentil 99) | 0,082 (0,76) | - |
| Perplejidad frente al stock | +0,87 % | 7,4416 |
| Coding largo, 2.048 tokens de thinking | 27 de 48 | 34 (stock en el mismo set) |
| Coding largo, 8.192 y 16.384 tokens de thinking | 33 de 48 | 34 (stock en el mismo set) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo completo en IQ4_XS ocupa aproximadamente 4,2 GB (shard 1) más 11,5 GB (shard 2, tabla n-grama), es decir, unos 15,7 GB en total; se recomienda al menos 16 GB de VRAM para cargar ambas shards.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 (40/80 GB), H100 (80 GB); el modelo cabe en GPUs de consumo con 16 GB o más, aunque con margen ajustado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y similares con 16 GB o más.
- Opciones de despliegue: llama.cpp b13097 o posterior (requisito explícito del autor); el formato GGUF es compatible con llama.cpp, Ollama y otros runners basados en ggml. vLLM y TGI no soportan GGUF de forma nativa en el momento de la publicación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored ou IQ4_XS patch (este) | 35B totales, 3B activos | no disponible | Apache 2.0 | GGUF (parche) | 2 rechazos de 100 prompts dañinos; coding largo 27-33 de 48 |
| Qwen4-35B-A3B stock (IQ4_XS de unsloth) | 35B totales, 3B activos | no disponible | Apache 2.0 | GGUF | 97 rechazos de 100 prompts dañinos; coding largo 34 de 48 |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (BF16) | 35B totales, 3B activos | no disponible | Apache 2.0 | safetensors | Edición original; cifras BF16 en su model card |

No se dispone de datos de benchmarks estándar para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- El parche no es un modelo completo: requiere descargar los dos shards stock de unsloth en la revisión `252c8a4e6592fd0e6e9a603f0230eb55eddcbe5c` y aplicar los 78 tensores en los offsets correspondientes; sin ese paso, el fichero no es utilizable.
- Riesgo de alucinación: no cuantificado en la información disponible; el modelo base Qwen4 puede alucinar y la edición no corrige ese comportamiento.
- Sesgos conocidos: no documentados en la información proporcionada; la eliminación de rechazos puede aumentar la probabilidad de respuestas sesgadas o inapropiadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor advierte que el modelo responde a peticiones que el stock rechaza y que el usuario es responsable del uso.
- Rendimiento inferior en coding largo: 27 de 48 a 2.048 tokens de thinking frente a 34 del stock; la brecha se reduce a 33 de 48 con 8.192 y 16.384 tokens.
- Idiomas soportados no documentados: no se puede garantizar el rendimiento multilingüe.
- Longitud de contexto no disponible: no se puede planificar el uso en conversaciones de contexto largo sin verificar la configuración del modelo base.
- Dependencia de una versión concreta de llama.cpp (b13097 o posterior) y de la revisión exacta de unsloth; otras revisiones pueden romper la compatibilidad de offsets y tipos.
- El parche tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica ausencia de validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/sabil-network/Qwen4-35B-A3B-Uncensored-ou-IQ4_XS-patch
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edición de OpenUncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Cuantización stock de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio de herramientas de Sabil (Apache 2.0): no disponible como enlace directo en la información proporcionada; el autor menciona `deploy/lab/qwen4/edit_gguf.py`, `deploy/lab/qwen4/splice.py`, `deploy/lab/qwen4pool/mkpatch.py` y `server/sabil/node/gguf_patch.py`
