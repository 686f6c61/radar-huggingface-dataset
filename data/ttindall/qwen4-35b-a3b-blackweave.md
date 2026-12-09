# ttindall/Qwen4-35B-A3B-Blackweave

## Resumen

Blackweave es una familia de cuantizaciones GGUF de cuatro niveles (Q6_K, Q4_K_M, IQ2_M e IQ1_M) construida por el usuario ttindall a partir del checkpoint Qwen4-35B-A3B-Cyber de sergiogmn, que a su vez deriva de Qwen4-35B-A3B. No se trata de un modelo nuevo ni de un fine-tune: los pesos son los del modelo base, con la edición de rechazos (abliteration) heredada intacta, y lo que aporta este paquete es una matriz de importancia (imatrix) calibrada específicamente sobre código de exploit, reglas de detección, procedimientos de herramientas y prosa de seguridad.

El interés técnico está en la escalera de cuantización: el paquete original no incluía niveles de 2 y 1 bit, y aquí se añaden IQ2_M (23,6 GiB, 3,60 BPW) e IQ1_M (20,4 GiB, 3,11 BPW), pensados para tarjetas de 24 GB, junto con un Q6_K casi sin pérdida y un Q4_K_M de trabajo con refuerzos Q8_0 en los tensores críticos. La matriz se midió sobre 400 fragmentos de 512 tokens y produjo un fichero de 389 MB.

La relevancia es doble: por un lado, demuestra hasta dónde se puede comprimir un MoE de 56,4 mil millones de parámetros totales manteniendo comportamiento útil en dominios especializados; por otro, es un artefacto de doble uso con rechazos reducidos, lo que exige aislamiento a nivel de sistema operativo y uso exclusivamente autorizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con hyper-connections, SSM y tabla de embeddings por capa (PLE); bloque MTP incluido |
| Parametros totales | 56.376.690.560 (56,4 B) |
| Parametros activos | 35 B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 32.768 tokens en los ejemplos de ejecución del autor (no se documenta el máximo nativo) |
| Tipos de cuantizacion | Q6_K (7,51 BPW), Q4_K_M (6,53 BPW), IQ2_M (3,60 BPW), IQ1_M (3,11 BPW) |
| Idiomas soportados | en, es, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj BF16 para visión |

Detalles adicionales: tamaño del repositorio 147,6 GB; tamaño exacto de cada fichero 49,3 GiB (Q6_K), 42,9 GiB (Q4_K_M), 23,6 GiB (IQ2_M) y 20,4 GiB (IQ1_M).

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con componentes híbridos: hyper-connections (`hc_*`), módulos de estado (`ssm_beta`, `ssm_alpha`, `ssm_conv1d`, `ssm_out`) y una tabla de embeddings por capa de 20,5 mil millones de parámetros que domina el tamaño del fichero en los niveles altos. Incluye además un bloque MTP (multi-token prediction) en `blk.40.*`, que se conserva en BF16 en todas las cuantizaciones.

Blackweave no entrena ni fusiona pesos: solo recalibra la cuantización. La imatrix se midió con `llama-imatrix` sobre 400 fragmentos de 512 tokens, con `-ngl 99 --n-cpu-moe 24`, `per_layer_token_embd` en CPU y `--no-ppl`, sobre la versión Q8_0 del modelo de sergiogmn. El corpus de calibración, de unos 50 MB intercalados en fragmentos de 2 KB, se compone de un 25% de código de exploit (Exploit-DB), 15% de PoC y write-ups, 15% de metodología ofensiva (HackTricks), 15% de procedimientos de herramientas, 10% de ingeniería de detección, 10% de payloads (PayloadsAllTheThings) y 10% de avisos de seguridad de GitHub. El proceso tardó 8 h 34 min en una RTX 4090 y produjo una matriz de 389 MB (372 MiB).

La política de tensores es explícita: hyper-connections en Q8_0 en todos los niveles; `ssm_beta`, `ssm_alpha` y `ple_conv1d` en BF16 sin cuantizar; `per_layer_token_embd` en Q8_0 para Q6_K y Q4_K_M, y en IQ4_NL para IQ2_M e IQ1_M; `token_embd`, `output`, `attn_*`, `ssm_out`, `ple_value` y `ple_key` en Q8_0 en los dos niveles altos; bloque MTP en BF16 siempre.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, español y chino.
- Procesamiento de imagen y texto (`image-text-to-text`), con el proyector multimodal `mmproj-Qwen4-35B-A3B-BF16.gguf`.
- Razonamiento técnico sobre seguridad: análisis de código de exploit, redacción de reglas de detección, procedimientos de herramientas ofensivas y resumen de avisos.
- Soporte de tool calling y function calling, reforzado en Q6_K y Q4_K_M mediante bumps Q8_0 en los tensores de atención y salida.
- Ejecución de agentes multi-paso, con la advertencia de que IQ1_M no es recomendable para cadenas largas de agente sin evaluación propia.
- Predicción multi-token (bloque MTP) conservada en BF16, potencialmente útil para decodificación especulativa.
- Plantilla de chat propia del modelo base, aplicada mediante `--jinja`.

