# Xylolabs/granite-4.2-8b-Tenstorrent-Tensix

## Resumen

`Xylolabs/granite-4.2-8b-Tenstorrent-Tensix` es una cuantización del modelo base `ibm-granite/granite-4.2-8b` (IBM Granite 4.2, 8.000 millones de parámetros) publicada por Xylolabs para su ejecución en aceleradores NPU de Tenstorrent con arquitectura Tensix (Blackhole y Wormhole). El modelo no es un entrenamiento nuevo: reproduce los pesos del Granite 4.2 8B en formatos de bloque de punto flotante (`bfloat8_b` y `bfloat4_b`) y los empaqueta como tiles nativos de Tensix (`tensix_pack.json`, `quant4.json`), de modo que el hardware los consuma directamente a través de `tt-metal`/`TT-NN`.

La relevancia de esta ficha es práctica: permite desplegar un LLM de 8B con licencia Apache 2.0 y soporte para 12 idiomas sobre hardware no-GPU, con dos variantes de precisión (BFP8 y BFP4) que ofrecen distinto compromiso entre tamaño, fidelidad numérica y velocidad. En Blackhole p300c, la variante BFP4 alcanza 4.176 tok/s de prefill y 31,8 tok/s de decode a batch 1 con 67,1 W de consumo, lo que la sitúa en un régimen de eficiencia energética difícil de igualar con GPU de consumo.

Es un proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc., y está orientado a desarrolladores que ya trabajan con el stack `tt-metal`/`ttnn`/`tt-forge` o que quieren evaluar inferencia en NPU Tensix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base IBM Granite 4.2 8B); cuantización en bloque de punto flotante (BFP) para tiles Tensix |
| Parametros totales | 8.000 millones (según el modelo base `ibm-granite/granite-4.2-8b`) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (depende del modelo base) |
| Tipos de cuantizacion | `bfloat8_b` (BFP8) y `bfloat4_b` (BFP4) en atención y MLP; resto de capas en BF16 |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh (12 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`) dentro de `bfp4-packed/` y `bfp8-packed/`; conversión a BF16 vía `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base IBM Granite 4.2 8B, un transformer decoder-only denso de 8.000 millones de parámetros. Xylolabs no ha realizado entrenamiento adicional: aplica una cuantización post-entrenamiento (GPTQ sobre formatos de bloque de punto flotante) y empaqueta los tensores como tiles nativos de Tensix. La cuantización afecta únicamente a las capas de atención y MLP, que pasan a `bfloat8_b` o `bfloat4_b`; el resto de parámetros permanecen en BF16.

La innovación técnica destacable es el formato de bloque de punto flotante (`bfloat8_b`, `bfloat4_b`) alineado con la unidad de cómputo Tensix, que permite ejecutar matmul directamente sobre tiles sin reordenaciones en tiempo de ejecución. Los pesos se almacenan empaquetados y se cargan con `tensix-runner` (`e4361257` o superior) o se desempaquetan a BF16 mediante `tensix-bfp-gptq`. La fidelidad numérica se reporta como divergencia KL media frente a BF16: 0,00487 para BFP8 y 0,13995 para BFP4, medida sobre 16.216 posiciones de inglés y coreano (WikiText-2 test y Wikipedia en coreano, en texto plano y con plantilla de chat).

## Capacidades

- Generación de texto en 12 idiomas: inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino.
- Razonamiento y generación de código heredados del modelo base Granite 4.2 8B (capacidades del base, no verificadas en esta ficha).
- Ejecución en NPU Tenstorrent Tensix (Blackhole p300c y TT-QuietBox 2) mediante `tensix-runner`.
- Dos modos de precisión intercambiables: BFP8 (mayor fidelidad, 10,119 GB empaquetados) y BFP4 (menor huella, 6,135 GB empaquetados).
- Decodificación trazada (`plain traced decode`) con MTP desactivado en los benchmarks reportados; coincidencia greedy-32 con `transformers`.
- Soporte de plantilla de chat (la medición KL incluye posiciones con plantilla de chat).
- No se documentan en la información disponible capacidades de tool calling, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Inferencia en NPU Tenstorrent para prototipos de IA generativa: cargar `bfp4-packed/` con `tensix-runner run` y servir generación de texto en un TT-QuietBox 2 sin depender de GPU, aprovechando el consumo de 67,1 W en decode.
- Evaluación de cuantización BFP4 frente a BFP8: comparar la divergencia KL (0,13995 vs 0,00487) y el throughput (31,8 vs 25,8 tok/s en decode tg128) para decidir el formato según tolerancia a pérdida de calidad.
- Despliegue multilingüe de bajo consumo: atender consultas en español, francés, alemán, árabe o japonés con un único modelo de 8B sobre hardware Tensix, útil en entornos con restricciones térmicas o de presupuesto eléctrico.
- Investigación en formatos de bloque de punto flotante: usar `tensix-bfp-gptq` para desempaquetar a BF16 y analizar el impacto de `bfloat4_b`/`bfloat8_b` en capas de atención y MLP de forma aislada.
- Generación de texto en entornos edge o embebidos con NPU dedicada: el paquete BFP4 de 6,135 GB cabe en memoria de un TT-QuietBox 2 y evita el coste de una GPU dedicada.
- Integración en pipelines de CI para validar el stack `tt-metal`/`TT-NN`: el requisito de `tensix-runner` `e4361257`+ y la coincidencia greedy-32 con `transformers` permiten usar el modelo como test de regresión numérica.
- Servicio de chat con plantilla: la medición KL incluye posiciones con plantilla de chat, por lo que el modelo es apto para despliegues conversacionales sobre Tensix.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c, batch 1, decode trazado sin MTP, `tensix-runner` `f46e7e1` sobre TT-NN 0.83.0):

