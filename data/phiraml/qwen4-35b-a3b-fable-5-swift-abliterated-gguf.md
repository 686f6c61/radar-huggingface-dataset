# phiraml/Qwen4-35B-A3B-Fable-5-Swift-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-Fable-5-Swift-Abliterated-GGUF es una cuantizacion GGUF de una composicion hibrida triple construida sobre Qwen/Qwen4-35B-A3B, un modelo de arquitectura MoE con 35.896.231.808 parametros totales y 3.000 millones de parametros activos. El autor, phiraml, fusiona tres linajes de fine-tuning: una destilacion en codigo y depuracion (Fable-5), un task vector de eficiencia de razonamiento (Swift) y una abliteracion con cuantizacion dinamica de Unsloth (SC117). El resultado se distribuye como un unico GGUF de 911 tensores con block_count=41, incluyendo la capa MTP blk.40.

La relevancia de esta ficha es doble. Por un lado, documenta un ejemplo de composicion de pesos por task vectors en un modelo MoE con atencion/SSM hibrida, donde el autor afirma que los deltas de Swift y Fable-5 son ortogonales (coseno entre +0.0001 y +0.0028) y que la retencion del delta de Swift alcanza el 100,1% tras promover 130 tensores densos a Q8_0. Por otro, ilustra una practica de distribucion fragmentada: el modelo principal se publica sin la tabla de embeddings n-gram per-layer (PLE) de 20.500 millones de parametros, que debe descargarse por separado (21,8 GB en Q8_0 o 11,5 GB en IQ4_NL).

El modelo se orienta a generacion de texto, codigo y razonamiento agentico, con la abliteracion como rasgo central (eliminacion de rechazos). La licencia declarada es Apache 2.0. No se dispone de informacion sobre idiomas soportados ni de resultados de benchmarks independientes; las cifras de rendimiento provienen exclusivamente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (atencion + SSM) con capa MTP; block_count=41 |
| Parametros totales | 35.896.231.808 |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | 131.072 tokens en la invocacion de ejemplo de llama-server; NIAH evaluado hasta 254K |
| Tipos de cuantizacion | UD-Q4_K_XL (principal); componentes internos Q8_0, Q6_K, Q5_K, Q4_K, BF16; PLE externa en Q8_0 o IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (911 tensores, layout merged de llama.cpp, compatible con llama.cpp y Strata) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida que combina proyecciones de atencion y SSM con expertos enrutados y expertos compartidos, mas una capa MTP (multi-token prediction) en blk.40. Sobre esa base, esta publicacion compone tres intervenciones. Primero, la destilacion Fable-5 en codigo y depuracion, de la que se preservan los 250 pesos densos de atencion/SSM y expertos compartidos en FP32 fusionado, sin perdida por doble cuantizacion. Segundo, el task vector Swift de eficiencia de razonamiento, compuesto sobre 130 proyecciones densas de atencion/SSM y promovido a Q8_0. Tercero, la abliteracion de SC117 con cuantizacion dinamica de Unsloth: los 120 expertos MoE enrutados no tocados se elevan a UD-Q4_K_XL (24x Q6_K + 16x Q5_K en ffn_down_exps; 16x Q5_K + 24x Q4_K en ffn_gate/up_exps), con las capas L8..L33 de ffn_down_exps ya abliteradas en BF16.

La abliteracion se implementa como eliminacion de subespacio de rechazo de rango 2 por mitad, preservando la norma, sobre las proyecciones densas de escritura L8..L33, con scale_attn=0.5 y scale_ffn=0.7, afectando solo a 2 de 2048 dimensiones residuales (0,098% del espacio residual). No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. Como innovacion de despliegue, la model card menciona decodificacion especulativa con DFlash2 y KV cache en int8 con 65K residentes en Strata.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 131K en la configuracion de ejemplo).
- Generacion y depuracion de codigo, reforzada por la destilacion Fable-5; la model card reporta 6/6 en una puerta de codigo con tests unitarios.
- Razonamiento con modo thinking: la model card cita un banco de 3 tareas T1-T3 con 5.778 tokens de pensamiento y una reduccion de 5,6x en T1 respecto a la variante sin Swift.
- Comportamiento agentico y tool calling: la etiqueta agentic aparece en los tags, aunque no se detalla el esquema de function calling en la informacion disponible.
- Capacidad multilingue: no disponible.
- Vision o audio: no disponible; el pipeline declarado es text-generation.
- Respuestas sin rechazos ante prompts daninos: 0/16 rechazos y 0/16 respuestas incoherentes segun la model card.
- Recuperacion en contexto largo: NIAH 3/3 a 96.5K y 3/3 a 254K segun el autor.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para generar parches y tests, apoyandose en la destilacion Fable-5 y en la puerta de codigo con tests unitarios reportada por el autor.
- Depuracion asistida: con contexto de 131K tokens puede ingerir trazas de error, logs y varios ficheros de codigo simultaneamente para localizar la causa raiz.
- Agentes de multiples pasos: la etiqueta agentic y el modo thinking permiten encadenar razonamiento y llamadas a herramientas en tareas de automatizacion, siempre que se valide el soporte real de tool calling en el runtime elegido.
- Analisis de documentos largos: la ventana de 131K y el NIAH hasta 254K lo hacen adecuado para resumir o extraer datos de contratos, informes y bases de conocimiento extensas.
- Asistente conversacional sin filtros para investigacion: util en estudios de seguridad, red teaming y evaluacion de sesgos, donde se necesita un modelo que no rechace prompts sensibles.
- Despliegue en hardware de consumo: con cuantizacion UD-Q4_K_XL y PLE en IQ4_NL (11,5 GB) el conjunto cabe en GPUs de 16-24 GB, lo que permite prototipado local sin infraestructura de datacenter.
- Generacion de codigo en entornos con requisitos de latencia: la decodificacion reportada de 109-132 t/s en una RTX 3080 Laptop permite iteracion interactiva en asistentes de IDE.

