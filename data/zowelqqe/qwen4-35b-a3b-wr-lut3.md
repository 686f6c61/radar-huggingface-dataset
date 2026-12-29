# zowelqqe/Qwen4-35B-A3B-WR-LUT3

## Resumen

Qwen4-35B-A3B-WR-LUT3 es una cuantización GGUF de 3 bits del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario zowelqqe el 26 de diciembre de 2026. El modelo base es un transformer MoE (Mixture of Experts) con 56.416.429.952 parámetros totales según los metadatos del Hub, y 3B de parámetros activos según la nomenclatura A3B. La variante WR-LUT3 aplica el formato propietario WR-LUT (Weight-Residual Lookup-Table), una cuantización vectorial 4D con escalado óptimo por fila posterior a la vector quantization, que reduce los tensores MoE a 3,00 bits por peso.

El objetivo declarado por el autor es ejecutar el modelo completo en una única GPU de 16 GB de VRAM con hasta 32K de contexto usando KV cache en q8_0, o 128K con q4_0. La versión WR-LUT2.5-256K del mismo repositorio alcanza 262.144 tokens de contexto en 14,95 GiB de VRAM neta. El repo incluye además binarios precompilados de llama.cpp parcheado para Windows x64 y Linux x86_64 con CUDA 12, ya que el tipo GGML_TYPE_WRLUT2/3/4 no está integrado en el llama.cpp upstream.

La relevancia actual reside en que permite inferencia local de un MoE de 56B en hardware de consumo (RTX A4000 16 GB medido: 2.155 tok/s de prefill y 80,66 tok/s de decode) con calidad superior a IQ4_XS de 18,74 GiB en WikiText-2 y Code PPL, según las mediciones del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas Gated DeltaNet (30 de 40 capas activas) y atención completa (10 capas) |
| Parametros totales | 56.416.429.952 (56,4B, incluye tabla Engram) |
| Parametros activos | 3B (según nomenclatura A3B; no se detalla desglose en la información disponible) |
| Longitud de contexto | 32.768 tokens con KV q8_0 (preset WR-LUT3); 128K con KV q4_0; 262.144 en el preset WR-LUT2.5-256K del mismo repo |
| Tipos de cuantizacion | WR-LUT3 (3,00 bpw en tensores MoE 3D), Q8_0 en tensores no-MoE y tabla Engram; WR-LUT2.5 disponible como alternativa |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con formato propietario GGML_TYPE_WRLUT3 no integrado en upstream |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE híbrido. Según la model card del cuantizador, 30 de sus 40 capas activas emplean Gated DeltaNet con estado recurrente de tamaño constante, y solo 10 usan atención completa. Esta proporción explica que ampliar el contexto de 4K a 32K con KV cache q8_0 añada únicamente +34 MiB de VRAM, porque la mayor parte de las capas no acumula KV cache lineal con la longitud. El autor menciona además una tabla Engram (per_layer_token_embd.weight) de 20,27 GiB en Q8_0 que permanece mapeada de forma perezosa en RAM del sistema.

La cuantización WR-LUT3 aplica vector quantization 4D con escalado óptimo por fila posterior a la VQ sobre los 123 tensores MoE tridimensionales, a 3,00 bits por peso, dejando intactos en Q8_0 los tensores no-MoE. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, fases de RLHF o DPO) no están disponibles en la información proporcionada. La innovación técnica destacada por el autor es el formato WR-LUT y el runtime parcheado que lo soporta mediante kernels CUDA propios (wrlut.cu) y hooks en ggml.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento multi-paso y soporte de agentes (el modelo base Qwen4 está orientado a tareas agénticas; la información disponible no detalla tool calling de forma explícita).
- Generación de código (el autor reporta Code PPL como métrica de evaluación de la cuantización).
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se reportan capacidades de visión, audio ni thinking mode en la información disponible.
- Longitud de contexto efectiva de 32K a 256K según preset, con rendimiento de prefill de 2.135–2.155 tok/s y decode de 79–80,7 tok/s en hardware de 16 GB.