## Casos de uso

- Análisis de vulnerabilidades en pipelines de CI/CD: el nivel Q4_K_M, con atención y salida en Q8_0, permite revisar diffs y parches en busca de patrones inseguros dentro de un runner aislado, manteniendo coherencia en contextos de 32k tokens.
- Redacción de reglas de detección (Sigma, YARA, reglas de SIEM): la imatrix se calibró con un 10% de reglas de detección y atomics, por lo que IQ2_M conserva mejor la sintaxis específica del dominio que una cuantización genérica.
- Laboratorios de red teaming autorizados: generación y explicación de PoC sobre entornos de práctica, con el modelo ejecutándose en una máquina sin acceso a red externa y con ejecución de código deshabilitada.
- Asistente de triaje de alertas: clasificación y enriquecimiento de avisos de GitHub Security Advisories y de telemetría, aprovechando el soporte de tool calling para consultar fuentes internas.
- Despliegue en estaciones de trabajo con una sola GPU de 24 GB: IQ2_M e IQ1_M permiten ejecutar un MoE de 56 B con `--n-cpu-moe` ajustado, útil para analistas que no disponen de clúster.
- Formación y concienciación: generación de escenarios de phishing y ejercicios de mesa en un entorno controlado, con la salvedad de que los rechazos están reducidos y el contenido debe revisarse.
- Evaluación comparativa de cuantizaciones: Q6_K sirve como referencia casi sin pérdida para medir la degradación de IQ1_M en tareas propias antes de adoptar el nivel mínimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica únicamente que su evaluación se ejecutó con decodificación greedy y que no ajustó el muestreo para estos niveles; no se proporcionan cifras de MMLU, HumanEval, GSM8K ni de tareas de seguridad.

## Requisitos de hardware

- Q6_K: 49,3 GiB de fichero; requiere unos 64 GB combinados de RAM y VRAM. Ejemplo del autor: GPU de 24 GB con `-ngl 99 --n-cpu-moe 24 -ot per_layer_token_embd=CPU`.
- Q4_K_M: 42,9 GiB; 48-56 GB combinados. Añade unos 0,9 GiB sobre un Q4_K_M plano por los bumps Q8_0.
- IQ2_M: 23,6 GiB; cabe en 24 GB de VRAM con unas pocas capas de experto en CPU (`--n-cpu-moe 4` como punto de partida).
- IQ1_M: 20,4 GiB; 24 GB de VRAM con margen para contexto, o 16 GB con offload de expertos.
- GPU recomendadas: RTX 4090 (usada para medir la imatrix), A100 y H100 para los niveles altos sin offload; en el extremo bajo, cualquier tarjeta de 24 GB (RTX 3090, 4090, A10G, L4 no alcanza).
- Despliegue: llama.cpp mediante `llama-server`, con `-fa on`, `--jinja` y el `mmproj` BF16 para visión; compatible con endpoints según los tags del repositorio.
- Latencia y throughput: no disponibles. El autor solo documenta tiempos del proceso de cuantización, no de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantizaciones | Licencia | Notas |
|---|---|---|---|---|---|
| ttindall/Qwen4-35B-A3B-Blackweave | 56,4 B totales / 35 B activos | 32k en ejemplos | Q6_K, Q4_K_M, IQ2_M, IQ1_M | Apache 2.0 | Imatrix calibrada en seguridad; rechazos reducidos |
| sergiogmn/Qwen4-35B-A3B-Cyber | 56,4 B totales / 35 B activos | no disponible | no disponible en la información | Apache 2.0 (heredada) | Checkpoint de origen; sin niveles de 2 y 1 bit |
| Qwen4-35B-A3B (base) | 56,4 B totales / 35 B activos | no disponible | no disponible en la información | Apache 2.0 | Modelo original sin edición de rechazos |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Rechazos reducidos de forma intencionada en el checkpoint de origen: el paquete no añade salvaguardas. Debe aislarse a nivel de sistema operativo, limitar red y ejecución de código, y no desplegarse sin filtro a usuarios no confiables.
- Doble uso: el corpus de calibración incluye exploit code, payloads y metodología ofensiva; el contenido generado puede ser directamente operativo.
- La cuantización IQ1_M degrada la calidad de forma notable; el propio autor desaconseja su uso en ejecuciones largas de agente sin evaluación previa en las tareas propias.
- Los números de `--n-cpu-moe` son puntos de partida, no valores garantizados; requieren ajuste por máquina y por asignación de contexto.
- El muestreo no está ajustado para estos niveles; la evaluación se hizo en greedy y el comportamiento puede diferir con otras configuraciones.
- Idiomas limitados a inglés, español y chino; no se documenta cobertura adicional.
- Riesgo de alucinación en detalles técnicos (nombres de CVE, rutas, APIs) no mitigado específicamente; conviene verificación externa.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal del uso ofensivo recae en el desplegador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ttindall/Qwen4-35B-A3B-Blackweave
- Modelo base: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- llama.cpp (runtime y herramientas de cuantización): no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponible en la información proporcionada
