# peenerbox/Qwen4-35B-A3B-Uncensored-Heretic-v3-exl3

## Resumen
Qwen4-35B-A3B-Uncensored-Heretic-v3-exl3 es una cuantización EXL3 (`mul1`) creada por el usuario peenerbox a partir del modelo base OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3. Se distribuye en cuatro revisiones (ramas) pensadas para hardware Intel Arc de consumo y profesional, desde una B570 de 10 GB hasta dos Pro B70 en paralelo con 64 GB totales, con el objetivo de ejecutar un modelo MoE de 35.000 millones de parámetros totales y 3.000 millones activos con decodificación rápida y contexto muy largo.

El modelo es multimodal (pipeline image-text-to-text), incorpora una torre de visión en BF16 sin cuantizar y emplea attención dispersa de Qwen4 junto con una tabla PLE de n-gramas externa. La cuantización se ha calibrado con 512.000 tokens a 4K de contexto y Hessianos ponderados por afinidad de experto, buscando cumplir la ruta rápida de `xe-serve v0.19.0` (codebook `mul1`, bitrates uniformes por capa, spine en 8 bits).

Es relevante porque demuestra que un MoE de esta escala puede desplegarse íntegramente en GPU Intel Arc con cuantizaciones agresivas (3,17 a 6,08 bpw), manteniendo ventanas de contexto de hasta 1M de tokens y decodificación superior a 100 tok/s en una única Pro B70. Además, la variante "uncensored" del modelo base busca eliminar filtros de rechazo, lo que interesa a quienes necesitan contenido sin restricciones editoriales.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (transformer MoE con atención dispersa y torre de visión) |
| Parametros totales | 35.000 millones (etiqueta A3B); pesos completos reportados en el Hub: 10.970.286.576 |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | 524.288 tokens (1× B70) y 1.048.576 tokens (2× B70) con KV en INT8 |
| Tipos de cuantizacion | EXL3 `mul1` en expertos (3,0–6,0 bpw según rama); spine 8 bits; `lm_head` 4–8 bits; embed_tokens BF16; visión BF16 |
| Idiomas soportados | en, de, zh, multilingüe (según etiquetas del Hub) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3, exllamav3) |

## Arquitectura y entrenamiento
El modelo es un MoE de tipo Qwen4 (`qwen4_moe`) con 40 capas y atención dispersa (`first_sparse_pos = 2051`), más una torre de visión en BF16 que puede residir en RAM. Cada capa combina expertos enrutados, un `shared_expert` y mecanismos de atención (`linear_attn` y `self_attn`) que en esta cuantización se almacenan en 8 bits y se desempaquetan en tiempo de carga a `int8_had128`. El modelo base tiene 35.000 millones de parámetros totales con 3.000 millones activos por token.

No se dispone de información detallada sobre el dataset de entrenamiento del modelo base (número de tokens, composición, uso de RLHF o DPO). La cuantización EXL3 se calibró con 512.000 tokens a 4K de contexto y Hessianos ponderados por afinidad de experto (`-mae 0.01`). Como innovaciones destacables, la rama principal integra decodificación especulativa DFlash-2 con `K=7`, y todas las variantes usan bitrates uniformes por capa (`gate == up`) para preservar los kernels fusionados de `xe-serve`.

## Capacidades
- Generación de texto en inglés, alemán, chino y otros idiomas multilingües.
- Comprensión de imágenes (pipeline image-text-to-text) gracias a la torre de visión BF16.
- Razonamiento de múltiples pasos con contexto muy largo (hasta 1M de tokens).
- Soporte de cuantización INT8 del KV cache para extender el contexto.
- Decodificación especulativa DFlash-2 para acelerar la generación.
- Variante "uncensored": el modelo base está ajustado para reducir rechazos.
- Compatible con la ruta rápida de `xe-serve v0.19.0` en GPU Intel Arc.
- No se documenta soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso
- Asistentes conversacionales de contexto largo en estaciones de trabajo Intel Arc: con 524K–1M tokens de ventana, el modelo puede mantener historiales extensos de conversación o documentos completos sin truncar.
- Análisis de documentos extensos con imágenes intercaladas: la torre de visión BF16 permite extraer información de capturas, gráficos o páginas escaneadas junto con el texto circundante.
- Generación de texto en alemán y chino en entornos locales: el modelo soporta explícitamente ambos idiomas, útil para redacción técnica multilingüe sin depender de servicios en la nube.
- Despliegue en clústeres pequeños de tarjetas Arc Pro B70 (2× 64 GB): la rama `6.08bpw_s8_h8_2xb70` ofrece la máxima calidad de cuantización y 1M de contexto para cargas de inferencia concurrentes.
- Investigación sobre alineación y censura: la variante "uncensored" permite estudiar el comportamiento del modelo sin filtros editoriales, útil para evaluación de sesgos o estudios de seguridad.
- Prototipado en GPU de consumo (B570 10 GB o B580 12 GB): la rama `3.17bpw_s8_h4_b570` mantiene 107 tok/s de decodificación con 9,2 GiB de VRAM, adecuada para pruebas de concepto y demos locales.
- Procesamiento de passkeys y tareas NIAH: el modelo pasa pruebas de aguja en pajar con 5.241 tokens de prompt, útil para pipelines de recuperación sobre contextos largos.

