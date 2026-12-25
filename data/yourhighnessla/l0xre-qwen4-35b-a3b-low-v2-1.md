# YourHighnessLA/L0xRE-Qwen4-35B-A3B-Low-v2.1

## Resumen

L0xRE-Qwen4-35B-A3B-Low-v2.1 es una cuantización GGUF publicada por el usuario YourHighnessLA sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token (inferido del sufijo A3B). La publicación se distribuye en dos ficheros GGUF principales más un borrador especulativo DFlash2 y un proyector de visión BF16, con el objetivo de ejecutar el modelo con la práctica totalidad de los pesos en una GPU de 12 GB de VRAM.

El interés de esta ficha radica en que el autor afirma que el cuerpo y la cabeza del modelo ocupan 9 GiB o menos en GPU, trasladando la tabla PLE (`per_layer_token_embd`) a memoria del host, y que soporta contextos de hasta 1 millón de tokens con decodificación especulativa y scoring disperso por bloques. Es una variante orientada al despliegue local en hardware de consumo, con requisitos de runtime propios.

La información disponible procede únicamente de la model card y de los metadatos de Hugging Face; no hay datos sobre entrenamiento, benchmarks estándar ni temática de entrenamiento adicional. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con QSA y scoring disperso por bloques; decodificación especulativa DFlash2 |
| Parametros totales | 35B (según nombre del modelo; alcance del recuento sin verificar) |
| Parametros activos | ~3B (inferido del sufijo A3B) |
| Longitud de contexto | Hasta 1M tokens (etiqueta `1m-context`); medido a 512K y 1M en la model card |
| Tipos de cuantizacion | GGUF; PLE en Q5_1, drafter en Q6_K, proyector de visión BF16; cuantización del cuerpo no especificada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repartido en dos shards) + GGUF drafter + GGUF mmproj |

Ficheros publicados en el repositorio (tamaño total del repo: 27,3 GB):

| Fichero | Tamano | Funcion |
|---|---:|---|
| `L0xRE-Qwen4-35B-A3B-Low-v2.1-00001-of-00002.gguf` | 10.675.505.472 bytes | Cuerpo + cabeza en GPU + `token_embd.weight` en CPU |
| `L0xRE-Qwen4-35B-A3B-Low-v2.1-00002-of-00002.gguf` | 15.360.344.256 bytes | Tabla PLE n-gram en Q5_1, mapeada en host |
| `qwen4-dflash2-q6_k.gguf` | 335.232.064 bytes | Borrador especulativo DFlash2 Q6_K |
| `mmproj-Qwen4-35B-A3B-BF16.gguf` | 902.822.144 bytes | Proyector de visión BF16 bajo demanda |

## Arquitectura y entrenamiento

Se trata de una cuantización GGUF de un modelo Qwen4 de 35B con arquitectura MoE y unos 3B parámetros activos. La model card menciona QSA (mecanismo de atención propio de la familia Qwen4) y *tiled sparse scoring*, y describe la división del tensor `per_layer_token_embd` (PLE) en una tabla n-gram almacenada en el segundo shard y mapeada en memoria del host. El modelo base es Qwen/Qwen4-35B-A3B; el autor solo documenta el procedimiento de cuantización, no datos de entrenamiento del modelo original ni del proceso de destilación o ajuste.

El pipeline de inferencia recomendado combina el borrador especulativo `qwen4-dflash2-q6_k.gguf` con verificación lineal (`--spec-draft-n-max 3`), lo que permite acelerar la decodificación manteniendo los pesos principales dentro de la GPU. El proyector de visión BF16 se carga bajo demanda para capacidades multimodales. Todo el conjunto depende de un runtime propio, L0xRE (v0.1.8 o superior; L0xRE-NEXT v0.2.1 recomendado), que no es compatible con llama.cpp, Ollama, vLLM ni TGI estándar.

## Capacidades

