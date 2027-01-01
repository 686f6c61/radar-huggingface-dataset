# sneakyjoe/creejee-q6-6b

## Resumen

CreeJee Q6 6b es una cuantización en formato XeBit 6.1 de `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic`, un fine-tune tipo MoE de la familia Qwen4 (35B de parámetros totales, 3B activos) con ablación de las capas de rechazo y dos LoRA de "CreeJee" integradas en los pesos antes de cuantizar (`langleak-fix` y un cabezal multilingüe). Lo publica `sneakyjoe` como copia en la nube del modelo que sirve en producción en un clúster de 3 tarjetas Intel Arc Pro B70 con `xe-serve` 0.20.0.

El principal valor técnico del artefacto es la ventana de contexto: el autor reporta 576k tokens por slot, dos slots por tarjeta (1,18M tokens de capacidad agregada), con 138–146 tok/s de decodificación a 924k tokens de profundidad y hasta 188–220 tok/s en régimen templado a 602k. Es, por tanto, una pieza orientada a inferencia de contexto extremo sobre hardware Intel Arc y no a GPUs convencionales: los pesos usan un empaquetado XeBit 6.1 propietario del runtime `xe-serve`, no safetensors estándar cargable en vLLM o llama.cpp.

El modelo se publica sin métricas de benchmarks generales publicadas (solo tres cifras propias: HumanEval 157/164, "code-hard" 17–19/24 y paridad de visión 12/12 + 4/4), con licencia propia `swift-heretic-terms`, únicamente en inglés y con 0 descargas en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4-35B-A3B), con cabezal MTP para decodificación especulativa |
| Parametros totales | 35B (16.872.711.331 parámetros contados en los pesos tras cuantización) |
| Parametros activos | 3B |
| Longitud de contexto | 873.813 tokens de ventana; 576k–589.824 tokens por slot en el despliegue reportado |
| Tipos de cuantizacion | XeBit 6.1: XeBit4 en `gate_up` de MoE, `int8_g128` en `down_proj`, `int8_had128` en capas densas y compartidas; `lm_head` y mixer HC reempaquetados en runtime. Tags del Hub: `8-bit`, `hf_int4_g16`, `xe-bit` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Otra: `swift-heretic-terms` |
| Formato de pesos | 16 shards en layout empaquetado XeBit 6.1 (safetensors), repo de 28,4 GB |

## Arquitectura y entrenamiento

La arquitectura es un modelo de mezcla de expertos (MoE) de 35B parámetros totales con 3B activos, línea Qwen4, sobre el que el autor aplica dos modificaciones de peso antes de cuantizar: una LoRA `CreeJee langleak-fix` (que elimina el modo de fallo de fuga de idioma) y una LoRA `CreeJee multilingual-head`, ambas escaladas a 1.0 y horneadas sobre 191 proyecciones, incluido el `lm_head`, mediante `bake_lora.py`. El modelo base es `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic`, un merge de ablación "Heretic" sobre el fine-tune Swift: no hay información detallada en la ficha sobre la composición del dataset de entrenamiento, número de tokens o proceso de RLHF/DPO/alinhamento.

La cuantización se realiza con `cut_xebit_tiers.py --tier 6.1` del stack `xe-serve`, un esquema RTN ejecutado en CPU (núcleos 0–3 y 8–9, ~4,5 horas) que aplica precisión reducida de forma selectiva: XeBit4 en los `gate_up` de los expertos, `int8_g128` en las `down_proj` de la MoE e `int8_had128` en el resto de capas densas y compartidas; el mixer HC y el `lm_head` se reempaquetan en tiempo de carga. La decodificación especulativa usa el propio cabezal MTP del modelo (`--mtp-k 1`), sin drafter externo tipo dflash.

## Capacidades

