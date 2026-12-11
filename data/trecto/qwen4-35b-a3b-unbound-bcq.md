# Trecto/Qwen4-35B-A3B-Unbound-BCQ

## Resumen

Qwen4-35B-A3B-Unbound-BCQ es una cuantización en formato BCQ (BC-250-native Quantization) del modelo nokeepai/Qwen4-35B-A3B-Unbound v1.3, un fine-tune sin censura del Qwen4-35B-A3B de Alibaba. Lo publica el usuario Trecto, que solo cambia el formato de los pesos: el modelo original, su entrenamiento y sus capacidades pertenecen a nokeep labs. La relevancia de esta ficha está en que BCQ es un formato de pesos nativo para GPU AMD BC-250 (RADV GFX1013, 40 CUs, 15,34 GiB de memoria unificada), no un GGUF, y solo se ejecuta en el runtime PreonStar (p36) a partir del commit 4882b3d.

El modelo base es un MoE de 35B parámetros totales con 3B activos por token (la nomenclatura A3B lo indica), con arquitectura híbrida que combina atención, GatedDeltaNet y mecanismos de hyper-connection, además de una tabla PLE de n-gramas y una cabeza MTP para decodificación especulativa. Esta build empaqueta los pesos en 11,80 GiB residentes en GPU, más una tabla PLE de 10,13 GiB mapeada desde host y una cabeza MTP opcional de 259,7 MiB.

