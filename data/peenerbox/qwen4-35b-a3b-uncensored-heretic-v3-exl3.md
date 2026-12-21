# peenerbox/Qwen4-35B-A3B-Uncensored-Heretic-v3-exl3

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v3-exl3 es una cuantización EXL3 (formato propietario de ExLlamaV3) del modelo OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3, un modelo MoE multimodal de arquitectura Qwen4 con 35.000 millones de parámetros totales y 3.000 millones de parámetros activos por token. La cuantización la ha realizado el usuario peenerbox y está optimizada específicamente para GPUs Intel Arc Pro B70 (32 GB y 64 GB) mediante el servidor de inferencia xe-serve.

El modelo base es una variante "uncensored" (sin filtros de contenido) del Qwen4-35B-A3B, con capacidades de visión (pipeline image-text-to-text), atención dispersa (sparse attention) y soporte multilingüe en inglés, alemán y chino. La cuantización EXL3 reduce el peso en disco a 20,43 GiB en la revisión de 4,35 bits por peso (1× B70) o unos 27 GiB en la de 6,08 bits por peso (2× B70), manteniendo el tower de visión en BF16 y el backbone en 8 bits.

Su relevancia radica en que permite ejecutar un modelo MoE de 35B con contexto de hasta 1 millón de tokens en hardware Intel Arc consumer/prosumer, un nicho con escaso soporte de cuantizaciones de alta calidad. La ficha debe leerse con cautela: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado benchmarks estándar (MMLU, HumanEval, etc.).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (qwen4_moe) con atención dispersa y tower de visión |
| Parametros totales | 35B (según nombre del modelo; no se detalla desglose) |
| Parametros activos | 3B (A3B, según nombre del modelo) |
| Longitud de contexto | Hasta 524.288 tokens (1× B70) o 1.048.576 tokens (2× B70) con KV en INT8 |
| Tipos de cuantizacion | EXL3 (codebook mul1), 4,35 bpw y 6,08 bpw; Spine y lm_head en 8 bits; visión en BF16 |
| Idiomas soportados | Inglés, alemán, chino, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (exllamav3), safetensors; requiere tabla PLE externa (ngram_int8_row128.bin o ngram_bf16.bin) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen4 con atención dispersa (sparse attention, con `first_sparse_pos = 2051`), tower de visión para entrada image-text-to-text y un mecanismo PLE (ngram embedding) que se distribuye como tabla externa. La cuantización EXL3 se realizó con exllamav3 v1.7.4 sobre una NVIDIA RTX PRO 6000 de 96 GB, usando calibración de 512.000 tokens con `-cr 125 -cc 4096`, Hessians ponderados por afinidad de experto (`-mae 0.01`) y codebook `mul1`. La revisión de 4,35 bpw asigna 5,0 bpw a las capas de borde (0-2 y 37-39) y 4,0 bpw a las capas centrales (3-36); la de 6,08 bpw usa 6,0 bpw uniforme en las 40 capas. El Spine (`linear_attn`, `self_attn`, `shared_expert`) y el `lm_head` se mantienen en 8 bits, y el tower de visión en BF16 con residencia en RAM.

No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens vistos, ni si se aplicaron técnicas de RLHF, DPO u otras. El sufijo "Uncensored-Heretic" indica que el modelo base ha sido modificado para eliminar o reducir los filtros de contenido, pero no se documenta el método empleado.

## Capacidades

- Generación de texto y razonamiento en inglés, alemán y chino.
- Generación de código (verificado con Python en los benchmarks del autor).
- Capacidades de visión: entrada image-text-to-text mediante tower de visión en BF16.
- Contexto largo: hasta 524.288 tokens (1× B70) o 1.048.576 tokens (2× B70) con KV en INT8.
- Decodificación especulativa DFlash-2 (con `--dflash-k 7`), con tasas de aceptación del 35,9 % al 46,8 % según el test.
- Atención dispersa nativa de Qwen4.
- Modo "uncensored": sin filtros de contenido del modelo base.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Inferencia local en Intel Arc Pro B70: el modelo está diseñado y verificado para xe-serve en 1× B70 (32 GB) o 2× B70 (64 GB), permitiendo ejecutar un MoE de 35B en hardware Intel con decodificación de ~170-226 tok/s.
- Procesamiento de documentos largos con visión: la combinación de contexto de hasta 1M tokens y tower de visión permite analizar documentos extensos con imágenes (informes, PDFs escaneados) en una sola pasada.
- Generación de código en local: verificado con Python en los benchmarks del autor; adecuado para entornos sin conexión o con requisitos de privacidad.
- Investigación sobre modelos sin censura: útil para estudiar comportamiento de modelos "uncensored" y comparar con versiones alineadas.
- Traducción y generación multilingüe inglés-alemán-chino: el test de prosa alemana muestra ausencia de deriva de idioma.
- Pruebas de recuperación en contexto largo (NIAH): el test passkey con 7.288 tokens de prompt supera la prueba (NIAH_PASS = True) en 0,9 s.
- Evaluación de cuantizaciones EXL3: las dos revisiones (4,35 y 6,08 bpw) sirven para comparar calidad frente a tamaño en hardware Intel.

