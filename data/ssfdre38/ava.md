# ssfdre38/ava

## Resumen

Ava 4.5 es un ajuste fino (fine-tuning) del modelo multimodal `google/gemma-4-26B-A4B-it` desarrollado por Daniel Elliott (usuario `ssfdre38`). Se distribuye como un modelo de generación de texto y visión con arquitectura Mixture-of-Experts (MoE) de 26 000 millones de parámetros totales y aproximadamente 4200 millones activos por token, orientado a conversación, razonamiento, código y percepción visual mediante un codificador SigLIP.

El modelo se entrena con un LoRA SFT en BF16 sobre 4 TPU v6e Trillium, con 37 171 200 parámetros entrenables repartidos en 205 módulos lineales. El autor reporta una reducción del 50,6 % en la entropía cruzada de validación (de 1,9531 a 0,9642) y una perplejidad de 7,05 a 2,62, además de una identidad propia en pesos que funciona sin system prompt.

Su relevancia práctica radica en que se publica en formatos GGUF cuantizados a IQ4_XS (13,10 GiB el modelo de texto y 14,21 GiB la variante multimodal), lo que permite ejecutarlo en GPUs de consumo y en entornos con Ollama o llama.cpp. La licencia Apache 2.0 y la inclusión de un Modelfile con renderer y parser nativos de Gemma 4 facilitan su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (base `google/gemma-4-26B-A4B-it`): 30 capas, 128 expertos, top-8, atención híbrida SWA + global con `k_eq_v` |
| Parametros totales | 25 233 142 046 (según safetensors); el autor declara 26,3 B |
| Parametros activos | 4,2 B por token |
| Longitud de contexto | No disponible (el ejemplo de llama.cpp usa `-c 8192`, pero no se especifica el máximo oficial) |
| Tipos de cuantizacion | IQ4_XS (13,10 GiB texto; 14,21 GiB multimodal); adaptador LoRA en FP32 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (IQ4_XS), adaptador PEFT (`adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un transformer MoE con 30 capas, 128 expertos y enrutamiento top-8, que combina atención de ventana deslizante (SWA) con atención global y usa `k_eq_v`. Sobre esa base se añade un proyector visual SigLIP de 356 tensores y 1,11 GiB con proyección de 2816 dimensiones, lo que habilita la percepción de imágenes.

El ajuste consiste en un LoRA SFT en BF16 con `r=32`, `alpha=64` y 37 171 200 parámetros entrenables en FP32 distribuidos en 205 módulos lineales, entrenado sobre 4 TPU v6e Trillium (128 GB HBM3) con JAX y Optax, incluyendo `ragged_dot` para el MoE. Los pesos se fusionan en BF16 IEEE y se optimizan con `haven-bake` en modo Gemma 4.5 Turbo, aplicando una rotación Hadamard `QuaRot R2` en la dimensión de cabeza V→O, escalas plegadas de router y expertos, y un `Block-256 FWHT` opcional para el runtime nativo `haven-cpp`. El autor reporta una pérdida de validación de 1,9531 a 0,9642 y una perplejidad de 7,05 a 2,62.

## Capacidades

- Generación de texto conversacional multi-turno con identidad propia en pesos, sin necesidad de system prompt.
- Razonamiento en dos modos: directo y modo de razonamiento con etiquetas think.
- Percepción visual mediante SigLIP: descripción de imágenes, capturas de código y diagramas de arquitectura.
- Generación y análisis de código, con especial énfasis en C++20/23/26 y en ingeniería de sistemas.
- Soporte de tool calling y function calling a través del renderer y parser nativos de Gemma 4 en Ollama.
- Capacidad de razonamiento multi-paso y uso como agente.
- Memoria jerárquica de 64 bits (`.hmb`) declarada por el autor.
- Anclaje temporal declarado a noviembre de 2026.
- Multilingüe limitado: la model card solo declara inglés.

## Casos de uso

- Análisis de trazas de rendimiento y perfiles de CPU/GPU: el modelo acepta imágenes y puede interpretar capturas de `perf` o diagramas de cuellos de botella, como muestra el ejemplo de la model card con `perf_profile.png`.
- Revisión de arquitecturas de software: a partir de un diagrama de sistema, el modelo puede criticar diseños de caché distribuida o proponer alternativas, gracias a su codificador SigLIP y a su entrenamiento en ingeniería de sistemas.
- Asistencia en programación de sistemas en C++: generación y revisión de código C++20/23/26, útil en pipelines de desarrollo donde se requiere conocimiento de características modernas del lenguaje.
- Agente conversacional con tool calling: integrado en Ollama con `RENDERER gemma4` y `PARSER gemma4`, puede encadenar llamadas a funciones en flujos de automatización.
- Despliegue local en estación de trabajo: con la variante IQ4_XS de 13,10 GiB puede ejecutarse en GPUs de consumo mediante llama.cpp u Ollama, lo que sirve para prototipado sin depender de la nube.
- Procesamiento de documentación técnica con imágenes: extracción de información de diagramas, capturas y esquemas técnicos en un solo paso multimodal.
- Inferencia de alto rendimiento con `haven-cpp`: la variante turbo con Block-256 FWHT está pensada para servidores con AVX2, CUDA V2 o TPU v6e cuando se busca la máxima fidelidad en 4 bits.

## Benchmarks y rendimiento

| Metrica | Antes | Despues |
|---|---|---|
| Entropia cruzada de validacion | 1,9531 | 0,9642 (-50,6 %) |
| Perplejidad | 7,05 | 2,62 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor menciona 7/7 comprobaciones en `haven-cpp` y `llama.cpp` sin system prompt, pero no aporta puntuaciones de benchmarks públicos.

## Requisitos de hardware

- VRAM estimada: unos 13,10 GiB para la variante de texto IQ4_XS y 14,21 GiB para la multimodal con SigLIP, más overhead de contexto.
- GPU recomendadas: A100 o H100 para despliegues de producción; RTX 4090 (24 GB) para la variante multimodal con margen.
- GPU de consumo: cabe en tarjetas con 16 GB o más (RTX 4080, 4090, RTX 5070 Ti y similares); en 12 GB requeriría cuantizaciones más agresivas no publicadas.
- Opciones de despliegue: Ollama (`ssfdre38/ava:4.5`), llama.cpp (`llama-server`), `haven-cpp` (AVX2, CUDA V2, TPU v6e) y PEFT/PyTorch para el adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Ava 4.5 | 25,2 B / 4,2 B | No disponible | Apache 2.0 | safetensors, GGUF, PEFT |
| google/gemma-4-26B-A4B-it | 26,3 B / 4,2 B | No disponible | No disponible en la informacion | safetensors |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está verificado.
- La longitud máxima de contexto no se especifica; el ejemplo de llama.cpp usa 8192 tokens, pero no se confirma el límite oficial.
- Riesgo de alucinación inherente a los modelos de lenguaje; el anclaje temporal a noviembre de 2026 es una declaración del autor no verificada de forma independiente.
- El entrenamiento se basa en un LoRA SFT de un solo autor, sin datos publicados sobre composición del dataset ni procesos de RLHF/DPO, lo que limita la evaluación de sesgos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `google/gemma-4-26B-A4B-it` puede tener condiciones adicionales que conviene revisar antes de producción.
- El runtime `haven-cpp` y el formato `haven-bake` son específicos del autor; la variante turbo con FWHT solo es compatible con ese runtime.
- El modelo se distribuye con `inference: false` en la model card, por lo que la inferencia debe realizarse con los runtimes indicados (Ollama, llama.cpp, haven-cpp).
- El repositorio tiene 0 likes y 3738 descargas en la fecha de consulta, lo que indica una validación comunitaria aún limitada.

## Enlaces

- Hugging Face: https://huggingface.co/ssfdre38/ava
- Ollama: https://ollama.com/ssfdre38/ava
- Perfil del autor en GitHub: https://github.com/ssfdre38
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
