# Qubitium/llama3.2-1b-instruct-tenstorrent-bf4-w4a16

## Resumen

Este repositorio contiene un checkpoint de Llama-3.2-1B-Instruct cuantizado específicamente para su ejecución nativa en aceleradores Tenstorrent (familia Blackhole, tarjeta p300c). Lo desarrolla el usuario Qubitium y no es un modelo nuevo: es un artefacto de despliegue que reformatea los pesos del decodificador en los formatos de bloque flotante propietarios de Tenstorrent (`bf4_b` y `bf8_b`) mediante GPTQ con realimentación de error, de modo que el chip los consume sin recuantizar. La relevancia está en que resuelve el problema clásico de las cuantizaciones "para hardware": la revisión 1 tenía los bloques de exponente alineados con `in_features`, lo que provocaba una recuantización al subir los pesos con un error del 3,4–5,0 % y un 8 % en la salida de una capa real. La revisión 2, publicada el 14 de noviembre de 2026, alinea los bloques con `out_features` y consigue una deriva de 0,0 en las 81 tensores de bloque flotante.

El modelo base es Llama-3.2-1B-Instruct de Meta, con 1.235 millones de parámetros nominales (2.011.924.706 contados en los safetensors del repo, que incluyen embedding y cabeza atada), ventana de contexto de 128k tokens y licencia Llama 3.2. El repo ocupa 4,5 GB y usa la librería gptqmodel con código personalizado para decodificar los códigos de bloque flotante. La cuantización es W4A16: pesos en 4 bits con formatos de bloque Tenstorrent, activaciones en 16 bits.

La ficha describe tanto el modelo base como el artefacto cuantizado, porque el interés práctico de este checkpoint está en su comportamiento medido sobre hardware Tenstorrent (throughput, latencia, recuperación de passkey) y en las penalizaciones de perplejidad frente al modelo denso, no en capacidades nuevas que no existen respecto a Llama-3.2-1B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), pesos en bloque flotante Tenstorrent |
| Parametros totales | 2.011.924.706 (safetensors del repo, incluye embedding y cabeza atada); modelo base nominal 1.235 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; validado en dispositivo hasta 32k con recuperación de passkey correcta y 64k con fallo (igual que el denso en bf16 sobre CPU) |
| Tipos de cuantizacion | W4A16; pesos en `bf4_b` (4 bits con exponente compartido por bloque de 16 valores) y `bf8_b` (8 bits) para pesos y caché KV; GPTQ con act-order |
| Idiomas soportados | No disponible en la información proporcionada (heredados de Llama-3.2-1B-Instruct: inglés principal, multilingüe limitado) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors con códigos de bloque flotante y código personalizado; requiere GPTQModel `main` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de Llama 3.2 con atención por grupos (GQA), RoPE y capa de salida atada al embedding. Sobre esa base, este checkpoint no reentrena: aplica GPTQ secuencial con act-order sobre una rejilla de cuantización que coincide exactamente con la que consume el chip Tenstorrent. Cada bloque se calibra sobre las salidas de los bloques ya cuantizados, y las columnas se resuelven en orden de diagonal de Hessiana, algo que la disposición de bloques en el eje de salida permite sin coste porque un bloque nunca cruza dos columnas. La calibración usa 65.536 tokens (128 × 512) extraídos de 4.000 registros de `neuralmagic/calibration`, ocho veces más que la revisión 1.

La innovación técnica clave es la orientación de los bloques de exponente. En `ttnn.linear(x, W^T)` el operando es `[in, out]` y un tile `bf4_b`/`bf8_b` comparte un exponente por cada 16 valores de su última dimensión; por tanto los bloques deben correr a lo largo de `out_features`. La revisión 1 los alineaba con `in_features`, lo que forzaba una recuantización en la subida a dispositivo con la deriva mencionada. La revisión 2 sube con deriva 0,0 en los 81 tensores, incluidos QKV fusionado y la cabeza atada. No se documenta RLHF ni DPO adicional: se hereda el alineamiento del modelo instruct original de Meta.

## Capacidades

- Generación de texto y razonamiento conversacional de un modelo instruct de 1B, con calidad limitada por su tamaño.
- Respuesta a instrucciones y formato de chat heredado de Llama-3.2-1B-Instruct.
- Recuperación de información en contexto largo: passkey retrieval correcto a 8k, 16k y 32k tokens en dispositivo; falla a 64k, igual que el denso en bf16 sobre CPU.
- Ejecución nativa en Tenstorrent Blackhole p300c con prefill por chunks de 2.048 tokens y caché KV paginada en `bf8_b`.
- Inferencia batch multiusuario en dispositivo: hasta 32 usuarios por 4 tarjetas con decodificación trazada.
- Referencia de corrección en CPU/GPU mediante GPTQModel (no es la ruta rápida).
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información proporcionada; el modelo base 1B de Llama 3.2 es solo texto.

