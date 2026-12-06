# Qubitium/llama3.2-1b-instruct-tenstorrent-bf8-bf4-w4a16

## Resumen

`llama3.2-1b-instruct-tenstorrent-bf8-bf4-w4a16` es un checkpoint cuantizado de Llama-3.2-1B-Instruct publicado por Qubitium, diseñado específicamente para ejecutarse de forma nativa en aceleradores Tenstorrent (familia Blackhole, tarjeta p300c). No es una cuantización genérica: los pesos del decodificador se almacenan como block floats nativos de Tenstorrent (`bf4_b` y `bf8_b`), resueltos con GPTQ sobre la propia rejilla de hardware, de modo que el checkpoint se sube al chip sin re-cuantización alguna.

La relevancia de esta revisión 2 (14 de noviembre de 2026) está en el layout: los bloques de exponente se alinean ahora con `out_features` (`block_axis: "out"`), lo que elimina la deriva de pesos en la subida al dispositivo (0.0 en las 81 matrices block-float) y mejora la perplejidad en GSM8K de +2,20 % a +0,83 % frente al modelo denso. La revisión 1, con bloques en `in_features`, re-cuantizaba cada peso al subir y sigue disponible como tag `v1-in-axis`.

El modelo tiene 2.011.924.706 parámetros reales (según safetensors, incluye embeddings y cabeza atada), un repositorio de 4,5 GB y licencia Llama 3.2. Su interés es doble: sirve como referencia de corrección en CPU/GPU vía GPTQModel y como caso práctico de despliegue de un LLM de 1B completamente en chip Tenstorrent con KV cache paginada y prefill por chunks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), pesos en block float Tenstorrent (`bf4_b`/`bf8_b`), cuantización GPTQ W4A16 |
| Parametros totales | 2.011.924.706 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64k probado en dispositivo (passkey falla a 64k, igual que el denso en bf16); 32k con recuperación correcta |
| Tipos de cuantizacion | `bf4_b` (4 bits block float) y `bf8_b` (8 bits block float) para pesos; activaciones en bf16 (W4A16); KV cache en bf16 o `bfloat8_b` |
| Idiomas soportados | no disponibles en la información proporcionada (heredados de Llama 3.2) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (custom_code, librería gptqmodel) |

## Arquitectura y entrenamiento

El modelo base es Llama-3.2-1B-Instruct, un transformer decoder-only denso con atención causal estándar, QKV fusionado y cabeza de salida atada a los embeddings. Sobre él, Qubitium aplica GPTQ secuencial con act-order: cada bloque se calibra sobre las salidas de los bloques ya cuantizados y las columnas se resuelven en orden de la diagonal de la Hessiana, algo que el layout por `out_features` permite porque un bloque nunca cruza dos columnas. La calibración usa 65.536 tokens (128 × 512) extraídos de 4.000 registros, ocho veces más que la revisión 1.

La innovación técnica central es el layout de los block floats: cada tile `bf4_b`/`bf8_b` comparte un exponente por cada 16 valores de su última dimensión, y el operando de `ttnn.linear(x, W^T)` es `[in, out]`. Al bloquear en `out`, la subida al chip no re-cuantiza (deriva 0.0 en las 81 matrices, incluido QKV fusionado y la cabeza atada). En el runner de dispositivo solo residen en chip los pesos `bf4_b`/`bf8_b`; los códigos bf8 del embedding permanecen empaquetados en host y solo se decodifican las filas de los tokens actuales en cada paso. El KV cache vive en un pool paginado y el prefill se ejecuta en chunks de 2.048 tokens.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados de Llama-3.2-1B-Instruct.
- Razonamiento matemático básico (el autor evalúa perplejidad sobre GSM8K test).
- Recuperación de información en contexto largo: passkey retrieval correcto a 8k, 16k y 32k en dispositivo.
- Inferencia por lotes en dispositivo: hasta 4 tarjetas × 32 usuarios con KV cache paginada.
- Ejecución nativa en Tenstorrent Blackhole p300c con matmuls HiFi4.
- Referencia de corrección en CPU/GPU vía GPTQModel (no es la ruta rápida).
- Tool calling, function calling, agentes y capacidades multilingües: no documentadas en la información proporcionada (el modelo base las soporta parcialmente, pero esta ficha no las verifica).

