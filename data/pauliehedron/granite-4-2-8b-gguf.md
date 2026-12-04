# Pauliehedron/granite-4.2-8b-GGUF

## Resumen

Pauliehedron/granite-4.2-8b-GGUF es una colección de cuantizaciones GGUF del modelo denso IBM Granite 4.2 8B, publicada por el usuario Pauliehedron. No se trata de un modelo nuevo, sino de un artefacto de distribución: el autor convierte los pesos originales de IBM a formato GGUF mediante la cadena `convert_hf_to_gguf.py` de llama.cpp y genera varias compresiones con calibración imatrix propia, además de transcribir a GGUF las versiones FP4 oficiales de IBM (MXFP4 y NVFP4). El objetivo es facilitar la inferencia local y en CPU/GPU de consumo con llama.cpp y gmlx.

El modelo base es un transformer denso de 8.791.592.960 parámetros (aproximadamente 8,8 mil millones), sin mezcla de expertos ni cabeza MTP. La licencia del modelo base y de este repositorio es Apache 2.0, lo que permite uso comercial sin restricciones adicionales. El repositorio ocupa 85,4 GB e incluye desde una referencia F16 de 17,60 GB hasta cuantizaciones de 4 bits de entre 4,82 y 5,88 GB.

La relevancia de esta ficha radica en que el autor publica mediciones reproducibles de calidad (KLD frente a la referencia F16) y de rendimiento (prefill y decodificación a 32K y 64K de contexto) en un Apple M1 Max, lo que permite elegir la cuantización adecuada con datos concretos en lugar de estimaciones. El modelo está etiquetado únicamente en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia IBM Granite 4.2), sin MoE ni cabeza MTP |
| Parametros totales | 8.791.592.960 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (las mediciones se realizan a 32K y 64K) |
| Tipos de cuantizacion | F16, Q6_K, Q4_K_M, IQ4_NL, IQ4_XS, MXFP4, NVFP4 (todas con imatrix salvo las FP4) |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (contenedor uniforme de 363 tensores densos y 81 tensores F32 pequeños para normas/rope/freqs) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 8,8 mil millones de parámetros. El contenedor GGUF generado por el autor mantiene una estructura uniforme en todas las compresiones densas: 282 tensores principales más 81 tensores F32 pequeños para normas, rope y frecuencias. Las transcripciones FP4 añaden sus tensores de escala por tensor. No hay mezcla de expertos ni cabeza de predicción multi-token (MTP) en esta familia.

El proceso de cuantización combina dos vías. Las compresiones propias (Q6_K, Q4_K_M, IQ4_NL, IQ4_XS) se generan a partir de safetensors mediante `convert_hf_to_gguf.py` a F16, seguido de `llama-imatrix` para calibrar y `llama-quantize --imatrix` por cuantización; el imatrix de calibración está en el repositorio, aunque el corpus de calibración no. Las transcripciones FP4 parten de los checkpoints oficiales de IBM cuantizados con llm-compressor (esquema GPTQ, tamaño de bloque 128, orden de activación estático, calibrado sobre 2.000 muestras SFT); la cuantización es de IBM y la transcripción al contenedor GGUF es del autor, con re-codificación de las proyecciones q/k de atención del MXFP4 desde los valores canónicos del F16 de la familia.

## Capacidades

- Generación de texto conversacional en inglés, con etiquetas `conversational` en el pipeline.
- Razonamiento y respuesta a instrucciones heredados del modelo base IBM Granite 4.2 8B.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Ejecución local mediante llama.cpp y gmlx, incluidas rutas específicas para FP4.
- Soporte de decodificación con contexto largo: las mediciones cubren profundidades de 32K y 64K sin cuantización de KV ni atención dispersa.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni modo de razonamiento explícito; deben verificarse en la model card del modelo base.

## Casos de uso

- Inferencia local en estaciones de trabajo Apple Silicon: el autor mide Q6_K a 280 tokens/s de prefill y 21,4 tokens/s de decodificación a 32K de contexto en un M1 Max de 64 GB, lo que permite asistentes conversacionales interactivos sin GPU dedicada.
- Servicio de chat con contexto largo en un solo equipo: a 64K de profundidad, Q6_K mantiene 194 tokens/s de prefill y 14,6 tokens/s de decodificación con 17 GB de RSS, adecuado para resumir documentos extensos o mantener historiales largos.
- Despliegue con restricciones de memoria: IQ4_XS ocupa 4,82 GB y Q4_K_M 5,35 GB, lo que permite ejecutar el modelo en portátiles con 8-16 GB de RAM unificada o GPU de consumo.
- Evaluación de calidad de cuantizaciones: los valores KLD publicados (0,1097 para Q6_K, 0,2858 para Q4_K_M, 0,3122 para IQ4_NL, 0,3142 para IQ4_XS) permiten seleccionar el compromiso tamaño/calidad con criterio medido.
- Prototipado de pipelines con FP4 en hardware compatible: las transcripciones MXFP4 (5,88 GB) y NVFP4 (6,13 GB) permiten probar rutas de cuantización de IBM en formato GGUF, con la advertencia de que solo son accesibles vía gmlx.
- Integración en herramientas de línea de comandos y agentes locales basados en llama.cpp: el formato GGUF y la licencia Apache 2.0 facilitan el empaquetado en aplicaciones de escritorio y scripts de automatización.
- Reproducibilidad de experimentos: el repositorio incluye el F16 de referencia y el imatrix de calibración, lo que permite recalcular logits y comparar cuantizaciones en el mismo host.

