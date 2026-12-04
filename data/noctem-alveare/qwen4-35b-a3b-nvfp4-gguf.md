# noctem-alveare/Qwen4-35B-A3B-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-NVFP4-GGUF es una conversión a formato GGUF del checkpoint NVFP4 publicado por RadixArk, que a su vez cuantiza el modelo Qwen4-35B-A3B de Qwen. El resultado es un artefacto listo para llama.cpp que empaqueta la arquitectura MoE de Qwen4 (40 capas más una capa MTP, 256 expertos con top-8) en un contenedor optimizado para GPUs Blackwell con tensor cores FP4 nativos. La conversión la firma el usuario noctem-alveare y no introduce reentrenamiento ni recalibración: solo cambia el formato de contenedor.

La relevancia de esta ficha es doble. Por un lado, demuestra que un modelo MoE con 20.480 millones de parámetros reales en safetensors puede servirse en una GPU de 32 GB manteniendo los expertos en NVFP4 y delegando la tabla engram (PLE) de 20,5 GB a la CPU. Por otro, expone las peculiaridades de convertir checkpoints ModelOpt a GGUF: escalas por experto, escalas de activación y una tabla PLE en FP8 E4M3 que requiere parchear el convertidor para no perder su escala escalar.

El contexto declarado es de 1.048.576 tokens, aunque la configuración de ejemplo del autor arranca con 16.384 y recomienda bajar a 8.192 en tarjetas de 16 GB. La licencia es Apache-2.0 y el idioma declarado en la model card es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capa MTP y tabla engram (PLE); 40 capas + 1 capa MTP |
| Parametros totales | 20.480.458.753 (dato real de safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B aproximados (256 expertos, top-8) |
| Longitud de contexto | 1.048.576 tokens (declarado); ejemplo de ejecución con 16.384 |
| Tipos de cuantizacion | Expertos NVFP4 (W4A4), densos Q8_0, PLE FP8 E4M3, torre de visión y cabeza MTP en BF16 |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tres ficheros: backbone 22,1 GB, PLE 20,5 GB, mmproj 903 MB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 40 capas más una capa MTP (multi-token prediction) para decodificación especulativa. Cada capa enruta entre 256 expertos con top-8, dimensión oculta 2048 y FFN de experto 512. El checkpoint incorpora además una tabla engram PLE (per-layer embedding) de 128 × 160.003.584 entradas en FP8 E4M3 con escala escalar 0,005126953125, que actúa como memoria n-gram por capa. La torre de visión corresponde a Qwen3-VL y se exporta como proyector BF16 independiente.

No hay información sobre el entrenamiento original de Qwen4-35B-A3B en la documentación proporcionada: no se detallan tokens, composición del dataset ni si hubo RLHF o DPO. La conversión a GGUF se hizo con `convert_hf_to_gguf.py` de llama.cpp (commit `d8c5a34`) y un parche local: `--ple-only` eliminaba `per_layer_token_embd.scale`, que el runtime busca con `TENSOR_NOT_REQUIRED` y habría caído a 1.0, un error de 195× en la tabla engram. El parche conserva la escala junto a la tabla. Los 120 tensores de expertos NVFP4 mantienen los códigos calibrados de RadixArk y sus escalas de activación por experto; los tensores densos quedan en Q8_0 (594 de 707) sin restos de BF16/F16.

## Capacidades

- Generación de texto y razonamiento en inglés, con sanity check verificado (`17 * 23 = 391`) y definiciones coherentes según el autor.
- Capacidad multimodal: incluye torre de visión Qwen3-VL exportada como `mmproj` BF16, por lo que acepta entrada de imagen además de texto.
- Decodificación especulativa mediante la cabeza MTP (`--spec-type draft-mtp`), que acelera la generación usando predicciones multi-token.
- Memoria n-gram por capa (engram PLE) que aporta contexto léxico adicional, a costa de latencia en los primeros tokens de cada contexto n-gram nuevo.
- No hay mención explícita a tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documenta modo thinking ni soporte de audio.

## Casos de uso

- Despliegue local en estación de trabajo con GPU Blackwell de 32 GB: el par backbone + PLE cabe con `--load-mode mmap --lazy-mode on` y PLE en CPU, permitiendo servir un MoE de 20B reales sin clúster.
- Asistente de documentación técnica en inglés: la ventana de 1M tokens permite ingerir manuales completos y hacer preguntas sobre ellos, aunque en la práctica conviene limitar `-c` a 16k-32k por memoria.
- Análisis de capturas y diagramas: la torre de visión Qwen3-VL permite extraer texto y describir figuras en pipelines de documentación técnica.
- Prototipado de agentes con decodificación especulativa: la cabeza MTP con `--spec-draft-n-max 2` reduce el coste por token en flujos de generación larga.
- Servidor HTTP compatible con la API de llama.cpp: el ejemplo usa `llama-server` en el puerto 8080, integrable como backend de aplicaciones web o plugins de IDE.
- Evaluación comparativa de cuantizaciones: útil para medir la degradación de NVFP4 frente a BF16 en tareas de razonamiento y matemáticas antes de adoptar el checkpoint original en vLLM o SGLang.
- Experimentación con memoria engram: la tabla PLE separada permite estudiar el efecto del contexto n-gram en la perplejidad sin recargar el backbone.

## Benchmarks y rendimiento

Mediciones del autor en una RTX PRO 4500 Blackwell (32 GB), PLE en CPU y contexto de 4k. Son un único equipo y una única configuración; el propio autor recomienda reproducirlas.

| Prueba | Resultado |
|---|---|
| Procesamiento de prompt (prompt corto) | 501 t/s |
| Procesamiento de prompt (bench de 641 tokens) | 2926 t/s |
| Generación de tokens | 129–132 t/s |
| Carga del par completo (43 GB) | menos de un minuto con mmap + lazy |
| Sanity check aritmético | `17 * 23 = 391` correcto |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 22,1 GB para el backbone en NVFP4 + Q8_0; la PLE de 20,5 GB puede residir en CPU o sumarse a VRAM si hay 64 GB o más.
- GPU recomendadas: Blackwell con FP4 nativo (sm_120/sm_121), como RTX PRO 4500/6000 Blackwell o B200, para aprovechar la aceleración W4A4.
- En GPUs anteriores a Blackwell, llama.cpp ejecuta NVFP4 con activaciones Q8: se mantiene el ahorro de memoria pero se pierde la ventaja de velocidad FP4.
- Cabe en consumer GPU de 32 GB (RTX 5090 y similares) con PLE en CPU; en tarjetas de 16 GB hay que añadir `-ncmoe 20` y bajar el contexto a 8.192.
- Despliegue: exclusivamente llama.cpp, build 12973 o superior con soporte `qwen4exp` y NVFP4; imagen oficial `ghcr.io/ggml-org/llama.cpp:full-cuda13`. No probado en vLLM ni SGLang.
- Throughput medido: 129–132 t/s de generación y hasta 2.926 t/s de prefill en el equipo de referencia.
- Latencia adicional: las consultas a la tabla engram son CPU-bound y penalizan los primeros tokens de cada contexto n-gram nuevo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-GGUF (este) | 20,48B reales, ~3B activos | 1.048.576 | NVFP4 + Q8_0 + FP8 PLE | Apache-2.0 | GGUF en HF, solo llama.cpp |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 20,48B reales, ~3B activos | 1.048.576 | NVFP4 | Apache-2.0 | Safetensors en HF, para vLLM/SGLang |
| Qwen4-35B-A3B (original) | 20,48B reales, ~3B activos | 1.048.576 | BF16 | Apache-2.0 | Safetensors en HF |

La comparación con otras familias (Mixtral, DeepSeek MoE, Llama 4) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los expertos están en 4 bits: la calidad esperada es la del release NVFP4 de RadixArk, no la del modelo BF16.
- La tabla engram añade latencia en CPU en los primeros tokens de cada contexto n-gram nuevo; puede notarse en cargas interactivas.
- Solo probado en llama.cpp; usuarios de vLLM o SGLang deben usar el checkpoint original.
- Las cifras de rendimiento provienen de una sola máquina y configuración; hay que reproducirlas antes de dimensionar producción.
- El idioma declarado es únicamente inglés; el rendimiento en castellano no está verificado.
- Riesgo de alucinación no cuantificado: no hay benchmarks de fidelidad publicados.
- La licencia Apache-2.0 permite uso comercial, pero exige atribución a RadixArk y Qwen; conviene revisar también los términos del modelo base original.
- El parche del convertidor (`--ple-only` con pérdida de escala) es un fallo upstream pendiente de reportar; conversiones futuras sin el parche producirían un modelo silenciosamente degradado.
- El nombre comercial "35B-A3B" no coincide con los 20,48B reales de safetensors; hay que dimensionar hardware con la cifra real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noctem-alveare/Qwen4-35B-A3B-NVFP4-GGUF
- Modelo base cuantizado: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen Docker de llama.cpp: ghcr.io/ggml-org/llama.cpp:full-cuda13
- Script de conversión: `convert_hf_to_gguf.py` en el repositorio de llama.cpp
