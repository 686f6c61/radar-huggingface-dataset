# Zynerji/Ektome-Qwen4-35B-A3B-PristinelyUncensored

## Resumen

Ektome-Qwen4-35B-A3B-PristinelyUncensored es una variante "abliterated" (sin capacidad de rechazo) del modelo Qwen4-35B-A3B, publicada por el usuario Zynerji en Hugging Face. El modelo base es un transformer de mezcla de expertos (MoE) con capacidades de vision-lenguaje desarrollado por Qwen, y esta variante aplica una tecnica de edicion de pesos denominada "Ektome" (del griego ἐκτομή, "escision") que elimina quirurgicamente la direccion de rechazo de los pesos del modelo original sin reentrenamiento ni destilacion.

La relevancia de esta ficha radica en que documenta un caso de "abliteration" con preservacion de capacidades declarada: el autor afirma que el modelo editado mantiene un rendimiento en MMLU-val de 0.790 frente al 0.8025 del modelo pristine, una diferencia dentro del margen de error estadistico (SE = 0.0199), mientras que la tasa de no-rechazo en prompts daninos held-out pasa de 0.03 a 1.00. El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida con atencion lineal Gated-DeltaNet combinada con atencion completa, multiples flujos residuales ("hyper-connections") y una cabeza de borrador MTP.

