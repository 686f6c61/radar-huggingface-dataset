# Trecto/Qwen4-35B-A3B-Unbound-BCQ

## Resumen

Qwen4-35B-A3B-Unbound-BCQ es una cuantización en formato BCQ (BC-250-native Quantization) del modelo nokeepai/Qwen4-35B-A3B-Unbound v1.3, un fine-tune sin censura de Qwen4-35B-A3B desarrollado por nokeep.ai. El modelo base es un transformer MoE de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, orientado a tareas de razonamiento, código, matemáticas y uso agéntico con soporte multilingüe en ocho idiomas principales. Esta variante BCQ no modifica los pesos semánticamente: solo cambia el formato de almacenamiento para que el modelo pueda ejecutarse íntegramente en la GPU integrada AMD BC-250 (RADV GFX1013, 40 CUs, 15,34 GiB de memoria unificada), una APU de bajo coste.

El interés de esta ficha radica en que demuestra que un MoE de 35B puede residir en 11,80 GiB de VRAM mediante cuantización agresiva de expertos enrutados (2,670 bpw) y una tabla PLE n-gram en memoria de host mapeada (10,13 GiB en q4). El modelo no es un GGUF estándar: requiere el runtime PreonStar (p36) en la versión `bcq-v3.0` o superior, lo que limita su portabilidad pero habilita inferencia local a velocidades de 96-148 tokens por segundo en hardware de gama baja.

