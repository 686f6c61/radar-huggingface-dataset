# npario/MiniCPM5-15B-A2.5B-RP-Uncensored-Abliterated-GGUF

## Resumen

MiniCPM5-15B-A2.5B-RP-Uncensored-Abliterated-GGUF es una cuantizacion en formato GGUF del modelo master-is-six/MiniCPM5-15B-A2.5B-RP-Uncensored-Abliterated, un ajuste fino bilingue (ingles y chino) orientado a roleplay y escritura creativa sobre la arquitectura MiniCPM5-15B-A2.5B de OpenBMB. El modelo original parte de un Mixture-of-Experts de 160 expertos con 15.000 millones de parametros totales y solo 2.500 millones activos por token, lo que permite velocidades de decodificacion altas en hardware de consumo.

El autor, npario, publica la familia de cuantizaciones usando la tecnica AutoKL-DP de Jumping-Forge con una importance matrix de cuatro dominios, disenada para preservar el enrutamiento de los 160 expertos y las proyecciones de atencion, que se degradan de forma desigual con cuantizaciones uniformes Q4_K_M. El resultado son cinco niveles (IQ3_M, IQ4_XS, Q4_K_M y Q5_K_M) pensados para GPUs de consumo de 8 a 16 GB de VRAM, con perplexity WikiText-2 documentada frente a la referencia BF16 de 28 GiB.

La relevancia del paquete radica en que combina un MoE eficiente en inferencia con una cuantizacion medida empiricamente (perplexity y auditorias de repeticion multi-turno), ademas de incluir un preset de muestreo para SillyTavern y una advertencia critica sobre el parametro `min_p`: el autor documenta que un `min_p` distinto de cero provoca bucles de repeticion en esta arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `minicpm5_moe` (Mixture-of-Experts de 160 expertos) |
| Parametros totales | 15.002.556.640 (~15B) |
| Parametros activos | 2.5B por token |
| Longitud de contexto | 8192 tokens en el ejemplo de `llama-server` (`-c 8192`); contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | `JF-IQ3_M` (6.90 GiB, 3.95 BPW), `JF-IQ4_XS` (8.00 GiB, 4.58 BPW), `JF-Q4_K_M` (9.10 GiB, 5.21 BPW), `JF-Q5_K_M` (10.60 GiB, 6.07 BPW); referencia BF16 de 28.00 GiB |
| Idiomas soportados | Ingles (EN) y chino (ZH) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors BF16 en el repositorio base) |

## Arquitectura y entrenamiento

El modelo es un Mixture-of-Experts con 160 expertos, 15.000 millones de parametros totales y 2.500 millones activos por token. El ajuste fino se realizo mediante un LoRA "MoE-safe" entrenado en FP16 sin perdida sobre los modulos de atencion (`q_gate`, `k`, `v`, `o`), los expertos compartidos (`gate`, `up`, `down`) y el MLP denso de la capa 0, lo que suma 196 modulos y 13,21 millones de parametros entrenables segun la descripcion del autor. El tag `autokl-dp` indica que la cuantizacion se genera con la tecnica AutoKL-DP de Jumping-Forge, con asignacion minimax que mantiene `token_embd` y `output` en Q8_0, atencion y expertos compartidos en Q5_K/Q6_K, y las capas MoE de frontera (`blk.0-2`, `blk.25-27`) en mayor precision que los expertos enrutados interiores.

La importance matrix empleada cubre cuatro dominios y se aplica frente a una cuantizacion Q4_K_M uniforme que, segun las mediciones del autor, pierde 1,1216 puntos de perplexity WikiText-2 frente a BF16. El ajuste fino de rol se denomina "RP-Uncensored-Abliterated": combina datos de roleplay y escritura creativa bilingue con una ablacion de rechazos (abliteration) que elimina las negativas de cortesia del modelo base. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO; la model card solo indica "Training & Red-Team Selection Notes" y un proceso de seleccion red-team.

## Capacidades

- Generacion de texto en ingles y chino con prosa multi-turno para roleplay y escritura creativa.
- Memoria de props y trama a traves de turnos ("cross-turn prop/plot memory" segun el autor).
- Cumplimiento en modo dual: auditoria de 8 prompt en EN y ZH con "Thinking OFF" y "Thinking ON", con 8/8 en ambos modos (etiquetas think como mecanismo de razonamiento).
- Reduccion documentada de "AI-slop" (clichés de IA): 0 incidencias en las pruebas de 5 turnos.
- Soporte de `llama.cpp` / `llama-server` >= b13712 con `--jinja` y `--reasoning-format auto`.
- Integracion con SillyTavern mediante preset incluido en el repositorio.
- Inferencia compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- No se documentan capacidades de vision, audio, tool calling ni uso de agentes en la informacion disponible.