## Casos de uso

- Servicio de chat a gran escala en aceleradores Tenstorrent: con 4 tarjetas p300c y 32 usuarios por tarjeta, el modelo entrega 9.126 tok/s a 2k de contexto (trazado) y 3.768 tok/s a 8k, adecuado para atención al cliente automatizada con conversaciones multi-turno.
- Recuperación aumentada sobre documentos largos: el passkey retrieval funciona a 32k y el prefill de 32k tarda 3,05 s en una tarjeta, lo que permite indexar y consultar contratos o informes extensos en el propio dispositivo.
- Despliegue edge o on-premise con requisitos de soberanía de datos: al ejecutarse íntegramente en chip Tenstorrent sin GPU externa, encaja en entornos donde no se puede enviar texto a la nube.
- Referencia de validación de pipelines de cuantización: el checkpoint sirve para verificar que un stack GPTQModel + Tenstorrent reproduce logits (coseno 0,9993 frente a CPU fp32) y continuaciones greedy (16/16 tokens iguales) antes de pasar a modelos mayores.
- Generación de asistentes para tareas cortas de código o matemáticas: con perplejidad GSM8K de 4,4261 (+0,83 % frente al denso), es viable para autocompletado y resolución de problemas aritméticos simples en producción.
- Benchmarking de hardware: las tablas de throughput por contexto (2k a 32k) y de latencia de un solo usuario (131 tok/s a 8k, 62 tok/s a 64k) permiten dimensionar clústeres Tenstorrent para cargas de inferencia concretas.
- Pruebas de regresión de servidores LLM: el runner `tt_llama_decode.py` con `bench --ctx` y `passkey` ofrece una suite reproducible para validar cambios en el runtime.

## Benchmarks y rendimiento

Calidad (CPU, fp32, 40 ventanas × 512 tokens; held-out de `neuralmagic/calibration` filas 8000-8999):

| Modelo | PPL nm held-out | vs denso | PPL GSM8K test | vs denso |
|---|---|---|---|---|
| Denso `unsloth/Llama-3.2-1B-Instruct` | 4,5226 | — | 4,3895 | — |
| Revisión 1 (`v1-in-axis`) | 4,5983 | +1,67 % | 4,4859 | +2,20 % |
| Revisión 2 (esta) | 4,5942 | +1,58 % | 4,4261 | +0,83 % |

Corrección en dispositivo (Blackhole p300c, HiFi4):

| Comprobación | Resultado |
|---|---|
| Deriva de subida, 81 tensores `bf4_b`/`bf8_b` | 0,0 |
| Logits último token prefill vs CPU fp32 | coseno 0,9993 (300 tok), 0,9993 (8k), 0,9992 (16k); argmax igual |
| Continuación greedy vs CPU fp32, prompt 300 tok | 16/16 tokens iguales |
| Passkey retrieval (profundidades 0,25/0,5/0,75) | 8k, 16k, 32k: recuperado |
| Passkey a 64k | falla, igual que el denso bf16 en CPU con el mismo prompt |

Throughput (decode trazado, 4 tarjetas × 32 usuarios):

| Contexto | KV cache | Trazado | Servido (host loop + readback) | Paso por tarjeta |
|---|---|---|---|---|
| 2k | bf16 | 9.126 tok/s | 8.578 tok/s | 13,9-14,2 ms |
| 8k | bf16 | 3.768 tok/s | 3.597 tok/s | 33,9-34,1 ms |
| 16k | bf8 | 3.040 tok/s | 2.628 tok/s | 41,9-42,3 ms |
| 32k | bf8 | 1.628 tok/s | 1.557 tok/s | 78,5-78,8 ms |

Latencia de un solo usuario, una tarjeta:

| Contexto | KV cache | Paso | tok/s |
|---|---|---|---|
| 8k | bf16 | 7,6 ms | 131 |
| 16k | bf8 | 12,3 ms | 81 |
| 32k | bf8 | 13,6 ms | 73 |
| 64k | bf8 | 16,2 ms | 62 |

Prefill (un usuario, en caliente): 8k en 0,40 s; 16k en 1,54 s; 32k en 3,05 s; 64k en 15,2 s.

## Requisitos de hardware

