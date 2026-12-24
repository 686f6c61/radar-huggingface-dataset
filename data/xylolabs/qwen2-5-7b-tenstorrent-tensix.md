# Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix

## Resumen

Qwen2.5-7B-Tenstorrent-Tensix es una publicación de pesos de Qwen/Qwen2.5-7B cuantizados y empaquetados específicamente para los NPU Tensix de Tenstorrent (Wormhole y Blackhole), distribuida por el usuario Xylolabs. El repositorio no contiene un modelo nuevo entrenado desde cero: es una conversión del modelo base de 7.600 millones de parámetros a formatos de bloque en coma flotante (`bfloat8_b` y `bfloat4_b`) junto con el resto de pesos en `bf16`, organizados en dos carpetas de precisión distinta.

La relevancia de la ficha es de tipo de despliegue: permite ejecutar un LLM de 7B sobre aceleradores Tenstorrent mediante el ecosistema `tt-metal`/`ttnn`/`tt-forge` y el ejecutor `tensix-runner`. El autor reporta métricas de rendimiento muy concretas en Blackhole (TT-QuietBox 2), con hasta 9.194 tok/s de prefill y 100,76 tok/s de decodificación sostenida en configuración de 4 chips con BFP4, además de una divergencia KL media frente a BF16 de 0,05152 (BFP4) y 0,00133 (BFP8).

Solo se declara el idioma inglés en las etiquetas del repositorio, aunque el modelo base Qwen2.5-7B tiene un perfil multilingüe más amplio; la licencia es Apache 2.0, la misma del modelo original. El repositorio ocupa 13,2 GB y registra 28 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen2.5-7B), con pesos empaquetados en tiles Tensix |
| Parametros totales | 7,6 mil millones (7.615.616.512 en Qwen2.5-7B base) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-7B soporta hasta 128K tokens; no se confirma en esta ficha) |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en MLP, `bfloat8_b` en atencion, `bf16` en el resto); BFP8 (`bfloat8_b` en atencion y MLP, `bf16` en el resto); bloque en coma flotante con GPTQ |
| Idiomas soportados | Ingles (segun la etiqueta `language: [en]` del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen2.5-7B original: un transformer decoder-only denso de 7B parámetros. El trabajo de Xylolabs se limita a la cuantizacion y al empaquetado. Aplica cuantizacion de bloque en coma flotante (block floating point) optimizada para los tiles de los núcleos Tensix, con una precision distinta por tipo de capa: en la variante BFP4, las capas MLP usan `bfloat4_b`, la atención usa `bfloat8_b` y el resto permanece en `bf16`; en la variante BFP8, atención y MLP usan `bfloat8_b` y el resto `bf16`.

No se documenta en la información disponible ningún reentrenamiento, destilación ni ajuste fino adicional: el repositorio declara la relación `base_model: quantized`. Las modificaciones respecto al modelo base se anotan en un fichero `NOTICE` del propio repositorio.

La cuantizacion se evalúa midiendo la divergencia KL media frente a BF16 en 8.184 posiciones del test de WikiText-2 y de Wikipedia en coreano: 0,05152 para BFP4 y 0,00133 para BFP8. El pipeline de cuantizacion corresponde al repositorio `tensix-bfp-gptq` del mismo autor.

## Capacidades

- Generación de texto autoregresiva en inglés, heredada de Qwen2.5-7B.
- Razonamiento y resolución de problemas de complejidad media, propias de un modelo denso de 7B.
- Generación de código y completado de instrucciones, con las capacidades del modelo base (no verificadas específicamente tras la cuantizacion).
- No se documentan enlaces ni compatibilidad con plantillas de chat, tool calling o modo agente en la información proporcionada; estas capacidades dependen del ejecutor `tensix-runner`.
- No hay capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think).
- Inferencia determinista en decodificación greedy: el autor reporta que 32 tokens greedy coinciden con `transformers` (32/32 en 1 chip y TP4, 31+1/32 en TP2) con PCC mínimo por capa mayor o igual que 0,999806.

## Casos de uso

- Despliegue en hardware Tenstorrent: en entornos con Wormhole o Blackhole, sirve como modelo de 7B cuantizado ejecutable via `tensix-runner`, evitando GPUs NVIDIA por completo. Es el caso de uso principal del repositorio.
- Evaluación de eficiencia energética: con 1,206 J/tok en BFP4 over 1 chip Blackhole (70,3 W) y 2,131 J/tok en 4 chips, es adecuado para estudios comparativos de consumo y rendimiento en inferencia de 7B.
- Prototipado de cuantizacion de bloque: los pesos empaquetados y su métrica KL sirven para investigar el impacto de `bfloat4_b`/`bfloat8_b` por capa en modelos de 7B, validando la fidelidad frente a BF16.
- Servicio de generación de texto en inglés con contexto corto a medio: con 57,82 tok/s de decodificación en un solo chip en BFP4, cubre tareas interactivas de complejidad baja (resúmenes, redacción asistida, completado).
- Procesamiento por lotes de prefill: el rendimiento de prefill (4.296 tok/s en 1 chip, 9.194 tok/s en 4) lo hace apto para indexar o resumir documentos en pipelines offline con batch grande de entrada.
- Validación de una pila de software `tt-metal`/`ttnn`: sirve como caso de referencia para probar versiones de TT-NN y aislar regresiones de precisión (PCC por capa) frente al modelo en `transformers`.
- Desempaquetado a BF16 para recuperar el modelo base: con la utilidad `tensix-bfp-gptq`, se puede obtener una versión BF16 y continuar el trabajo en entorno estándar de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. Sólo se reportan métricas de calidad de cuantizacion y rendimiento del hardware.