## Benchmarks y rendimiento

Datos publicados por el autor en 1× Intel Arc Pro B70 (32 GB), xe-serve v0.18.0, KV INT8, `--max-seq 524288`, sampling `--temp 1.0 --top-p 0.95 --top-k 20`:

| Revision | Test | Prompt tokens | Prefill (tok/s) | Decode (tok/s) | DFlash-2 accept | Resultado |
|---|---|---:|---:|---:|---:|---|
| 4.35bpw_s8_h8_1xb70 | Prosa alemana + código Python (1024 tok) | 81 | 958,0 | 170,71 | 35,9 % | Alemán y código limpios, sin deriva |
| 4.35bpw_s8_h8_1xb70 | Prefill contexto largo + passkey NIAH | 7.288 | 9.111,5 | 225,98 | 46,8 % | NIAH_PASS = True (0,9 s) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 18,65 GiB en GPU para la revisión 4,35 bpw (con visión en RAM) sobre 1× B70 de 32 GB; ~13,5 GiB por GPU para la revisión 6,08 bpw en 2× B70 (64 GB total).
- GPU recomendadas: Intel Arc Pro B70 (1× 32 GB o 2× 64 GB con `--tp 2`). La cuantización se generó en NVIDIA RTX PRO 6000 96 GB, pero el despliegue verificado es en Intel Arc.
- No cabe en GPUs consumer NVIDIA típicas (RTX 4090 24 GB) sin reducir contexto o cuantización adicional; no se documenta soporte para ellas.
- Opciones de despliegue: xe-serve v0.18.0+ (servidor específico para EXL3 en Intel Arc). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 958 tok/s (prompt corto) a 9.111 tok/s (contexto largo); decode de 170,71 a 225,98 tok/s en 1× B70 según el test.
- Requiere tabla PLE externa (`ngram_int8_row128.bin` o `ngram_bf16.bin`) y, opcionalmente, modelo DFlash-2 para decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Heretic-v3-exl3 (este) | 35B totales / 3B activos | Hasta 1M (2× B70) | Apache 2.0 | Hugging Face (0 descargas) | Cuantización EXL3 para Intel Arc |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3 | 35B / 3B | No disponible | No disponible | Hugging Face | Modelo base en BF16 |
| Qwen4-35B-A3B (versión estándar) | 35B / 3B | No disponible | No disponible | No disponible | Modelo original con alineación |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. La comparativa se limita a parámetros, contexto y licencia; no hay benchmarks que permitan comparar calidad.

## Limitaciones y advertencias

- Modelo "uncensored": no aplica filtros de contenido; puede generar material sensible, ofensivo o inseguro. No apto para producción sin capas de moderación externas.
- Riesgo de alucinación no cuantificado: no hay benchmarks de fidelidad ni evaluaciones de seguridad publicadas.
- 0 descargas y 0 likes en el momento de la consulta: proyecto sin validación comunitaria.
- Requiere hardware Intel Arc Pro B70 y xe-serve; no es portable a otros backends sin reconversión.
- Dependencia de tabla PLE externa y, opcionalmente, de DFlash-2; el despliegue no es autocontenido.
- Idiomas limitados a inglés, alemán y chino; no se documenta español.
- La cuantización a 4,35 bpw puede degradar calidad frente al BF16 original; no hay evaluación comparativa publicada.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza "uncensored" traslada la responsabilidad de moderación al desplegador.
- El modelo base no documenta dataset de entrenamiento ni método de eliminación de filtros.

## Enlaces

- Hugging Face: https://huggingface.co/peenerbox/Qwen4-35B-A3B-Uncensored-Heretic-v3-exl3
- Modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Guía de conversión EXL3 de xe-serve: https://github.com/SergiioB/xe-serve/blob/main/docs/EXL3-CONVERSION-GUIDE.md
- Repositorio xe-serve: https://github.com/SergiioB/xe-serve
- Tabla PLE compartida: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE
