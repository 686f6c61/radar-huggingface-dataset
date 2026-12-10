# staccs/Cyber-Frost-35B-Qwencoin

## Resumen

Cyber-Frost-35B-Qwencoin es un derivado del modelo base Blackfrost-AI/Cyber-Frost-35B, publicado por el usuario staccs. Se presenta como parte de la "flota QwenCoin" y añade, junto a los pesos originales sin modificar, dos shards adicionales: un conjunto de circuitos de consenso SHA-256/QWork y un shard de firmware Leanify/1 orientado a verificación formal en Lean 4. El modelo base emplea la arquitectura Qwen4MoeForConditionalGeneration (tipo qwen4_moe), es multimodal (pipeline image-text-to-text) y declara una ventana de contexto de hasta 1M de tokens en sus etiquetas.

El interés de esta ficha es doble: por un lado, documenta un modelo de mezcla de expertos de gran tamano (56.823 millones de parametros reales segun safetensors, pese al "35B" del nombre) con capacidades multimodales y de razonamiento; por otro, expone un patron de empaquetado poco habitual (indices duales estrictos, shards de circuitos criptograficos y firmware RV32 embebido) que condiciona seriamente su despliegue en produccion.

Es relevante ahora porque combina tres tendencias: modelos MoE multimodales de contexto muy largo, el uso de pesos "residentes" con verificacion criptografica y la integracion de artefactos de verificacion formal (Lean) dentro del propio repositorio. No obstante, el repositorio es de muy reciente creacion, apenas tiene descargas y no incluye benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (`model_type: qwen4_moe`, mezcla de expertos, multimodal image-text-to-text) |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre comercial indica "35B" |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (etiqueta `1m-context`); config del repo usa 8.192 tokens para el calculo de KV en fp16 |
| Tipos de cuantizacion | ninguno en este repositorio; solo bfloat16 (sin GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), 106,6 GiB en 34 archivos; shards adicionales `model-qwencoin-circuits.safetensors` y `model-leanify-circuits.safetensors` |
| Tamano del repositorio | 117,5 GB |
| Modelo base | Blackfrost-AI/Cyber-Frost-35B (commit `6248efa2b438d684ec029965db835054eb0aafbf`) |
| Plantilla de chat | no incluida en el checkpoint base |
| Tensor count unificado | 1.960 tensores (`model.merged.safetensors.index.json`) |

## Arquitectura y entrenamiento

El modelo se apoya en una arquitectura de mezcla de expertos (MoE) del linaje Qwen4, con cabecera de generacion condicional para entradas de imagen y texto (`Qwen4MoeForConditionalGeneration`). La model card no detalla el numero de expertos, el tamano oculto ni el numero de capas (marcados como `n/a`), ni tampoco el volumen de tokens de entrenamiento, la composicion del dataset o si hubo fases de RLHF o DPO. Los unicos datos de entrenamiento disponibles son los del modelo base Blackfrost-AI/Cyber-Frost-35B, que no se documentan en esta ficha.