- Generación de texto conversacional (pipeline no disponible en metadata, tag `conversational` y `endpoints_compatible`).
- Ventana de contexto de hasta 1M tokens, con mediciones del autor a 10K, 90K, 512K y 1M.
- Pipeline multimodal: proyector de visión BF16 suministrado (`mmproj-Qwen4-35B-A3B-BF16.gguf`).
- Decodificación especulativa con borrador DFlash2 (hasta 3 tokens verificados por ronda).
- Scoring disperso por bloques (tiled sparse scoring) para reducir coste de atención en contextos largos.
- Capacidad de razonamiento, código y matemáticas presumida por la familia Qwen4, pero no documentada en la model card.
- Soporte de tool calling, agentes y multi-step reasoning: no documentado en la información disponible.
- Capacidades multilingües: no disponibles (la model card no declara idiomas).

## Casos de uso

- Asistencia de código en local: con ventana de 1M tokens y decodificación especulativa, puede cargar un repositorio completo y generar parches sin salir de la máquina del desarrollador, siempre que se use el runtime L0xRE.
- Análisis de documentos extensos: procesar manuales de cientos de miles de tokens manteniendo 9 GiB del modelo en GPU y el resto en host, útil en portátiles con GPU de 12 GB.
- Resumen y extracción sobre corpus legales o técnicos: la ventana de 1M tokens permite resumir expedientes completos sin chunking agresivo, reduciendo pérdidas de contexto entre fragmentos.
- Prototipado multimodal sobre hardware de consumo: gracias al proyector BF16 `mmproj`, se pueden realizar tareas de descripción de imagen o pregunta-respuesta visual en una RTX 3060 de 12 GB.
- Evaluación de modelos MoE en investigación: la arquitectura A3B (3B activos) y las métricas de throughput del autor (hasta 428 t/s de decodificación en RTX 5090) facilitan experimentos de prompting iterativos.
- Despliegue detrás de una API compatible con `endpoints_compatible`: el tag indica compatibilidad con el estándar de endpoints, lo que permite integrarlo como backend conversacional en un servicio interno.
- Benchmarking de decodificación especulativa: el drafter DFlash2 Q6_K y las métricas de PPL (WikiText-2 PPL 7.7104) sirven como referencia para comparar estrategias especulativas en otros modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos cuantitativos provienen de la model card del autor:

| Metrica | Valor | Contexto |
|---|---:|---|
| WikiText-2 PPL | 7.7104 | — |
| Decode narrativa (RTX 3060 12 GB, v0.1.8) | 69,93 t/s | 1M, `-b 2048 -ub 1024 --spec-draft-n-max 3` |
| Decode código (RTX 3060 12 GB, v0.1.8) | 106,76 t/s | Mismo perfil |
| Prefill 10K | 1.261,88 t/s | RTX 3060 12 GB |
| Prefill 90K | 1.176,10 t/s | RTX 3060 12 GB |
| Decode 90K | 90,02 t/s | RTX 3060 12 GB |
| VRAM pico | 11.217 MiB | RTX 3060 12 GB |
| Decode (RTX 5090, v0.1.8) | 114-145 t/s | 1M `n_max=3` |
| Prefill 90K (RTX 5090) | 5.404-5.436 t/s | 1M `n_max=3` |

Rendimiento con L0xRE-NEXT v0.2.1:

| GPU | Perfil | Decode ensayo / codigo (t/s) | Mejora vs v0.2.0 prompt corto | Mejora vs v0.2.0 tras 20K tokens | Prefill 10K (t/s) | Pico MiB |
|---|---|---:|---:|---:|---:|---:|
| RTX 5090 | `qwen4-1m` | 273 / 428 | +40% / +50% | +62% / +63% | 6.283 | 11.878 |
| RTX 4090 | `qwen4-1m` | 217 / 327 | +24% / +29% | +44% / +46% | 6.716 | 11.766 |
| RTX 3060 | `qwen4-1m` | 125 / 178 | +13% / +15% | +21% / +22% | 1.975 | 11.375 |
| RTX 3060 | `qwen4-reduced-12gb` | 114 / 161 | +12% / +15% | — | — | 10.227 |
| RTX 3060 | `qwen4-8gb` | 88 / 118 | +9% / +10% | — | — | 5.871 |

Nota del autor: los perfiles `qwen4-reduced-12gb` y `qwen4-8gb` mantienen parte de los expertos en memoria de CPU; los porcentajes comparan tiempo por ronda de borrador.

## Requisitos de hardware

- VRAM: el autor declara que todos los pesos en GPU caben en 12 GB tanto a 512K como a 1M de contexto; el pico medido en RTX 3060 12 GB es de 11.375 MiB (perfil `qwen4-1m`, v0.2.1).
- GPU recomendadas según la model card: RTX 3060 12 GB (mínimo práctico), RTX 4090 (300 W) y RTX 5090 como referencia de máximo rendimiento.
- Cabe en GPU de consumo con 12 GB o más; con perfiles `qwen4-8gb` (pico ~5.871 MiB) el requisito baja a una GPU de 8 GB, a cambio de mantener expertos en CPU.
- Despliegue: exclusivamente con el runtime propietario L0xRE v0.1.8+ (recomendado L0xRE-NEXT v0.2.1). No se documenta soporte en llama.cpp, Ollama, vLLM ni TGI.
- Throughput declarado: hasta 428 t/s de decode en RTX 5090 (código, 1M), 327 t/s en RTX 4090 y 178 t/s en RTX 3060; prefill de 90K entre 1.176 t/s (RTX 3060) y 5.436 t/s (RTX 5090).
- Almacenamiento: 27,3 GB para el conjunto de ficheros del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros (total / activos) | Contexto | Licencia | Formato / runtime |
|---|---|---|---|---|
| L0xRE-Qwen4-35B-A3B-Low-v2.1 | 35B / ~3B | Hasta 1M | Apache 2.0 | GGUF; L0xRE runtime |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B / ~3B | No documentado en la información disponible | Apache 2.0 (heredada) | Pesos originales, safetensors presumible; runtime estándar del modelo base |
| Otras variantes MoE cuantizadas (p. ej. Qwen3 MoE GGUF) | No disponible | No disponible | No disponible | GGUF; llama.cpp/Ollama |

La comparativa se limita al modelo base y a variantes GGUF de la misma familia MoE; no hay datos suficientes en la información proporcionada para establecer otras comparaciones cuantitativas (benchmarks, PPL de referencia o latencias equivalentes).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card. Heredados del modelo base Qwen4-35B-A3B, no disponibles.
- Riesgo de alucinación: no evaluado en la información disponible; el PPL de WikiText-2 (7,71) solo mide modelado de lenguaje, no fiabilidad factual.
- Idiomas: no declarados; no hay garantía de calidad multilingüe.
- Restricciones de licencia: Apache 2.0 permitiría uso comercial, pero la cuantización es una modificación y la licencia del modelo base Qwen4 no está explicitada en la información disponible; conviene verificar la licencia del modelo base antes de uso comercial.
- Dependencia fuerte de un runtime propietario (L0xRE, versiones v0.1.8+ / v0.2.1). El conjunto no es portable a llama.cpp, vLLM u Ollama sin ingeniería adicional; esto introduce riesgo de cadena de suministro y de mantenimiento.
- Perfiles `qwen4-reduced-12gb` y `qwen4-8gb` mantienen expertos en CPU, con impacto directo en latencia no medido en la model card.
- La cifra de parámetros no está verificada (aviso explícito de Hugging Face sobre el recuento), por lo que el tamaño de 35B proviene del nombre del modelo.
- El autor no publica resultados de benchmarks estándar; no se puede validar el rendimiento relativo frente a otras variantes cuantizadas.
- El número de descargas (1.108) y liked (0) sugiere poca adopción y escaso contraste independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YourHighnessLA/L0xRE-Qwen4-35B-A3B-Low-v2.1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime L0xRE — release v0.2.1: https://github.com/seanyourhighness/L0xRE-Runtime/releases/tag/l0xre-v0.2.1
- Repositorio del runtime L0xRE: https://github.com/seanyourhighness/L0xRE-Runtime
