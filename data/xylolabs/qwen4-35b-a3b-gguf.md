# Xylolabs/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal (texto e imagen) de tipo MoE disperso desarrollado por Qwen (Alibaba), con 35.000 millones de parámetros totales y 3.000 millones activos por token. La ficha que nos ocupa, Xylolabs/Qwen4-35B-A3B-GGUF, es la colección de cuantizaciones GGUF de dicho modelo base, publicada por Xylolabs para su uso con llama.cpp, e incluye decodificación especulativa basada en MTP (multi-token prediction) y una tabla de n-gram embeddings que puede residir en GPU o en disco.

El interés de esta publicación radica en que permite ejecutar un modelo MoE de 35B con un coste de cómputo por token equivalente a un modelo de 3B activos, en equipos de consumo y estaciones de trabajo: desde cuantizaciones IQ2 (unos 23-27 GB de pesos) hasta Q8_0 (60,82 GB), con presets específicos para tarjetas de 16, 24, 32 y 48 GB de VRAM. La arquitectura Qwen4 combina atención lineal y atención dispersa, n-gram embeddings y una ventana de contexto nativa de 1.000.000 de tokens, lo que la orienta a cargas agénticas de largo horizonte.

Con licencia Apache-2.0, más de 359.000 descargas y un repositorio de 923,8 GB, la colección se actualiza con frecuencia (última revisión el 31 de diciembre de 2026) y está pensada tanto para servir en local con llama-server como para integrarse en pipelines propios que necesiten inferencia self-hosted sin depender de una API gestionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso; híbrido de atención lineal y atención dispersa con n-gram embeddings (arquitectura Qwen4) |
| Parametros totales | 35.000 millones (35B-A3B); metadatos del Hub: 20.480.458.752 |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 1.000.000 de tokens nativo; presets de la colección para 32K (24 GB), 64K (32 GB) y 256K (48 GB) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XS_S, IQ2_XXS, IQ1_M, IQ1_S, más presets VRAM-FULL (32GB-VRAM-FULL, 24GB-VRAM-FULL) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base original en formato Hugging Face Transformers con safetensors (según la model card de Qwen) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea un diseño MoE de 35B de parámetros totales con 3B activos por token. Su rasgo técnico principal es un híbrido de atención lineal y atención dispersa que reduce el tamaño de la caché KV y acelera la inferencia en secuencias largas, lo que hace posible la ventana nativa de 1.000.000 de tokens. Sobre esa base, la arquitectura añade n-gram embeddings: una tabla que se consulta en decodificación y mejora la calidad del texto generado sin aumentar el cómputo ni la memoria del acelerador. La ficha indica que la tabla n-gram puede residir en la tarjeta (variantes VRAM-FULL) o en disco/RAM (opción `--ple FILE`), y se distribuye en seis tamaños.

En cuanto al entrenamiento, la información proporcionada no detalla el número de tokens, la composición del dataset ni si se aplicaron RLHF o DPO. La model card del quantizador sí documenta el proceso de cuantización: las métricas de calidad se miden como KL medio frente a BF16 sobre WikiText-2, chats y texto held-out, con `-ngl 99` y 4.096 tokens de contexto. La difusión de conocimiento PLE (probabilistic lookup embeddings) reduce la VRAM necesaria con una penalización mínima en Q8_0 (KL 0,0242, top-1 94,05 %), que sube a 0,0423 (91,85 %) en Q4_K_M y 0,0907 (88,01 %) en Q2_K. Además, la colección admite MTP como mecanismo de decodificación especulativa (`--spec-type draft-mtp`, con 3 tokens de borrador por iteración).

## Capacidades

- Generación de texto multimodal: la pipeline es `image-text-to-text`, por lo que acepta entradas combinadas de imagen y texto.
- Razonamiento de largo horizonte: la ventana nativa de 1.000.000 de tokens y el diseño híbrido de atención permiten tareas agénticas prolongadas.
- Decodificación especulativa mediante MTP, con soporte en llama.cpp desde la build `b12969`.
- Consulta de n-gram embeddings (PLE) configurable en GPU o en host mediante `--ple`.
- Cuantizaciones optimizadas para distintos presupuestos de VRAM, incluidos presets "VRAM-FULL" con la tabla n-gram en tarjeta.
- Compatibilidad con llama.cpp (llama-server, llama-bench) y con el ecosistema Hugging Face para el modelo base (Transformers, vLLM, SGLang, TokenSpeed según la model card de Qwen).
- No se documentan en la información proporcionada capacidades de tool calling, function calling, modo "thinking" ni audio.

