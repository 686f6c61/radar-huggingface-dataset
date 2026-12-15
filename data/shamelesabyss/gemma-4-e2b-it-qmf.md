# ShamelesAbyss/Gemma-4-E2B-it-QMF

## Resumen

Gemma-4-E2B-it-QMF es un paquete de cuantizacion experimental del modelo de lenguaje google/gemma-4-E2B-it, publicado por ShamelesAbyss bajo el marco Quantum Morph Laboratory (QML) version 0.12.4 TITANFORGE. Se trata de un artefacto en formato propietario QMF v1, de ambito exclusivamente textual (excluye los pesos de vision_tower y audio_tower del modelo original), que comprime el backbone de lenguaje de 4.647.449.891 parametros a ratios de entre 2,75 y 3,25 bits por parametro (bpp).

El problema que aborda es la reduccion de huella de memoria para permitir inferencia 100% residente en GPU sobre hardware de consumo: los artefactos publicados ocupan entre 612,3 MiB y 888,2 MiB de VRAM en pesos, frente a los aproximadamente 8,66-9,54 GiB que requiere el modelo en BF16. El motor QML esta escrito en Rust seguro y se ejecuta sobre Vulkan/DX12 con buffers de almacenamiento segmentados, sin dependencias de Python en tiempo de ejecucion.

Es relevante como evidencia cientifica negativa y como caso de estudio de cuantizacion agresiva: el autor documenta explicitamente colapsos de comportamiento en las variantes de menor bpp (qmr-275-latex con 0/64 en evaluaciones, qmr-300-general con caidas severas) y recomienda unicamente int3-general.qmf para inferencia de texto util. El modelo no tiene descargas ni likes en el momento de la consulta y se publica como material experimental, no como artefacto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (gemma4_text): 35 capas, hidden 1536, intermediate 6144, head_dim 256 / global 512, 20 capas KV compartidas, use_double_wide_mlp=true, PLE [262144, 8960], embeddings atados |
| Parametros totales | 4.647.449.891 (backbone de texto, 600 tensores); modelo fuente completo: 5.123.178.979 parametros (2.011 tensores) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT3 Hadamard + GPTQ (int3-general, 3,2521 bpp); QMR-300 CONVERGENCE MAP-B + GPTQ (3,0000 bpp); QMR-275 LaTeX (2,7500 bpp) |
| Idiomas soportados | en |
| Licencia | apache-2.0 (con license_link a los terminos de Gemma 4 de Google) |
| Formato de pesos | QMF v1 (contenedor propietario de Quantum Morph Laboratory); el modelo base upstream usa safetensors BF16 |

## Arquitectura y entrenamiento

El modelo subyacente es google/gemma-4-E2B-it, un transformer de 35 capas con dimension oculta 1536, dimension intermedia 6144, head_dim 256 (global 512), 20 capas con KV compartida, MLP de doble anchura (use_double_wide_mlp=true), Per-Layer Embeddings de forma [262144, 8960] y embeddings atados. El paquete QMF conserva unicamente el backbone de texto (600 tensores de lenguaje), descartando vision_tower y audio_tower del modelo multimodal original.