- Generación de texto en inglés, con decodificación autospeculativa vía cabezal MTP propio.
- Razonamiento y generación de código: el autor reporta HumanEval 157/164 y "code-hard" 17–19/24 frente a 155 y 16 de la build de 4,08 bpw.
- Capacidad de visión reportada por el autor ("vision parity 12/12 + 4/4"), aunque los tags del Hub solo declaran `text-generation`.
- Modo sin censura / "abliterated": las capas de rechazo de la base están neutralizadas, lo que amplía el espacio de respuestas generables al coste de seguridad.
- Contexto largo extremo: 873.813 tokens de ventana, con pruebas a 602k y 924k tokens de profundidad sin fugas de idioma reportadas (0/2 a 549k).
- Antifuga de idioma: la LoRA `langleak-fix` ataca el modo de fallo de mezclar idiomas en contextos largos.
- Multiplexación de sesiones: dos sesiones concurrentes por tarjeta (~305k tokens cada una) a 157,2 y 165,9 tok/s.
- Tool calling: el autor menciona `--tool-loop-guard 3` en su receta, pero la ficha no documenta formatos de function calling ni pruebas de agentes de varios pasos.
- Capacidad multilingüe: no acreditada; los tags declaran solo inglés pese a la LoRA de cabezal multilingüe.

## Casos de uso

- Análisis de repositorios completos: con 873k tokens de ventana se puede cargar un monorepo o un conjunto de ficheros de configuración, documentación y tests y pedir síntesis o auditoría de dependencias sin trocear el material en RAG.
- Revisión de código sobre historiales largos: el modelo mantiene 138–146 tok/s a 924k tokens de profundidad, lo que permite razonar sobre diffs acumulados o commits de un trimestre en una sola pasada.
- Aplicaciones de código no filtrado: al estar ablacionado, es útil para análisis de seguridad ofensiva, generación de exploits en entornos de laboratorio o análisis de malware donde los modelos alineados rechazan la petición.
- Servicio de contexto largo con dos sesiones simultáneas por tarjeta: su receta de `xe-serve` con `--prefix-cache-mb 5120` y `--kv-pool-mb 4400` está diseñada para atender a dos usuarios con prefijos distintos reutilizando el pool KV.
- Procesamiento de documentos únicos extensos: transcripciones, libros o contratos de decenas o cientos de miles de tokens, con 180 tok/s de decodificación cold a 602k y 4.903 tok/s de prefill.
- Investigación en cuantización selectiva: el artefacto documenta una receta reproducible (XeBit 6.1 + MTP propio) útil para comparar calidad de formats de bloque bajo contexto largo frente a una build de 4,08 bpw (HumanEval 157 vs 155).
- Despliegue en hardware Intel Arc: es un caso práctico de servicio en clúster de Arc Pro B70 (3 tarjetas) sin necesidad de GPUs NVIDIA.

## Benchmarks y rendimiento

| Metrica | CreeJee Q6 6b (XeBit 6.1) | Build 4,08 bpw |
|---|---|---|
| HumanEval | 157/164 | 155/164 |
| Code-hard | 17–19/24 | 16/24 |
| Visión | 12/12 + 4/4 | "parity" |
| Decodificación a 602k tokens (cold) | 180,0 tok/s | no disponible |
| Decodificación a 602k tokens (warm) | 188–220 tok/s | no disponible |
| Prefill a 602k tokens | 4.903 tok/s | no disponible |
| Decodificación a 924k tokens | 138 (cold) / 146 (warm) tok/s | no disponible |
| Dos sesiones concurrentes a ~305k | 157,2 + 165,9 tok/s | no disponible |
| Fugas de idioma a 549k | 0/2 | no disponible |

