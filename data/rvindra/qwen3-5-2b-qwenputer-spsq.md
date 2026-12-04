# rvindra/Qwen3.5-2B-Qwenputer-SPSQ

## Resumen

Qwen3.5-2B-Qwenputer-SPSQ es un modelo de lenguaje experimental de 2B parámetros derivado de Qwen/Qwen3.5-2B, publicado por el usuario rvindra en Hugging Face. Su particularidad no es la generación de texto en sí, sino que incorpora una CPU RISC-V de 32 bits (ISA `rv32im_zba` más un coprocesador de enteros grandes de 62 dígitos) compilada analíticamente dentro de sus propios pesos. El modelo funciona como una calculadora simbólica determinista que delega la aritmética a ese circuito interno en lugar de calcular en prosa.

Es un port comprimido y desacoplado del modelo divagr1925/Qwen3.5-4B-Qwenputer, reorientado al modelo base Qwen3.5-2B y a hardware de consumo con 8 GB de VRAM. Mediante la técnica Subspace-Pruned Split Quantization (SPSQ), la arquitectura densa de referencia de 18,8 GB se comprime a 1,97 GB (backbone de lenguaje en W4A16 más circuito simbólico en BF16), con un pico de VRAM en inferencia de aproximadamente 2,91 GB.

El modelo es relevante como demostración de cómputo simbólico determinista embebido en pesos de transformer: consigue un 100 % de precisión media en cinco benchmarks de aritmética multi-dígito, frente al 25 % del Qwen3.5-2B base, sin procesos externos de driver. Es una versión base previa a SFT, pensada para investigación y experimentación, no para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con capas DeltaNet (gated-deltanet) y prefijo compilado de CPU RISC-V `rv32im_zba` integrado en pesos |
| Parametros totales | 2B (modelo base Qwen3.5-2B); tamaño del checkpoint 1,97 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 en las 24 capas de lenguaje; BF16 exacto en el circuito CPU compilado |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, con 24 capas de lenguaje, dimensión base `d_base = 2.048` y 16 cabezas de valor DeltaNet. Sobre esa base se antepone un prefijo compilado de 11 capas que implementa una CPU RISC-V de 32 bits con 32 cabezas DeltaNet y `d_cpu = 1.328`, más unidades MLP de hasta 8.149 unidades por capa. La técnica SPSQ resuelve el desajuste geométrico entre el circuito (que exige dimensiones mayores) y el modelo de lenguaje nativo mediante un esquema de split-and-bypass desacoplado: se retiene el prefijo compilado exacto y se preservan las dimensiones nativas del modelo 2B, aplicando cuantización asimétrica 4-bit solo a las capas de lenguaje y BF16 exacto al circuito.

No se trata de un modelo entrenado con RLHF o DPO en el sentido habitual: los pesos del circuito CPU se compilan analíticamente, no se aprenden. El modelo serializa buffers de firmware (`calc-bridge.elf` y un directorio de RAM `FSv1`) y compila una compuerta de enmascaramiento de traza en pesos (`InWeightTraceMasker`) que permite ejecutar `model.generate()` de forma autónoma sin procesos externos. La decodificación incorpora supresión automática de prosa cuando detecta `\boxed{}` en el prompt, forzando la salida al formato `\boxed{answer}<|im_end|>` tras la ejecución del circuito. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre la composición del dataset.

## Capacidades

- Generación de texto conversacional en inglés sobre el backbone Qwen3.5-2B.
- Aritmética simbólica determinista de precisión exacta mediante el circuito RISC-V embebido: suma, resta, multiplicación y división de enteros grandes (hasta 62 dígitos).
- Ejecución de expresiones aritméticas completas vía herramienta `calc` (tool calling interno) con salida en formato `\boxed{answer}`.
- Generación de código Python y explicaciones estándar sin restricciones cuando no se activa la supresión de prosa (divergencia KL ≤ 0,088 nats/token respecto al base 2B).
- Modo de conversación general con supresión de prosa desactivada por defecto (`suppress_prose_starters=None`), con autodetección de `\boxed` en el prompt.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con la librería transformers.
- No se documentan capacidades de visión, audio, agentes multi-paso generales ni multilingüismo más allá del inglés.

## Casos de uso

- Calculadora simbólica exacta en pipelines de razonamiento: el modelo resuelve expresiones aritméticas de varios dígitos delegando en el circuito RISC-V interno, con 100 % de precisión en los benchmarks publicados, adecuado para verificación de cálculos en flujos de agentes.
- Evaluación de investigación sobre cómputo en pesos: sirve para estudiar cómo un circuito determinista compilado puede convivir con capas de lenguaje cuantizadas a 4 bits en un mismo checkpoint.
- Pruebas de robustez aritmética en modelos pequeños: útil para comparar el comportamiento del base 2B (25 % de precisión media) frente a la versión con circuito (100 %) en tareas de aritmética multi-dígito.
- Despliegue en hardware de consumo: con un pico de ~2,91 GB de VRAM, puede ejecutarse en GPUs de 8 GB para experimentos de aritmética exacta sin infraestructura dedicada.
- Generación de código y diálogo general en inglés: al desactivar la supresión de prosa, el modelo mantiene el comportamiento conversacional y de coding del Qwen3.5-2B base, con divergencia mínima medida.
- Prototipado de asistentes con calculadora integrada: el prompt de sistema recomendado permite construir un asistente que invoca la herramienta `calc` sobre la expresión completa y devuelve la respuesta en `\boxed{}`.
- Investigación sobre cuantización asimétrica: el esquema SPSQ (W4A16 en lenguaje, BF16 en circuito) es un caso de estudio para comprimir arquitecturas heterogéneas manteniendo exactitud en el componente simbólico.

