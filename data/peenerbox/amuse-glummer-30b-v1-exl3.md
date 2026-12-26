# peenerbox/Amuse-Glummer-30B-v1-exl3

## Resumen
Amuse-Glummer-30B-v1-exl3 es una cuantización EXL3 de 5 bits por peso (bpw) del modelo TheDrummer/Amuse-Glummer-30B-v1, un ajuste fino orientado a roleplay sobre Muse-Glimmer-1.5-30B de Meta. La publicación corre a cargo de peenerbox y está pensada para ExLlamaV3 y el servidor xe-serve v0.19.0 o superior sobre GPU Intel Arc Pro B70 (32 GB o 64 GB en configuración dual). El problema que resuelve es la pérdida de visión en cuantizaciones EXL3: este paquete mantiene la torre de visión ViT-G/14 de 50 capas en BF16 sin cuantizar, así que permite inferencia multimodal imagen-texto directamente.

La relevancia de esta ficha está en que documenta un exploit de cuantización (verbo "tailored") que conserva visión nativa junto a pesos de texto de 5,0 bpw, algo que las guías de conversión de xe-serve advierten que no ocurre por defecto cuando las capas `*.trellis` están cuantizadas. Incluye además benchmarks verificados en una única Arc Pro B70 de 32 GB con prefill de 2.602,5 tok/s y decodificación de 56,14 tok/s en contextos largos, con decodificación especulativa DFlash-2 (K=11).

