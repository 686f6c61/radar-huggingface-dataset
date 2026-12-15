# Xylolabs/gemma-4-12B-Tenstorrent-Tensix

## Resumen
Este repositorio contiene una versión cuantizada del modelo google/gemma-4-12B, publicada por Xylolabs y optimizada para ejecutarse sobre NPUs Tenstorrent Tensix (arquitectura Blackhole). No es un modelo nuevo, sino una conversión de pesos en formatos block-floating-point (bfloat4_b y bfloat8_b) empaquetados en tiles Tensix, con el objetivo de reducir el espacio de almacenamiento y habilitar la inferencia en hardware Tenstorrent mediante TT-NN y tensix-runner. El modelo base tiene 12B parámetros y un pipeline declarado any-to-any, lo que implica capacidades multimodales en origen; sin embargo, la conversión solo cubre el camino de texto, ya que la torre de visión no está portada al dispositivo.

La relevancia de esta ficha radica en su nicho: despliegue de un LLM de 12B en aceleradores Tensix, un ecosistema emergente. La cuantización BFP4 reduce el paquete a unos 10,3 GB y BFP8 a 15,7 GB, con una degradación medible en KL respecto a BF16 (0,07334 y 0,00201 respectivamente). El repositorio ocupa 21,9 GB e incluye ambos formatos empaquetados. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base google/gemma-4-12B); pesos empaquetados en Tensix tiles |
| Parametros totales | 12B (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el benchmark evalúa profundidad de decodificación a 4096 tokens) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atención y MLP, resto bf16) y BFP8 (bfloat8_b en atención y MLP, resto bf16) |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensix tiles empaquetados (`tensix_pack.json`, `quant4.json`); unpack a BF16 vía tensix-bfp-gptq |

## Arquitectura y entrenamiento
El modelo base google/gemma-4-12B es un transformer de 12B parámetros con pipeline any-to-any, lo que indica soporte multimodal en su versión original. Los pesos distribuidos aquí han sido cuantizados mediante la herramienta tensix-bfp-gptq: las capas de atención y MLP se convierten a block-floating-point (bfloat4_b o bfloat8_b) y el resto permanece en bf16, todo almacenado como tiles Tensix empaquetados. No se ha realizado un entrenamiento nuevo: es una conversión post-entrenamiento orientada a la ejecución en NPUs Tensix.

La cuantización se evalúa mediante divergencia KL frente a BF16 sobre 8.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), con un límite de KL media de 1,5 veces la referencia Q4_K_M. Los valores reportados son 0,07334 para BFP4 y 0,00201 para BFP8. No hay información disponible sobre datos de entrenamiento del modelo base, composición del dataset ni técnicas de alineamiento (RLHF/DPO) en la información proporcionada.

## Capacidades
- Generación de texto en inglés y coreano (los idiomas evaluados en el benchmark KL).
- Inferencia en NPUs Tenstorrent Tensix (Blackhole) mediante tensix-runner y TT-NN.
- Ejecución de prefill y decode con tiles Tensix empaquetados; decodificación trazada (traced decode).
- Soporte de cuantización dual: BFP4 (menor huella) y BFP8 (mayor fidelidad).
- Unpack a BF16 para su uso fuera del dispositivo Tensix.
- El pipeline declarado es any-to-any, pero la torre de visión no está portada al dispositivo: solo se ejecutan prompts de texto.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, modo thinking ni razonamiento multi-paso específicas de esta conversión.

## Casos de uso
- Despliegue de inferencia de texto en hardware Tenstorrent Blackhole: usar `bfp4-packed/` o `bfp8-packed/` con tensix-runner para servir un LLM de 12B en una TT-QuietBox 2, aprovechando el prefill de ~2.675-2.765 tok/s y el decode de ~16,5-18,5 tok/s.
- Evaluación de cuantización block-floating-point: comparar la degradación KL de BFP4 (0,07334) frente a BFP8 (0,00201) para decidir el formato según el presupuesto de fidelidad y memoria en un proyecto de investigación.
- Prototipado en investigación de NPUs: validar pipelines de TT-NN y tt-metal con un modelo de 12B antes de portar modelos propios, usando la coincidencia greedy-32 tokens con transformers como referencia de corrección.
- Generación de texto en entornos con restricciones de memoria: el paquete BFP4 (10,297 GB) permite cargar el modelo en dispositivos con menos de 16 GB de memoria de acelerador.
- Conversión y unpack a BF16: usar `tensix-bfp-gptq` para recuperar pesos BF16 y ejecutar el modelo en GPUs convencionales o en frameworks estándar como transformers.
- Benchmarking de rendimiento en hardware Tenstorrent: reproducir las métricas de prefill pp512, primer token a 512 tokens y decode tg128 a profundidad 4096 para caracterizar un chip Blackhole en una placa p300c.
- Integración en pipelines de CI para validar conversiones de modelos: ejecutar la comprobación de coincidencia greedy-32 tokens entre el dispositivo y transformers como test de regresión.

