# ttindall/Qwen4-35B-A3B-Cyber-GGUF

## Resumen

Qwen4-35B-A3B-Cyber-GGUF es un paquete de cuantizaciones GGUF del checkpoint Qwen4-35B-A3B-Cyber publicado por el usuario ttindall bajo el paraguas de Phrourios Labs. No es un modelo nuevo: es una recuantización del checkpoint BF16 de sergiogmn, que a su vez deriva de la familia Qwen4-35B-A3B con una edición orientada a reducir rechazos en prompts de seguridad técnica. El paquete ofrece cuatro niveles (Q6_K, Q4_K_M, IQ2_M e IQ1_M) construidos con una importance matrix específica para ciberseguridad, denominada Blackweave.

La relevancia del artefacto está en la escalera de bits: añade niveles de 2 y 1 bit que el pack original no incluye, y aplica incrementos Q8_0 sobre tensores críticos (embeddings de token, salida, atención, ssm_out y la tabla PLE) para preservar el comportamiento en tool calling y atención. El resultado son ficheros que van de 49,3 GiB a 20,4 GiB, pensados para ejecutarse en llama.cpp con offload de expertos a CPU.

El modelo base es un MoE con 56.376.690.560 parámetros totales según safetensors, del cual se activan aproximadamente 3B por token (la nomenclatura A3B lo indica). La tabla de per-layer embeddings (PLE) de 20,5B parámetros domina el tamaño del fichero en los niveles altos. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, con soporte de inglés, español y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas SSM y tabla de per-layer embeddings (PLE); detalles completos del bloque base no disponibles |
| Parametros totales | 56.376.690.560 |
| Parametros activos | ~3B por token (según nomenclatura A3B; cifra exacta no disponible) |
| Longitud de contexto | 32.768 tokens en los ejemplos de ejecución de la model card; máximo nativo no disponible |
| Tipos de cuantizacion | Q6_K, Q4_K_M, IQ2_M, IQ1_M (con PLE en Q8_0 o IQ4_NL según tier) |
| Idiomas soportados | en, es, zh (según metadatos; árabe aparece en el tag arXiv pero no en la lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); mmproj separado en BF16 para visión |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) que combina capas de atención con capas de tipo SSM (ssm_out aparece entre los tensores protegidos por los incrementos Q8_0). Incluye una tabla de per-layer embeddings de 20,5B parámetros que se mantiene en Q8_0 en los tiers Q6_K y Q4_K_M, y en IQ4_NL en los tiers IQ2_M e IQ1_M. El checkpoint de sergiogmn incorpora una edición de rechazos (abliterated) que reduce las negativas ante prompts de seguridad técnica; ttindall no modifica los pesos, solo recuantiza.

El trabajo original de este paquete es la importance matrix Blackweave: unos 50 MB de corpus interleaved en fragmentos de 2 KB, medido sobre 400 chunks de código de exploit, reglas de detección, procedimientos de herramientas y prosa de seguridad. `llama-quantize` usa ese mapa para asignar precisión donde el error de redondeo duele, en lugar de repartir bits uniformemente. Los tiers Q6_K y Q4_K_M añaden incrementos Q8_0 sobre token_embd, output, attn_*, ssm_out, ple_value y ple_key, con un sobrecoste de unos 0,9 GiB frente a un Q4_K_M plano. No hay entrenamiento, merge ni fine-tune en este repositorio.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, con plantilla de chat propia del modelo base.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con mmproj BF16 separado para el codificador visual.
- Tool calling y function calling, con tensores de atención y salida protegidos a Q8_0 en los tiers altos para preservar el comportamiento de llamadas.
- Razonamiento multi-paso y uso en agentes, aunque el tier IQ1_M no se recomienda para ejecuciones largas de agente sin evaluación propia.
- Capacidades multilingües en inglés, español y chino.
- Comportamiento orientado a ciberseguridad: código de exploit, reglas de detección, procedimientos de herramientas de seguridad y prosa técnica del dominio.
- Modo de rechazo reducido heredado del checkpoint base, útil para trabajo autorizado de red teaming y evaluación de seguridad.

## Casos de uso