- Inferencia nativa: tarjetas Tenstorrent Blackhole p300c, una o varias (hasta 4 en las pruebas del autor), con matmuls HiFi4 y runtime fijado en `requirements/tenstorrent-py312.txt`.
- VRAM estimada en GPU: no disponible en la información proporcionada; el repo ocupa 4,5 GB en safetensors, y con cuantización W4A16 el peso efectivo ronda los 0,5-1 GB, pero el autor no publica cifras de VRAM.
- GPU recomendadas: no disponibles; el autor solo describe CPU/GPU como referencia de corrección, no como ruta rápida.
- Cabe en GPU de consumo: no confirmado por el autor; por tamaño (1B en 4 bits) sería viable en GPUs de 8 GB o más, pero esta ficha no puede verificarlo con los datos disponibles.
- Despliegue: GPTQModel (`main` obligatorio, con el PR #4010 para el runner de contexto largo), `scripts/tt_llama_decode.py` para dispositivo, y GPTQModel + Transformers para CPU/GPU.
- Latencia y throughput: ver tablas de benchmarks; el throughput no depende de los valores de los pesos, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qubitium, rev. 2) | 2,01 B (1B base) | 64k probado, passkey hasta 32k | `bf4_b`/`bf8_b` nativo Tenstorrent, W4A16 | llama3.2 | Hugging Face, 90 descargas |
| Llama-3.2-1B-Instruct (denso, Meta) | 1,24 B | 128k (según model card de Meta) | bf16/fp16 | llama3.2 | Hugging Face, ampliamente disponible |
| Revisión 1 (`v1-in-axis`) | 2,01 B | igual | `bf4_b`/`bf8_b` con bloque en `in_features` | llama3.2 | Tag git en el mismo repo |

No se dispone de datos de benchmarks comparativos con otras cuantizaciones W4A16 (por ejemplo, GPTQ estándar para GPU) en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint está pensado para Tenstorrent Blackhole p300c; en CPU/GPU es solo una referencia de corrección, no la ruta rápida.
- Requiere GPTQModel `main`; versiones antiguas fallan al cargar por el argumento `block_axis` en lugar de decodificar mal los códigos, lo que evita un fallo silencioso pero rompe la compatibilidad hacia atrás.
- Un `generate` con prompts muy cortos puede fallar en `paged_update_cache` en `main` actual; hasta que se fusione el PR #4011 hay que instalar la rama `fix/tt-llama-kv-pool-geometry`.
- Passkey retrieval falla a 64k, igual que el modelo denso en bf16 en CPU con el mismo prompt; no debe asumirse contexto efectivo de 64k para recuperación fiable.
- El autor activa `GPTQ_BYPASS_SAFETY_CHECKS=1` para el despliegue en dispositivo; conviene revisar `docs/tenstorrent.md` antes de usarlo en producción.
- Licencia Llama 3.2: uso comercial permitido con las condiciones de Meta (política de uso aceptable, atribución y límite de 700 millones de usuarios mensuales para el titular de la licencia).
- Riesgo de alucinación y sesgos: no documentados específicamente para esta cuantización; se heredan del modelo base de 1B, con capacidad limitada de razonamiento complejo.
- Idiomas soportados: no verificados en esta ficha; la model card no los detalla.
- La perplejidad en GSM8K mejora respecto a la revisión 1, pero sigue un +0,83 % por encima del denso, y la perplejidad general es un +1,58 % superior.

## Enlaces

- Hugging Face: https://huggingface.co/Qubitium/llama3.2-1b-instruct-tenstorrent-bf8-bf4-w4a16
- Revisión 1 (tag): https://huggingface.co/Qubitium/llama3.2-1b-instruct-tenstorrent-bf8-bf4-w4a16/tree/v1-in-axis
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Repositorio GPTQModel: https://github.com/ModelCloud/GPTQModel
- PR del runner de contexto largo: https://github.com/ModelCloud/GPTQModel/pull/4010
- PR de corrección de KV pool: https://github.com/ModelCloud/GPTQModel/pull/4011
- Documentación de serving en Tenstorrent: https://github.com/ModelCloud/GPTQModel/blob/main/docs/tt-llama-paged-serving.md
- Dataset de calibración: `neuralmagic/calibration` (referenciado en la model card, sin URL directa en la información proporcionada)