## Benchmarks y rendimiento
Datos medidos por el autor en `1× Intel Arc Pro B70 (32 GB, PCIe 4.0 x16)` con `xe-serve v0.19.0`, `--kv-quant int8`, `--max-seq 524288`, `--vision-residency ram`, `--dflash-k 7`, tabla PLE `ngram_int8_row128.bin`, muestreo `--temp 1.0 --top-p 0.95 --top-k 20`:

| Revision | Prueba | Tokens de prompt | Prefill (tok/s) | Decode (tok/s) | Resultado |
|---|---|---:|---:|---:|---|
| `4.35bpw_s8_h8_1xb70` | Prosa corta en alemán (DFlash-2 K=7) | 50 | 641,9 (TTFT 77,9 ms) | 132,73 | Prosa alemana limpia |
| `4.35bpw_s8_h8_1xb70` | Prefill de contexto largo + NIAH | 5.241 | 10.047,1 (TTFT 521,6 ms) | 179,44 | NIAH_PASS = True |
| `3.17bpw_s8_h4_b570` | Simulación B570 con límite de 9,2 GiB (`--moe-host-gb 14`, serial) | 57 | 271,1 | 107,38 | 90,1 % de aciertos en caché MoE (3,98 GiB VRAM MoE) |

Salida de `xe-serve v0.19.0 inspect` para la rama `4.35bpw_s8_h8_1xb70`: arquitectura `qwen4_moe`, `quant_method: "exl3"`, `format_version: "1.7.4"`, tier `EXL3-4.31`, `had_block: 128`, 502 tensores BF16 (1,7810 GiB, visión), 31.759 tensores EXL3 (17,9037 GiB), 480 tensores FP16 (0,7492 GiB), total 20,4339 GiB y 4,8297 bits efectivos por peso.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada por rama (disco excluyendo `ngram_embedding`):
  - `4.35bpw_s8_h8_1xb70`: 20,43 GiB en disco, 18,65 GiB en GPU con visión en RAM.
  - `6.08bpw_s8_h8_2xb70`: ~27 GiB en disco, ~13,5 GiB por GPU en configuración `--tp 2`.
  - `3.65bpw_s8_h5_b580`: 18,09 GiB en disco, verificado con límite de 11,2 GiB de VRAM.
  - `3.17bpw_s8_h4_b570`: 16,16 GiB en disco, verificado con límite de 9,2 GiB de VRAM.
- GPU objetivo: Intel Arc Pro B70 (32 GB, una o dos unidades), Arc B580 (12 GB), Arc B570 (10 GB), Arc Pro B50 (16 GB). No se documenta soporte para NVIDIA ni AMD.
- Cabe en GPU de consumo Intel (B570 y B580) mediante descarga de expertos a RAM del host (`--moe-host-gb 14`).
- Opciones de despliegue: `xe-serve v0.19.0` (cliente compatible ExLlamaV3) con decodificación especulativa DFlash-2, tablas PLE externas y KV en INT8.
- Latencia y throughput: TTFT de 77,9 ms con prompt de 50 tokens y 521,6 ms con 5.241 tokens en Pro B70; decodificación de 107 a 179 tok/s según rama y carga.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Heretic-v3-exl3 (este) | 35B totales / 3B activos | 524K–1M | Apache 2.0 | Hugging Face, EXL3 para Intel Arc |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3 (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face |
| SergiioB/Qwen4-35B-A3B-PLE (tabla PLE compartida) | n/a (tabla auxiliar) | n/a | no disponible | Hugging Face, formato int8/bf16 |
| Qwen4-35B-A3B-Dflash2 (borrador especulativo) | no disponible | n/a | no disponible | Hugging Face |

No hay información sobre otros MoE comparables (por ejemplo, Mixtral, DeepSeek-MoE o Qwen3-MoE) en los datos proporcionados, por lo que no se incluyen cifras de rendimiento comparativas.

## Limitaciones y advertencias
- Sesgos conocidos: al ser una variante "uncensored", el modelo puede generar contenido sin filtros editoriales; se debe revisar antes de exponerlo a usuarios finales.
- Riesgo de alucinación: no se dispone de datos de evaluación sobre alucinación en el modelo base ni en esta cuantización.
- Limitación de contexto: la ventana de 524K–1M depende de KV en INT8 y de que la tabla PLE externa esté disponible; sin ella, el contexto efectivo puede reducirse.
- Restricción de licencia: Apache 2.0 permite uso comercial, pero el modelo base podría tener condiciones adicionales no documentadas aquí.
- Dependencia de ecosistema: solo funciona con `xe-serve` compatible con ExLlamaV3; no hay pesos GGUF, y los formatos estándar de vLLM o llama.cpp no son compatibles.
- La rama principal necesita descargar la tabla PLE `ngram_int8_row128.bin` o `ngram_bf16.bin` por separado (ahorra ~19 GB si se excluye `ngram_embedding.safetensors`).
- Las cuantizaciones de 3,17 y 3,65 bpw degradan calidad frente a 6,08 bpw; hay que validar la salida en aplicaciones sensibles.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en pipelines automatizados.

## Enlaces
- Hugging Face: https://huggingface.co/peenerbox/Qwen4-35B-A3B-Uncensored-Heretic-v3-exl3
- Modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Guía de conversión EXL3 de `xe-serve`: https://github.com/SergiioB/xe-serve/blob/main/docs/EXL3-CONVERSION-GUIDE.md
- Repositorio `xe-serve`: https://github.com/SergiioB/xe-serve
- Tabla PLE compartida (referenciada): https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE
