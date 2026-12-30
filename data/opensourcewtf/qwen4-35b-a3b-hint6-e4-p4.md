# OpensourceWTF/Qwen4-35B-A3B-HINT6-E4-P4

## Resumen

Qwen4-35B-A3B-HINT6-E4-P4 es una cuantización de precisión mixta del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario OpensourceWTF el 29 de diciembre de 2026. No es un modelo entrenado desde cero, sino un pack de pesos derivado del modelo base mediante la técnica HINT (Hadamard-rotated int8), diseñada específicamente para inferencia nativa en Apple Silicon Metal 4 (NAX) y para el runtime Quicksilver (`qpk` / `qsrv` / `qwen4`).

El pack reduce el tronco a 6 bits (6,625 bpw) y los expertos enrutados a 4 bits (4,625 bpw), con la tabla PLE de n-gramas en 4 bits y descargada a SSD. El resultado ocupa 21,77 GiB para los pesos del modelo (23 ficheros `.safetensors`) más 11,33 GiB para la tabla NGRAM compartida, con una ocupación combinada de 33,10 GiB en disco. La propuesta destaca porque decodifica pesos sub-8-bit directamente a `int8` antes de la multiplicación matricial, aprovechando los tensor cores `int8 × int8` de Metal 4, lo que reduce el ancho de banda de memoria sin degradar la calidad hasta niveles típicos de cuantizaciones de 4 bits.

La relevancia actual radica en la combinación de calidad (KLD de 0,029752 en `sel-rp`, frente a 0,029105 del pack HINT8-E4-P4) y tamaño reducido, orientado a equipos Apple Silicon que necesitan ejecutar un MoE de 35B de parámetros totales en memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con atención completa, DSA indexer, GDN, expertos compartidos, hyper-connections, PLE y MTP |
| Parametros totales | No disponible (el nombre de ID indica 35B; no verificado) |
| Parametros activos | No disponible (el nombre de ID indica A3B; no verificado) |
| Longitud de contexto | No disponible (la evaluación usa ventanas de 8.192 tokens) |
| Tipos de cuantizacion | HINT6 (tronco), HINT4 (expertos enrutados y PLE), HINT8 (MTP), BF16/F32 (embeddings, routers, gates, normas, etc.) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (23 ficheros) |

## Arquitectura y entrenamiento

El modelo base es un MoE `qwen4_moe` con bloques de atención completa, un indexador DSA, capas GDN, expertos compartidos, hyper-connections, módulos PLE (n-gramas almacenados en una tabla aparte) y cabezas MTP. El pack mantiene sin cuantizar en BF16/F32 los embeddings, los routers y gates de expertos, las normas, las proyecciones `in_proj_{a,b}`, `conv1d`, `A_log`, `dt_bias` de GDN, el `conv1d` de PLE, `block_inject_weight` de hyper-connection y todo `model.visual.*`. Los módulos MTP (`mtp.*`, 18 lineales y sus expertos) se mantienen en HINT8 (I8-H256-B256F).

La innovación clave es el esquema HINT: en lugar de descomprimir a fp16/bf16, los pesos se decodifican en línea a `int8` tras aplicar una rotación Hadamard de 256 puntos por bloque, lo que convierte outliers en bloques casi gaussianos y permite una única escala f32 por bloque. Los niveles de cuantización se generan con aritmética de bits IEEE-754 `half` (sin tablas SMEM, cero LUT), y la decodificación es determinista (0 ULP entre `f64` y `f32`) para auditar la calidad bit a bit. Para los expertos enrutados se aplica GPTQ + LDLQ + CD y se mantiene el eje `E` como dimensión 0 con slices alineados a páginas de 16 KiB / 4 KiB para streaming directo desde SSD. No se indica si el base participó en etapas de RLHF o DPO, ni el número de tokens de entrenamiento.

## Capacidades

- Generación de texto y razonamiento general (heredadas del modelo base Qwen4-35B-A3B).
- Capacidad de visión por la presencia de `model.visual.*` en el pack (no cuantizado).
- Capacidad de predicción multi-token mediante módulos MTP.
- Razonamiento de múltiples pasos y agentes (no confirmado explícitamente en la información disponible).
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Incremento de contexto y arranque por la tabla PLE de n-gramas (STREAM en SSD, 4 bits).

## Casos de uso

- Inferencia local en Apple Silicon: el pack está diseñado para Metal 4 (NAX) y el runtime Quicksilver, por lo que se puede ejecutar en equipos Mac con memoria unificada aprovechando tensor cores `int8 × int8` y el streaming SSD de los expertos.
- Evaluación comparativa de cuantizaciones: sirve como referencia para comparar fidelidad frente al base (KLD 0,029752 en `sel-rp`, 0,041537 en `sel-code`, 0,035867 en `wikitext-2`) frente a otros packs de la familia HINT.
- Prototipado de agentes de código: el modelo conserva el rendimiento del base en tareas de código (KLD `sel-code` de 0,041537, 95,67% top-1) con un tronco de 6 bits, adecuado para generación de código asistida en local.
- Streaming de expertos en disco: la organización `E`-first y las slices alineadas a páginas permiten cargar expertos bajo demanda desde SSD, útil en equipos con VRAM limitada.
- Investigación sobre rotaciones Hadamard y decodificación determinista: el pack es auditable bit a bit contra kernels HINT8, útil para validar nuevos kernels Metal.
- Integración en pipelines de evaluación reproducibles: los pesos son deterministas en decodificación, lo que facilita reproducir experimentos con `f32` y `bf16` de referencia en `oMLX 0.8.5`.

## Benchmarks y rendimiento

Evaluación de KLD con 36 ventanas × 8.192 tokens (294.876 posiciones puntuadas, método `yaqa`, con PLE HINT4). Referencias: `f32` en `oMLX 0.8.5` para `sel-rp` y `sel-code`; `bf16` en `oMLX 0.8.5` para `wikitext-2`.

| Pack | Trunk / Routed bpw | sel-rp KLD (top-1) | sel-code KLD (top-1) | wikitext-2 KLD (top-1) |
|---|---:|---:|---:|---:|
| HINT8-E6-P4 | 8,125 / 6,625 | 0,019731 (94,21%) | 0,026003 (96,54%) | 0,025637 (93,57%) |
| HINT8-E5-P4 | 8,125 / 5,625 | 0,021908 (94,00%) | 0,029013 (96,35%) | 0,027432 (93,41%) |
| HINT8-E4-P4 | 8,125 / 4,625 | 0,029105 (93,09%) | 0,040650 (95,73%) | 0,035070 (92,60%) |
| **HINT6-E4-P4 (este pack)** | **6,625 / 4,625** | **0,029752 (93,01%)** | **0,041537 (95,67%)** | **0,035867 (92,53%)** |
| HINT5-E3-P4 | 5,625 / 3,625 | 0,059360 (90,38%) | 0,087456 (93,78%) | 0,068421 (89,72%) |
| HINT4-E2-P4 | 4,625 / 2,750 | 0,140332 (85,28%) | 0,188073 (90,76%) | 0,161626 (84,21%) |
| HINT4L (SMEM LUT) | 8,125 / 4,375 | 0,033528 (92,70%) | 0,047800 (95,37%) | 0,040220 (92,15%) |
| oQ4e (referencia) | ~4,5 | — | — | — |

El autor reporta una reducción de KLD del 32–35% frente a `oQ4e` (-35,2% en `sel-rp`, -34,1% en `sel-code`, -31,6% en `wikitext-2`).

## Requisitos de hardware

- VRAM estimada: los pesos del pack ocupan 21,77 GiB en disco; la tabla NGRAM-HINT4 añade 11,33 GiB. La memoria residente en inferencia no está documentada.
- GPU recomendadas: Apple Silicon con Metal 4 (NAX) para ejecución nativa de kernels HINT. No se indica compatibilidad con GPUs NVIDIA u otras.
- GPU de consumo: no disponible; el diseño está orientado a memoria unificada de Apple Silicon, no a GPUs de consumo discretas.
- Despliegue: runtime Quicksilver (`qpk` / `qsrv` / `qwen4`) con soporte de streaming SSD. No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que el formato HINT reduce a la mitad los bytes de staging en el bucle K interno y evita transposiciones al cargar.

## Comparativa con modelos similares

| Modelo | Tronco / Expertos bpw | sel-rp KLD | sel-code KLD | wikitext-2 KLD | Licencia |
|---|---:|---:|---:|---:|---|
| HINT8-E6-P4 | 8,125 / 6,625 | 0,019731 | 0,026003 | 0,025637 | Apache 2.0 |
| HINT8-E4-P4 | 8,125 / 4,625 | 0,029105 | 0,040650 | 0,035070 | Apache 2.0 |
| **HINT6-E4-P4** | **6,625 / 4,625** | **0,029752** | **0,041537** | **0,035867** | Apache 2.0 |
| HINT5-E3-P4 | 5,625 / 3,625 | 0,059360 | 0,087456 | 0,068421 | Apache 2.0 |
| oQ4e (referencia) | ~4,5 | — | — | — | no disponible |

## Limitaciones y advertencias

- Diseñado exclusivamente para Apple Silicon Metal 4 (NAX) y runtime Quicksilver; no hay evidencia de funcionamiento en otras plataformas.
- Requiere la tabla PLE NGRAM-HINT4 externa (11,33 GiB) para el funcionamiento completo con PLE en 4 bits; sin ella el comportamiento del modelo no está documentado.
- El recuento de parámetros no está verificado; el ID sugiere 35B totales y 3B activos, pero no se confirma.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos de este pack; hereda los del base sin cuantificar.
- Licencia Apache 2.0: permite uso comercial, pero no se detallan restricciones adicionales del autor.
- No se han publicado tasas de throughput, latencia ni consumo de memoria en tiempo de ejecución.
- El material de referencia cita técnicas como GPTQ, LDLQ y CD, pero no aporta cifras de entrenamiento ni detalles del dataset del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT6-E4-P4
- Tabla PLE NGRAM: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-NGRAM-HINT4
- HINT8-E6-P4: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8-E6-P4
- HINT8-E5-P4: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8-E5-P4
- HINT8-E4-P4: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT8-E4-P4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