| Variante | Tamano empaquetado (GB) | KL medio vs BF16 | Prefill pp512 (tok/s) | Primer token, prompt 512 (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Consumo decode (W) |
|---|---:|---:|---:|---:|---:|---:|---:|
| BFP4 (`bfp4-packed/`) | 6,135 | 0,13995 | 4.176 | 122,6 | 31,8 | 29,2 | 67,1 |
| BFP8 (`bfp8-packed/`) | 10,119 | 0,00487 | 4.080 | 125,5 | 25,8 | 26,1 | 70,1 |

La divergencia KL se midió sobre 16.216 posiciones de inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible; las condiciones completas se remiten a `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, concretamente Blackhole p300c y TT-QuietBox 2 (los benchmarks reportados se ejecutaron en Blackhole p300c).
- Huella de pesos empaquetados: 6,135 GB (BFP4) y 10,119 GB (BFP8); el repositorio completo ocupa 14,6 GB.
- No es ejecutable en GPU convencional sin desempaquetar a BF16 mediante `tensix-bfp-gptq`, que produce pesos BF16 estándar; en ese caso aplican los requisitos del modelo base Granite 4.2 8B (no detallados en la información disponible).
- Despliegue: `tensix-runner` (`e4361257`+ para carga de pesos; `f46e7e1` sobre TT-NN 0.83.0 para los benchmarks), con soporte de `tt-metal`, `ttnn` y `tt-forge` como stack asociado.
- Descarga selectiva: `hf download Xylolabs/granite-4.2-8b-Tenstorrent-Tensix --include "bfp4-packed/*"`.
- Consumo en decode: 67,1 W (BFP4) y 70,1 W (BFP8) a batch 1.
- Throughput: 4.176 tok/s de prefill y 31,8 tok/s de decode en BFP4; 4.080 tok/s y 25,8 tok/s en BFP8.
- Latencia de primer token con prompt de 512 tokens: 122,6 ms (BFP4) y 125,5 ms (BFP8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/granite-4.2-8b-Tenstorrent-Tensix` (BFP4/BFP8) | 8B (denso) | No disponible | Tiles Tensix (BFP4/BFP8) para NPU Tenstorrent | Apache 2.0 | Hugging Face, repo de 14,6 GB |
| `ibm-granite/granite-4.2-8b` (modelo base) | 8B (denso) | No disponible | Safetensors BF16, ejecutable en GPU/CPU | Apache 2.0 | Hugging Face |
| `ibm-granite/granite-4.2-8b` cuantizado a GGUF (terceros) | 8B (denso) | No disponible | GGUF (Q4/Q5/Q8) para llama.cpp/Ollama | Apache 2.0 | Hugging Face, según repositorio de terceros |
| Modelos de 7-9B en GPU (p. ej. Llama 3.1 8B, Qwen2.5 7B) | 7-8B | No disponible en esta ficha | Safetensors/GGUF, GPU CUDA | Según modelo | Hugging Face |

La comparativa cuantitativa frente a alternativas no está disponible en la información proporcionada: no se han publicado métricas de calidad (MMLU, HumanEval, GSM8K) para esta cuantización ni para los modelos comparables en el material consultado. La diferencia clave de esta ficha es el soporte nativo de NPU Tensix y el consumo de 67-70 W en decode, que no se puede contrastar con datos de GPU en la información disponible.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,13995 frente a BF16, sustancialmente mayor que la de BFP8 (0,00487); para tareas sensibles a la precisión numérica conviene usar BFP8 o desempaquetar a BF16.
- Los benchmarks de rendimiento se han medido solo en Blackhole p300c, batch 1, decode trazado sin MTP y greedy-32; no hay datos de batch mayor, de Wormhole ni de decodificación especulativa.
- El modelo está pensado para el stack Tenstorrent (`tensix-runner` `e4361257`+, TT-NN 0.83.0); no es un checkpoint estándar de `transformers` ni de `llama.cpp`/Ollama sin desempaquetar a BF16.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No se documentan en la información disponible sesgos conocidos, riesgos de alucinación específicos ni limitaciones de contexto o idioma más allá de la lista de 12 idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero los cambios respecto al modelo base se listan en `NOTICE` y deben respetarse las obligaciones de atribución.
- La longitud de contexto del modelo base no se detalla en la información proporcionada; debe consultarse la model card de `ibm-granite/granite-4.2-8b` antes de planificar despliegues con ventanas largas.
- El repositorio tiene 100 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 11 de noviembre de 2026, actualizado el 16 de diciembre de 2026) con validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio de Hugging Face
- Logotipo y assets: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
