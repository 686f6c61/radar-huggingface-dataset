# realmistaking/Muse-Glimmer-1.5-30B-DFlash2-CompactVRAM-309MiB-563MiB-GGUF

## Resumen

Muse-Glimmer-1.5-30B-DFlash2-CompactVRAM-309MiB-563MiB-GGUF es un paquete de borradores (draft) cuantizados en GGUF para decodificación especulativa DFlash2, publicado por el usuario realmistaking como derivado del modelo base meta-models/Muse-Glimmer-1.5-30B-assistant. No es un modelo de lenguaje completo, sino un asistente de decodificación especulativa de muy bajo peso (309 MiB o 563 MiB) pensado para acompañar a un modelo objetivo Muse Glimmer 1.5 30B ya cuantizado y acelerar su generación.

El problema que resuelve es el coste en VRAM que suele introducir el borrador de especulación: el borrador oficial en Q4_K de Meta ocupa sustancialmente más, y este repositorio lo reduce con cuantizaciones IQ2_XXS/IQ3_M/UD-Q3_K_XL y una variante CompactVRAM. Según la model card, con llama.cpp estándar y contexto de 128K se obtienen aceleraciones de decodificación en caliente de entre 2,16× y 2,35× respecto a la generación directa, con un consumo extra de VRAM de servidor de entre 396 y 402 MiB.

