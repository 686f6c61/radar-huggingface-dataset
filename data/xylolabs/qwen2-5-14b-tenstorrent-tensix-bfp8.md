# Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix-BFP8

## Resumen

Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix-BFP8 es una cuantización de los pesos del modelo base Qwen/Qwen2.5-14B empaquetada en tiles nativos de Tensix para aceleradores NPU de Tenstorrent (Wormhole y Blackhole). El objetivo no es servir el modelo en GPU convencional, sino ejecutarlo de forma eficiente sobre la pila tt-metal/ttnn de Tenstorrent mediante el runner propio del autor, Tensix Runner.

El repositorio incluye dos carpetas de precisión: bfp8-packed (atención y MLP en bfloat8_b, resto en bf16, 17,161 GB empaquetados) y bfp4-packed (gate/up del MLP en bfloat4_b, atención y down del MLP en bfloat8_b, resto en bf16, 13,764 GB). La variante BFP8 presenta una divergencia media KL respecto a BF16 de 0,00178, muy baja, medida sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano.

Se publica como modelo base de completado de texto (sin ajuste de instrucciones) bajo licencia Apache 2.0, coherente con el modelo original. Es relevante porque ejemplifica el empaquetado de pesos en formato block-floating-point para hardware no GPU, un nicho en crecimiento para despliegues de bajo consumo energético.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen2.5-14B; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | No disponible (el recuento de parámetros del repo figura como no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Block floating point: bfloat8_b y bfloat4_b (empaquetado Tensix), con capas residuales en bf16 |
| Idiomas soportados | Inglés (etiqueta `language: [en]`); el modelo base Qwen2.5 soporta más idiomas, pero no se declara aquí |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp8-packed/`, `bfp4-packed/`); conversión a BF16 mediante tensix-bfp-gptq |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-14B (transformer denso de la familia Qwen2.5), pero el trabajo del autor se centra en la cuantización y el empaquetado, no en el entrenamiento. Los pesos se almacenan como tiles Tensix con precisión block-floating-point: en `bfp8-packed/` las matrices de atención y MLP usan `bfloat8_b` y el resto queda en `bf16`; en `bfp4-packed/` las proyecciones gate/up del MLP bajan a `bfloat4_b`, atención y down del MLP a `bfloat8_b` y el resto en `bf16`.

No se documenta en la información disponible el proceso de cuantización (algoritmo, calibración, número de tokens de calibración) más allá de que se apoya en el repositorio tensix-bfp-gptq. La calidad se valida con la divergencia KL media frente a BF16 sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano: 0,00178 para BFP8 y 0,08835 para BFP4. También se reporta que la decodificación greedy-32 coincide 32/32 con transformers en configuraciones de 1, 2 y 4 chips, con PCC mínimo por capa >= 0,999977.

## Capacidades

- Generación de texto y completado (modelo base, no ajustado a instrucciones).
- Razonamiento y conocimiento general heredados de Qwen2.5-14B (no se detallan en la información proporcionada).
- Ejecución sobre NPU Tenstorrent Wormhole y Blackhole mediante tt-metal/ttnn y Tensix Runner.
- Soporte de paralelismo tensorial (TP) en 1, 2 y 4 chips con `FABRIC_1D_RING`.
- Decodificación trazada (traced decode) con MTP desactivado en las mediciones publicadas.
- Conversión a BF16 para inspección o uso fuera del hardware Tensix mediante `tensix_bfp.packed unpack`.
- Capacidades de tool calling, agentes, visión o audio: no disponibles en la información proporcionada (el modelo es de texto y base).

## Casos de uso

- Inferencia de bajo consumo en NPU Tenstorrent: desplegar Qwen2.5-14B en TT-QuietBox 2 (Blackhole) con 1 chip y obtener 24,17 tok/s de decodificación tg128 a 70,5 W, útil en entornos con presupuesto energético estricto.
- Servicio de completado de texto en inglés: al ser un modelo base, encaja en pipelines de autocompletado, generación de borradores o reescritura donde no se requiere formato de chat.
- Escalado horizontal en 4 chips: con TP4 se alcanzan 42,02 tok/s de decodificación tg128 y 3.697,36 tok/s de prefill pp512 en BFP8, adecuado para cargas concurrentes moderadas con prefill intensivo.
- Investigación en cuantización block-floating-point: comparar BFP8 (KL 0,00178) y BFP4 (KL 0,08835) frente a BF16 para estudiar el compromiso precisión/tamaño en hardware Tensix.
- Evaluación de la pila tt-metal/ttnn: usar el modelo como referencia de corrección numérica (coincidencia greedy 32/32 con transformers) al desarrollar kernels o portar modelos.
- Prototipado de asistentes de código o documentación en inglés: aprovechando el conocimiento de Qwen2.5-14B como modelo base para tareas de continuación, siempre que se acepte la ausencia de ajuste instructivo.
- Despliegue en entornos edge con Wormhole/Blackhole: el empaquetado en tiles Tensix evita la conversión en tiempo de ejecución y reduce el tamaño del repo a 17,161 GB (BFP8) o 13,764 GB (BFP4).

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con límite de placa de 180 W, batch 1, decodificación trazada sin MTP, TT-NN 0.83.0):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 2.151,12 | 27,59 | 26,11 | 28,23 | 75,4 | 2,669 |
| bfp4-packed | 2 | 824,14 | 36,73 | 33,38 | 37,55 | 122,2 | 3,255 |
| bfp4-packed | 4 | 4.324,86 | 43,27 | 39,12 | 46,23 | 219,1 | 4,739 |
| bfp8-packed | 1 | 2.144,01 | 24,17 | 22,57 | 24,22 | 70,5 | 2,913 |
| bfp8-packed | 2 | 819,49 | 32,93 | 30,16 | 33,65 | 127,3 | 3,783 |
| bfp8-packed | 4 | 3.697,36 | 42,02 | 37,83 | 42,92 | 225,4 | 5,252 |

Calidad frente a BF16 (KL media sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano):

| Variante | Tamaño empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| bfp4-packed | 13,764 | 0,08835 |
| bfp8-packed | 17,161 | 0,00178 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole (el rendimiento medido corresponde a Blackhole p300c en TT-QuietBox 2).
- VRAM en GPU: no aplica; el modelo está empaquetado para Tensix y no se distribuye en formato ejecutable por CUDA. El tamaño del repo es de 27,8 GB, con carpetas empaquetadas de 17,161 GB (BFP8) y 13,764 GB (BFP4).
- GPU recomendadas: no disponibles; este artefacto no está pensado para GPU. Para GPU convencional habría que usar el modelo base Qwen/Qwen2.5-14B en otro formato.
- Despliegue: Tensix Runner (XylolabsInc/tensix-runner) sobre tt-metal/ttnn 0.83.0; conversión a BF16 con tensix-bfp-gptq. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; en 1 chip BFP8 se obtienen 24,17 tok/s de decodificación tg128 con 70,5 W y 2,913 J/tok.
- Escalado: soporta TP en 1, 2 y 4 chips; el prefill en 4 chips alcanza 3.697,36 tok/s (BFP8) y 4.324,86 tok/s (BFP4).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix-BFP8 | No disponible (base Qwen2.5-14B) | No disponible | Tiles Tensix BFP8/BFP4 para Wormhole y Blackhole | Apache 2.0 | Hugging Face, 44 descargas |
| Qwen/Qwen2.5-14B (base) | 14B (familia Qwen2.5-14B) | No disponible en esta ficha | safetensors BF16, GPU/CPU | Apache 2.0 | Hugging Face, ampliamente usado |
| Otras cuantizaciones de Qwen2.5-14B (GPTQ/AWQ/GGUF) | 14B | No disponible | GPU/CPU | Apache 2.0 (según derivado) | Hugging Face |

No se dispone de datos de benchmarks comparativos entre esta cuantización y alternativas en la información proporcionada; la única comparación interna es BFP8 frente a BFP4 y BF16 en términos de KL y throughput.

## Limitaciones y advertencias

- Es un modelo base de completado de texto: no está ajustado a instrucciones ni a formato de chat, por lo que puede producir continuaciones incoherentes si se usa como asistente.
- La etiqueta de idioma declara únicamente inglés; el rendimiento en castellano no está verificado en esta ficha.
- La variante BFP4 introduce una divergencia KL media de 0,08835 frente a BF16, notablemente mayor que BFP8 (0,00178); para tareas sensibles a la precisión conviene BFP8.
- El artefacto está acoplado al hardware Tenstorrent y a la versión de tt-metal/ttnn (0.83.0 en las mediciones); cambios de versión pueden afectar la corrección numérica.
- No es un proyecto oficial de Tenstorrent: el autor declara no estar afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- Riesgo de alucinación propio de un modelo de 14B sin ajuste instructivo; no se han publicado evaluaciones de sesgo ni de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben documentarse (el autor indica que están en `NOTICE`).
- El recuento de parámetros del repositorio figura como no verificado; no debe inferirse el tamaño de los pesos ni el consumo de memoria a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-14b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