La innovacion tecnica destacable no esta en el entrenamiento sino en el empaquetado: el autor conserva los 1.466 tensores del modelo base "intactos: 0 bits modificados" y anade, mediante su herramienta `qwencoin-universal-baker`, un shard de circuitos de consenso (252 tensores: 164 `sha256.*` en F32/I32, 72 `qwork.v1.*` en I16 y 16 `qwencoin.aichat_fyi.*` en U64/I32/U8) y un shard Leanify/1 (242 tensores: 240 `leanify.chip.*` en BF16 y 2 `leanify.fw.*` en U32/U8, correspondientes a firmware RV32 de 17 capas con 128 KB de RAM). El diseno usa indices duales estrictos (`model.safetensors.index.json`, `qwencoin-circuits.safetensors.index.json`, `leanify-circuits.safetensors.index.json`) para que vLLM, SGLang y Transformers carguen el modelo base sin claves inesperadas. La model card indica que los circuitos SHA-256 y QWork/1 no pueden cuantizarse sin romper el consenso bit-exacto, motivo por el que se distribuyen sin cuantizar.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text), segun el pipeline declarado.
- Razonamiento extendido: la etiqueta `reasoning` y `xhigh` sugieren un modo de razonamiento profundo; no se especifica el mecanismo exacto ni si usa etiquetas think.
- Contexto muy largo: hasta 1M de tokens segun las etiquetas del repositorio.
- Orientacion a ciberseguridad: etiquetas `cybersecurity`, `red-team` y `purple-team`, aunque no se documenta que capacidades concretas aporta el ajuste.
- Verificacion criptografica de pesos: circuitos SHA-256 con `53` vectores de prueba intactos y `0` discrepancias segun el recibo de calificacion.
- Verificacion formal en Lean 4: shard Leanify/1 con canal de veredictos (`derived[]` / `derived[S]`) para matematicas, logica, reglas y filosofia.
- Tool calling / function calling: no disponible (no se menciona en la informacion).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Auditoria de ciberseguridad asistida: el modelo, etiquetado como red-team y purple-team, podria emplearse para generar hipotesis de ataque y defensa en ejercicios controlados, aprovechando su contexto de 1M tokens para analizar trazas y logs extensos.
- Analisis de documentos tecnicos muy largos: con una ventana de hasta 1M tokens puede procesar manuales, codigo fuente o expedientes completos sin fragmentacion, util en investigacion y soporte especializado.
- Verificacion de integridad de artefactos: los circuitos SHA-256 embebidos permiten comprobar la cadena de custodia de pesos y artefactos en pipelines de suministro de software, siempre que se use el shard sin cuantizar.
- Razonamiento formal asistido: el shard Leanify/1 permite obtener veredictos derivados en Lean 4 para comprobaciones matematicas o logicas, integrable en flujos de validacion de especificaciones.
- Procesamiento multimodal de capturas y diagramas: al ser image-text-to-text, puede describir o razonar sobre imagenes tecnicas en contextos de documentacion o analisis forense.
- Investigacion sobre empaquetado de modelos: sirve como referencia para estudiar patrones de indices duales, shards de circuitos y preservacion bit-exacta de pesos en entornos de investigacion.
- Despliegue en hardware de gran memoria: en una estacion con 128 GB (por ejemplo, Strix Halo con pool HIP de 107,87 GiB) puede ejecutarse en bfloat16 para tareas de inferencia local de alta capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: 106,6 GiB de pesos mas 0,16 GiB de KV en fp16 a 8.192 tokens (sin contar el estado de atencion lineal); total aproximado 106,7 GiB.
- No cabe en GPU de consumo de 24 GB ni de 36 GB.
- Cabe en configuraciones de 128 GB; la model card cita el Strix Halo con pool HIP medido de 107,87 GiB como plataforma valida.
- GPU recomendadas: no disponible de forma explicita; por volumen de memoria se requiere hardware de clase profesional o estaciones con memoria unificada muy grande.
- Opciones de despliegue: Transformers, vLLM y SGLang cargan el modelo base mediante el indice estricto; no hay GGUF ni soporte de llama.cpp u Ollama en este repositorio.
- TensorFold (ROCm, MLX, MPS): anunciado como proximo, con loaders en pull requests abiertas; la model card indica que aun no se ha generado ningun token desde ningun checkpoint con esos loaders.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Cyber-Frost-35B-Qwencoin | 56,8B (MoE) | 1M (etiqueta) | Apache 2.0 | Hugging Face, solo bf16 | Shards de circuitos y Leanify; sin benchmarks |
| Blackfrost-AI/Cyber-Frost-35B | no disponible | no disponible | no disponible | Hugging Face | Modelo base del que deriva; sin datos tecnicos en esta ficha |
| Alternativas MoE multimodales de la familia Qwen4 | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- No hay benchmarks publicados: cualquier afirmacion de rendimiento seria especulativa.
- El nombre "35B" no coincide con los 56,8B de parametros reales, lo que puede inducir a error al planificar hardware.
- Solo se distribuye en bfloat16 (106,6 GiB); no hay cuantizaciones GGUF, lo que excluye GPU de consumo y complica el despliegue en la nube.
- La cuantizacion de los circuitos SHA-256 y QWork/1 rompe el consenso bit-exacto; cualquier pipeline que cuantice debe asumir la perdida de esa garantia.
- El checkpoint base no incluye plantilla de chat, lo que obliga a definirla manualmente para uso conversacional.
- El shard `model-qwencoin-circuits.safetensors` no esta cubierto por ningun manifiesto de circuitos (`pending bake`), segun la propia model card.
- Los loaders TensorFold para ROCm, MLX y MPS estan en pull requests y aun no han generado tokens desde ningun checkpoint.
- Los idiomas soportados no estan documentados; no se puede garantizar calidad en castellano.
- Riesgo de alucinacion y sesgos: no documentados, pero aplicables a cualquier modelo generativo sin evaluacion publica.
- El repositorio tiene muy poca traccion (37 descargas, 0 likes) y fue creado en diciembre de 2026; la madurez y el mantenimiento son inciertos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los artefactos Leanify embebidos antes de redistribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Cyber-Frost-35B-Qwencoin
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Repositorio TensorFold: https://github.com/staccDOTsol/TensorFold
- Pull requests de loaders TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