## Casos de uso

- Servicio de chat de bajo coste en aceleradores Tenstorrent: el checkpoint sube al chip sin recuantización y sirve 32 usuarios concurrentes a 9.126 tok/s con contexto de 2k, lo que permite desplegar un asistente conversacional sencillo en hardware no NVIDIA.
- Validación de pipelines de cuantización: sirve como referencia de corrección para verificar que una toolchain de bloque flotante sube pesos con deriva cero antes de cuantizar modelos mayores.
- Pruebas de recuperación en contexto largo: el runner incluye passkey retrieval a 8k, 16k y 32k, útil para certificar que la caché KV paginada en `bf8_b` no degrada la atención.
- Benchmarking de throughput y latencia en Blackhole: los scripts `bench --ctx` y `passkey` permiten medir tok/s por tarjeta y paso de decodificación (13,9–14,2 ms a 2k; 78,5–78,8 ms a 32k) para dimensionar clústeres.
- Generación de texto embebida en entornos con restricciones de memoria: con 4,5 GB de repo y pesos de 4 bits, el modelo cabe en dispositivos con poca VRAM o en la propia tarjeta Tenstorrent.
- Investigación sobre formatos de bloque flotante: comparar la revisión 1 (`v1-in-axis`) con la 2 permite estudiar el impacto del eje de bloqueo en la perplejidad (+1,67 % frente a +1,58 % en texto general; +2,20 % frente a +0,83 % en GSM8K).
- Referencia de corrección frente a CPU fp32: comparar logits de prefill (coseno 0,9993 a 300, 8k y 16k tokens, argmax igual) para auditar implementaciones de decodificación.

## Benchmarks y rendimiento

Calidad (CPU, fp32, 40 ventanas de 512 tokens; `nm held-out` son filas 8000–8999 de `neuralmagic/calibration`, disjuntas de las de calibración 0–3999):

| Modelo | nm held-out PPL | vs denso | GSM8K test PPL | vs denso |
|---|---|---|---|---|
| dense `unsloth/Llama-3.2-1B-Instruct` | 4,5226 | — | 4,3895 | — |
| revisión 1 (`v1-in-axis`) | 4,5983 | +1,67 % | 4,4859 | +2,20 % |
| revisión 2 (esta) | 4,5942 | +1,58 % | 4,4261 | +0,83 % |

Corrección en dispositivo (Blackhole p300c, matmuls HiFi4):

| Comprobación | Resultado |
|---|---|
| Deriva de subida, 81 tensores `bf4_b`/`bf8_b` | 0,0 |
| Logits de último token en prefill vs CPU fp32 | coseno 0,9993 (300 tok), 0,9993 (8k), 0,9992 (16k); argmax igual |
| Continuación greedy vs CPU fp32, prompt de 300 tokens | 16/16 tokens iguales |
| Passkey retrieval (profundidades 0,25 / 0,5 / 0,75) | 8k, 16k, 32k: recuperado |
| Passkey a 64k | falla, igual que el denso bf16 en CPU con el mismo prompt |

Throughput, decodificación trazada, 4 tarjetas × 32 usuarios:

| Contexto | KV cache | Trazado | Servido (host loop + readback) | Paso por tarjeta |
|---|---|---|---|---|
| 2k | bf16 | 9.126 tok/s | 8.578 tok/s | 13,9–14,2 ms |
| 8k | bf16 | 3.768 tok/s | 3.597 tok/s | 33,9–34,1 ms |
| 16k | bf8 | 3.040 tok/s | 2.628 tok/s | 41,9–42,3 ms |
| 32k | bf8 | 1.628 tok/s | 1.557 tok/s | 78,5–78,8 ms |

Latencia de un usuario, una tarjeta:

| Contexto | KV cache | Paso | tok/s |
|---|---|---|---|
| 8k | bf16 | 7,6 ms | 131 |
| 16k | bf8 | 12,3 ms | 81 |
| 32k | bf8 | 13,6 ms | 73 |
| 64k | bf8 | 16,2 ms | 62 |