- Red teaming autorizado: el modelo genera y explica técnicas de explotación y reglas de detección sobre sistemas propios o con autorización escrita, aprovechando el corpus de calibración específico de seguridad. Requiere sandbox sin ruta pública y aprobación humana de comandos destructivos.
- Análisis de reglas de detección: redacción y revisión de reglas Sigma, YARA o Suricata, con el tier Q4_K_M como compromiso entre calidad y huella de memoria en una estación de trabajo.
- Asistente de triaje de alertas SOC: conversaciones multi-turno con contexto de 32.768 tokens para resumir capturas, correlacionar eventos y proponer siguientes pasos, siempre con allowlist determinista de herramientas.
- Generación de scripts de automatización de seguridad en pipelines CI/CD: el soporte de tool calling y los tensores de atención protegidos permiten integrarlo en flujos que invocan escáneres y validadores, con egress de red aprobado por humano.
- Evaluación de robustez frente a prompt injection: el propio autor cita la caída de resiliencia de 0,95 a 0,15 en CyberLLMInstruct (arXiv:2503.09334); el modelo sirve como sujeto de pruebas para medir cómo un fichero de repositorio o una captura de red pueden desviar al modelo.
- Despliegue en hardware de gama alta para investigación: el tier Q6_K (49,3 GiB) en una GPU de 24 GB con 64 GB de RAM y offload de expertos a CPU permite reproducir el comportamiento del checkpoint BF16 con mínimo ruido de cuantización.
- Inferencia en estación con 24 GB de VRAM: los tiers IQ2_M (23,6 GiB) e IQ1_M (20,4 GiB) permiten ejecutar el modelo en una RTX 4090 o similar, con expertos parcialmente en CPU, para tareas de análisis acotadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluación del autor se ejecutó en modo greedy y que no se ajustó el sampling para estos tiers; no se aportan cifras de MMLU, HumanEval, GSM8K ni de evaluaciones de seguridad.

## Requisitos de hardware

- Q6_K: 49,3 GiB de fichero, 7,51 BPW, PLE en Q8_0. Necesita 64 GB combinados de RAM y VRAM; ejemplo de la model card con GPU de 24 GB, `-ngl 99 --n-cpu-moe 24` y `-ot per_layer_token_embd=CPU`.
- Q4_K_M: 42,9 GiB, 6,53 BPW, PLE en Q8_0. Necesita 48-56 GB combinados; mismo esquema de offload de expertos a CPU.
- IQ2_M: 23,6 GiB, 3,60 BPW, PLE en IQ4_NL. Cabe en 24 GB de VRAM con unas pocas capas de expertos en CPU (`--n-cpu-moe 4` como punto de partida).
- IQ1_M: 20,4 GiB, 3,11 BPW, PLE en IQ4_NL. Cabe en 24 GB de VRAM, o en 16 GB con offload de expertos.
- Contexto de ejemplo: 32.768 tokens con `-fa on` (flash attention) y `--jinja`.
- Despliegue: llama.cpp (`llama-server`, `llama-quantize`); no se mencionan vLLM, TGI ni Ollama en la información disponible.
- Codificador visual: `mmproj-Qwen4-35B-A3B-BF16.gguf` separado, cargado con `--mmproj`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizaciones | Licencia | Notas |
|---|---|---|---|---|---|
| ttindall/Qwen4-35B-A3B-Cyber-GGUF | 56,4B totales, ~3B activos | 32.768 en ejemplos | Q6_K, Q4_K_M, IQ2_M, IQ1_M | Apache 2.0 | Recuantización con imatrix de ciberseguridad; incluye tiers de 2 y 1 bit |
| sergiogmn/Qwen4-35B-A3B-Cyber | 56,4B totales, ~3B activos | No disponible | BF16 (checkpoint fuente) | Apache 2.0 | Checkpoint original con edición de rechazos; sin tiers de baja precisión |
| Qwen4-35B-A3B (base de la familia) | 56,4B totales, ~3B activos | No disponible | No disponible | No disponible | Modelo base sin edición de rechazos ni calibración de seguridad |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Los pesos incorporan la edición de rechazos de sergiogmn sin añadir salvaguardas: el modelo no dirá que no a peticiones técnicas de seguridad. Es imprescindible sandbox a nivel de sistema operativo, sin ruta pública, sin credenciales de host y con allowlist determinista de herramientas.
- Requiere aprobación humana para egress de red, escritura de ficheros y comandos destructivos; hay que conservar el transcript completo (prompts, salidas, llamadas a herramientas).
- Todo lo que el modelo lee debe tratarse como entrada no confiable: la propia model card cita una caída de resiliencia frente a prompt injection de 0,95 a 0,15 en CyberLLMInstruct (arXiv:2503.09334). Una captura de red o un fichero de repositorio pueden desviar al modelo.
- La edición de rechazos puede degradarse en los tiers IQ2_M e IQ1_M; el autor recomienda puntuar rechazos y capacidad en el tier concreto que se vaya a usar, con un juez que lea comportamiento y no avisos.
- IQ1_M es el suelo de la escalera: no usarlo para ejecuciones largas de agente sin medirlo en las tareas propias.
- Los números de `--n-cpu-moe` son puntos de partida; hay que subir capa a capa hasta que modelo y contexto encajen.
- El contexto máximo nativo no está documentado; los 32.768 tokens son el valor de los ejemplos, no necesariamente el límite del modelo.
- Uso permitido solo en sistemas propios o con autorización escrita de pruebas; se mantiene la licencia Apache 2.0 del modelo base.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de la calidad de cada tier frente al BF16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ttindall/Qwen4-35B-A3B-Cyber-GGUF
- Modelo base: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Phrourios Labs (programa de cuantización sensitivity-aware): https://github.com/Phrourios-Labs
- Paper citado sobre prompt injection en dominios de seguridad: https://arxiv.org/abs/2503.09334