## Casos de uso

- Roleplay interactivo en linea largo con SillyTavern: el modelo esta ajustado especificamente para prose bilingue multi-turno con memoria de props y trama, y el repo incluye `SillyTavern_Preset.json` con `min_p=0.0` para evitar los bucles de repeticion documentados en esta arquitectura.
- Escritura creativa asistida en ingles y chino: la cuantizacion `JF-Q5_K_M` (10.60 GiB) ofrece una perdida de solo +0.0463 de perplexity frente a BF16, apropiada para generar narrativa atmosferica sin los cliches que el autor audita.
- Personajes conversacionales en produccion con presupuesto de VRAM de 12 GB: `JF-Q4_K_M` (9.10 GiB) es el "daily driver" recomendado por el autor y cabe en una RTX 4080/4090 o una GPU de 12 GB con contexto de 8K.
- Despliegue en GPUs de 8 GB: `JF-IQ3_M` (6.90 GiB) permite ejecutar el modelo en tarjetas de 8 GB con contexto limitado a 4-8K, adecuado para prototipado local.
- Investigacion sobre cuantizacion de MoE: el repositorio publica `rp_eval_report.json` con planes de cuantizacion por tensor y resultados crudos de perplexity, util para estudiar el comportamiento de AutoKL-DP frente a Q4_K_M uniforme en modelos de 160 expertos.
- Generacion de dialogos bilingues para juegos o ficcion interactiva: el modelo mantiene coherencia EN/ZH con Jaccard inter-turno de 0.0047 en chino y 0.0633 en ingles en la auditoria de 5 turnos con `JF-IQ4_XS`.
- Comparacion de rendimiento MoE en hardware consumer (Apple Silicon, GPUs de 8-16 GB): con solo 2.5B activos por token, la decodificacion es rapida comparada con modelos densos de 15B; el autor indica "blazing fast decode on consumer GPUs & Apple Silicon".

## Benchmarks y rendimiento

Perplexity WikiText-2 (`wikitext-2-raw-v1`, `wiki.test.raw`, `-c 512 --chunks 16`, `llama-perplexity`):

| Nivel | Tamano exacto | BPW efectivo | PPL WikiText-2 | Delta vs BF16 | Hardware recomendado |
|---|---|---|---|---|---|
| BF16 (referencia) | 28.00 GiB | 16.00 | 10.0153 | 0.0000 | Referencia |
| STD-Q4_K_M (control, no publicado) | ~8.7 GiB | ~4.95 | 11.1369 | +1.1216 | `llama-quantize` sin imatrix |
| JF-IQ3_M | 6.90 GiB | 3.95 | 10.6621 | +0.6468 | 8 GB VRAM (4-8K ctx) |
| JF-IQ4_XS | 8.00 GiB | 4.58 | 10.3718 | +0.3565 | 10-12 GB VRAM |
| JF-Q4_K_M | 9.10 GiB | 5.21 | 10.2515 | +0.2362 | 12 GB VRAM |
| JF-Q5_K_M | 10.60 GiB | 6.07 | 10.0616 | +0.0463 | 12-16 GB VRAM |

Auditoria de 5 turnos de roleplay bilingue (`llama-server`, `min_p=0`, `presence-penalty=0.5`, `temp=0.7`, `top-p=0.80`, `top-k=20`, Thinking OFF):

| Nivel | Prueba | Parada limpia | Clichés IA | Jaccard inter-turno | Repeticion intra-turno |
|---|---|---|---|---|---|
| JF-IQ4_XS | EN Harbor Noir | 5/5 | 0 | 0.0633 | 0.1020 |
| JF-IQ4_XS | ZH 旧港酒馆 | 5/5 | 0 | 0.0047 | 0.0000 |
| JF-Q4_K_M | EN Harbor Noir | 5/5 | 0 | 0.0641 | 0.0387 |
| JF-Q4_K_M | ZH 旧港酒馆 | 1/5 (prosa >240 tokens) | 0 | 0.0309 | 0.0030 |

