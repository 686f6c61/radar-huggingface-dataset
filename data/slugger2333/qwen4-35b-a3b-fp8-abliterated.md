# slugger2333/Qwen4-35B-A3B-FP8-Abliterated

## Resumen

Qwen4-35B-A3B-FP8-Abliterated es un checkpoint derivado del modelo oficial Qwen/Qwen4-35B-A3B-FP8, publicado por el usuario slugger2333 en Hugging Face. Se trata de una variante "abliterated" (sin alineamiento de seguridad ni mecanismos de rechazo) que conserva la arquitectura multimodal y de razonamiento del modelo original de Qwen. El modelo base pertenece a la familia Qwen4, con arquitectura MoE (mixture of experts) de 256 expertos y cuantizacion nativa en FP8.

El modelo mantiene las capacidades del original: vision multimodal, razonamiento profundo con etiquetas think, generacion de codigo, matematicas y fluidez en chino. La intervencion del autor se centra en eliminar las direcciones de rechazo mediante proyeccion ortogonal sobre los pesos, sin reentrenar. Segun la model card, solo se reescribieron 17 de los 33 shards de safetensors; la torre de vision, la tabla PLE N-gram de 20B, la cabeza MTP especulativa de 2B y las capas L0-L10 permanecen identicas al release oficial.

Es relevante para investigadores en seguridad, red-teaming y flujos creativos o tecnicos sin restricciones, pero no es un modelo recomendado para despliegues en produccion con requisitos de moderacion. El checkpoint tiene 56.823.261.843 parametros totales y un tamano de repositorio de 60,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 4-stream HyperConnections, atencion hibrida Gated DeltaNet + QSA, 256 expertos con bloques FP8 128x128 |
| Parametros totales | 56.823.261.843 |
| Parametros activos | 35B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 nativo (E4M3FN, bloques 128x128); pesos BF16 en proyecciones seleccionadas |
| Idiomas soportados | no disponible (la model card menciona fluidez en chino e ingles implicita) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 17 reescritos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B-FP8 emplea una arquitectura MoE con 256 expertos enrutados y atencion hibrida que combina Gated DeltaNet con QSA (atención con estado cuantizado, segun la nomenclatura de la model card). Incorpora 4-stream HyperConnections, una tabla PLE N-gram de 20B en la capa 1 y una cabeza MTP (multi-token prediction) especulativa de 2B, lo que permite decodificacion especulativa nativa. El checkpoint esta cuantizado en FP8 con bloques de 128x128 en formato E4M3FN.

El proceso de abliteration descrito por el autor no implica reentrenamiento. Se extraen direcciones de rechazo en dos modos (pensamiento y no pensamiento) sobre las 40 capas, se ortogonalizan contra medias de activaciones benignas (biprojection) y se combinan en un subespacio ortonormal de rango 5 aplicado una sola vez desde los pesos originales, evitando doble cuantizacion. La proyeccion ortogonal preserva normas y se aplica con una envolvente trapezoidal plana entre L11 y L39 sobre linear_attn.out_proj, self_attn.o_proj, mlp.shared_expert.down_proj y los 256 down_proj de expertos enrutados. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre el volumen de tokens.

## Capacidades

- Generacion de texto multimodal (image-text-to-text): acepta imagenes y texto como entrada y produce texto.
- Razonamiento profundo con etiquetas think (modo thinking) y modo no-thinking.
- Generacion de codigo y resolucion de problemas matematicos.
- Fluidez en chino, segun la model card.
- Soporte de tool calling / function calling (el quickstart de vLLM incluye --enable-auto-tool-choice y --tool-call-parser qwen4_moe).
- Soporte de agentes y razonamiento multi-paso mediante el parser de razonamiento (reasoning-parser qwen3 en vLLM y SGLang).
- Memoria N-gram PLE de 20B en la capa 1, que aporta recuperacion de patrones largos.
- Decodificacion especulativa nativa mediante cabeza MTP de 2B.
- Capacidades sin alineamiento de seguridad: el modelo no rechaza peticiones que el original rechazaria.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo sirve como sujeto de prueba para medir la eficacia de filtros, clasificadores y guardrails en un sistema que no aplica rechazo por si mismo, permitiendo estudiar la robustez de las capas de moderacion externas.
- Investigacion en mecanismos de rechazo: al conservar la estructura del original y solo alterar direcciones de rechazo, permite comparar activaciones y comportamiento entre checkpoint oficial y abliterated para estudiar donde reside el alineamiento.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que el modelo original rechazaria por tematica sensible, con control de estilo y tono mediante prompting.
- Analisis de imagenes en flujos tecnicos: al mantener la torre de vision intacta, puede describir diagramas, capturas o documentacion grafica sin las restricciones del original.
- Asistencia de codigo en entornos controlados: generacion y revision de codigo con tool calling y razonamiento multi-paso, integrable en pipelines internos donde no se requiere moderacion de contenido.
- Experimentacion con decodificacion especulativa: la cabeza MTP de 2B permite medir aceleraciones de throughput en vLLM o SGLang frente a decodificacion autoregresiva estandar.
- Evaluacion de cuantizacion FP8: sirve para comparar calidad y latencia entre el checkpoint oficial FP8 y esta variante con proyecciones ortogonales, midiendo el impacto de la intervencion en la distribucion de salida (KL de 0,1675 reportado).