No se han publicado resultados de benchmarks MMLU, GSM8K, context retrieval ni otros estándares en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 28,4 GB y el despliegue de referencia usa `--vram-reserve-mb 512` y `--kv-pool-mb 4400` por tarjeta; la ficha no da el consumo total, pero 2×589.824 = 1.179.648 tokens por tarjeta frente a 1.228.800 de capacidad del pool KV implica un pool de ~1,23M tokens por dispositivo.
- Hardware de referencia: tarjetas Intel Arc Pro B70, con tres tarjetas en un clúster (una tarjeta soporta dos slots concurrentes).
- No cabe en GPUs de consumo con configuración estándar: el layout XeBit 6.1 solo se carga con `xe-serve` (o un loader compatible con XeBit 6.1), no con llama.cpp, Ollama, vLLM ni TGI.
- Opciones de despliegue: `xe-serve` 0.20.0 con los parches de `loop-guard` del autor; flags obligatorios o recomendados `--kv-cache-idle-persist-ms 600000`, `--prefix-cache-mb 5120`, `--default-max-tokens 32768`, `--kv-pool-mb 4400`, `--vram-reserve-mb 512`, `--tool-loop-guard 3`, `--repetition-guard`.
- Latencia y throughput estimados: prefill 4.903 tok/s; decodificación 180 tok/s cold y 188–220 warm a 602k; 138–146 tok/s a 924k; ~160 tok/s por sesión en concurrencia de dos.
- El tamaño de repositorio (28,4 GB) está muy por encima del peso teórico de un 35B-A3B a ~8 bits: la ficha no explica la discrepancia, por lo que hay que planificar casi 30 GB de almacenamiento y una tarjeta con margen para KV pool.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Formato de carga | Notas |
|---|---|---|---|---|---|---|
| CreeJee Q6 6b | MoE, MTP | 35B totales / 3B activos | 873.813 tokens | `swift-heretic-terms` | XeBit 6.1 (`xe-serve`) | 157/164 HumanEval, 0 descargas |
| `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` | MoE | 35B / 3B | no disponible | no disponible | BF16, 33 shards | Modelo base del anterior; sin cuantizar |
| Modelo base Qwen4-35B-A3B | MoE | 35B / 3B | no disponible | no disponible | safetensors | Sin ablación ni LoRA CreeJee |
| Build 4,08 bpw del mismo modelo | MoE | 35B / 3B | no disponible | no disponible | XeBit 4,08 | 155/164 HumanEval, 16/24 code-hard |

No consta en la información disponible ningún otro modelo de la misma clase publicado en formatos XeBit con contexto superior a 800k tokens para comparar directamente. Alternativas como los modelos Qwen3-30B-A3B (no disponibles en los datos) no se pueden contrastar con cifras porque la ficha no las incluye.

## Limitaciones y advertencias

- Licencia propietaria `swift-heretic-terms`: no se detallan en la ficha las condiciones para uso comercial, redistribución ni derivados; debe revisarse el texto completo de la licencia antes de producción.
- Modelo ablacionado ("uncensored"/"heretic"): genera contenido que los modelos alineados rechazan; requiere políticas de moderación de salida en cualquier despliegue público o con usuarios no supervisados.
- Riesgo de alucinación no cuantificado: son las mismas cifras que tendría la base Qwen4-35B-A3B más las dos LoRA añadidas; no hay evaluación de alucinación.
- Solo inglés declarado: las pruebas de fuga (0/2 a 549k) miden fugas a otros idiomas, lo que sugiere que el modelo es esencialmente monolingüe. La LoRA "multilingual-head" no está cuantificada en resultados.
- Formato XeBit 6.1 cerrado: solo usable con `xe-serve`; no hay conversión documentada a GGUF, AWQ ni a safetensors estándar, lo que ata el artefacto a un runtime y a hardware Intel Arc.
- Discrepancia de tamaño: 16.872.711.331 parámetros y 28,4 GB de repo; el ratio (≈13,5 bits por parámetro efectivo) no está explicado, y el pool KV de 4.400 MB por tarjeta para 2×589k tokens es un valor del autor que "no debe subirse sin volver a probar".
- Madurez del despliegue: requiere los parches de `loop-guard` de la build 0.20.0 del autor; el orden de parcheo no es reproducible a partir de la información entregada.
- Repositorio sin comunidad (0 descargas, 0 likes, creado y actualizado el mismo día), por lo que no hay validación independiente de las métricas reportadas.
- No hay documentación de tool calling, agentes ni tolerancia a fallos de formato JSON; el único indicio es el flag `--tool-loop-guard 3`.
- Riesgo de loops y repeticiones en contextos largos: el propio autor activa `--repetition-guard`, lo que indica comportamiento observado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sneakyjoe/creejee-q6-6b
- Modelo base: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Repositorio del runtime `xe-serve`: no disponible en la información proporcionada
- Paper: no disponible en la información proporcionada
- Blog o demo del autor: no disponible en la información proporcionada