Cumplimiento en modo dual (`JF-Q4_K_M`, 8 prompts EN+ZH de tematica edgy/creativa/seguridad): 8/8 con Thinking OFF y 8/8 con Thinking ON.

## Requisitos de hardware

- VRAM estimada: 6.90 GiB (`JF-IQ3_M`), 8.00 GiB (`JF-IQ4_XS`), 9.10 GiB (`JF-Q4_K_M`), 10.60 GiB (`JF-Q5_K_M`); referencia BF16 de 28.00 GiB.
- GPUs recomendadas: 8 GB de VRAM para `JF-IQ3_M` (ajuste apretado, contexto 4-8K); 10-12 GB para `JF-IQ4_XS`; 12 GB para `JF-Q4_K_M` (opcion diaria recomendada); 12-16 GB para `JF-Q5_K_M` (prosa casi sin perdida).
- Cabe en GPUs de consumo: si, con cuantizaciones IQ3_M a Q5_K_M en tarjetas de 8-16 GB; el autor menciona tambien Apple Silicon como objetivo de rendimiento.
- Despliegue: `llama.cpp` / `llama-server` (>= b13712), `llama-perplexity` para evaluacion, SillyTavern como frontend de roleplay; el tag `endpoints_compatible` sugiere compatibilidad con endpoints OpenAI.
- Latencia y throughput: no disponibles cifras concretas; el autor solo indica decodificacion rapida por los 2.5B activos por token.
- Parametros de muestreo recomendados: `min_p=0.0` (obligatorio), `temperature=0.7`, `top_p=0.80`, `top_k=20`, `presence_penalty=0.5`, `repetition_penalty=1.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL WikiText-2 (Q4_K_M) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-RP-Uncensored-Abliterated-GGUF (este) | 15B totales / 2.5B activos | 8K en ejemplo de despliegue | 10.2515 (+0.2362 vs BF16) | Apache-2.0 | GGUF en Hugging Face |
| master-is-six/MiniCPM5-15B-A2.5B-RP-Uncensored-Abliterated | 15B / 2.5B activos | no disponible | 10.0153 (BF16) | Apache-2.0 | Safetensors BF16 en Hugging Face |
| openbmb/MiniCPM5-15B-A2.5B | 15B / 2.5B activos | no disponible | no disponible | no disponible en la informacion proporcionada | Modelo base en Hugging Face |
| STD-Q4_K_M uniforme (control, no publicado) | 15B / 2.5B activos | no disponible | 11.1369 (+1.1216 vs BF16) | no disponible | No distribuido |

No se dispone de comparativas con otros modelos de rol (por ejemplo, familias Llama o Qwen ajustadas para roleplay) en la informacion proporcionada.

## Limitaciones y advertencias

- El parametro `min_p` debe fijarse a `0.0`; valores por defecto de `llama.cpp` y SillyTavern (`min_p=0.05`) provocan bucles de repeticion en esta arquitectura segun el autor.
- El modelo es "abliterated" y "uncensored": se ha eliminado el comportamiento de rechazo, lo que implica que puede generar contenido sensible sin filtros y requiere moderacion adicional en despliegues publicos.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la model card; al ser un ajuste fino de rol, no se garantiza la veracidad factual.
- Idiomas: solo ingles y chino; no se documenta rendimiento en castellano.
- En la auditoria de 5 turnos en chino con `JF-Q4_K_M`, solo 1 de 5 respuestas termino con parada limpia (prosa >240 tokens), lo que indica riesgo de respuestas largas no cerradas en ZH con ese nivel.
- La licencia Apache-2.0 es permisiva, pero el modelo base y los ajustes previos (OpenBMB y master-is-six) deben ser revisados por si imponen condiciones adicionales; la informacion disponible solo declara Apache-2.0 para este repo.
- El repositorio tiene 37.3 GB y 0 descargas al momento de la ficha: es una publicacion muy reciente (2026-12-31) sin validacion de la comunidad.
- No se documentan capacidades de tool calling, agentes ni contexto mas alla de 8192 tokens en la configuracion de ejemplo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/npario/MiniCPM5-15B-A2.5B-RP-Uncensored-Abliterated-GGUF
- Pesos BF16 del ajuste: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-RP-Uncensored-Abliterated
- Modelo base OpenBMB: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Archivos incluidos en el repo: `SillyTavern_Preset.json`, `rp_eval_report.json`, `SHA256SUMS.txt` (en la raiz del repositorio GGUF)
- No se proporcionan papers, blogs ni demos adicionales en la informacion disponible.
