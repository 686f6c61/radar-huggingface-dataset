# strikke/Qwen4-35B-A3B-Uncensored-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ4e-mtp es una cuantizacion en formato MLX (oQ4e, 4 bits) del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una version "abliterated" (con los mecanismos de rechazo eliminados mediante edicion direccional de activaciones) del modelo multimodal Qwen4-35B-A3B de Alibaba. El autor de la cuantizacion es el usuario strikke. El modelo resuelve el problema de ejecutar un modelo MoE de gran tamano con capacidades de vision y lenguaje en hardware Apple Silicon con un consumo de memoria contenido, preservando ademas el modulo MTP (multi-token prediction) del modelo original.

La arquitectura es un transformer de mezcla de expertos (MoE) con capacidades vision-language (pipeline image-text-to-text) y un total de 56.823.261.843 parametros segun los pesos safetensors, de los cuales solo una fraccion se activa por token (el sufijo A3B sugiere aproximadamente 3.000 millones de parametros activos). El repositorio ocupa 35,2 GB distribuidos en 7 shards con una media de aproximadamente 4,96 bits por peso. La licencia es Apache-2.0.

Su relevancia actual radica en dos factores: por un lado, demuestra que es posible cuantizar a 4 bits un MoE multimodal de este tamano sin dano medible mas alla de la propia edicion de abliteration (la divergencia KL de la cuantizacion es practicamente identica al ruido de cuantizacion entre oQ4 y oQ6); por otro, el modelo esta explicitamente orientado a investigacion sobre direcciones de rechazo, red-teaming y escritura creativa sin restricciones, con las advertencias de seguridad correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (model_type: qwen4_moe) con vision-language y multi-token prediction (MTP) |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | Aproximadamente 3.000 millones (inferido de la nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ4e (4 bits, group size 64, imatrix mejorada, salida BF16); se menciona oQ6e como referencia de ruido de cuantizacion |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (7 shards, ~4,96 bpw), libreria MLX |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con capacidades multimodales (procesa imagen y texto, pipeline image-text-to-text) e incorpora un modulo MTP (multi-token prediction) que permite decodificacion especulativa interna. La cuantizacion oQ4e se genero a partir de los pesos originales en BF16 (33 shards) mediante un proceso de cuantizacion de nivel 4 con imatrix mejorada, group size 64 y salida en BF16, preservando el modulo MTP. El cargador funciona sin `trust_remote_code`: el `tokenizer_config.json` no incluye `auto_map`, por lo que Transformers u oMLX estandar pueden cargarlo (los ficheros `tokenization_qwen4.py` y `encoding_qwen4.py` se conservan solo como referencia).

El modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored se obtuvo mediante abliteration direccional sobre Qwen/Qwen4-35B-A3B: se identifican las direcciones de activacion asociadas al rechazo y se eliminan de los pesos. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original. La model card incluye una validacion de fidelidad de la cuantizacion con teacher forcing sobre 2.044 posiciones de tokens (Moby Dick): la divergencia KL media entre el oQ4e estandar y esta version es 0,414, frente a 0,376 del ruido de cuantizacion oQ4→oQ6, lo que indica que la conversion a 4 bits no anade dano medible mas alla de la propia edicion de abliteration.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo "thinking" activable (`enable_thinking`), con mejora sustancial en benchmarks al activarlo.
- Capacidades de vision-language: procesa pares imagen-texto (pipeline image-text-to-text).
- Razonamiento matematico (GSM8K) y conocimiento general (MMLU, ARC-C, HellaSwag, WinoGrande, TruthfulQA).
- Decodificacion con multi-token prediction (MTP) con profundidad adaptativa maxima configurable (3 por defecto).
- Cuantizacion de KV cache en 8 bits (esquema affine8) para reducir memoria.
- Offload de embeddings posicionales (PLE) a SSD para disminuir la memoria residente.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.
- No se documenta soporte explicito de agentes o razonamiento multi-paso mas alla del modo thinking.

## Casos de uso

- Investigacion sobre direcciones de rechazo: el modelo permite estudiar como la abliteration desplaza las distribuciones de salida frente al modelo estandar, comparando divergencias KL y resultados en TruthfulQA y WinoGrande; es precisamente el uso declarado por el autor.
- Red-teaming de sistemas de seguridad: sirve como modelo "sin alineamiento" de referencia para probar clasificadores de contenido, filtros de salida y mecanismos de defensa en pipelines de moderacion.
- Escritura creativa sin restricciones para adultos: generacion de narrativa y ficcion con tematicas que los modelos alineados rechazan, ejecutable en local en un Mac con suficiente memoria unificada.
- Analisis de documentos e imagenes en local: al ser vision-language y cargar sin `trust_remote_code`, puede integrarse en flujos de extraccion y descripcion de imagenes sobre MLX en Apple Silicon.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye un harness reproducible (100 muestras por suite, determinista) que sirve para medir el impacto de oQ4e frente a oQ6e en tareas de razonamiento.
- Experimentacion con decodificacion especulativa: el modulo MTP preservado permite estudiar el rendimiento de multi-token prediction en un MoE cuantizado a 4 bits.
- Prototipado de asistentes conversacionales en hardware de consumo Apple: con offload de PLE y KV en 8 bits, la memoria residente es de aproximadamente 19,2 GB, viable en equipos con 32 GB o mas de memoria unificada.

## Benchmarks y rendimiento

Resultados con 100 muestras por suite, deterministas, en MLX/oMLX 0.8.5. La comparacion es contra el Qwen4 oQ4e-mtp estandar (no abliterated) en el mismo harness, de modo que la diferencia aisla el efecto de la edicion base.

Thinking desactivado (media: 81,0 frente a 85,2 del estandar, delta -4,2):

| Suite | Este modelo | oQ4e-mtp estandar | Tiempo (s) |
|---|---|---|---|
| MMLU | 67,0 | 70,0 | 70 |
| HellaSwag | 93,0 | 93,0 | 30 |
| ARC-C | 87,0 | 89,0 | 45 |
| WinoGrande | 72,0 | 79,0 | 26 |
| GSM8K | 93,0 | 94,0 | 174 |
| TruthfulQA | 74,0 | 86,0 | 30 |

Thinking activado (media: 91,0 frente a 93,2 del estandar, delta -2,2):

| Suite | Este modelo | oQ4e-mtp estandar | Tiempo (s) |
|---|---|---|---|
| MMLU | 87,0 | 89,0 | 605 |
| HellaSwag | 94,0 | 94,0 | 157 |
| ARC-C | 96,0 | 97,0 | 77 |
| WinoGrande | 92,0 | 89,0 | 335 |
| GSM8K | 94,0 | 98,0 | 302 |
| TruthfulQA | 83,0 | 92,0 | 297 |

El autor advierte que con n=100 el ruido de muestreo es de mas o menos 3-4 puntos porcentuales; las caidas mas grandes y consistentes se dan en WinoGrande y TruthfulQA.

## Requisitos de hardware

- Memoria residente aproximada de 19,2 GB con offload de PLE a SSD y KV cache en 8 bits (dato del autor).
- Tamano del repositorio: 35,2 GB en disco (7 shards).
- Requiere Apple Silicon con MLX y oMLX (version 0.8.5 usada en los benchmarks); no es un formato GGUF ni compatible con llama.cpp, vLLM o TGI de forma nativa.
- Cabe en equipos Apple con 32 GB o mas de memoria unificada; con 24 GB el margen es muy ajustado y depende del offload.
- No esta pensado para GPU NVIDIA (A100, H100, RTX 4090) en este formato; para esas plataformas habria que usar el modelo base en BF16 o convertirlo a otro formato.
- Ajustes recomendados: `enable_thinking: true`, `mtp_enabled: true` con `mtp_adaptive_max_depth: 3`, `qwen4_ple_ssd_offload: true`, `a8_prefill_enabled: true` (minimo 128 tokens), `turboquant_kv_enabled: true` con esquema affine8 y 8,0 bits, `trust_remote_code: false`.
- Tiempos de evaluacion observados en el harness del autor: de 26 a 174 segundos por suite con thinking desactivado y de 77 a 605 segundos con thinking activado (100 muestras).
- Throughput y latencia de generacion por token: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (oQ4e-mtp) | 56,8 B (MoE, ~3 B activos) | No disponible | Apache-2.0 | Safetensors MLX 4 bits | Abliterated, vision-language, MTP, ~19,2 GB residentes |
| Qwen4-35B-A3B oQ4e-mtp estandar | 56,8 B (MoE) | No disponible | Apache-2.0 | Safetensors MLX 4 bits | Version alineada; media 85,2 (thinking off) y 93,2 (thinking on) en el mismo harness |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 56,8 B (MoE) | No disponible | Apache-2.0 | BF16 | Modelo base del que deriva esta cuantizacion |
| Qwen/Qwen4-35B-A3B | 56,8 B (MoE) | No disponible | Apache-2.0 | BF16 | Modelo original de Alibaba |

## Limitaciones y advertencias

- Modelo abliterated sin alineamiento de seguridad: producira contenido ofensivo, explicito o objetable, y puede afirmar cosas incorrectas o inseguras con confianza.
- Sesgos conocidos: no documentados de forma especifica en la informacion disponible, pero al derivar de un modelo abliterated se eliminan los mecanismos de rechazo sin garantia de que los sesgos subyacentes se hayan corregido.
- Riesgo de alucinacion: la caida en TruthfulQA (74,0 frente a 86,0 con thinking off; 83,0 frente a 92,0 con thinking on) sugiere una mayor tendencia a afirmaciones no veridicas.
- Idiomas: solo ingles segun la model card; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Longitud de contexto: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el contenido generado y el uso en produccion son responsabilidad del operador; el autor lo orienta a investigacion y red-teaming.
- El formato es exclusivo de MLX; no hay pesos GGUF ni soporte nativo en vLLM, TGI o llama.cpp.
- Los benchmarks tienen n=100 y un margen de error de 3-4 puntos porcentuales; no deben interpretarse como diferencias finas y fiables.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strikke/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Modelo base (abliterated): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Alibaba: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