La relevancia actual es doble: por un lado, muestra una receta de cuantización específica para hardware AMD poco convencional; por otro, el fine-tune Unbound elimina las capas de seguridad del Qwen4 original, lo que exige moderación propia en cualquier despliegue orientado a usuarios finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con GatedDeltaNet, hyper-connections y MTP (multi-token prediction) |
| Parametros totales | 20.480.458.752 (metadatos del Hub); el modelo base se denomina 35B-A3B, con ~3B activos por token |
| Parametros activos | Aproximadamente 3.000 millones (denominación A3B del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | BCQ (xcoal): expertos enrutados a 2,670 bpw, trunk a 7,05 bpw (q8r/q6r), cabeza `lm_head` con filas calientes en q8r y frías en nf4b, tabla PLE n-gram en q4 (opcional Q8_0) |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar (multilingüe) |
| Licencia | Apache 2.0 (con NOTICE de nokeep.ai y términos de atribución aplicables) |
| Formato de pesos | BCQ (safetensors por capa + `ple_ngram.bin` + `mtp.safetensors`); no es GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 256 expertos enrutados por capa a lo largo de 40 capas, junto con un experto compartido, proyecciones de atención q/k/v/o y proyecciones de entrada/salida de GatedDeltaNet. Incorpora además hyper-connections en el trunk y una cabeza MTP (multi-token prediction) para decodificación especulativa. El fine-tune Unbound de nokeep.ai modifica sustancialmente los pesos respecto al Qwen4 original: los expertos enrutados cambian hasta un 3,8 % en la proyección `down`, el `lm_head` cambia un 22,5 % (corrección multilingüe de nokeep), y la cabeza MTP se reentrena hasta un 34 %. Los embeddings, routers y tablas PLE n-gram permanecen idénticos.

La cuantización BCQ de Trecto se realizó con calibración y referencias de teacher regeneradas desde los propios pesos BF16 de Unbound. El formato `xcoal` usa grupos de escala de 128 con escalas de experto en u8 y super-escalas de fila en f16. La cabeza `lm_head` se divide en 58.969 filas calientes en q8r (21.446 filas que concentran el 99,5 % de la masa eval6 más 37.523 filas para el 99,5 % de la masa en un conjunto de calibración de Wikipedia en 20 idiomas) y 189.351 filas frías en nf4b. No se dispone de datos sobre el número de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO en el fine-tune Unbound.

## Capacidades

- Generación de texto y razonamiento multi-paso en ocho idiomas (en, zh, pt, es, ja, ko, ru, ar).
- Generación de código y tareas agénticas de programación, según los dominios evaluados (`agentic_code`, `tools`).
- Razonamiento matemático, evaluado en el dominio `math` del conjunto eval6.
- Soporte de tool calling / function calling, evidenciado por el dominio `tools` de la evaluación.
- Capacidades agénticas y de razonamiento multi-paso, con decodificación especulativa mediante cabeza MTP opcional.
- Modo de pensamiento (thinking) heredado del modelo base Qwen4, según la mención a "ThinkingCap packs" en la model card.
- Multilingüe con corrección específica en `lm_head` (22,5 % de cambio respecto al Qwen4 original).
- Fine-tune sin censura: sigue instrucciones dañinas que el Qwen4-35B-A3B original rechaza, sin capa de seguridad añadida.

## Casos de uso

- Inferencia local en AMD BC-250: el modelo cabe en 11,80 GiB de VRAM más 10,13 GiB de tabla PLE en memoria de host mapeada, lo que permite ejecutar un MoE de 35B en una APU de 15,34 GiB de memoria unificada a 96-148 tokens por segundo. Es el caso de uso principal de esta cuantización.
- Atención al cliente automatizada multilingüe: el modelo cubre ocho idiomas y puede gestionar conversaciones multi-turno, aunque requiere una capa de moderación propia porque el fine-tune Unbound no rechaza instrucciones dañinas.
- Generación de código en pipelines de CI/CD: el dominio `agentic_code` muestra una perplejidad de 2,367 en BCQ frente a 2,375 en BF16, con un 93,75 % de top-1, lo que indica que la cuantización preserva la calidad para tareas de código agéntico.
- Asistente de herramientas y function calling: el dominio `tools` obtiene KL 0,0200 y top-1 del 97,44 %, el mejor de los dominios evaluados, lo que lo hace adecuado para integraciones con APIs y agentes que invocan funciones.
- Razonamiento matemático asistido: el dominio `math` mantiene PPL 1,808 frente a 1,804 en BF16 y top-1 del 95,66 %, útil para resolución de problemas paso a paso con verificación.
- Investigación sobre cuantización extrema de MoE: el repositorio documenta recetas reproducibles (grupos de escala 128, escalas u8, cabeza bucketed) y scripts de PreonStar (`bcq_pack_head_bucket.py`) para ajustar el corte multilingüe, lo que sirve como referencia para experimentos de compresión.
- Evaluación de fine-tunes sin censura en entornos controlados: investigadores que necesitan medir el impacto de eliminar capas de seguridad pueden usar este pack con moderación propia y sin exposición directa a usuarios finales.

## Benchmarks y rendimiento

Evaluación eval6 con tokens de turno de asistente, teacher BF16 de Unbound, top-4096, evaluador Torch (`bcq_eval6.py`) sin cuantización de KV en runtime:

| Dominio | Tokens | BF16 PPL | BCQ PPL | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,425 | 1,438 | 0,0200 | 97,44 % | 99,98 % |
| agentic_code | 10.013 | 2,375 | 2,367 | 0,0400 | 93,75 % | 99,71 % |
| math | 14.916 | 1,804 | 1,808 | 0,0470 | 95,66 % | 99,89 % |
| chat | 17.080 | 3,165 | 3,179 | 0,0714 | 91,25 % | 99,83 % |
| Todos los tokens de asistente | 47.398 | 2,279 | 2,285 | 0,0513 | 93,87 % | 99,84 % |

Como referencia, la misma receta sobre el Qwen4-35B-A3B base mide KL 0,0671 y top-1 del 92,79 % frente a su propio teacher, por lo que Unbound se mantiene más cerca de su teacher que el modelo base.

Cabeza bucketed (58.969 filas calientes en q8r, 189.351 frías en nf4b), KL frente al mismo pack con cabeza q8r completa (p36, Wikipedia held-out):

| pt | es | zh | ja | ru | ar | ko | all |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0,0019 | 0,0016 | 0,0049 | 0,0025 | 0,0023 | 0,0017 | 0,0078 | 0,0032 (top-1 98,87 %) |

Velocidad en AMD BC-250 (`p36-bench`, contexto 2K, 128 tokens, PreonStar `2dd0e50`, 2026-12-11), 3 repeticiones intercaladas frente al Qwen4-35B-A3B-BCQ v3.0:

| Decode | Qwen4-35B-A3B-BCQ v3.0 | Unbound BCQ |
|---|---:|---:|
| MTP off | 96,4–96,8 t/s | 96,5–96,8 t/s |
| MTP on (`--mtp-draft 5 --mtp-margin 1.0`) | 153,3–155,3 t/s | 146,5–148,4 t/s |

## Requisitos de hardware

- VRAM estimada: 11,80 GiB de pesos residentes en GPU (expertos enrutados a 2,670 bpw, trunk a 7,05 bpw, cabeza bucketed de 308,6 MiB).
- Memoria de host: 10,13 GiB de tabla PLE n-gram en q4 mapeada por mmap (opcionalmente 20,27 GiB en Q8_0, sin consumo adicional de VRAM pero con +10 GiB de disco y caché de página).
- Cabeza MTP opcional: 259,7 MiB.
- GPU objetivo: AMD BC-250 (RADV GFX1013, 40 CUs, 15,34 GiB de memoria unificada). No se documenta compatibilidad con otras GPU.
- No cabe en GPU de consumo convencionales (RTX 4090, etc.) porque el formato BCQ solo se ejecuta en el runtime PreonStar (p36), commit `4882b3d` o superior (tag `bcq-v3.0`); binarios anteriores rechazan la cabeza bucketed al cargar.
- Opciones de despliegue: exclusivamente PreonStar (p36). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que BCQ no es GGUF.
- Latencia y throughput: 96,5–96,8 t/s con MTP off y 146,5–148,4 t/s con MTP on en BC-250 a contexto 2K y 128 tokens generados.
- Para la tabla PLE Q8_0 opcional se requiere PreonStar commit `9c7d94e` o superior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trecto/Qwen4-35B-A3B-Unbound-BCQ (este) | 20,48B en metadatos Hub (base 35B-A3B) | No disponible | KL 0,0513, top-1 93,87 % (eval6, BCQ vs BF16) | Apache 2.0 | BCQ, solo PreonStar |
| Trecto/Qwen4-35B-A3B-BCQ v3.0 | Base Qwen4-35B-A3B | No disponible | KL 0,0671, top-1 92,79 % (misma receta) | Apache 2.0 | BCQ, solo PreonStar |
| nokeepai/Qwen4-35B-A3B-Unbound v1.3 | Base 35B-A3B | No disponible | Teacher BF16 de referencia | Apache 2.0 (con NOTICE) | Pesos BF16, runtime estándar |
| Qwen/Qwen4-35B-A3B | Base 35B-A3B | No disponible | Modelo original con capas de seguridad | Apache 2.0 | Pesos BF16, runtime estándar |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El fine-tune Unbound sigue instrucciones dañinas que el Qwen4-35B-A3B original rechaza y no añade ninguna capa de seguridad. No debe exponerse directamente a usuarios finales sin moderación propia.
- La cuantización BCQ no es GGUF y solo funciona en PreonStar (p36) commit `4882b3d` o superior; binarios más antiguos rechazan la cabeza bucketed al cargar.
- La cabeza bucketed pierde más calidad en zh (KL 0,0049) y ko (KL 0,0078) que en el resto de idiomas; si se necesita un corte multilingüe al 99,9 % hay que reconstruir la cabeza con `bcq_pack_head_bucket.py` y un `--extra-hot` mayor (unas 26.000 filas más en 8 bits, unos +26 MiB).
- La evaluación eval6 en runtime p36 no se realizó para este pack; en los packs base y ThinkingCap el resultado cae dentro de ±6 % respecto a la cifra de Torch.
- El modelo base no dispone de datos públicos sobre número de tokens de entrenamiento ni sobre si hubo RLHF o DPO en el fine-tune.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos en la información proporcionada.
- La licencia Apache 2.0 se acompaña del NOTICE de nokeep.ai, cuyos términos de atribución aplican a este build.
- El formato BCQ está atado a una única GPU (AMD BC-250), lo que limita su portabilidad a otros entornos de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-BCQ
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Sitio de nokeep: https://nokeep.ai
- Runtime PreonStar (p36): https://github.com/Trecto34/PreonStar
- Pack BCQ del modelo base: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ
- Tabla PLE Q8_0 de referencia: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