Es relevante ahora porque permite mantener el modelo objetivo completo en GPU de 12-16 GB (por ejemplo, una RTX 4080 SUPER de 16 GB) con ventanas de contexto de 128K e incluso pilotos de 512K, usando tan solo dos flags de servidor y sin fork del runtime. El repositorio ocupa 2,3 GB, está licenciado bajo Apache-2.0 y se etiqueta únicamente en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (borrador de decodificacion especulativa DFlash2 para Muse Glimmer 1.5; el modelo base es de tipo no especificado) |
| Parametros totales | no disponible (el ID y las etiquetas mencionan 30B para el modelo base objetivo, no para el borrador; alcance de recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K en pruebas documentadas; piloto separado de 512K (contexto del modelo objetivo, no del borrador) |
| Tipos de cuantizacion | IQ2_XXS (309 MiB), IQ2_XXS compacta, 563 MiB compacta mixta, UD-IQ2_XXS, UD-IQ2_XS, UD-IQ3_M, UD-Q3_K_XL (variantes del asistente y del objetivo probadas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La información disponible describe un componente de decodificación especulativa tipo DFlash2, no una arquitectura de red neuronal completa con detalle técnico en la ficha. El autor no documenta dimensiones exactas del borrador ni el proceso de entrenamiento; la model card se centra en la cuantización y en la integración con el runtime. El borrador se emplea con `--spec-type draft-dflash2` contra un modelo objetivo Muse Glimmer 1.5 30B; en el seguimiento se mencionan 52 bloques de decodificador que permanecen en GPU, pero ese dato corresponde al objetivo, no al borrador.

La innovación técnica destacable es la variante Zero Entropy (ZE) para verificación adaptativa en árbol, disponible a través del fork llama.cpp-glimmer (rama `glimmer`, release `glimmer-v0.1.0`), que según la ficha debe compilarse desde código fuente o descargarse como binario precompilado para Linux x86-64, NVIDIA Ada SM89 y CUDA 13. El autor documenta métodos y resultados en archivos `METHODS.md` y `RESULTS.md` del propio repositorio.

## Capacidades

- No genera texto por sí mismo: actúa como borrador para acelerar la decodificación especulativa de cuantizaciones Muse Glimmer 1.5 30B (Ora 2.5, Ora 3.1, UD-IQ2_XXS, UD-IQ2_XS, UD-IQ3_M, UD-Q3_K_XL).
- Decodificación especulativa DFlash2 con llama.cpp estándar (probado con el commit upstream e09483c).
- Verificación adaptativa con Zero Entropy (ZE) mediante el fork llama.cpp-glimmer, con variante compacta de 309 MiB para menor consumo de VRAM.
- Soporte de contexto largo: 128K documentado en pruebas de rendimiento; existe un piloto independiente de 512K (dataset de 16 GB, Ora 3.1).
- Reproducción de calidad de salida: las pruebas "checks" (15 preguntas cortas repetidas dos veces a 128K, muesca si supera 192 tokens) reportan 24/30 a 30/30 según el objetivo con el borrador de 309 MiB estándar.
- Antecedente de un estudio específico de encaje en 12 GiB con Ora 2.5 a 128K (pico de 11.741 MiB).
- Capacidad multilingüe no documentada: solo inglés.
- Tool calling, agentes, visión, audio y modo pensamiento: no disponibles en la información de la ficha; dependen del modelo objetivo, no del borrador.

## Casos de uso

- Acelerar un modelo Muse Glimmer 1.5 30B en producción con llama.cpp: añadir los flags `--model-draft Glimmer-1.5-30B-DFlash2-309MiB-stock-IQ2_XXS.gguf --spec-type draft-dflash2` al servidor para obtener 2,16-2,35× de velocidad a 128K, reduciendo el coste de latencia sin cambiar el pipeline.
- Inferencia local en una GPU de 16 GB: manteniendo todas las capas del objetivo en GPU (por ejemplo UD-IQ3_M a 128K, 75,1 tok/s con borrador 309 estándar), el borrador apenas consume 396-402 MiB adicionales, lo que deja margen para el contexto y otros servicios.
- Presupuesto ajustado de 12 GiB: usar el borrador de 309 MiB con Ora 2.5 a 128K, que midió un pico de 11.741 MiB, para servir un modelo de 30B en hardware modesto antes de comprar GPUs mayores.
- Optimización de coste en despliegues autohospedados (self-hosted): la reducción de 82,7% en bytes de pesos del asistente frente al Q4_K de Meta permite reservar más memoria al propio modelo o al batching en servidores pequeños.
- Evaluación de cuantizaciones del objetivo: el autor documenta una matriz de 6 objetivos × contextos (32K/64K/128K) para comparar rendimiento y calidad, útil para equipos que eligen cuantización final.
- Experimento de contexto de 512K con Ora 3.1: aplicar el piloto a casos de resumen de documentos muy largos (hasta 512K tokens) combinando el borrador compacto con el fork de ZE.
- Servidores compatibles con endpoints: el repo está etiquetado como `endpoints_compatible`, lo que permite integrarlo en despliegues que ya sigan el esquema de endpoints de Hugging Face.

## Benchmarks y rendimiento

Datos de decodificación en caliente (tok/s) con llama.cpp estándar y borrador de 309 MiB, medidos en una RTX 4080 SUPER de 16 GB con todo el decodificador en GPU y 130.560 tokens de historial a 128K:

| Objetivo | 32K | 64K | 128K | vs directo a 128K | Checks 309 estándar | 128K ZE |
|---|---:|---:|---:|---:|---:|---:|
| Ora 2.5 | 103,5 | 93,3 | 84,2 | 2,18× | 30/30 | 96,3 (28/30) |
| Ora 3.1 | 94,8 | 91,2 | 80,6 | 2,23× | 30/30 | 101,7 (30/30) |
| UD-IQ2_XXS | 98,5 | 88,8 | 79,2 | 2,18× | 24/30 | 94,1 (24/30) |
| UD-IQ2_XS | 91,3 | 84,3 | 77,5 | 2,21× | 30/30 | 95,3 (26/30) |
| UD-IQ3_M | 92,0 | 85,1 | 75,1 | 2,35× | 28/30 | 95,2 (30/30) |
| UD-Q3_K_XL | 86,9 | 83,5 | 67,5 | 2,16× | 26/30 | no disponible |

Además, con el borrador ZE de 563 MiB se registraron 120,4 tok/s en UD-IQ3_M y 119,9 tok/s en Ora 3.1 a 128K.

No se han publicado resultados de benchmarks estándar de calidad (MMLU, HumanEval, GSM8K) para este borrador en la información disponible; las cifras de "checks" son pruebas internas de generación con el objetivo y el borrador, no puntuaciones de benchmark del modelo base.

## Requisitos de hardware

- VRAM del borrador: 309 MiB (GGUF IQ2_XXS estándar y variantes compactas) o 563 MiB (ZE adaptativo); el coste extra total de servidor documentado es de 396-402 MiB con el borrador de 309 MiB.
- VRAM objetivo documentada: encaje en 12 GiB con Ora 2.5 a 128K (pico de 11.741 MiB; el borrador de Meta llega a 12.870 MiB), de 16 GB con UD-IQ3_M a 128K (75,1 tok/s, todas las capas en GPU) y un caso especial UD-Q3_K_XL a 64K usando 14.176 MiB de servidor (90,3 tok/s, 30/30 checks).
- GPU usada en las pruebas: una RTX 4080 SUPER de 16 GB (NVIDIA Ada SM89); no hay datos de rendimiento en A100, H100, RTX 4090 ni en GPUs de 12 GB físicas (el presupuesto de 12 GiB se midió en una GPU de 16 GB, no en hardware de 12 GB).
- El binario precompilado de ZE está dirigido a Linux x86-64, NVIDIA Ada SM89 y CUDA 13; el borrador estándar de 309 MiB funciona con llama.cpp upstream sin necesidad de fork.
- Despliegue compatible: llama-server (`--spec-type draft-dflash2`), llama.cpp upstream e09483c, fork llama.cpp-glimmer (ZE); no se documenta compatibilidad con vLLM, TGI, Ollama ni llama.cpp sin soporte DFlash2.
- Latencia/throughput: los valores de la tabla son de decodificación; el autor indica que el borrador 309 estándar añade 2,16-2,35× de velocidad a 128K respecto a generación directa, y que el ZE de 563 MiB sube a ~120 tok/s en los objetivos UD-IQ3_M y Ora 3.1.

## Comparativa con modelos similares

| Aspecto | Este repo (309 MiB) | Meta Q4_K (borrador DFlash2 de Meta) | ARRANCORE LowVRAM-L3 |
|---|---|---|---|
| Peso en disco | 309 MiB (563 MiB variante ZE) | no disponible (82,7% más de bytes según la ficha) | no disponible |
| VRAM extra de servidor a 128K | 396-402 MiB | 12.870 MiB pico con Ora 2.5 (vs 11.741 MiB con stock 309) | 540 MiB más que stock 309 en UD-IQ3_M |
| Velocidad a 128K (Ora 3.1) | ~80,6 tok/s (ZE: 101,7-119,9) | no disponible | 85,3 tok/s (UD-IQ3_M) vs 75,1 con stock 309 |
| Checks 128K (Ora 3.1) | 30/30 | no disponible | no disponible |
| Licencia | Apache-2.0 | no disponible | no disponible |
| Disponibilidad | Hugging Face + llama.cpp estándar | Hugging Face (meta-models) | mencionado en la model card |

## Limitaciones y advertencias

- Idiomas: solo inglés etiquetado; no se documenta rendimiento multilingüe ni evaluación en otros idiomas.
- No apto como modelo generativo general: es un borrador especulativo; debe cargarse junto con un objetivo Muse Glimmer 1.5 30B y requiere un llama.cpp con soporte DFlash2. Sin `draft-dflash2` no funciona como modelo independiente.
- Precisión no garantizada: la model card reporta checks de 24/30 a 30/30 según el objetivo y el borrador, lo que implicaría casos de salida incorrecta/anómala; no se ofrecen garantías de calidad del objetivo.
- Riesgo de alucinación del sistema: no hay detalles sobre sesgos del borrador ni evaluación de seguridad; las pruebas documentadas son limitadas (15 preguntas repetidas dos veces).
- Hardware: no hay verificación en GPUs de 12 GB físicas; el presupuesto de 12 GiB se midió en una tarjeta de 16 GB. Las cifras de throughput son de una RTX 4080 SUPER; extrapolar a otras GPUs puede ser incierto.
- Licencia: Apache-2.0, pero el uso comercial debe heredar las condiciones del modelo base Muse Glimmer 1.5 30B (no disponibles en la información proporcionada).
- Runtime: la variante ZE requiere el fork llama.cpp-glimmer y un binario precompilado para Linux x86-64/Ada SM89/CUDA 13; en otros entornos no hay garantía de funcionamiento.
- Tamaño del repo: 2,3 GB, aunque los pesos individuales son de 309/563 MiB; el resto corresponde a evidencias y artefactos.
- Metadatos: el ID y las etiquetas mencionan 30B, que corresponde al objetivo, no al borrador; no implica tamaño del asistente.

## Enlaces

- Hugging Face: https://huggingface.co/realmistaking/Muse-Glimmer-1.5-30B-DFlash2-CompactVRAM-309MiB-563MiB-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Modelo objetivo (Glimmer 1.5 30B): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF de Unsloth (UD): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- GGUF de Ora: https://huggingface.co/oracomputing/Muse-Glimmer-1.5-30B-Ora-GGUF
- GGUF Q4_K de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Descarga borrador 309 MiB: https://huggingface.co/realmistaking/Muse-Glimmer-1.5-30B-DFlash2-CompactVRAM-309MiB-563MiB-GGUF/resolve/main/Glimmer-1.5-30B-DFlash2-309MiB-stock-IQ2_XXS.gguf
- Descarga borrador 563 MiB ZE: https://huggingface.co/realmistaking/Muse-Glimmer-1.5-30B-DFlash2-CompactVRAM-309MiB-563MiB-GGUF/resolve/main/Glimmer-1.5-30B-DFlash2-563MiB-compact-mixed-IQ2_XXS.gguf
- Descarga borrador 309 MiB compacto: https://huggingface.co/realmistaking/Muse-Glimmer-1.5-30B-DFlash2-CompactVRAM-309MiB-563MiB-GGUF/resolve/main/Glimmer-1.5-30B-DFlash2-309MiB-compact-IQ2_XXS.gguf
- Setup: https://huggingface.co/realmistaking/Muse-Glimmer-1.5-30B-DFlash2-CompactVRAM-309MiB-563MiB-GGUF/blob/main/RUN.md
- Benchmarks: https://huggingface.co/realmistaking/Muse-Glimmer-1.5-30B-DFlash2-CompactVRAM-309MiB-563MiB-GGUF/blob/main/BENCHMARKS.md
- SHA256SUMS: https://huggingface.co/realmistaking/Muse-Glimmer-1.5-30B-DFlash2-CompactVRAM-309MiB-563MiB-GGUF/blob/main/SHA256SUMS
- Métodos del barrido de cuantizaciones: https://huggingface.co/realmistaking/Muse-Glimmer-1.5-30B-DFlash2-CompactVRAM-309MiB-563MiB-GGUF/blob/main/evidence/quant-sweep/METHODS.md
- Resultados del barrido de cuantizaciones: https://huggingface.co/realmistaking/Muse-Glimmer-1.5-30B-DFlash2-CompactVRAM-309MiB-563MiB-GGUF/blob/main/evidence/quant-sweep/RESULTS.md
- Estudio 128K/12 GiB: https://huggingface.co/datasets/realmistaking/Glimmer-1.5-30B-12GB-DFlash2-128K-Ora-2.5-Fit-Study
- Piloto 512K/16 GB: https://huggingface.co/datasets/realmistaking/Glimmer-1.5-30B-16GB-DFlash2-512K-Ora-3.1-Pilot
- Fork llama.cpp-glimmer (GitHub): https://github.com/evanking12/llama.cpp-glimmer
- Release ZE v0.1.0: https://github.com/evanking12/llama.cpp-glimmer/releases/tag/glimmer-v0.1.0
- Upstream llama.cpp probado: https://github.com/ggml-org/llama.cpp/tree/e09483ccbf39153b8b8825586cb5d0bf7006d7dc
