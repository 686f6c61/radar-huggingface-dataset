# Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix

## Resumen

Qwen3-4B-Base-Tenstorrent-Tensix es una cuantización del modelo base Qwen3-4B-Base de Alibaba Qwen, adaptada específicamente para ejecutarse en aceleradores Tenstorrent Tensix (arquitectura Blackhole). La publicación corre a cargo de Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., que convierte los pesos originales en BF16 a tiles Tensix en formato de bloque de coma flotante `bfloat4_b` y `bfloat8_b`.

El modelo resuelve un problema muy concreto: permitir la inferencia de un LLM denso de 4.000 millones de parámetros sobre hardware Tenstorrent en lugar de GPU convencionales, con dos niveles de compresión (4 y 8 bits por bloque) que reducen el peso empaquetado a 3,607 GB y 5,424 GB respectivamente. La relevancia actual está en la diversificación del hardware de inferencia y en el interés creciente por formatos de cuantización nativos de aceleradores no-NVIDIA.

Se trata de un modelo únicamente de preentrenamiento (sin etapa de instrucciones ni RLHF), de arquitectura transformer causal densa con 36 capas, GQA (32 cabezas de consulta, 8 de clave-valor) y una ventana de contexto de 32.768 tokens heredada de Qwen3-4B-Base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA 32 Q / 8 KV, qk layernorm |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | `bfloat4_b` (atención y MLP en 4 bits por bloque, resto BF16) y `bfloat8_b` (atención y MLP en 8 bits por bloque, resto BF16), en formato block-floating-point |
| Idiomas soportados | No disponible en la ficha; el modelo base Qwen3 se preentrenó en 119 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B-Base: un transformer causal denso de 36 capas con atención de consultas agrupadas (GQA) de 32 cabezas de consulta y 8 de clave-valor, más qk layernorm para estabilizar el entrenamiento. El modelo base se preentrenó sobre 36 billones de tokens en 119 idiomas, con un pipeline de tres etapas: la primera de modelado de lenguaje general, la segunda centrada en razonamiento, STEM y código, y la tercera de extensión de contexto hasta 32.768 tokens. No se aplicó etapa de instrucciones ni de alineación (RLHF/DPO) en esta variante Base.

La contribución específica de esta publicación es la cuantización a tiles Tensix mediante el pipeline `tensix-bfp-gptq` de Xylolabs. Los tensores de atención y MLP se convierten a formatos de bloque de coma flotante (`bfloat4_b` o `bfloat8_b`) almacenados como tiles nativos del acelerador, mientras que el resto de tensores permanece en BF16. La fidelidad de la cuantización se mide con la divergencia KL frente al modelo BF16 sobre 8.184 posiciones de texto plano en inglés y coreano: 0,04765 para la variante de 4 bits y 0,00126 para la de 8 bits. La decodificación greedy reproduce exactamente la salida de Transformers (32/32 coincidencias) en configuraciones de 1, 2 y 4 chips, con una PCC mínima por capa de 0,999965.

## Capacidades

- Generación de texto autoregresiva en modo completado (modelo base, sin ajuste de instrucciones).
- Razonamiento, matemáticas y código heredados del preentrenamiento de Qwen3, aunque sin modo de pensamiento explícito ni plantilla de chat.
- Comprensión de contexto largo hasta 32.768 tokens.
- Capacidad multilingüe amplia (119 idiomas en el modelo base), aunque la evaluación de fidelidad de la cuantización solo cubre inglés y coreano.
- Ejecución nativa en aceleradores Tenstorrent Blackhole mediante `ttnn` y `tt-metal`, con soporte de tensor paralelo (TP2 y TP4) sobre topología `FABRIC_1D_RING`.
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio en esta variante.

## Casos de uso

- Inferencia de bajo consumo en hardware Tenstorrent: despliegue del modelo en TT-QuietBox 2 con Blackhole `p300c` a 180 W TDP, donde la variante `bfp4-packed` alcanza 113,83 tokens/s en un solo chip y 0,616 J/token, útil para entornos con restricciones energéticas.
- Investigación en cuantización de bloques: la pareja de variantes con KL publicado (0,04765 y 0,00126) sirve como referencia reproducible para estudiar el compromiso entre compresión y fidelidad en formatos block-floating-point.
- Generación de texto en pipelines de completado: al ser un modelo base, encaja en tareas de continuación de texto, resumen extractivo o reescritura donde no se requiere formato conversacional.
- Prototipado de despliegues multi-chip: el soporte de TP2 y TP4 con `FABRIC_1D_RING` permite medir escalado de throughput (154,94 tokens/s con 2 chips en `bfp4-packed`) en clústeres Tenstorrent.
- Evaluación de portabilidad de modelos: útil para equipos que quieren validar si un modelo Qwen3 puede migrarse de GPU a aceleradores Tensix sin reentrenamiento.
- Benchmarking de eficiencia energética: los datos de J/token publicados (0,616 a 1,568 según configuración) permiten comparar coste energético frente a GPU en cargas de decodificación por lotes de tamaño 1.
- Base para ajuste fino posterior: al conservar la licencia Apache 2.0 y los pesos en tiles desempaquetables a BF16, puede servir como punto de partida para fine-tuning en dominios específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son de inferencia en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 (tok/s) | d4096 (tok/s) | Steady (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.298,56 | 113,83 | 92,00 | 125,10 | 77,1 | 0,616 |
| `bfp4-packed/` | 2 | 8.107,77 | 154,94 | 129,04 | 170,69 | 128,9 | 0,755 |
| `bfp4-packed/` | 4 | 7.824,92 | 146,73 | 124,72 | 160,68 | 204,1 | 1,270 |
| `bfp8-packed/` | 1 | 4.116,11 | 84,53 | 64,85 | 88,64 | 80,9 | 0,913 |
| `bfp8-packed/` | 2 | 6.530,79 | 121,69 | 104,40 | 130,29 | 135,6 | 1,041 |
| `bfp8-packed/` | 4 | 7.692,98 | 131,67 | 113,68 | 143,78 | 225,5 | 1,568 |

Además, se reporta fidelidad numérica: KL media de 0,04765 (`bfp4-packed`) y 0,00126 (`bfp8-packed`) frente a BF16, y coincidencia greedy 32/32 con Transformers en 1, 2 y 4 chips.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo está diseñado para aceleradores Tenstorrent Tensix, no para GPU NVIDIA o AMD.
- Tamaño en disco: 3,607 GB empaquetado para `bfp4-packed` y 5,424 GB para `bfp8-packed`; el repositorio completo ocupa 7,5 GB.
- Hardware objetivo: Tenstorrent Blackhole `p300c` (TT-QuietBox 2), con configuraciones validadas de 1, 2 y 4 chips mediante tensor paralelo (TP2/TP4 sobre `FABRIC_1D_RING`).
- Consumo: 77,1 W (1 chip, `bfp4-packed`) hasta 225,5 W (4 chips, `bfp8-packed`).
- No cabe en GPU de consumo: los pesos están en formato de tiles Tensix y requieren `tensix-runner` o desempaquetado previo a BF16 con `tensix_bfp.packed unpack` para su uso en otros entornos.
- Opciones de despliegue: `tensix-runner` (versión `ce67aea` o posterior) y el pipeline `tensix-bfp-gptq` para desempaquetar a BF16. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; en un chip `bfp4-packed` se obtienen 113,83 tok/s en tg128 y 125,10 tok/s en régimen estable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix | 4,0B (3,6B sin embeddings) | 32.768 | Tiles Tensix `bfloat4_b` / `bfloat8_b` | Apache 2.0 | Hugging Face, 47 descargas |
| Qwen/Qwen3-4B-Base | 4,0B (3,6B sin embeddings) | 32.768 | safetensors BF16, GPU/CPU | Apache 2.0 | Hugging Face, modelo oficial |
| Qwen3-4B (variante instruct) | 4,0B | 32.768 | safetensors BF16, GPU/CPU | Apache 2.0 | Hugging Face, modelo oficial |

La diferencia clave frente al Qwen3-4B-Base original es el formato de pesos y el hardware objetivo: esta variante sacrifica portabilidad (no se ejecuta directamente en GPU) a cambio de inferencia nativa en Tensix con menor huella de memoria. Frente a la variante instruct, carece de ajuste de instrucciones y de modo de pensamiento.

## Limitaciones y advertencias

- Es un modelo base sin alineación: no sigue instrucciones de forma fiable ni responde en formato conversacional; requiere prompts de completado o fine-tuning posterior.
- La cuantización introduce degradación medible: KL de 0,04765 en `bfp4-packed` frente a 0,00126 en `bfp8-packed`, lo que puede afectar a tareas sensibles a la precisión numérica.
- La evaluación de fidelidad de la cuantización solo cubre inglés y coreano (8.184 posiciones); el comportamiento en otros idiomas del modelo base no está verificado.
- Dependencia fuerte del ecosistema Tenstorrent: requiere `tensix-runner` (`ce67aea` o posterior) y `ttnn 0.83.0`; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- El escalado a 4 chips no mejora el throughput frente a 2 chips en `bfp4-packed` (146,73 frente a 154,94 tok/s en tg128) y empeora la eficiencia energética (1,270 frente a 0,755 J/token).
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Riesgo de alucinación propio de un modelo de 4B sin alineación; no se han publicado evaluaciones de seguridad ni de sesgos.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de las condiciones del modelo base Qwen3-4B-Base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-4b-base-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper referenciado (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