## Casos de uso

- Asistencia de código en local: el preset Q4_K_M (35,76 GB de pesos, 22,7 GiB de VRAM, KL 0,0423) cabe en una RTX 4090 y permite servir un modelo de 35B con 3B activos sin depender de la nube; la model card advierte de que las cuantizaciones IQ1/IQ2 son más débiles en Python, por lo que para código conviene Q4_K_M o superior.
- Agentes autónomos con contexto muy largo: la ventana nativa de 1.000.000 de tokens, combinada con MTP, hace viable mantener trazas extensas de herramientas y documentos en una misma conversación; el preset de 48 GB con Q8_0 escala hasta 256K según la model card.
- Procesamiento de documentos con imagen: la pipeline `image-text-to-text` permite extraer información de capturas, escaneos o diagramas combinados con texto largo en una sola petición.
- Servidor de inferencia self-hosted: `llama-server -hf Xylolabs/Qwen4-35B-A3B-GGUF:Q4_K_M --jinja -ngl 99 --spec-type draft-mtp --spec-draft-n-max 3` arranca un endpoint compatible con la API de OpenAI, apto para integrarse en aplicaciones internas.
- Estaciones de trabajo con VRAM limitada (16 GB): el preset IQ2_M con proyector es el que la model card recomienda como menor KL medio en 16 GB, útil para prototipado y evaluación de agentes en portátiles con GPU.
- Investigación sobre cuantización: el repositorio publica la tabla completa de KL medio, top-1 y tamaño por cuantización, además de CSV, lo que permite reproducir estudios de compromiso precisión/VRAM en llama.cpp.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Sí publica métricas de fidelidad de la cuantización frente a BF16 (KL medio sobre WikiText-2, chats y texto held-out, con `-ngl 99` y contexto de 4.096) y velocidad de decodificación en DGX Spark con Q4_K_M.

| Cuantizacion | Tamano (GB) | VRAM (GiB) | KL medio | Top-1 (%) |
|---|---:|---:|---:|---:|
| Q8_0 | 60,82 | 35,6 | 0,0242 | 94,05 |
| Q6_K | 52,68 | 28,4 | 0,0259 | 93,73 |
| Q5_K_M | 42,96 | 25,7 | 0,0302 | 93,39 |
| Q4_K_M | 35,76 | 22,7 | 0,0423 | 91,85 |
| Q4_K_S | 34,59 | 21,7 | 0,0464 | 91,49 |
| IQ4_NL | 33,55 | 20,7 | 0,0484 | 91,07 |
| IQ4_XS | 32,54 | 19,7 | 0,0552 | 91,17 |
| Q3_K_M | 31,44 | 18,8 | 0,0605 | 90,22 |
| IQ3_S | 30,36 | 17,7 | 0,0711 | 89,48 |
| 32GB-VRAM-FULL | 29,91 | 17,1 | 0,0864 | 88,30 |
| IQ3_XXS | 29,28 | 16,7 | 0,0798 | 88,51 |
| Q2_K | 28,23 | 15,7 | 0,0907 | 88,01 |
| IQ2_M | 27,16 | 14,7 | 0,1068 | 86,35 |
| IQ2_S | 26,10 | 13,8 | 0,1406 | 85,14 |
| IQ2_XS | 24,47 | 17,4 | 0,1323 | 85,55 |
| IQ2_XS_S | 24,45 | 12,2 | 0,1677 | 83,46 |
| IQ2_XXS | 23,39 | 16,4 | 0,1519 | 84,25 |
| IQ1_M | 22,34 | 15,4 | 0,1691 | 83,84 |
| 24GB-VRAM-FULL | 22,01 | 15,1 | 0,1796 | 83,26 |
| IQ1_S | 21,27 | 14,4 | 0,1938 | 82,55 |

Velocidad en DGX Spark con Q4_K_M, `-ngl 99`, media de 5 ejecuciones, 128 tokens generados (`llama-bench` commit `1d113fe`):

| Ubicacion de la tabla n-gram | pp512 (tok/s) | pp4096 (tok/s) | tg0 (tok/s) | tg4096 (tok/s) | Ano. GB |
|---|---:|---:|---:|---:|---:|
| RAM (mmap desactivado) | 2490,44 | 2524,84 | 60,38 | 58,91 | 12,49 |
| SSD (mmap activado) | 2186,30 | 2491,58 | 59,41 | 57,34 | 0,96 |

## Requisitos de hardware