Fidelidad de cuantizacion:

| Carpeta | Formatos | Tamano (GB, empaquetado) | KL media a BF16 |
|---|---|---|---|
| BFP4 (`bfp4-packed/`) | MLP `bfloat4_b`; atención `bfloat8_b`; resto `bf16` | 6,269 | 0,05152 |
| BFP8 (`bfp8-packed/`) | Atención y MLP `bfloat8_b`; resto `bf16` | 9,121 | 0,00133 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), p300c con límite de 180 W por placa, batch 1, decodificación trazada plana (MTP desactivado), TT-NN 0.83.0:

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.296,26 | 57,82 | 53,67 | 58,27 | 70,3 | 1,206 |
| `bfp4-packed/` | 2 | 6.756,73 | 77,41 | 71,04 | 79,36 | 120,3 | 1,516 |
| `bfp4-packed/` | 4 | 9.194,18 | 98,56 | 87,61 | 100,76 | 214,7 | 2,131 |
| `bfp8-packed/` | 1 | 3.811,71 | 43,33 | 41,24 | 44,02 | 74,2 | 1,686 |
| `bfp8-packed/` | 2 | 6.195,61 | 59,71 | 57,11 | 64,23 | 133,3 | 2,076 |
| `bfp8-packed/` | 4 | 7.443,09 | 86,39 | 76,51 | 89,24 | 229,8 | 2,575 |

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, familias Wormhole y Blackhole. No se documenta soporte en GPU NVIDIA, AMD ni CPU.
- Tamaño en disco: 6,269 GB (BFP4 empaquetado) y 9,121 GB (BFP8 empaquetado); el repositorio completo ocupa 13,2 GB.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole (TT-QuietBox 2), con límite de 180 W por placa.
- Opciones de despliegue: `tensix-runner` del autor (comando `tensix-runner run` con `--kernels`), sobre TT-NN 0.83.0; cadena de herramientas Tenstorrent `tt-metal`, `ttnn` y `tt-forge`.
- Latencia y throughput: ver tabla de benchmarks; en 1 chip BFP4, decodificación sostenida de 58,27 tok/s y prefill de 4.296 tok/s.
- Empaquetado y desempaquetado: `tensix-bfp-gptq` (comando `python -m tensix_bfp.packed unpack`) para recuperar BF16.
- No se dispone de estimaciones de VRAM en GPU, ya que el formato no está pensado para CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B (base) | 7,6B | Hasta 128K (segun model card base) | BF16/FP16 | Apache 2.0 | Hugging Face, ampliamente soportado |
| Qwen2.5-7B-Tenstorrent-Tensix (este) | 7,6B | No disponible en la informacion proporcionada | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face, 28 descargas |
| Qwen2.5-7B-Instruct | 7,6B | Hasta 128K | BF16/FP16, GGUF, AWQ, GPTQ | Apache 2.0 | Hugging Face, ecosistema consolidado |
| Qwen2.5-7B cuantizado en GGUF (p. ej. Q4_K_M) | 7,6B | Segun modelo base | GGUF Q4-Q8 para CPU/GPU | Apache 2.0 | Amplia disponibilidad en Ollama, llama.cpp |

No se dispone de datos de benchmarks comparativos entre este paquete y las alternativas, por lo que la comparativa se limita a parámetros, formato y destino de ejecución.

## Limitaciones y advertencias

- Solo se declara el idioma inglés en la etiqueta `language`; el comportamiento multilingüe de Qwen2.5 no está verificada tras la cuantizacion en este paquete.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,05152 frente a BF16, notablemente mayor que la de BFP8 (0,00133); en tareas sensibles a la precisión conviene BFP8.
- La fidelidad se ha comprobado en decodificación greedy de 32 tokens y con PCC mínimo por capa de 0,999806; no hay verificación publicada en generaciones largas ni en tareas de razonamiento.
- El formato está diseñado exclusivamente para NPUs Tensix; no es directamente usable en vLLM, TGI, llama.cpp ni transformers sin desempaquetar antes a BF16.
- Requiere versiones concretas de TT-NN (0.83.0) y una carga de kernels externa; la compatibilidad con otras versiones de `tt-metal` no está documentada.
- Limitaciones del modelo base Qwen2.5-7B: riesgo de alucinacion en conocimiento factual, respuestas sesgadas según la distribución de sus datos de entrenamiento y capacidad de contexto efectiva dependiente del ejecutor.
- Se trata de un proyecto comunitario independiente, sin afiliación, aval ni patrocinio de Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial; las modificaciones se anotan en el fichero `NOTICE`, que conviene conservar en redistribuciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix
- Modelo base Qwen/Qwen2.5-7B: https://huggingface.co/Qwen/Qwen2.5-7B
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-tenstorrent-tensix/
- Repositorio del ejecutor: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles y rivales de benchmarks: BENCHMARKS.md (incluido en el repositorio de Hugging Face)