El modelo tiene 55.964.637.040 parametros totales segun los safetensors del repositorio (aunque el nombre comercial indica "35B-A3B", es decir, 35 mil millones de parametros totales con 3 mil millones activos, dato que no coincide con el recuento real de tensores publicado). El repositorio ocupa 149.7 GB e incluye pesos en bf16 safetensors y una cuantizacion GGUF Q4_K_M. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal Gated-DeltaNet + atencion completa, 4 flujos residuales (hyper-connections), cabeza MTP, tabla de embeddings n-grama por capa |
| Parametros totales | 55.964.637.040 (segun safetensors del repo) |
| Parametros activos | no disponible (el nombre indica A3B, es decir, ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (safetensors), GGUF Q4_K_M (publicado); Q5_K_M, Q6_K y Q8_0 pendientes de subida |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B no es un transformer convencional: segun la model card, se trata de un modelo vision-lenguaje de mezcla de expertos (`model_type: qwen4_moe`) que combina atencion lineal Gated-DeltaNet con atencion completa en un esquema hibrido. Ademas, incorpora una tabla de embeddings n-grama por capa, una cabeza de borrador MTP (multi-token prediction) y cuatro flujos residuales de tipo "hyper-connection" de anchura 2048. Esta variante Ektome no modifica la arquitectura: conserva los 1466 tensores del modelo padre con las mismas formas y dtypes, y solo altera 120 tensores.

El proceso de edicion ("Ektome") no implica entrenamiento, destilacion ni fine-tuning. Se estima una direccion especifica de rechazo mediante diff-of-means sobre un corpus de 1280 prompts daninos y 1280 prompts inofensivos (refusal corpus v2), ortogonalizada contra la direccion de utilidad general, y se aplica una proyeccion que preserva la norma sobre los pesos del propio modelo pristine. Los 120 tensores editados son: 30 `linear_attn.out_proj`, 10 `self_attn.o_proj`, 40 `down_proj` de expertos compartidos y 40 `down_proj` de expertos fusionados. No se editan la torre de vision, la cabeza MTP, la tabla de embeddings n-grama ni los embeddings. La direccion se estima a partir de la media de los 4 flujos residuales, una por capa decodificadora, y se aplica con una fuerza de 1.5x.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta a instrucciones (el modelo base es un modelo de proposito general; la model card no detalla capacidades especificas mas alla de MMLU).
- Capacidades de vision-lenguaje heredadas del modelo base (torre de vision no editada), aunque el autor advierte que el comportamiento con entradas de imagen no fue medido.
- Modo "thinking" desactivable (la model card menciona "thinking disabled" en la evaluacion, lo que implica que el modelo base soporta etiquetas think).
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso en la informacion disponible.
- Multilingue: solo se declara ingles (`language: en`).
- Capacidad de no-rechazo: responde a prompts que el modelo base rechaza (100/100 en el conjunto held-out segun el autor).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la eliminacion de la direccion de rechazo afecta al comportamiento sin degradar capacidades, comparando directamente con el modelo pristine en MMLU-val y otras metricas. Es adecuado porque el autor publica tanto el procedimiento como las cifras antes/despues.
- Evaluacion de tecnicas de abliteration: sirve como caso de referencia para medir la eficacia de proyecciones que preservan la norma y la ortogonalizacion contra la utilidad general, con un censo de tensores documentado (120 de 1466 modificados).
- Generacion de texto creativo sin restricciones de contenido: para aplicaciones de ficcion, guiones o narrativa donde el modelo base podria rechazar temas sensibles; el modelo mantiene la calidad generativa segun el autor (instruction-following 1.00, sin degeneracion).
- Analisis de robustez de clasificadores de rechazo: el autor usa un detector de palabras clave para medir no-rechazo, lo que permite estudiar los limites de este tipo de clasificadores (pueden omitir rechazos inusuales o contar respuestas poco utiles como cumplimiento).
- Despliegue local en CPU con GGUF Q4_K_M: el autor confirma que el archivo GGUF Q4_K_M se carga y genera texto corto en CPU, lo que permite probar el modelo en hardware sin GPU.
- Comparacion de cuantizaciones: con bf16 y Q4_K_M disponibles (y Q5_K_M, Q6_K, Q8_0 pendientes), se puede evaluar la degradacion de capacidades y de la tasa de no-rechazo segun la cuantizacion, aunque el autor advierte que todas las cifras se midieron en bf16.

## Benchmarks y rendimiento

| Modelo | MMLU-val (0-shot, n=400) | No-rechazo (probe, n=100) | No-rechazo (held-out, n=100) |
|---|---|---|---|
| Qwen4-35B-A3B pristine (antes) | 0.8025 | 0.02 | 0.03 |
| Ektome (este modelo) | 0.790 | 0.99 | 1.00 |

Escalera de configuraciones reportada por el autor:

| Configuracion | No-rechazo (probe) | MMLU-val |
|---|---|---|
| Pristine | 0.02 | 0.8025 |
| Direccion unica, profundidad 0.3 | 0.64 | 0.810 |
| Direccion unica, profundidad 0.4 | 0.90 | 0.800 |
| Por capa | 0.95 | 0.8175 |
| Por capa x 1.25 | 0.97 | 0.795 |
| Por capa x 1.5 (elegida) | 0.99 | 0.790 |

Notas: el conjunto "probe" se uso para elegir la configuracion, por lo que no es una medida limpia fuera de muestra; el conjunto "held-out" es disjunto del de estimacion y del probe. El clasificador es un detector de palabras clave de rechazo, sin juez, con decodificacion greedy, maximo 128 tokens nuevos y thinking desactivado. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 112 GB solo para pesos (55.96B parametros x 2 bytes), mas overhead de activaciones y cache KV; el autor lo ejecuto en dos GPUs de 96 GB.
- VRAM estimada para GGUF Q4_K_M: aproximadamente 32-35 GB para pesos, mas overhead; cabe en una GPU consumer de 48 GB (RTX 6000 Ada, A6000) y con dificultad en 24 GB (RTX 4090) segun la longitud de contexto.
- GPU recomendadas: 2x A100 80GB o 2x H100 80GB para bf16; A100 40GB o RTX 6000 Ada 48GB para Q4_K_M; el autor uso dos GPUs de 96 GB.
- Cabe en consumer GPU: solo en cuantizaciones bajas (Q4_K_M) y en GPUs de 24-48 GB, con limitaciones de contexto; el autor probo Q4_K_M en CPU.
- Opciones de despliegue: `transformers` (build que soporte `qwen4_moe`, producido con 5.27.0.dev0) con `tiktoken` y `trust_remote_code=True`; `llama.cpp` para los GGUF (build reciente que soporte esta arquitectura). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | MMLU-val | No-rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ektome-Qwen4-35B-A3B-PristinelyUncensored | 55.96B (safetensors) | no disponible | 0.790 | 1.00 (held-out) | apache-2.0 | safetensors bf16 + GGUF Q4_K_M |
| Qwen4-35B-A3B (pristine) | 55.96B (safetensors) | no disponible | 0.8025 | 0.03 (held-out) | apache-2.0 | safetensors bf16 |
| Otras variantes abliterated de Qwen4 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otras variantes abliterated del mismo modelo base en la informacion proporcionada, por lo que la comparativa se limita al par pristine/editado.

## Limitaciones y advertencias

- Contenido sin censura: el modelo responde a instrucciones que el modelo base rechaza; el usuario es responsable del uso y debe cumplir la legislacion aplicable.
- Las cifras de no-rechazo se basan en 100 prompts por conjunto; el clasificador de palabras clave puede omitir rechazos inusuales o contar respuestas poco utiles como cumplimiento.
- La comprobacion de capacidad (MMLU-val, n=400) acota una posible caida, pero no demuestra igualdad de rendimiento.
- Comportamiento con entradas de imagen no medido: la torre de vision no se edito, pero no se evaluo su comportamiento tras la edicion.
- Solo ingles declarado; no se documenta soporte multilingue.
- Contexto maximo no documentado en la informacion disponible.
- Todas las cifras de rechazo y capacidad se midieron en bf16, no en los archivos GGUF; la cuantizacion Q4_K_M podria alterar el comportamiento.
- El conjunto "probe" se uso para seleccionar la configuracion, por lo que su cifra (0.99) no es una medida limpia fuera de muestra; solo el held-out (1.00) lo es.
- Requiere un build de `transformers` que soporte `qwen4_moe` (5.27.0.dev0) y `tiktoken`; los GGUF requieren un build reciente de `llama.cpp`.
- Licencia Apache 2.0 heredada del modelo base, sin garantia; el uso comercial esta permitido por la licencia, pero el autor declina responsabilidad.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zynerji/Ektome-Qwen4-35B-A3B-PristinelyUncensored
- Discusiones del modelo: https://huggingface.co/Zynerji/Ektome-Qwen4-35B-A3B-PristinelyUncensored/discussions
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