## Casos de uso

- Inferencia local de un MoE de 56B en estación de trabajo con una GPU de 16 GB: el preset WR-LUT3 permite cargar el modelo completo con 32K de contexto en 14,63 GiB de VRAM neta, algo inviable con cuantizaciones estándar de 4 bits (IQ4_XS ocupa 18,74 GiB) en el mismo hardware.
- Atención al cliente con conversaciones largas: la combinación de 32K de contexto con KV cache q8_0 y un coste marginal de solo +34 MiB permite mantener historiales extensos en una sola GPU sin offload parcial.
- Procesamiento de documentos extensos y resumen: el preset WR-LUT2.5-256K del mismo repositorio habilita 262.144 tokens de contexto en 14,95 GiB, adecuado para análisis de contratos, informes o bases de código completas.
- Generación de código asistida en entornos con presupuesto de VRAM: el prefill de 2.155 tok/s y la baja penalización en Code PPL respecto a Q8_0 lo hacen viable para autocompletado y refactorización en IDE con latencia interactiva.
- Despliegue con llama-server como endpoint HTTP compatible: los binarios incluidos exponen llama-server.exe y llama-server, con tags endpoints_compatible, permitiendo servir el modelo detrás de una API local.
- Experimentación en investigación sobre cuantización vectorial: el repositorio incluye el código CUDA de los kernels WR-LUT, el parche ggml y un verificador de exactitud de 14 pruebas, útil para reproducir y auditar la técnica.
- Evaluación comparativa de cuantizaciones: el autor publica métricas de PPL, KL frente a Q8_0 y coincidencia Top-1/Top-5, lo que permite usar el repo como referencia metodológica para benchmarks de cuantización de MoE.

## Benchmarks y rendimiento

Los datos siguientes están medidos por el autor del cuantizador sobre una NVIDIA RTX A4000 16 GB, con prompts y semillas idénticas (seed=42, temp=0), y la tabla Engram en RAM del sistema (-ot per_layer_token_embd=CPU).

| Variante | Tamano shard 1 | VRAM en uso (-c 4096) | Cabe en 16 GB | WikiText-2 PPL | Code PPL | KL medio vs Q8_0 | Top-1 / Top-5 | Eval 30 tareas | pp512 (tok/s) | tg128 (tok/s) |
|---|---|---|---|---|---|---|---|---|---|---|
| Gold Q8_0 (ref, -ngl 18) | 35,61 GiB | 15,13 GiB | No | 6,486 | 1,272 | 0,0000 | 100,0% / 100,0% | 27/30 (90%) | 309 | 28,7 |
| WR-LUT3 | 14,60 GiB | 14,63 GiB | Sí | No disponible en el extracto | No disponible en el extracto | No disponible en el extracto | No disponible en el extracto | No disponible en el extracto | 2.155 | 80,66 |
| WR-LUT2.5-256K | 13,10 GiB | 14,95 GiB | Sí (256K) | No disponible en el extracto | No disponible en el extracto | No disponible en el extracto | No disponible en el extracto | No disponible en el extracto | 2.135 | 79,10 |