El repositorio ocupa 23,3 GB y declara 11.642.962.816 parámetros en los metadatos del Hub, aunque la nomenclatura del modelo apunta a 30B. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | muse_glimmer (transformer) con torre de visión ViT-G/14 de 50 capas |
| Parámetros totales | 11.642.962.816 según metadatos del Hub (el nombre comercial indica 30B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 524.288 tokens (configuración de referencia con `--max-seq 524288`) |
| Tipos de cuantización | EXL3 5,0 bpw (formato `mul1`), 6,2561 bits efectivos por peso; vision tower y bias en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con cuantización EXL3 (exllamav3) |

## Arquitectura y entrenamiento
El modelo base es TheDrummer/Amuse-Glummer-30B-v1, un ajuste fino de roleplay no abliterado sobre Muse-Glimmer-1.5-30B de Meta, que conserva el comportamiento de resistencia natural en personaje sin técnicas de abliteración. Esta versión aplica conversión EXL3 con `exllamav3 v1.7.4` usando los parámetros `-b 5.0 -hb 6 -vb 16 -eb 16 -cb mul1 -cr 125 -cc 4096`: 417 tensores en EXL3 (15,5995 GiB) y 1.019 tensores en BF16 (6,0873 GiB), con un total de 21,6867 GiB. La decisión clave de la receta es mantener la torre de visión en BF16 (`-vb 16`) para que xe-serve no desactive Vision al cargar el checkpoint.

La inspección con `xe-serve v0.19.0 inspect` reporta `architecture: muse_glimmer`, `quant_method: exl3`, `format_version: 1.7.4`, tier EXL3-5.00, y `xe_check_hf_quant.py: COMPATIBLE`. Se recomienda usarla junto al drafter SharkQuant/Muse-Glimmer-1.5-30B-assistant-EXL3-5.0bpw con `--dflash-k 11` para decodificación especulativa DFlash-2. No se dispone de datos en la información proporcionada sobre corpus de entrenamiento, número de tokens, procesos RLHF/DPO del modelo base ni composición del dataset.

## Capacidades
- Generación de texto conversacional en estilo roleplay y prosa narrativa (probado en RP corto en alemán).
- Capacidades de visión nativa en modalidad imagen-texto, con torre ViT-G/14 en BF16 operativa en xe-serve v0.19.0+.
- Atención a contexto largo de hasta 524.288 tokens con cuantización KV `int4`, validado con una prueba passkey NIAH correcta.
- Decodificación especulativa DFlash-2 con drafter externo (`--dflash-k 11`) que multiplica el rendimiento en prefill y decode.
- Modo de pensamiento configurable en `medium` por defecto, según las condiciones de muestreo de referencia.
- No se detalla en la información disponible soporte de tool calling, function calling, agentes multi-paso ni otros idiomas distintos de los mencionados en los benchmarks.

## Casos de uso
- Roleplay interactivo y personajes persistentes: la conservación de la resistencia natural en personaje sin abliteración permite mantener consistencia de personalidad, y la ventana de 524.288 tokens admite historiales extensos de conversación con la cuantización KV int4.
- Personajes con memoria visual: la torre ViT-G/14 en BF16 permite alimentar al modelo con imágenes para roleplay interactivo o diarios ilustrados sin degradar la percepción visual por la cuantización de texto.
- Escritura creativa asistida en idioma alemán u otros no verificados: el benchmark de prosa RP en alemán con 34,83 tok/s y TTFT de 264,8 ms demuestra viabilidad para generación narrativa interactiva.
- Procesamiento de documentos extensos con imagen y texto: la combinación de contexto de 524.288 tokens y visión nativa permite razonar sobre dossiers de hasta varios cientos de miles de tokens con capturas o escaneos adjuntos.
- Servicio de chat con prefill rápido en placas Intel Arc Pro B70: los 2.602,5 tok/s de prefill a 5.472 tokens de prompt habilitan productos conversacionales con latencia inferior a 2,1 s TTFT en contextos grandes.
- Pruebas de benchmarking local con decodificación especulativa: el stack xe-serve + DFlash-2 (K=11) es adecuado para validar configuraciones de cuantización EXL3 y cuantización KV int4 en estaciones de trabajo con una sola Arc Pro B70.
- Despliegue en clústeres de 2× Arc Pro B70 (64 GB): el modelo cabe con margen (~25,5 / 31,25 GiB en una sola tarjeta), lo que permite escalar a mayor concurrencia o tamaños de lote reservando VRAM para KV cache y visión.

## Benchmarks y rendimiento

Mediciones reales en 1× Intel Arc Pro B70 (32 GB, PCIe 4.0 x16), AMD Ryzen 7 3700X, 80 GB DDR4-3200, xe-serve v0.19.0, temp 1.0, top-p 0.95, top-k 64, `--kv-quant int4 --max-seq 524288`, drafter DFlash-2 K=11. VRAM: pesos 19,66 GiB, KV 2,30 GiB, visión 3,58 GiB (~25,5 / 31,25 GiB).

| Prueba | Tokens de prompt | Prefill (tok/s) | TTFT | Decode (tok/s) | Resultado |
|---|---:|---:|---:|---:|---|
| RP corto en alemán | 169 | 638,3 | 264,8 ms | 34,83 | Prosa RP limpia, effort `medium` |
| Prefill de contexto largo + Passkey NIAH | 5.472 | 2.602,5 | 2,10 s | 56,14 | `NIAH_PASS = True` |

## Requisitos de hardware
- VRAM estimada de referencia: ~25,5 GiB de 31,25 GiB disponibles en una Arc Pro B70 de 32 GB, repartidos en 19,66 GiB de pesos, 2,30 GiB de KV cache y 3,58 GiB de torre de visión.
- GPU recomendadas: Intel Arc Pro B70 (32 GB) para una sola tarjeta; 2× Arc Pro B70 (64 GB) para mayor holgura. La conversión reproducible se verificó en NVIDIA RTX PRO 6000 96 GB.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada (los benchmarks son exclusivamente sobre Arc Pro B70; ExLlamaV3 sí funciona en GPUs NVIDIA, pero no se aportan cifras para consumer).
- Opciones de despliegue: xe-serve v0.19.0+ es el servidor de referencia; el formato EXL3 implica ExLlamaV3 (no es GGUF, por lo que llama.cpp/Ollama no son directamente compatibles).
- Latencia y throughput: TTFT de 264,8 ms a 169 tokens y 2,10 s a 5.472 tokens; decode de 34,83 tok/s en RP corto y 56,14 tok/s en contexto largo con DFlash-2 K=11.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amuse-Glummer-30B-v1-exl3 (este) | 11,64B según metadatos (30B nominal) | 524.288 | 56,14 tok/s decode en contexto largo; NIAH pass | Apache 2.0 | Hugging Face, formato EXL3 |
| TheDrummer/Amuse-Glummer-30B-v1 (base) | 30B nominal | no disponible | no disponible | Apache 2.0 | Hugging Face, BF16/safetensors |
| peenerbox/Amuse-Glummer-30B-v1-heretic-exl3 | 30B nominal | no disponible | no disponible | Apache 2.0 | Hugging Face, EXL3 5,0 bpw + visión BF16, versión decensored |
| SharkQuant/Muse-Glimmer-1.5-30B-assistant-EXL3-5.0bpw | 30B nominal | no disponible | no disponible | no disponible | Hugging Face, drafter de decodificación especulativa |

## Limitaciones y advertencias
- La licencia Apache 2.0 cubre los pesos derivados, pero el modelo base pertenece a Meta (Muse-Glimmer-1.5-30B): conviene revisar las condiciones de uso del modelo original antes de explotación comercial en producción.
- La información proporcionada no detalla sesgos conocidos ni evaluación de seguridad; el ajuste está orientado a roleplay y conserva la resistencia en personaje, lo que puede no ser adecuado para casos de uso generalistas.
- Riesgo de alucinación no cuantificado: no se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K), solo pruebas de RP y NIAH.
- El contexto máximo (524.288) depende de `--kv-quant int4`; cuantizaciones KV más agresivas o contextos mayores pueden afectar la calidad.
- Requiere xe-serve v0.19.0 o superior para que la torre de visión se cargue correctamente; versiones anteriores pueden desactivar Vision silenciosamente.
- Al ser una cuantización EXL3, no es portable a llama.cpp, Ollama o vLLM sin reconversión; el ecosistema de despliegue está restringido a ExLlamaV3/xe-serve.
- El número de parámetros declarado (11,64B) no concuerda con la nomenclatura comercial (30B): no se ha aclarado en la información disponible a qué corresponde esa discrepancia.
- Idiomas soportados no declarados oficialmente; solo hay evidencia anecdótica de prosa RP en alemán y prompts presumiblemente en inglés.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/peenerbox/Amuse-Glummer-30B-v1-exl3
- Modelo base: https://huggingface.co/TheDrummer/Amuse-Glummer-30B-v1
- Variante heretic: https://huggingface.co/peenerbox/Amuse-Glummer-30B-v1-heretic-exl3
- Drafter DFlash-2: https://huggingface.co/SharkQuant/Muse-Glimmer-1.5-30B-assistant-EXL3-5.0bpw
- Guía de conversión EXL3 de xe-serve: https://github.com/SergiioB/xe-serve/blob/main/docs/EXL3-CONVERSION-GUIDE.md
- Repositorio xe-serve: https://github.com/SergiioB/xe-serve