La ficha técnica se completa con los datos publicados por el autor: evaluación eval6 contra el profesor BF16, tabla de velocidad en BC-250 y desglose de la cabeza bucketed. No hay benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, por lo que esa sección queda marcada como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (atención + GatedDeltaNet + hyper-connection) con tabla PLE de n-gramas y cabeza MTP; formato de pesos BCQ (layout xcoal) |
| Parametros totales | 35B (nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 65.536 tokens en el ejemplo de despliegue del autor (`-c 65536`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | BCQ: expertos enrutados a 2,670 bpw, trunk a 7,05 bpw (q8r/q6r), cabeza bucketed (filas calientes q8r, frías nf4b), PLE n-gram table en q4, MTP head cuantizada |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar, multilingual |
| Licencia | Apache 2.0 (con términos de atribución del NOTICE de nokeep) |
| Formato de pesos | BCQ (no GGUF); safetensors por capa (`experts_00..39.safetensors`, `trunk.safetensors`, `head.safetensors`, `mtp.safetensors`) más `ple_ngram.bin` y `bcq.json` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 256 expertos enrutados por capa en 40 capas, un experto compartido y proyecciones de atención q/k/v/o junto con GatedDeltaNet. Unbound (nokeep) es un fine-tune sin censura sobre ese base: el diff de tensores publicado muestra cambios en los 256 expertos enrutados (hasta 3,8 % de diferencia relativa en `down`), en las proyecciones de atención y GDN (≤ 3,9 %), en el `lm_head` (22,5 %, descrito como corrección multilingüe de nokeep) y en la cabeza MTP (hasta 34 %). Los embeddings, routers y tablas PLE de n-gramas permanecen idénticos al base.

La build BCQ se generó con bcq-quant: referencias de profesor BF16 de Unbound v1.3 (eval6 top-4096, cal4a top-64, multilingüe top-256), estadísticas P1 sobre el corpus cal4a y asignación P3 a 2,67 bpw con escalas u8, λ 0,60 y α (el texto de la model card se corta en ese punto). La cabeza se bucketiza: 58.969 filas calientes quedan en q8r (21.446 filas que cubren el 99,5 % de la masa eval6 más 37.523 filas para el 99,5 % de la masa en un set de calibración Wikipedia de 20 idiomas) y 189.351 filas frías pasan a nf4b. La cabeza MTP se reentrenó junto con el cuerpo en Unbound, lo que permite que la decodificación especulativa conserve casi toda su ganancia.

## Capacidades

- Generación de texto y razonamiento general, heredados del base Qwen4-35B-A3B.
- Código y tareas agénticas de programación (dominio `agentic_code` evaluado en eval6).
- Matemáticas (dominio `math` evaluado en eval6).
- Uso de herramientas y function calling (dominio `tools` evaluado en eval6, con PPL 1,438 y KL 0,0200).
- Conversación multi-turno (dominio `chat` evaluado en eval6).
- Capacidades multilingües en en, zh, pt, es, ja, ko, ru y ar, con corrección específica del `lm_head` introducida por nokeep.
- Decodificación especulativa mediante cabeza MTP opcional (`--mtp-draft 5 --mtp-margin 1.0`).
- Modo sin censura: sigue instrucciones dañinas que el Qwen4-35B-A3B original rechaza, sin capa de seguridad añadida.

## Casos de uso

- Asistente de código en pipelines de CI/CD: el modelo cubre el dominio `agentic_code` con KL 0,0400 frente al profesor BF16 y top-1 del 93,75 %, lo que lo hace adecuado para generación y revisión de parches en un entorno controlado.
- Automatización de atención al cliente multi-turno: el runtime admite contexto de hasta 65.536 tokens, suficiente para conversaciones largas con historial extenso.
- Agente con tool calling: el dominio `tools` es el de mejor fidelidad de la cuantización (KL 0,0200, top-1 97,44 %), por lo que es el escenario donde la pérdida frente al BF16 es menor.
- Razonamiento matemático asistido: el dominio `math` mantiene PPL 1,808 frente a 1,804 del profesor, útil para resolución de problemas paso a paso en entornos de investigación.
- Despliegue en hardware AMD BC-250: es el caso de uso nativo del formato; con 11,80 GiB de pesos residentes en GPU cabe en los 15,34 GiB de memoria unificada del BC-250.
- Procesamiento multilingüe en ocho idiomas: la cabeza bucketed conserva KL 0,0032 de media frente a la cabeza q8r completa en Wikipedia held-out, con pérdida mayor en zh y ko.
- Investigación sobre cuantización extrema: la build sirve como referencia reproducible (bcq-quant, PreonStar) para estudiar el impacto de 2,670 bpw en expertos enrutados.

## Benchmarks y rendimiento

Evaluación eval6 sobre tokens de turno de asistente contra el profesor BF16 de Unbound, top-4096, evaluador torch `bcq_eval6.py` sin cuantización KV en runtime:

| Dominio | Tokens | PPL BF16 | PPL BCQ | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,425 | 1,438 | 0,0200 | 97,44 % | 99,98 % |
| agentic_code | 10.013 | 2,375 | 2,367 | 0,0400 | 93,75 % | 99,71 % |
| math | 14.916 | 1,804 | 1,808 | 0,0470 | 95,66 % | 99,89 % |
| chat | 17.080 | 3,165 | 3,179 | 0,0714 | 91,25 % | 99,83 % |
| Todos los tokens de asistente | 47.398 | 2,279 | 2,285 | 0,0513 | 93,87 % | 99,84 % |

La misma receta sobre el Qwen4-35B-A3B base mide 0,0671 de KL y 92,79 % de top-1 contra su propio profesor, de modo que Unbound se mantiene más cerca de su profesor que el base. La ejecución eval6 sobre el runtime p36 no se realizó para este pack; en los packs base y ThinkingCap queda dentro de ±6 % de la cifra de torch.

Cabeza bucketed, KL frente al mismo pack con cabeza q8r completa (p36, Wikipedia held-out):

| pt | es | zh | ja | ru | ar | ko | all |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0,0019 | 0,0016 | 0,0049 | 0,0025 | 0,0023 | 0,0017 | 0,0078 | 0,0032 (top-1 98,87 %) |

Velocidad en AMD BC-250 (`p36-bench`, contexto 2K, 128 tokens, PreonStar `2dd0e50`, 2026-12-11, 3 repeticiones intercaladas frente al Qwen4-35B-A3B-BCQ v3.0):

| Decode | Qwen4-35B-A3B-BCQ v3.0 | Unbound BCQ |
|---|---:|---:|
| MTP off | 96,4–96,8 t/s | 96,5–96,8 t/s |
| MTP on | 153,3–155,3 t/s | 146,5–148,4 t/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU objetivo: AMD BC-250 (RADV GFX1013, 40 CUs, 15,34 GiB de memoria unificada); el formato BCQ es específico de esta GPU.
- Pesos residentes en GPU: 11,80 GiB (expertos enrutados 2,670 bpw, trunk 7,05 bpw, cabeza bucketed 308,6 MiB).
- Memoria de host: 10,13 GiB para la tabla PLE de n-gramas en q4, mapeada desde host (byte-idéntica al release base; se puede excluir con `--exclude "ple_ngram.bin"` si ya se tiene).
- Cabeza MTP opcional: 259,7 MiB.
- No cabe en GPUs consumer convencionales (RTX 4090, etc.) porque el runtime solo existe para BC-250; no hay soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Despliegue: exclusivamente PreonStar (p36), commit 4882b3d o superior (tag `bcq-v3.0`); binarios anteriores rechazan la cabeza bucketed al cargar.
- Throughput medido: 96,5–96,8 t/s sin MTP y 146,5–148,4 t/s con MTP en BC-250 a contexto 2K.
- Comando de referencia: `./PreonStar/p36-server -m Qwen4-35B-A3B-Unbound-BCQ -c 65536 --mtp-draft 5 --mtp-margin 1.0 --host 127.0.0.1 --port 8080`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trecto/Qwen4-35B-A3B-Unbound-BCQ | 35B totales, 3B activos | hasta 65.536 en despliegue | BCQ | Apache 2.0 | Hugging Face, runtime PreonStar |
| Trecto/Qwen4-35B-A3B-BCQ v3.0 | 35B totales, 3B activos | hasta 65.536 en despliegue | BCQ | Apache 2.0 | Hugging Face, runtime PreonStar |
| nokeepai/Qwen4-35B-A3B-Unbound v1.3 | 35B totales, 3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | safetensors | Apache 2.0 | Hugging Face |

Frente al pack BCQ base, Unbound BCQ rinde prácticamente igual en velocidad (96,5–96,8 t/s sin MTP; 146,5–148,4 t/s con MTP frente a 153,3–155,3 t/s) y mantiene KL 0,0513 contra su propio profesor, mientras que el base mide 0,0671. Frente al Unbound en BF16, la diferencia es de formato y de fidelidad: el BF16 es el profesor de referencia y este pack aproxima sus distribuciones con top-1 del 93,87 % agregado. No se dispone de datos de benchmarks estándar para comparar con otras familias de modelos.

## Limitaciones y advertencias

- Modelo sin censura: sigue instrucciones dañinas que el Qwen4-35B-A3B original rechaza y no incorpora capa de seguridad; no debe exponerse directamente a usuarios finales sin moderación propia.
- Riesgo de alucinación inherente al modelo base y al fine-tune; no se han publicado evaluaciones de factualidad en la información disponible.
- El formato BCQ no es portable: solo funciona en PreonStar (p36) sobre AMD BC-250; no hay soporte en vLLM, llama.cpp, Ollama, TGI ni en GPUs NVIDIA.
- La cabeza bucketed degrada más el multilingüe en zh (KL 0,0049) y ko (KL 0,0078) que en el resto de idiomas; se puede reconstruir con `bcq_pack_head_bucket.py` y un corte `--extra-hot` mayor (unas 26K filas más a 8 bits, unos +26 MiB).
- La evaluación eval6 se hizo con el evaluador torch y no con el runtime p36 para este pack; la desviación esperada en p36 es de ±6 % según los packs base y ThinkingCap.
- La licencia Apache 2.0 del repo convive con los términos de atribución del NOTICE de nokeep, que aplican a esta build; conviene revisarlos antes de uso comercial.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- El contexto nativo del modelo base no está documentado en la información disponible; el límite de 65.536 tokens es el usado en el ejemplo de despliegue del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-BCQ
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Pack BCQ de referencia: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
- Herramienta de cuantización bcq-quant: https://github.com/Trecto34/bcq-quant
- nokeep labs: https://nokeep.ai
