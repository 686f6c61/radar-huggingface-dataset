# VladHong/Nanbeige4.3-3B-MLA-GGUF

## Resumen

Nanbeige4.3-3B-MLA-GGUF es la distribucion en formato GGUF del checkpoint Nanbeige4.3-3B-MLA, una conversion del modelo Nanbeige4.3-3B en la que se sustituye la atencion estandar por Multi-head Latent Attention (MLA) al estilo de DeepSeek. La publica el usuario VladHong y conserva el esqueleto original de 22 capas fisicas recorridas en dos pasadas (looped skeleton), con pesos compartidos entre pasadas. El modelo base declara 4.606.663.680 parametros reales en safetensors, pese a la denominacion comercial "3B".

El valor practico de este repositorio no es el modelo en si, sino el paquete de inferencia: incluye un parche de unas 395 lineas que anade la arquitectura `nanbeige_mla` al arbol master de llama.cpp, junto con el codigo fuente ya parcheado y listo para compilar. Sin ese parche, el GGUF no carga en ninguna release oficial de llama.cpp. Es, por tanto, material para desarrolladores que quieran ejecutar MLA con esqueleto reentrante en CPU o GPU fuera del ecosistema de referencia.

La relevancia es acotada y experimental: el repositorio tiene cero descargas y cero likes en el momento de la ficha, la conversion es declaradamente lossy (ratio de perplejidad convertido/original de 1.294 sobre wikitext-2) y la licencia Apache 2.0 permite uso comercial, pero el soporte de la arquitectura depende de un parche no integrado upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Multi-head Latent Attention (estilo DeepSeek) y esqueleto reentrante de 22 capas fisicas x 2 pasadas; arch `nanbeige_mla` en llama.cpp |
| Parametros totales | 4.606.663.680 (4,61 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (8,58 GB) y Q4_K_M (2,63 GB, 4,90 BPW); cache KV en bf16 o Q8_0 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); checkpoint original en safetensors en el repo base |

## Arquitectura y entrenamiento

El modelo parte de Nanbeige4.3-3B y sustituye su atencion por Multi-head Latent Attention: compresion latente de las claves y valores, `k_pe` con RoPE, absorcion de `q_nope` mediante `attn_k_b` y descompresion de V con `attn_v_b` despues de la atencion. Sobre esa base se mantiene el esqueleto reentrante del modelo original: 22 capas fisicas que se recorren en `num_loops` pasadas con pesos compartidos, una normalizacion entre pasadas que reutiliza `output_norm` y una ranura KV por cada par (loop, capa), lo que da 44 ranuras en total.

La cache KV comprimida ocupa exactamente `kv_lora_rank + qk_rope_head_dim = 576` numeros por ranura, es decir, 25.344 bytes por token en bf16 y 12.672 bytes por token con cache Q8_0, coincidiendo byte a byte con `NanbeigeMLAPastCache` del release en safetensors. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; el repositorio solo documenta el proceso de conversion y validacion. La validacion reportada es generacion greedy con el mismo prompt y 24 tokens: la salida en HF (bf16, CUDA) y en llama.cpp BF16 (CPU) es identica token a token, y la version Q4_K_M acierta el primer token y se mantiene coherente.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento de un solo turno con contexto de conversacion; la validacion del autor muestra que el modelo infiere el contexto multi-mensaje a partir del prompt.
- No hay evidencia publicada de soporte de tool calling ni de function calling.
- No hay evidencia publicada de capacidades de agente o razonamiento multi-paso.
- No dispone de vision, audio ni modo de razonamiento explicito con etiquetas think.
- Inferencia en CPU y GPU mediante llama.cpp parcheado; compatible con endpoints por el tag `endpoints_compatible`.

## Casos de uso