- VRAM mínima: unos 12,2 GiB con IQ2_XS_S (24,45 GB de pesos); 14,7 GiB con IQ2_M; 22,7 GiB con Q4_K_M; 35,6 GiB con Q8_0 (tabla n-gram en disco, `-ngl 99`, 4.096 de contexto).
- Recomendaciones de la model card por presupuesto: IQ2_M en 16 GB (con proyector), IQ4_XS de la variante GSQ-RCO en 24 GB con contexto de 32K, Q5_K_M en 32 GB con 64K y Q8_0 en 48 GB con 256K.
- GPU de consumo: Q4_K_M cabe en una RTX 4090 (24 GB) y los presets IQ2/IQ3 en tarjetas de 16 GB o incluso de 12 GB con IQ2_XS_S. Los presets Q5, Q6 y Q8 exigen A100 40/80 GB, H100 o configuraciones multi-GPU.
- Despliegue: llama.cpp (build `b12969` o superior) con `llama-server`, `llama-bench` y soporte de MTP; el modelo base original admite además Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput: en DGX Spark con Q4_K_M se miden 60,38 tok/s de generación a 0 de contexto y 58,91 tok/s a 4.096 (tabla en RAM), con 2.490-2.525 tok/s de prefill a 512-4.096 tokens.
- La tabla n-gram añade entre 12,49 GB y menos de 1 GB de memoria anónima de proceso según resida en RAM o en SSD, con una caída de throughput de prefill de aproximadamente el 12 % al usar SSD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad cuantizada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-GGUF (Q4_K_M) | 35B totales, 3B activos | 1.000.000 nativo; 256K en preset de 48 GB | KL 0,0423 / top-1 91,85 % frente a BF16 | Apache-2.0 | Hugging Face, llama.cpp |
| Xylolabs/Qwen4-35B-A3B-GSQ-RCO-GGUF (IQ4_XS) | 35B totales, 3B activos | 32K en 24 GB | No disponible en la ficha | Apache-2.0 | Hugging Face, llama.cpp |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales, 3B activos | 1.000.000 | Referencia BF16 | Apache-2.0 | Hugging Face, vLLM, SGLang, TokenSpeed |

No se dispone en la información proporcionada de datos de otros modelos comparables de la misma categoría (MoE de ~30B activos) ni de sus cifras de benchmarks, por lo que la comparativa se limita a las variantes del propio Qwen4-35B-A3B.

## Limitaciones y advertencias

- No se han documentado sesgos conocidos del modelo en la información proporcionada; al ser un modelo multimodal, cabe esperar los sesgos habituales de sus datos de entrenamiento, que no se detallan.
- Riesgo de alucinación inherente a los modelos de lenguaje; la ausencia de benchmarks de razonamiento publicados impide cuantificarlo.
- Las cuantizaciones IQ1_S, IQ1_M, IQ2_XXS y IQ2_XS se reconstruyeron el 28 de diciembre de 2026 con 0,6 GB menos de tamaño pero peor rendimiento en Python y 4,6 GiB más de VRAM; la model card recomienda evitarlas cuando la precisión importe.
- El KL medio se degrada de forma notable por debajo de Q3: de 0,0605 en Q3_K_M a 0,1938 en IQ1_S y 0,1796 en 24GB-VRAM-FULL.
- Los idiomas soportados no están documentados en la ficha; la calidad multilingüe no puede verificarse a partir de los datos disponibles.
- El contexto práctico depende de la VRAM: 32K en 24 GB, 64K en 32 GB y 256K en 48 GB, muy por debajo de la ventana nativa de 1.000.000 de tokens.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base incluye términos propios de Qwen; conviene revisar los avisos de la ficha de Qwen/Qwen4-35B-A3B antes de producción.
- El repositorio ocupa 923,8 GB y sus archivos se actualizan periódicamente (cambios del 28, 30 y 31 de diciembre de 2026); fijar la revisión del repositorio es recomendable en despliegues reproducibles.
- Requiere llama.cpp `b12969` o superior para MTP; versiones anteriores no soportan la decodificación especulativa documentada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GSQ-RCO: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-gguf/
- Benchmarks del repositorio: BENCHMARKS.md (https://huggingface.co/Xylolabs/Qwen4-35B-A3B-GGUF/blob/main/BENCHMARKS.md)
- CSV de precisión por tamaño: accuracy-by-size.csv (https://huggingface.co/Xylolabs/Qwen4-35B-A3B-GGUF/blob/main/accuracy-by-size.csv)
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com/models/qwen4-35b-a3b
