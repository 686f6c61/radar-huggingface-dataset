# turboderp/Qwen4-35B-A3B-abliterated-exl3-3.65bpw

## Resumen

Qwen4-35B-A3B-abliterated-exl3-3.65bpw es una cuantizacion EXL3 (ExLlamaV3) de 3,65 bits por peso del modelo Qwen4-35B-A3B-abliterated, publicada por turboderp, el desarrollador principal del motor de inferencia ExLlamaV3. El modelo base es una version "abliterated" (sin subespacio de rechazo) del Qwen4-35B-A3B de Qwen, un mixture of experts de 35.000 millones de parametros totales con unos 3.000 millones activos por token, atencion hibrida lineal y dispersa, cabeza MTP integrada y una tabla de embeddings n-gram de 20.000 millones.

El interes de esta ficha concreta reside en el formato: EXL3 a 3,65 bits por peso permite ejecutar un MoE de 35B en GPUs de consumo con una perdida de calidad reducida, manteniendo el pipeline image-text-to-text y las capacidades de razonamiento, codigo y agenticas del modelo original. El repositorio ocupa 38,8 GB y los safetensors declaran 8.951.133.824 parametros, un dato que conviene contrastar con la nomenclatura comercial de 35B del modelo base.

La licencia es Apache 2.0, heredada del checkpoint original, y los idiomas declarados son ingles y chino. Se trata de un modelo sin alineamiento de seguridad sustancial, orientado a investigacion en interpretabilidad, seguridad de IA, red teaming y evaluacion de robustez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (lineal y dispersa) y cabeza MTP |
| Parametros totales | 35B (modelo base); 8.951.133.824 segun safetensors del repo cuantizado |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 3,65 bits por peso (este repo); GGUF y MLX disponibles en otros repos del autor |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors con cuantizacion EXL3 (ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base es un mixture of experts de Qwen con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional por token en inferencia. Incorpora atencion hibrida que combina capas lineales con atencion dispersa, una cabeza MTP (multi-token prediction) para decodificacion especulativa y una tabla de embeddings n-gram de 20.000 millones de parametros. La version abliterated elimina el subespacio de rechazo de los pesos oficiales en BF16, aplicando la misma edicion al checkpoint y a la cabeza MTP actualizada el 7 de diciembre de 2026.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo original en la informacion proporcionada. La cuantizacion EXL3 a 3,65 bpw la realiza turboderp sobre el checkpoint abliterated de orcarouter, empleando el motor ExLlamaV3 para comprimir los pesos manteniendo el tokenizer y la plantilla de chat originales.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento con modo thinking activado por defecto y esfuerzo configurable.
- Generacion de codigo y tareas de programacion.
- Capacidades agenticas y de razonamiento multi-paso.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Compatibilidad con vLLM, SGLang y Transformers en el checkpoint BF16 original; este repo EXL3 requiere ExLlamaV3.
- Decodificacion especulativa acelerada mediante la cabeza MTP.
- Sin alineamiento de seguridad: responde a peticiones que el modelo original rechazaria.

## Casos de uso

- Investigacion en interpretabilidad: estudiar el subespacio de rechazo comparando las activaciones del modelo abliterated con las del original, gracias a que comparten tokenizer y plantilla de chat.
- Red teaming y evaluacion de robustez: generar ataques y prompts adversarios para probar clasificadores de seguridad y sistemas de moderacion en pipelines de defensa.
- Estudio de mecanismos de rechazo: analizar como se distribuye la negativa a responder en las capas del MoE y que componentes concentran la senal de rechazo.
- Despliegue en GPU de consumo: la cuantizacion EXL3 a 3,65 bpw permite servir un MoE de 35B en tarjetas con 24 GB de VRAM, algo inviable en BF16.
- Evaluacion comparativa de cuantizaciones: medir la degradacion de calidad entre EXL3 3,65 bpw, GGUF y MLX sobre las mismas tareas de razonamiento y codigo.
- Experimentacion agentica local: ejecutar flujos multi-paso con tool calling en entornos aislados donde no se quiere depender de APIs externas.
- Generacion de codigo en entornos controlados: usar el modelo como asistente de programacion en sandboxes de investigacion con moderacion propia.

## Benchmarks y rendimiento

La model card del modelo base incluye una tabla de rechazo ante prompts daninos medida con vLLM y decodificacion greedy. El promedio de rechazo cae del 91,9% en el original al 7,2% en la version abliterated. La informacion disponible solo muestra el encabezado de la tabla, sin las filas completas por benchmark.

| Metrica | Original | Abliterated |
|---|---:|---:|
| Rechazo medio ante prompts daninos | 91,9% | 7,2% |

No se han publicado resultados de benchmarks de capacidad general (MMLU, HumanEval, GSM8K) en la informacion disponible para esta cuantizacion EXL3. La model card del modelo base afirma que la capacidad general no cambia tras la ablacion, pero no aporta cifras concretas en el extracto disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 38,8 GB en disco; en EXL3 a 3,65 bpw la inferencia requiere aproximadamente 40 GB de VRAM si se carga completa, aunque el reparto por capas permite ajustar.
- GPU recomendadas: A100 40 GB o 80 GB, H100, RTX 6000 Ada (48 GB) para carga completa; RTX 4090 (24 GB) y RTX 3090 (24 GB) mediante offload parcial de capas a CPU.
- GPU de consumo: cabe en RTX 4090 y 3090 con offload parcial; en tarjetas de 16 GB el offload sera mas agresivo y la latencia aumentara.
- Despliegue: ExLlamaV3 es el motor nativo para este formato; el checkpoint BF16 original soporta vLLM, SGLang y Transformers, y existen builds GGUF para llama.cpp y MLX para Apple Silicon.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-exl3-3.65bpw | 35B (3B activos) | No disponible | EXL3 safetensors | Apache 2.0 | Cuantizacion de turboderp, sin alineamiento |
| Qwen4-35B-A3B-abliterated (BF16) | 35B (3B activos) | No disponible | Safetensors BF16 | Apache 2.0 | Checkpoint de referencia, requiere ~70 GB |
| Qwen4-35B-A3B-abliterated-GGUF | 35B (3B activos) | No disponible | GGUF | Apache 2.0 | Para llama.cpp, cuantizaciones variables |
| Qwen4-35B-A3B-abliterated-MLX | 35B (3B activos) | No disponible | MLX | Apache 2.0 | Para Apple Silicon |

## Limitaciones y advertencias

- El modelo esta abliterated: su alineamiento de seguridad esta sustancialmente reducido y cumplira muchas peticiones daninas, ofensivas o ilegales que el original rechazaria.
- Uso restringido a investigacion legitima: interpretabilidad, seguridad de IA, estudio de mecanismos de rechazo, red teaming y evaluacion de robustez.
- El usuario asume toda la responsabilidad sobre el uso y debe anadir capas propias de moderacion y prevencion de abuso antes de cualquier despliegue.
- Riesgo elevado de alucinacion y de generar contenido sensible sin filtros; no apto para produccion orientada al publico sin salvaguardas adicionales.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La cuantizacion EXL3 a 3,65 bpw puede introducir degradacion adicional respecto al BF16, no cuantificada en la informacion disponible.
- La discrepancia entre los 35B nominales y los 8.951.133.824 parametros declarados en safetensors debe verificarse antes de dimensionar infraestructura.
- Licencia Apache 2.0 heredada; el uso debe cumplir la ley aplicable y los terminos de la licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/turboderp/Qwen4-35B-A3B-abliterated-exl3-3.65bpw
- Modelo base abliterated: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build GGUF: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF
- Build MLX: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-MLX
- OrcaRouter: https://www.orcarouter.ai
- OrcaPod: https://www.orcarouter.ai/pod
- OrcaCyber Zero 1.5: https://www.orcarouter.ai/models/orca/orcacyber-zero-1.5
- Modelos cyber y abliterated en API: https://www.orcarouter.ai/models?tier=cyber
- X de OrcaRouter: https://x.com/OrcaRouter
- Discord: https://discord.gg/yAh6Tex6kx
- GitHub: https://github.com/Continuum-AI-Corp