## Benchmarks y rendimiento
Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), un chip de una placa p300c, batch 1, decode sin MTP, traced decode, relojes de fábrica, media de 3 ejecuciones:

| Formato | Prefill pp512 (tok/s) | Primer token, prompt de 512 tokens (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia en decode (W) |
|---|---:|---:|---:|---:|---:|
| BFP4 (`bfp4-packed/`) | 2.675 | 191,4 | 18,5 | 17,9 | 61,3 |
| BFP8 (`bfp8-packed/`) | 2.765 | 185,2 | 16,5 | 16,0 | 65,7 |

Fidelidad de cuantización (KL media frente a BF16 sobre 8.184 posiciones de inglés y coreano):

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| BFP4 | 10,297 | 0,07334 |
| BFP8 | 15,746 | 0,00201 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole); los benchmarks se tomaron en un chip de una placa p300c (TT-QuietBox 2).
- Huella de almacenamiento: 10,297 GB empaquetado en BFP4 y 15,746 GB en BFP8; el repositorio completo ocupa 21,9 GB.
- Software: tensix-runner `e4361257` o superior, TT-NN 0.83.0, KMD 2.12.0, firmware 19.15.0; tensix-bfp-gptq para unpack a BF16.
- No es ejecutable en GPUs consumer (RTX 4090, etc.) en su formato empaquetado: requiere unpack a BF16 para frameworks estándar, lo que implicaría ~24 GB de pesos en BF16 para 12B parámetros.
- Opciones de despliegue: tensix-runner sobre TT-NN; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: primer token a 512 tokens en ~185-191 ms; decode de 16,0-18,5 tok/s según formato y profundidad; prefill de 2.675-2.765 tok/s.
- Potencia en decode: 61,3 W (BFP4) y 65,7 W (BFP8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-Tenstorrent-Tensix (BFP4/BFP8) | 12B | no disponible | BFP4, BFP8 | Apache 2.0 | Tenstorrent Tensix |
| google/gemma-4-12B (base) | 12B | no disponible | BF16 | Apache 2.0 (según card) | GPU/CPU genéricos |
| Referencia Q4_K_M (mencionada en la card) | 12B | no disponible | Q4_K_M | no disponible | GPU/CPU genéricos |

La comparativa se limita al modelo base y a la referencia Q4_K_M citada en la evaluación KL; no se dispone de datos de rendimiento de alternativas en el mismo hardware Tensix.

## Limitaciones y advertencias
- La torre de visión no está portada al dispositivo: solo se ejecutan prompts de texto pese al pipeline any-to-any declarado.
- Los pesos están empaquetados en tiles Tensix y no son directamente cargables por transformers, vLLM ni llama.cpp; requieren tensix-runner o unpack a BF16.
- Dependencia de versiones concretas de software (tensix-runner `e4361257`+, TT-NN 0.83.0, KMD 2.12.0, firmware 19.15.0); versiones distintas pueden romper la carga.
- La cuantización BFP4 introduce una divergencia KL de 0,07334 frente a BF16, superior a la de BFP8 (0,00201); para tareas sensibles a la fidelidad conviene BFP8.
- La evaluación KL cubre solo inglés y coreano; el comportamiento en otros idiomas no está verificado.
- No se documentan datos sobre sesgos, riesgo de alucinación ni límites de contexto del modelo base en la información disponible.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- Licencia Apache 2.0 heredada del modelo base; los cambios se listan en el fichero NOTICE.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-12B
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark completo: https://huggingface.co/Xylolabs/gemma-4-12B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
