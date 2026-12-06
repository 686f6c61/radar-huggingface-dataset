# zosmaai/CyberZorro-35B-A3B-NVFP4-Basalt

## Resumen

CyberZorro-35B-A3B-NVFP4-Basalt es un empaquetado en un unico contenedor `.basalt` del modelo Cyber-Frost-35B-NVFP4 de Blackfrost AI, un fine-tune con licencia Apache-2.0 de Qwen/Qwen4-35B-A3B orientado a ciberseguridad y red-team. El modelo original es un MoE de 35.000 millones de parametros totales con 3.000 millones activos, atencion hibrida, tabla de embeddings por capa (PLE) de tipo n-gram, hyper-connections y torre de vision dinamica. Zosma AI no reentrena los pesos: los reempaqueta, anade una cabeza borrador DFlash 2 y los mide en hardware consumer Blackwell.

La relevancia practica esta en el despliegue: el checkpoint NVFP4 original requiere vLLM o SGLang y, segun su propia model card, entre dos y cuatro B300 de centro de datos. Este pack ejecuta los mismos pesos en una unica RTX 5090 con 32 GB de VRAM, con contexto de 262.144 tokens, KV en int8 y 8 sesiones concurrentes, alcanzando 938 tok/s agregados y 17.184 tok/s de prefill sobre un prompt de 126.062 tokens.

El contenedor ocupa 46.176.597.700 bytes distribuidos en 18 secciones: tronco GGUF, expertos NVFP4 copiados bit a bit del checkpoint original, tabla PLE en Q8_0, proyector de vision, cabezas densas en Q6_K, la cabeza DFlash 2 y la cabeza MTP nativa conservada como borrador alternativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida, PLE n-gram, hyper-connections y torre de vision dinamica (Qwen4) |
| Parametros totales | 35.000 millones (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura del modelo base) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (expertos: codigos U8 E2M1, escalas F8_E4M3 por bloque de 16, scale_2 F32), Q6_K (proyecciones densas), Q8_0 (tabla PLE), int8 (matrices de hyper-connection y KV cache) |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (contenedor unico de 18 secciones; tronco en GGUF, expertos NVFP4) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas y 256 expertos enrutados por capa, atencion hibrida (combinacion de mecanismos de atencion), una tabla de embeddings por capa (Per-Layer Embedding) de tipo n-gram con 160.003.584 filas de 128 dimensiones, hyper-connections y una torre de vision dinamica con proyector `qwen3vl_merger`. Cyber-Frost es un fine-tune de Blackfrost AI sobre estos pesos, con orientacion declarada a ciberseguridad y red-team; la model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El empaquetado de Zosma AI no reentrena nada: los codigos y escalas de los expertos se copian bit a bit del checkpoint NVFP4 original, las proyecciones densas se cuantizan una sola vez a Q6_K y la tabla PLE a Q8_0. Sobre ese contenedor se anade una cabeza borrador DFlash 2 (de `RadixArk/Qwen4-35B-A3B-Dflash2`) para decodificacion especulativa, con una tasa de aceptacion del 81-89 % a 5,6-6,2 tokens por ventana en salida estructurada. La cabeza MTP nativa del checkpoint se conserva como alternativa seleccionable con `--drafter mtp`. El motor Basalt exige capacidad de computo 12.0 (sm_120), por lo que rechaza tarjetas sm_89 y sm_86.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento configurable (`reasoning_effort`, incluido `"none"`).
- Razonamiento multi-paso y soporte declarado de agentes.
- Generacion de codigo, con rendimiento medido especificamente en prompts de codigo.
- Salida estructurada (JSON) con throughput notablemente superior gracias a la cabeza DFlash 2.
- Vision: torre de vision dinamica con proyector incluido en el contenedor.
- Contexto largo real: recuperacion exacta de aguja en medio de un prompt de 126.062 tokens.
- Orientacion a ciberseguridad y red-team (fine-tune de Cyber-Frost).
- Decodificacion especulativa con dos cabezas borrador intercambiables (DFlash 2 y MTP).
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Analisis de seguridad y red-team: el fine-tune esta orientado a tareas ofensivas y defensivas de ciberseguridad, y el contexto de 262.144 tokens permite cargar informes de auditoria, trazas o volcados completos en una sola sesion.
- Generacion de codigo en produccion: 636 tok/s en prompts de codigo en una RTX 5090, adecuado para autocompletado e integracion en pipelines de CI/CD donde la latencia por token es critica.
- Extraccion de datos estructurados: 1.020 tok/s en salida JSON con aceptacion del 81-89 % del borrador DFlash 2, util para pipelines de parsing, clasificacion y enriquecimiento a gran escala.
- Analisis de documentos extensos: con 262.144 tokens de contexto y recuperacion exacta de agujas en prompts de 126.000 tokens, sirve para revision de contratos, literatura tecnica o expedientes completos.
- Atencion al cliente con contexto largo: 8 sesiones concurrentes a 938 tok/s agregados con KV elastico (0,6 GiB en reposo de 24,3 GiB direccionables), lo que abarata las sesiones cortas.
- Procesamiento de imagenes y documentos escaneados: la torre de vision integrada permite tareas multimodales sobre capturas, diagramas o PDF renderizados.
- Despliegue en estaciones de trabajo consumer: una sola RTX 5090 sostiene el modelo completo en VRAM (18,9 GiB), sin necesidad de centro de datos.