Prefill (un usuario, en caliente): 8k tokens 0,40 s; 16k 1,54 s; 32k 3,05 s; 64k 15,2 s.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 4,5 GB y los pesos son de 4 bits, por lo que el checkpoint completo cabe en tarjetas consumer de 8 GB o más.
- GPU recomendadas: no se documentan requisitos para GPU; la ruta rápida es Tenstorrent Blackhole p300c (una o cuatro tarjetas). En CPU/GPU el modelo funciona solo como referencia de corrección.
- Cabe en GPU consumer: sí, por tamaño de pesos, aunque no es el objetivo del checkpoint.
- Opciones de despliegue: GPTQModel `main` con `scripts/tt_llama_decode.py` en Tenstorrent; en CPU/GPU, `GPTQModel` con `transformers` como referencia. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tablas de la sección anterior; paso de 7,6 ms a 8k y 16,2 ms a 64k con un usuario, y hasta 9.126 tok/s con 32 usuarios en 4 tarjetas a contexto 2k.
- Nota de instalación: requiere el runtime fijado en `requirements/tenstorrent-py312.txt`, `GPTQ_BYPASS_SAFETY_CHECKS=1` y, hasta que se fusione el PR #4011, la rama `fix/tt-llama-kv-pool-geometry` para prompts muy cortos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (revisión 2) | 2.011 M en safetensors (base 1.235 M) | 128k (validado a 32k en dispositivo) | W4A16, `bf4_b`/`bf8_b` nativo Tenstorrent | llama3.2 | Hugging Face, 90 descargas |
| `meta-llama/Llama-3.2-1B-Instruct` | 1.235 M | 128k | bf16 denso | llama3.2 | Hugging Face oficial |
| `unsloth/Llama-3.2-1B-Instruct` (referencia de calidad) | 1.235 M | 128k | bf16 denso | llama3.2 | Hugging Face |
| Revisión 1 `v1-in-axis` del mismo repo | 2.011 M | 128k | W4A16 con bloques en `in_features` | llama3.2 | Tag git del mismo repo |

Frente al denso, la revisión 2 paga +1,58 % de perplejidad en texto general y +0,83 % en GSM8K, pero gana la capacidad de ejecutarse nativamente en Tenstorrent sin recuantización. La revisión 1 es peor en ambas métricas y, además, no puede correr exactamente en el dispositivo.

## Limitaciones y advertencias

- Modelo de 1B parámetros: razonamiento, matemáticas y código limitados; los benchmarks de calidad son de perplejidad, no de exactitud en tareas.
- Riesgo de alucinación inherente a un instruct pequeño; no se documentan mitigaciones específicas.
- Sesgos: no se documentan análisis de sesgo en la información proporcionada; se heredan los del modelo base de Meta.
- Idiomas: no se especifican en la model card; el modelo base está orientado principalmente al inglés.
- Contexto: aunque el base soporta 128k, en dispositivo la recuperación de passkey falla a 64k, igual que el denso en bf16 sobre CPU.
- Licencia Llama 3.2: uso comercial permitido con condiciones (atribución, política de uso aceptable y límite de 700 millones de usuarios mensuales para licenciatarios), a revisar antes de producción.
- Dependencia estricta de GPTQModel `main`: una versión antigua falla al cargar por el argumento `block_axis` en lugar de decodificar mal los códigos.
- Bug conocido en `paged_update_cache` con prompts muy cortos en `main` actual; requiere la rama `fix/tt-llama-kv-pool-geometry` hasta que se fusione el PR #4011.
- El checkpoint está pensado para Tenstorrent; en CPU/GPU es solo una referencia de corrección, no una ruta de alto rendimiento.
- Los datos de throughput se midieron con un checkpoint de geometría y anchos idénticos, no necesariamente con este; el propio autor indica que el throughput no depende de los valores de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Qubitium/llama3.2-1b-instruct-tenstorrent-bf4-w4a16
- Revisión 1 (tag): https://huggingface.co/Qubitium/llama3.2-1b-instruct-tenstorrent-bf8-bf4-w4a16/tree/v1-in-axis
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Referencia de calidad densa: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Repositorio GPTQModel: https://github.com/ModelCloud/GPTQModel
- PR de serving en contexto largo: https://github.com/ModelCloud/GPTQModel/pull/4010
- PR de corrección de geometría KV: https://github.com/ModelCloud/GPTQModel/pull/4011
- Documentación de serving paginado Tenstorrent: https://github.com/ModelCloud/GPTQModel/blob/main/docs/tt-llama-paged-serving.md
- Dataset de calibración: `neuralmagic/calibration` (referenciado en la model card, sin URL directa en la información proporcionada)