- Evaluacion de MLA en llama.cpp: compilar el parche y medir latencia y consumo de cache KV frente a atencion estandar con el mismo esqueleto de 22 capas, para decidir si merece la pena adoptar MLA en despliegues propios.
- Prototipado de chat bilingue ingles-chino en entornos sin GPU: la version Q4_K_M de 2,63 GB cabe en memoria RAM de un portatil y permite iterar sobre prompts sin infraestructura dedicada.
- Investigacion sobre esqueletos reentrantes: el modelo permite estudiar como afecta compartir pesos entre dos pasadas a la calidad y a la perplejidad, con un checkpoint pequeno y reproducible.
- Pruebas de cuantizacion: sirve como banco de pruebas para medir la degradacion de Q4_K_M frente a BF16 en un modelo con MLA, dado que el autor documenta el error de cuantizacion de forma explicita.
- Generacion de texto de bajo coste en pipelines internos: con 4,61 mil millones de parametros y licencia Apache 2.0, puede integrarse en tareas de resumen o clasificacion sin restricciones comerciales.
- Desarrollo de kernels y parches upstream: el parche de 395 lineas es un caso de estudio para quien quiera combinar las maquinarias de las arquitecturas `nanbeige` y `deepseek2` en llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento cualitativo es el ratio de perplejidad convertido/original de 1.294 sobre wikitext-2, que mide el coste de la conversion, no la calidad absoluta del modelo. Tampoco se publican cifras de throughput ni de latencia.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,7-3 GB para Q4_K_M y 8,6-9 GB para BF16, mas la cache KV (25.344 bytes por token en bf16 o 12.672 bytes por token con cache Q8_0).
- GPU recomendadas: cualquier GPU con 4 GB o mas para Q4_K_M (RTX 3050, RTX 4060, RTX 4090); para BF16 se recomienda 12 GB o mas (RTX 3060 12 GB, RTX 4070 Ti, A100, H100).
- Cabe en GPU de consumo: si, tanto en Q4_K_M como en BF16 con 12 GB o mas.
- Despliegue: exclusivamente llama.cpp con el parche `nanbeige_mla` aplicado sobre master; no funciona en releases oficiales, y no hay soporte documentado para vLLM, TGI, Ollama ni otros motores.
- La compilacion del parche puede hacerse solo con CPU (`-DGGML_CUDA=OFF`) y cualquier toolchain C++17; el autor no publica cifras de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Atencion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-MLA (este) | 4,61 mil millones | No disponible | MLA + esqueleto reentrante x2 | Apache 2.0 | GGUF con parche propio de llama.cpp |
| Nanbeige4.3-3B original | No disponible en la informacion | No disponible | Estandar | No disponible en la informacion | Checkpoint safetensors |
| DeepSeek-V2 (referencia de MLA) | No disponible en la informacion | No disponible | MLA | No disponible en la informacion | Pesos oficiales |
| Qwen2.5-3B | No disponible en la informacion | No disponible | Estandar (GQA) | No disponible en la informacion | Multiples formatos, soporte amplio en llama.cpp |

La comparativa cuantitativa no es posible con los datos proporcionados; solo se confirma que este modelo se distingue por combinar MLA con un esqueleto de dos pasadas y por requerir un parche de llama.cpp no integrado upstream.

## Limitaciones y advertencias

- No funciona en ninguna release oficial de llama.cpp: requiere aplicar `nanbeige_mla.patch` o compilar el zip incluido, lo que complica el mantenimiento y la actualizacion.
- La conversion es lossy: ratio de perplejidad convertido/original de 1.294 sobre wikitext-2, segun el propio autor.
- La cuantizacion Q4_K_M introduce error adicional tras el primer token, tal como documenta la validacion.
- Solo se declaran ingles y chino; no hay soporte verificado de castellano.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que permitan estimarlo.
- Repositorio con cero descargas y cero likes: sin validacion por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el parche de llama.cpp se distribuye sin garantias y su integracion upstream no esta confirmada.
- El tag `endpoints_compatible` no garantiza compatibilidad con APIs de inferencia gestionadas, dado que la arquitectura no esta en llama.cpp oficial.

## Enlaces

- Repositorio GGUF: https://huggingface.co/VladHong/Nanbeige4.3-3B-MLA-GGUF
- Modelo base (safetensors y metodo): https://huggingface.co/Vladhong/Nanbeige4.3-3B-MLA
- llama.cpp: https://github.com/ggml-org/llama.cpp