## Benchmarks y rendimiento

Rendimiento medido por Zosma AI con temporizaciones del propio servidor, tres ejecuciones por clase de prompt, `reasoning_effort: "none"` y respuestas de 600 tokens.

| Clase de prompt | DFlash 2 (tok/s) | MTP (tok/s) | Delta |
|---|---:|---:|---:|
| Prosa | 397 | 408 | — |
| Estructurado (JSON) | 1.020 | 680 | +50 % |
| Codigo | 636 | 531 | +20 % |
| Chat en prosa | 437 | 424 | — |
| 8 concurrentes (agregado) | 938 | 956 | — |

| Hardware | Decodificacion (prosa / estructurado / codigo / chat) | Agregado 8 concurrentes |
|---|---|---|
| 1x RTX 5090 32 GB | 397 / 1.020 / 636 / 437 tok/s | 938 tok/s |
| 3 GPU (5090 + 2x 5060 Ti, MTP) | 196 / 324 / 257 / 208 tok/s | 514 tok/s |
| 1x RTX 5060 Ti 16 GB | 153 / 362 / 237 / 155 tok/s | 327 tok/s |
| 2x RTX 5060 Ti 16 GB | 87 / 111 / 87 / 79 tok/s | 111 tok/s |

Prefill en la RTX 5090: 17.184 tok/s sobre un prompt de 126.062 tokens (7,4 s hasta el primer token). Carga y memoria:

| Metrica | 5090 | 1x 5060 Ti | 2x 5060 Ti | Split de 3 GPU |
|---|---|---|---|---|
| Tiempo de carga | 64 s | 50 s | 40 s | 60 s |
| VRAM | 18,9 GiB | 12,6 GiB | 4,8 + 1,8 GiB | 11,3 + 4,3 + 4,8 GiB |
| RAM de host | 0,5 GiB | 6,8 GiB | 14,4 GiB | 8,1 GiB |

Fidelidad respecto al modelo base (wikitext-2 test, 8 fragmentos de 512 tokens, 4.088 filas, top-64):

| Metrica | Valor |
|---|---|
| KLD (Qwen4 base → este modelo), media / mediana / p99 | 0,262 / 0,110 / 2,199 |
| Token top-1 identico | 83,7 % |
| Perplejidad wikitext-2, base / este modelo | 15,381 / 14,210 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM en inferencia: 18,9 GiB en RTX 5090 con todo el modelo en tarjeta; 12,6 GiB en una RTX 5060 Ti con expertos en RAM de host; 4,8 + 1,8 GiB en dos 5060 Ti.
- GPU recomendada: RTX 5090 de 32 GB como configuracion de referencia. Tambien funciona en RTX 5060 Ti de 16 GB y en repartos multi-GPU.
- Restriccion de arquitectura: el motor exige capacidad de computo 12.0 (sm_120); las tarjetas sm_89 y sm_86 son rechazadas, por lo que no es compatible con RTX 4090, A100 ni H100.
- Cabe en GPU consumer: si, en RTX 5090 y RTX 5060 Ti; en las de 16 GB el motor coloca los expertos en RAM de host mediante su cache automatica.
- Despliegue: exclusivamente mediante el motor Basalt (version igual o superior a `95ff7677`, compilado con `-DCMAKE_CUDA_ARCHITECTURES=120`). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput: 397-1.020 tok/s en decodificacion de un solo flujo segun clase de prompt en la 5090; 17.184 tok/s de prefill; 7,4 s de TTFT sobre 126.062 tokens.
- Nota sobre multi-GPU: un reparto sobre enlaces PCIe x4 reduce el throughput a la mitad; dos 5060 Ti resultan mas lentas que una sola.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CyberZorro-35B-A3B-NVFP4-Basalt | 35B totales / 3B activos | 262.144 | 397-1.020 tok/s en 1x RTX 5090; 938 tok/s agregados | Apache-2.0 | Hugging Face, motor Basalt |
| Blackfrost-AI/Cyber-Frost-35B-NVFP4 (upstream) | 35B totales / 3B activos | no disponible | requiere vLLM o SGLang y 2-4 B300 | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible en la informacion | no disponible | Hugging Face |

La comparativa se limita a los modelos citados en la informacion proporcionada; no hay datos de benchmarks estandar para contrastar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- El fine-tune introduce un desplazamiento real de distribucion respecto a Qwen4 base (KLD p99 de 2,199), concentrado en el comportamiento de seguridad y rechazo; conviene auditar las respuestas en dominios sensibles.
- El modelo esta orientado a red-team y ciberseguridad: puede generar contenido ofensivo si no se aplican filtros y politicas de uso.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de veracidad.
- Dependencia total del motor Basalt: no hay pesos en safetensors ni GGUF estandar exportables, lo que limita la portabilidad y el uso con herramientas habituales.
- Requiere GPU con capacidad de computo 12.0; queda excluido de A100, H100 y RTX 4090.
- En tarjetas de 16 GB los expertos residen en RAM de host, con el coste de latencia asociado.
- El repositorio registra 0 descargas y 2 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y el fine-tune upstream deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zosmaai/CyberZorro-35B-A3B-NVFP4-Basalt
- Modelo base (fine-tune): https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-NVFP4
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cabeza borrador DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga/basalt
- Perfil de Zosma AI: https://huggingface.co/zosmaai