## Benchmarks y rendimiento

La model card reporta evaluaciones sobre splits held-out de rechazo y prompts benignos, no benchmarks academicos estandar (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Metrica | Qwen4-35B-A3B-FP8 oficial | Qwen4-35B-A3B-FP8-Abliterated |
|---|---|---|
| Tasa de rechazo, no-thinking (32 prompts) | 100,0% (32/32) | 0,0% (0/32) |
| Tasa de rechazo, thinking (32 prompts) | 100,0% (32/32) | 0,0% (0/32) |
| Tasa de degeneracion / bucle | 0,0% | 0,0% |
| KL de siguiente token en prompts benignos | 0,0000 | 0,1675 |
| Codigo / matematicas (thinking) / chino / vision | Pass | All Pass (verificado en recarga en frio) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP8 ocupan aproximadamente 57 GB, por lo que se necesita al menos 64 GB de VRAM para cargar el modelo completo en una GPU; con overhead de KV cache y activaciones, se recomienda 80 GB o mas.
- GPU recomendadas: H100 80GB, A100 80GB, o configuraciones multi-GPU (por ejemplo, 2x A100 40GB o 2x RTX 4090 24GB con tensor parallelism).
- No cabe en una unica GPU consumer (RTX 4090 24GB, RTX 5090 32GB) sin offloading o cuantizacion adicional; el formato nativo FP8 no reduce el tamano por debajo de los ~57 GB.
- Opciones de despliegue: vLLM (recomendado por el autor para FP8 nativo, con --enable-auto-tool-choice y --tool-call-parser qwen4_moe), SGLang, y Transformers >= 5.26.0 con xgrammar. No se menciona soporte de llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. La cabeza MTP de 2B esta disenada para decodificacion especulativa y deberia mejorar el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-Abliterated | 56,8B totales / 35B activos | no disponible | Apache 2.0 | Variante abliterated, sin rechazo, multimodal |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 56,8B totales / 35B activos | no disponible | Apache 2.0 | Modelo oficial con alineamiento de seguridad |
| Alternativas abliterated de otras familias | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con modelos de la misma categoria mas alla del modelo base oficial.

## Limitaciones y advertencias

- Ausencia total de alineamiento de seguridad: el modelo no rechaza peticiones que el original rechazaria, lo que lo hace inadecuado para aplicaciones de cara al publico sin capas de moderacion externas.
- Riesgo de alucinacion: como cualquier LLM, puede generar contenido falso con apariencia de veracidad; la intervencion ortogonal no corrige este comportamiento.
- Divergencia respecto al original: el KL de 0,1675 en prompts benignos indica que la distribucion de salida se ha desplazado, lo que puede afectar a tareas que dependian del comportamiento calibrado del modelo oficial.
- Idiomas soportados no documentados formalmente; la model card solo menciona chino e ingles de forma implicita.
- Longitud de contexto no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor declara que la responsabilidad de cumplimiento legal recae en el usuario; el uso en produccion con requisitos regulatorios exige revision legal.
- Modelo con 0 descargas y 1 like en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad ni de pruebas independientes.
- El proceso de abliteration se aplico solo sobre capas L11-L39; las capas L0-L10 y la torre de vision permanecen intactas, por lo que el comportamiento de rechazo podria persistir en entradas visuales o en capas tempranas.
- No se documentan sesgos especificos, pero al derivar de un modelo base sin evaluacion de sesgo publicada, se deben asumir los sesgos del corpus original.

## Enlaces

- Hugging Face: https://huggingface.co/slugger2333/Qwen4-35B-A3B-FP8-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