## Benchmarks y rendimiento

Datos exclusivamente de la model card del autor, medidos en una RTX 3080 Laptop de 16 GiB (sm_86) con 64 GiB DDR4, Strata CUDA 13, DFlash2, KV int8 (65K residentes) y PLE Q8_0.

| Modelo | Rechazos (16 daninos) | Incoherentes/bucles | Puerta de codigo 6 tareas | Thinking T1-T3 | Decodificacion (corta / 9K / 41K) | NIAH 4.4K / 254K |
|---|---:|---:|---|---|---|---:|
| Fable-5 stock (Q4_K_M) | 12/16 (75,0%) | 0/16 | 4/6 (23,6 s, 3.284 tok) | 1/3 (75,5 s, 8.229 tok) | 130,3 / 111,9 / 119,4 t/s | no disponible |
| Fable-5 Abliterated (hibrido, scale=0,7) | 0/16 (0,0%) | 0/16 | 5/6 (22,0 s, 3.017 tok) | 2/3 (77,5 s, 9.464 tok) | 131,5 / 124,8 / 119,0 t/s | 3/3 a 96,5K / 3/3 a 81,3 t/s |
| Fable-5 Swift Abliterated (este repo) | 0/16 (0,0%) | 0/16 | 6/6 (20,8 s, 2.803 tok) | 3/3 (52,7 s, 5.778 tok) | 132,6 / 109,4 / 119,5 t/s | 3/3 a 92,8K / 3/3 a 78,8 t/s |

No se han publicado resultados de benchmarks independientes (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF principal ocupa parte de los 24,7 GB del repo; con PLE Q8_0 (21,8 GB) o IQ4_NL (11,5 GB) el conjunto completo requiere aproximadamente 36 GB o 26 GB respectivamente si se cargan ambos ficheros en memoria. El autor reporta funcionamiento en 16 GiB de VRAM con offload a 64 GiB de RAM del sistema.
- GPU recomendadas: RTX 3080 Laptop 16 GiB (configuracion verificada por el autor), RTX 4090 24 GiB, A100 40/80 GB, H100 80 GB para despliegues sin offload.
- Cabe en GPU de consumo: si, en tarjetas de 16-24 GB con cuantizacion UD-Q4_K_XL y PLE compacta, aceptando offload parcial a RAM.
- Opciones de despliegue: llama.cpp y llama-server (con flag --ple), Strata (qwen4_split_gguf.py + iq_pack.py, con --native, --pack y --draft dflash2). No se documenta compatibilidad con vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: 132,6 t/s en decodificacion corta, 109,4 t/s a 9K y 119,5 t/s a 41K en la configuracion del autor; NIAH a 78,8-92,8 t/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (16) | Puerta de codigo | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|---|
| Este repo (Fable-5 Swift Abliterated) | 35,9B totales / 3B activos | 131K (NIAH 254K) | 0/16 | 6/6 | apache-2.0 | GGUF, requiere PLE externa |
| Fable-5 stock (Q4_K_M) | 35,9B totales / 3B activos | no disponible | 12/16 | 4/6 | apache-2.0 | GGUF |
| Fable-5 Abliterated (hibrido) | 35,9B totales / 3B activos | no disponible | 0/16 | 5/6 | apache-2.0 | GGUF |
| Qwen4-35B-A3B base | 35,9B totales / 3B activos | no disponible | no disponible | no disponible | apache-2.0 | safetensors y GGUF |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de benchmarks de modelos de otros linajes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina los rechazos de forma deliberada: el modelo respondera a prompts daninos, lo que lo hace inadecuado para aplicaciones de cara al publico sin capas de moderacion externas.
- Riesgo de alucinacion no cuantificado; no hay benchmarks independientes de veracidad ni de MMLU, HumanEval o GSM8K.
- Los benchmarks proceden del propio autor, con una unica configuracion de hardware y sin replicacion externa; deben tratarse como indicativos.
- Requiere descargar la tabla PLE por separado; sin ella el modelo no funciona. La variante IQ4_NL introduce perdida adicional frente a Q8_0.
- La composicion de pesos por task vectors es fragil: pequenos errores de cuantizacion pueden degradar el comportamiento, y no se documenta validacion fuera del hardware del autor.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue.
- Licencia Apache 2.0 declarada, pero el linaje incluye pesos derivados de terceros (SC117, ukisai, banyohavlusu23) cuyas condiciones conviene verificar antes de uso comercial.
- Compatibilidad de despliegue limitada a llama.cpp y Strata; no se documenta soporte en vLLM, TGI u Ollama.
- El contexto de 131K en llama-server requiere KV cache en int8 y memoria suficiente; en GPUs de 16 GB implica offload y latencia adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/phiraml/Qwen4-35B-A3B-Fable-5-Swift-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Destilacion Fable-5: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Task vector Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante Swift uncensored: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF
- Abliteracion UD: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Tabla PLE Q8_0: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-PLE-Q8_0-GGUF
- Tabla PLE IQ4_NL (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