El autor afirma que ambas variantes superan a IQ4_XS (18,74 GiB) en WikiText-2 y Code PPL, aunque el extracto de la model card no incluye las cifras concretas de esos dos PPL para las variantes WR-LUT. Las cifras de throughput HTTP en vivo son 76,75 tok/s para WR-LUT3 y 71,8–75,9 tok/s para WR-LUT2.5-256K con contextos de 4K a corto sobre 256K.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,63 GiB para WR-LUT3 con contexto 4K y KV q8_0; 14,95 GiB para WR-LUT2.5-256K con 262.144 tokens de contexto y KV q4_0.
- RAM del sistema: 32 GB recomendados, porque la tabla Engram Q8_0 de 20,27 GiB permanece mapeada de forma perezosa en RAM (-ot per_layer_token_embd=CPU).
- GPU recomendadas: cualquier NVIDIA sm_80 o superior con 16 GB, como RTX 4060 Ti 16 GB, RTX 5060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080, RTX 5070 Ti, RTX 5080 y RTX A4000 16 GB. Los binarios cubren sm_80, 86, 89 y 90, con PTX para compatibilidad futura con RTX 50xx.
- Cabe en GPU de consumo: sí, en las 16 GB enumeradas. El autor estima que en GPUs de 16 GB con mayor ancho de banda (RTX 4080, 5080, 4070 Ti Super, 5070 Ti) el decode supera los 100 tok/s, aunque esta cifra no está medida en la tabla.
- Opciones de despliegue: llama-server, llama-cli, llama-bench y llama-perplexity incluidos en los bundles de runtime para Windows x64 (CUDA 12 con DLLs empaquetadas) y Linux x86_64 (glibc 2.31+, AVX2). No se menciona soporte de vLLM, TGI, Ollama ni otros runtimes.
- Latencia y throughput medidos en RTX A4000 16 GB: prefill pp512 de 2.135–2.155 tok/s, decode tg128 de 79,10–80,66 tok/s y decode HTTP en vivo de 71,8–76,75 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (WikiText-2 / Code PPL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-WR-LUT3 | 56,4B totales / 3B activos | 32K (q8_0 KV), 128K (q4_0 KV) | No disponible en el extracto | Apache-2.0 | GGUF en Hugging Face, runtime propio |
| Qwen4-35B-A3B-WR-LUT2.5-256K | 56,4B totales / 3B activos | 262.144 | No disponible en el extracto | Apache-2.0 | GGUF en Hugging Face, runtime propio |
| Qwen4-35B-A3B Q8_0 (referencia) | 56,4B totales / 3B activos | No especificado | 6,486 / 1,272 | Apache-2.0 | GGUF disponible |
| IQ4_XS (cuantización estándar de 4 bits) | 56,4B totales / 3B activos | No especificado | Peor que WR-LUT según el autor (valores no publicados en el extracto) | Apache-2.0 | GGUF estándar en llama.cpp |

La comparación se limita al ecosistema de cuantizaciones del mismo modelo base, que es lo que ofrece la información disponible. No hay datos de modelos alternativos de otros fabricantes.

## Limitaciones y advertencias

- El formato GGML_TYPE_WRLUT2/3/4 es propietario y no está fusionado en llama.cpp upstream. Para ejecutarlo hay que usar los binarios parcheados o compilar el árbol de código incluido en runtime/, lo que introduce dependencia de un mantenedor único y riesgo de deriva frente a versiones futuras de llama.cpp.
- Los datos de calidad (WikiText-2 PPL, Code PPL, KL frente a Q8_0, coincidencia Top-1/Top-5 y evaluación de 30 tareas) de las variantes WR-LUT3 y WR-LUT2.5 no aparecen en el extracto de la model card, por lo que no se pueden verificar numéricamente las afirmaciones del autor.
- Riesgo de alucinación del modelo base: no se documentan pruebas de fidelidad ni tasas de alucinación en la información proporcionada.
- Idiomas soportados no disponibles: no se puede confirmar calidad en castellano ni en otros idiomas.
- La tabla Engram de 20,27 GiB se mapea en RAM; con menos de 32 GB de memoria del sistema pueden aparecer paginaciones o fallos de carga.
- Los benchmarks provienen de una única GPU (RTX A4000 16 GB, sm_86) y de mediciones del propio cuantizador; no hay validación independiente en el material disponible.
- Licencia Apache-2.0: permitida para uso comercial, pero deben respetarse las condiciones del modelo base Qwen4-35B-A3B, cuya licencia aplica también al trabajo derivado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zowelqqe/Qwen4-35B-A3B-WR-LUT3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF Q8_0 de origen: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio del formato y runtime WR-LUT: https://github.com/zowelqqee/wrlut-gguf
- Release de binarios Windows CUDA 12: https://github.com/zowelqqee/wrlut-gguf/releases/tag/v1.0.0-win-cuda12