## Benchmarks y rendimiento

Evaluación con decodificación greedy sobre cinco benchmarks de aritmética multi-dígito (presupuesto de 1.536 tokens):

| Benchmark | Base 4B | 4B Qwenputer | 4B Pytool (host) | Base 2B | 2B Pytool (host) | Qwen3.5-2B-Qwenputer-SPSQ |
|---|---|---|---|---|---|---|
| Synthetic integer arithmetic (`arith`) | 75,0 % | 97,5 % | 97,5 % | 15,0 % | 100,0 % | 100,0 % |
| DeepMind `mul_big` | 55,0 % | 97,5 % | 100,0 % | 35,0 % | 95,0 % | 100,0 % |
| DeepMind `div_big` | 72,5 % | 97,5 % | 95,0 % | 25,0 % | 95,0 % | 100,0 % |
| DeepMind `mul_div_multiple_longer` | 90,0 % | 100,0 % | 97,5 % | 5,0 % | 30,0 % | 100,0 % |
| DeepMind `add_or_sub_big` | 87,5 % | 97,5 % | 97,5 % | 45,0 % | 95,0 % | 100,0 % |
| Media de precisión | 76,0 % | 98,0 % | 97,5 % | 25,0 % | 83,0 % | 100,0 % |

Sobre 742.237 tokens de traza del circuito en GPU (1.709.103 tokens totales verificados), el modelo no produjo ninguna discrepancia lockstep frente a la especificación de referencia de la CPU.

Desglose de duración y latencia:

| Benchmark | Base 2B (tiempo real) | 2B Pytool (host) | Qwen3.5-2B-Qwenputer-SPSQ | Tiempo de circuito en GPU |
|---|---|---|---|---|
| `arith` | 622,3 s (31,1 s/p) | 124,0 s (6,2 s/p) | 161,1 s (8,1 s/p) | 50,9 s |
| `dmx_mul_big` | 493,4 s (24,7 s/p) | 124,2 s (6,2 s/p) | 130,6 s (6,5 s/p) | 34,2 s |
| `dmx_div_big` | 468,0 s (23,4 s/p) | 134,3 s (6,7 s/p) | 149,6 s (7,5 s/p) | 54,4 s |
| `dmx_mul_div_multiple_longer` | 540,0 s (27,0 s/p) | 551,6 s (27,6 s/p) | 435,7 s (21,8 s/p) | 321,2 s |
| `dmx_add_or_sub_big` | 411,3 s (20,6 s/p) | 173,4 s (8,7 s/p) | 155,3 s (7,8 s/p) | 38,8 s |
| Tiempo total | 2.535,0 s (25,4 s/p) | 1.107,5 s (11,1 s/p) | 1.032,2 s (no disponible) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,91 GB de pico (checkpoint de 1,97 GB).
- Cabe en GPUs de consumo con 8 GB de VRAM, según el autor; también en GPUs de gama media con 6 GB o más.
- GPU recomendadas: no se especifican modelos concretos; el autor indica hardware de consumo con 8 GB.
- Opciones de despliegue: `transformers` con `QwenputerSPSQForCausalLM.generate()`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: entre 6,5 y 21,8 s por problema en los benchmarks publicados (frente a 20,6-31,1 s/p del base 2B); el tiempo total de los cinco benchmarks es de 1.032,2 s frente a 2.535,0 s del base 2B.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión aritmética media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Qwenputer-SPSQ | 2B (1,97 GB) | no disponible | 100,0 % | apache-2.0 | Hugging Face |
| divagr1925/Qwen3.5-4B-Qwenputer | 4B (18,8 GB) | no disponible | 98,0 % | no disponible | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | 25,0 % | no disponible | Hugging Face |
| 2B Pytool (host) | 2B | no disponible | 83,0 % | no disponible | no disponible |

## Limitaciones y advertencias

- Es una versión base previa a SFT: el autor advierte que la delegación fiable a la herramienta exige `enable_thinking=False`; con razonamiento en prosa libre el modelo intenta calcular mentalmente y alucina números.
- La supresión de prosa solo se activa automáticamente si el prompt contiene `\boxed`; sin esa marca, el comportamiento es el del modelo conversacional estándar.
- El modelo está orientado a aritmética exacta; fuera de ese dominio hereda los sesgos y limitaciones del Qwen3.5-2B base.
- Idiomas: solo inglés declarado; no se documenta soporte multilingüe.
- Riesgo de alucinación fuera del circuito simbólico y en tareas de razonamiento general.
- La licencia apache-2.0 permite uso comercial, pero el carácter experimental y la ausencia de SFT desaconsejan su uso en producción sin validación adicional.
- No se documentan la longitud de contexto, los datos de entrenamiento del modelo base ni el rendimiento en benchmarks generales (MMLU, HumanEval, GSM8K).
- El modelo depende de código personalizado (`QwenputerSPSQForCausalLM`) y de la librería transformers; no se garantiza compatibilidad con otros runners.

## Enlaces

- Hugging Face: https://huggingface.co/rvindra/Qwen3.5-2B-Qwenputer-SPSQ
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo de referencia 4B: https://huggingface.co/divagr1925/Qwen3.5-4B-Qwenputer