No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la documentacion proporcionada. La innovacion tecnica del paquete QMF reside en el proceso de compresion: cuantizacion INT3 con transformada de Hadamard y GPTQ, compresion por filas en bloques de 256 MiB para evitar el fallo de la version anterior (v0.12.3 KEYSTONE se detuvo en el tensor 1.579/2.011 porque embed_tokens_per_layer.weight requeria 17,50 GiB en decodificacion completa), y ejecucion 100% en GPU con 277 operaciones GPU y 0 fallbacks a CPU sobre una GPU de portatil de 8 GiB con Vulkan/DX12. El motor esta escrito en Rust seguro (#![forbid(unsafe_code)]) sin dependencias de Python en runtime.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline text-generation, tag conversational).
- Razonamiento extendido mediante modo think (se mencionan etiquetas think y el canal thought en la documentacion de evaluacion).
- Capacidades multimodales del modelo base (vision, audio) no disponibles en este paquete, que es text-only por diseno.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles segun el campo language.
- Capacidad especial: cuantizacion agresiva a 3,25 bpp con fidelidad numerica verificada contra logits de referencia BF16 (streaming_reference=true, SHA-256 de _ref_logits.qref 81b6e23b...).

## Casos de uso

- Inferencia de texto en GPU de consumo de 8 GiB: la variante recomendada int3-general.qmf ocupa 888,2 MiB en pesos y se ejecuta 100% residente en una RTX 4070 Laptop de 8 GiB, permitiendo desplegar un modelo de 4.647 millones de parametros donde BF16 (8,66-9,54 GiB) no cabe.
- Investigacion en cuantizacion extrema: los tres artefactos publicados (3,2521, 3,0000 y 2,7500 bpp) sirven como evidencia comparativa de umbrales de colapso conductual, con evaluaciones documentadas en los conjuntos TITAN, CHIMERA, SCRIBE, CONVERGENCE y MICRO.
- Reproduccion de fidelidad numerica: el paquete incluye logits de referencia BF16 (_ref_logits.qref) que permiten verificar la desviacion de la cuantizacion respecto al modelo original en un entorno reproducible.
- Evaluacion de motores de inferencia en Rust: el motor qml 0.12.4 (TITANFORGE) con buffers segmentados Vulkan/DX12 puede usarse como banco de pruebas para tecnicas de compresion por filas y gestion de memoria en GPU.
- Prototipado de asistentes conversacionales en ingles sobre hardware modesto, aceptando las limitaciones de calidad de la cuantizacion a 3,25 bpp y la ausencia de vision y audio.
- Estudio de fallos de cuantizacion: qmr-275-latex.qmf se publica explicitamente como evidencia cientifica negativa (0/12 TITAN, 0/12 CHIMERA, 0/16 SCRIBE, 0/24 CONVERGENCE, 0/10 MICRO) por bucles de repeticion de 1024 tokens por debajo de 3,0 bpp.

## Benchmarks y rendimiento

| Metrica | int3-general | qmr-300-general | qmr-275-latex |
|---|---|---|---|
| TITAN | 8/12 | 1/12 | 0/12 |
| CHIMERA | 9/12 | 3/12 | 0/12 |
| SCRIBE | no disponible | no disponible | 0/16 |
| CONVERGENCE | no disponible | no disponible | 0/24 |
| MICRO | 9/10 | 3/10 | 0/10 |
| Throughput | 32,04 tok/s | no disponible | no disponible |
| Razonamiento extendido (8K/4K, --chat --think) | 12/12 completadas (0/12 pass estricto con greedy; 11/12 limitadas a 4096 tokens) | 7/12 completadas antes de interrupcion | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores son evaluaciones internas del autor sobre conjuntos propios y no son comparables con benchmarks publicos.

## Requisitos de hardware

- VRAM estimada para inferencia: 888,2 MiB de pesos (int3-general), 748,5 MiB (qmr-300-general), 612,3 MiB (qmr-275-latex), mas embeddings PLE [262144, 8960] residentes en CPU.
- GPU recomendadas: el autor valida sobre NVIDIA GeForce RTX 4070 Laptop GPU de 8 GiB con Vulkan; el modelo en BF16 requiere ~8,66-9,54 GiB, por lo que no cabe en GPUs de 8 GiB sin cuantizar.
- Cabe en GPU de consumo: si, en GPUs de 8 GiB o superiores mediante los artefactos QMF; el modelo base BF16 excede el limite de 7,76 GiB de VRAM de la RTX 4070.
- Opciones de despliegue: motor qml 0.12.4 (v0.12.4 TITANFORGE, binario Windows qml.exe) con backend Vulkan/DX12; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 32,04 tok/s medidos en int3-general sobre RTX 4070 Laptop con RAYON_NUM_THREADS=10 y suelo de RAM libre de 6,0 GiB; el resto de variantes sin dato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E2B-it-QMF (int3-general) | 4.647.449.891 (texto) | no disponible | 8/12 TITAN, 9/12 CHIMERA, 9/10 MICRO, 32,04 tok/s | apache-2.0 | Hugging Face, 0 descargas |
| google/gemma-4-E2B-it (base BF16) | 5.123.178.979 totales | no disponible | referencia BF16 | Apache 2.0 | Hugging Face (upstream) |
| Gemma-4-E2B-it-QMF (qmr-300-general) | 4.647.449.891 (texto) | no disponible | 1/12 TITAN, 3/12 CHIMERA, 3/10 MICRO | apache-2.0 | Hugging Face |
| Gemma-4-E2B-it-QMF (qmr-275-latex) | 4.647.449.891 (texto) | no disponible | 0/64 colapso conductual | apache-2.0 | Hugging Face (solo investigacion) |

No se dispone de datos de benchmarks publicos que permitan comparar con alternativas de otros autores de la misma categoria.

## Limitaciones y advertencias

- qmr-275-latex.qmf presenta colapso conductual catastrofico (0/12 TITAN, 0/12 CHIMERA, 0/16 SCRIBE, 0/24 CONVERGENCE, 0/10 MICRO) por bucles de repeticion de 1024 tokens por debajo de 3,0 bpp; el autor indica explicitamente que no debe desplegarse.
- qmr-300-general.qmf muestra una caida severa de precision a 3,0000 bpp (1/12 TITAN, 3/12 CHIMERA, 3/10 MICRO) frente a int3-general; solo apto para investigacion.
- Solo se recomienda int3-general.qmf para inferencia de texto util; el resto de artefactos son evidencia experimental.
- El paquete es text-only: no incluye pesos de vision ni audio del modelo base multimodal.
- Idioma limitado a ingles.
- La evaluacion de razonamiento extendido con --chat --think quedo parcialmente cerrada: int3-general obtuvo 0/12 de pass estricto en modo greedy y 11/12 tareas limitadas a 4096 tokens dentro del canal thought; qmr-300-general solo completo 7/12 casos antes de una interrupcion del host (BSOD en Windows).
- El motor QML es propietario y requiere el binario qml 0.12.4 (TITANFORGE); no hay soporte documentado para runtimes estandar de la comunidad (llama.cpp, vLLM, Ollama).
- El repositorio tiene 0 descargas y 0 likes, sin validacion independiente de terceros.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero inherentes al modelo base y agravados por la cuantizacion a 3,25 bpp.
- La licencia apache-2.0 del artefacto enlaza a los terminos de Gemma 4 de Google; conviene revisar las condiciones de uso comercial del modelo base antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShamelesAbyss/Gemma-4-E2B-it-QMF
- Modelo base upstream: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio GitHub Quantum Morph Laboratory: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory
- Release v0.12.4 TITANFORGE: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory/releases/tag/v0.12.4
- Informe de investigacion PRISMATIC_GEMMA4_E2B.md: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory/blob/main/docs/research/PRISMATIC_GEMMA4_E2B.md
- Coleccion en Hugging Face: https://huggingface.co/collections/ShamelesAbyss/quantum-morph-laboratory-6b15f26335f8a6a66b63fa0c
- Terminos de licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