## Benchmarks y rendimiento

Calidad medida por el autor el 25 de noviembre de 2026 sobre WikiText-2 (test, `wiki.test.raw`), n_ctx 8192, 8 chunks, referencia F16 generada en la misma sesión. La estadística es KLD media; la columna de instrumento indica la herramienta empleada.

| Cuantizacion | KLD (instrumento) | Same-top | Nota |
|---|---|---|---|
| F16 (referencia) | — | — | Referencia en sesión |
| Q6_K (imatrix) | 0,1097 (llama-perplexity) | 94,5% | Cola 99%: 2,72 |
| Q4_K_M (imatrix) | 0,2858 (llama-perplexity) | 87,6% | Cola 99%: 8,09 |
| IQ4_NL (imatrix) | 0,3122 (llama-perplexity) | 86,7% | Cola 99%: 8,37 |
| IQ4_XS (imatrix) | 0,3142 (llama-perplexity) | 86,6% | Cola 99%: 8,38 |
| NVFP4 | 0,3773 (gmlx kld) | 84,2% | Instrumento alternativo |
| MXFP4 | 0,8801 (gmlx kld) | 73,3% | Instrumento alternativo |

Rendimiento en Apple M1 Max (32 núcleos GPU, 64 GB de memoria unificada), un solo flujo, prefill (pp) y decodificación (tg) en tokens/s, y RSS medido con el protocolo de estado de `llama-bench`:

| Cuantizacion | 32K pp / tg | 64K pp / tg | RSS @32K / @64K (MB) |
|---|---|---|---|
| Q6_K (imatrix) | 280,0 / 21,4 | 194,0 / 14,6 | 13.108 / 17.039 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este artefacto ni para el modelo base.

## Requisitos de hardware

- VRAM/RAM según cuantización: F16 17,60 GB; Q6_K 7,22 GB; Q4_K_M 5,35 GB; IQ4_NL 5,08 GB; IQ4_XS 4,82 GB; MXFP4 5,88 GB; NVFP4 6,13 GB.
- Memoria residente medida con KV a contexto largo: 13.108 MB a 32K y 17.039 MB a 64K para Q6_K, sin cuantización de KV.
- GPU de consumo: las cuantizaciones de 4 bits (IQ4_XS, IQ4_NL, Q4_K_M) caben en GPUs con 8 GB o más de VRAM; Q6_K requiere al menos 8-10 GB y contexto moderado.
- GPU de datacenter: A100, H100 y similares pueden servir F16 o Q6_K con contexto largo; no se proporcionan mediciones en estas plataformas.
- Apple Silicon: validado en M1 Max de 64 GB; el rendimiento en otros chips no está documentado.
- Opciones de despliegue: llama.cpp para todas las cuantizaciones densas; gmlx 0.5.7 es necesario para las transcripciones FP4 (MXFP4 y NVFP4), que no son rutas estándar de llama.cpp.
- Throughput conocido: únicamente los valores de la tabla anterior (Q6_K en M1 Max); no hay datos de latencia para el resto de cuantizaciones.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento del modelo base frente a alternativas, por lo que la comparación se limita a características del artefacto.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Granite 4.2 8B GGUF (este repositorio) | 8,79B | No disponible | Apache 2.0 | GGUF (F16 a IQ4_XS, MXFP4, NVFP4) | Mediciones KLD y de velocidad publicadas |
| IBM Granite 4.2 8B (original) | 8,79B | No disponible | Apache 2.0 | Safetensors | Pesos de referencia; requiere conversión para llama.cpp |
| IBM Granite 4.2 8B MXFP4/NVFP4 (oficial) | 8,79B | No disponible | Apache 2.0 | Safetensors comprimidos (GPTQ, bloque 128) | Cuantización de IBM; este repositorio ofrece transcripción GGUF |

No se han identificado en la información disponible otros modelos comparables de la misma categoría con datos verificables.

## Limitaciones y advertencias

- El modelo está etiquetado únicamente en inglés; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Las mediciones de calidad y velocidad provienen de un único host (M1 Max) y de una única sesión; no son extrapolables a otras plataformas.
- Las filas NVFP4 y MXFP4 usan un instrumento distinto (gmlx kld) y no son directamente comparables con las filas medidas con llama-perplexity; el propio autor advierte que no se mezclan silenciosamente.
- MXFP4 presenta un KLD de 0,8801 y un same-top del 73,3%, muy por debajo de las alternativas de 4 bits; no es recomendable para producción sin validación específica.
- La re-derivación byte-exacta de las cuantizaciones propias requiere el corpus de calibración, que no está incluido en el repositorio; solo se incluye el imatrix numérico.
- Las transcripciones FP4 solo funcionan con gmlx, no con llama.cpp estándar, lo que limita su portabilidad.
- Riesgo de alucinación y sesgos heredados del modelo base IBM Granite 4.2 8B; no se documentan evaluaciones de sesgo en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base de IBM por si añaden condiciones adicionales.
- El repositorio tiene 0 likes y una fecha de creación posterior a la de los pesos base; la comunidad de validación es reducida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pauliehedron/granite-4.2-8b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Versión MXFP4 oficial de IBM: https://huggingface.co/ibm-granite/granite-4.2-8b-mxfp4
- Versión NVFP4 oficial de IBM: https://huggingface.co/ibm-granite/granite-4.2-8b-nvfp4
- llama.cpp: https://github.com/ggml-org/llama.cpp
- gmlx: https://github.com/asher/gmlx
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
