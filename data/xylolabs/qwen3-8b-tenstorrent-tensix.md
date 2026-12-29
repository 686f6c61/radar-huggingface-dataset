# Xylolabs/Qwen3-8B-Tenstorrent-Tensix

## Resumen

Qwen3-8B-Tenstorrent-Tensix es una exportación cuantizada del modelo Qwen3-8B de Alibaba, empaquetada en formato de bloques de coma flotante (block-floating-point) y con disposición de teselas (tiles) específica para las NPU Tenstorrent Tensix. La publica Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent Inc., y su objetivo es hacer ejecutable un modelo de 8.200 millones de parámetros en aceleradores Tenstorrent (arquitecturas Wormhole y Blackhole) mediante el runtime `tensix-runner` v0.4.0 o superior.

El repositorio ofrece dos variantes: BFP4 (`bfp4-packed/`, 7,164 GB) con MLP en `bfloat4_b` y atención en `bfloat8_b`, y BFP8 (`bfp8-packed/`, 9,881 GB) con atención y MLP en `bfloat8_b`; en ambas el resto de capas permanece en `bf16`. Frente al modelo base, la variante BFP4 incurre en una divergencia media de 0,0342 en KL sobre 16.240 posiciones en inglés y coreano, mientras que BFP8 baja a 0,0010, lo que permite elegir entre huella y fidelidad.

Es relevante ahora porque demuestra una vía de despliegue de LLM en hardware no GPU con consumo energético moderado: en una Blackhole p300c a 180 W TDP se alcanzan 68,86 tok/s en generación con un solo chip en BFP4 (1,109 J/token) y 109,79 tok/s con dos chips en tensor paralelo. Hereda del Qwen3-8B base sus 32.768 tokens de contexto nativo (131.072 con YaRN), su alternancia entre modo de razonamiento y modo directo, y soporte de más de 100 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (base Qwen3-8B): 36 capas, GQA con 32 cabezas Q y 8 KV; exportación con cuantización block-floating-point en teselas Tensix |
| Parametros totales | 8.200 millones (6.950 millones sin embeddings) |
| Parametros activos | No aplica: modelo denso, no MoE |
| Longitud de contexto | 32.768 tokens nativos; 131.072 tokens con YaRN |
| Tipos de cuantizacion | `bfloat4_b` (MLP) y `bfloat8_b` (atención y MLP) en formato block-floating-point; resto en `bf16`. Carpetas `bfp4-packed/` y `bfp8-packed/` |
| Idiomas soportados | Más de 100 idiomas y dialectos según el modelo base; la model card no detalla la lista |
| Licencia | Apache 2.0 (heredada del modelo base; cambios documentados en `NOTICE`) |
| Formato de pesos | Safetensors empaquetados en teselas Tensix (`bfp4-packed/`, `bfp8-packed/`), descomprimibles a `bf16` para Transformers con `python -m tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B: un transformer causal denso de 36 capas con atención grouped-query (32 cabezas de consulta y 8 de clave-valor), 8.200 millones de parámetros totales y 6.950 millones sin contar los embeddings. Soporta dos modos de inferencia conmutables dentro del mismo modelo: modo de razonamiento, para matemáticas, lógica y código, y modo directo, para diálogo general de menor coste. El entrenamiento del modelo base consta de fase de preentrenamiento y fase de post-entrenamiento; la model card no detalla número de tokens ni composición del dataset.

La aportación de Xylolabs no está en el entrenamiento sino en la cuantización y el empaquetado. Los pesos se convierten a bloques de coma flotante (`bfloat4_b` y `bfloat8_b`) y se reorganizan en teselas de 32x32 propias del flujo `ttnn`/`tt-metal`, lo que reduce el espacio de 14,5 GB del repositorio a carpetas de 7,164 GB (BFP4) y 9,881 GB (BFP8). La precisión se degrada de forma asimétrica: BFP4 mantiene la atención en 8 bits y comprime solo el MLP a 4 bits. La cuantización se evalúa por divergencia KL frente al modelo original, y la paridad greedy es de 32/32 en un chip, en TP2 y en `bfp8-packed` con TP4.

## Capacidades

- Generación de texto y razonamiento en dos modos conmutables: modo de razonamiento (lógica compleja, matemáticas y código) y modo directo (diálogo general). Ambos modos emiten etiquetas think cuando corresponde.
- Generación y comprensión de código fuente, con mejoras declaradas frente a contrapartidas instruct de Qwen2.5 en modo directo y frente a QwQ en modo razonamiento.
- Matemáticas y razonamiento lógico-matemático en modo de razonamiento.
- Seguimiento de instrucciones, escritura creativa, role-playing y conversaciones multiturno.
- Capacidades de agente y llamada a herramientas en ambos modos, con integración de herramientas externas.
- Multilingüe: más de 100 idiomas y dialectos, con seguimiento de instrucciones y traducción.
- Sin capacidades de visión, audio ni modalidad múltiple en este modelo.
- Inferencia con paridad greedy verificada en Blackhole p300c (1 chip, TP2 y TP4 con BFP8).

## Casos de uso

- Atención al cliente multiturno: el modelo sostiene conversaciones largas grazie a su ventana de 32.768 tokens nativos (131.072 con YaRN), y puede desplegarse en NPU Tensix a baja potencia si la organización prefiere no depender de GPUs.
- Generación de código asistida en una red interna: soporta llamada a herramientas, por lo que puede conectarse a linters, compiladores o al sistema de control de versiones en un flujo tipo agente.
- Automatización de tareas agénticas: el modelo integra herramientas externas y mantiene coherencia en razonamiento multifase, lo que permite construir agentes de extracción de datos con visitas a APIs.
- Traducción y localización a decenas de idiomas: el soporte multilingüe del modelo base, combinado con el modo directo de baja latencia, lo sitúa como candidato para traducción automática en volumen.
- Evaluación de razonamiento en entornos de recursos restringidos: interesante para laboratorios que quieran probar modelos de razonamiento en NPU Tenstorrent (Wormhole, Blackhole) y medir consumo (1,109 J/token en BFP4 con un chip).
- Docencia e investigación en automatización: por ejemplo, comparar BFP4 y BFP8 (divergencia KL 0,0342 frente a 0,0010) para estudiar el impacto de la cuantización en un modelo real.
- Asistentes de escritura creativa y role-playing: las mejoras de alineación con preferencias humanas del Qwen3 base se aplican directamente a este export.
- Prototipado de servicios de texto en infraestructura de borde: la ejecución en una Blackhole p300c de 180 W TDP ofrece un perfil de consumo adecuado para despliegues junto a la fuente de datos.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de la familia MMLU, HumanEval o GSM8K del modelo base. Sí publica mediciones de rendimiento en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, `--kernels` trazado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `bfp4-packed/` | 1 | 3.864 | 68,86 | 60,61 | 80,8 | 1,109 |
| `bfp4-packed/` | 2 (TP2) | 5.554 | 109,79 | 94,84 | 147,9 | 1,266 |
| `bfp4-packed/` | 4 (TP4) | 7.859 | 86,46 | 93,51 | 207,8 | 2,106 |
| `bfp8-packed/` | 1 | 3.594 | 53,64 | 48,27 | 81,9 | 1,503 |
| `bfp8-packed/` | 2 (TP2) | 4.992 | 84,28 | 75,05 | 147,8 | 1,646 |
| `bfp8-packed/` | 4 (TP4) | 6.974 | 95,41 | 85,83 | 239,1 | 2,343 |

Calidad de la cuantización: divergencia KL media de 0,0342 para BFP4 y 0,0010 para BFP8 frente al modelo original, medida sobre 16.240 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano). Paridad greedy de 32/32 en 1 chip, TP2 y BFP8 con TP4.

## Requisitos de hardware

- Aceleradores objetivo: NPU Tenstorrent Tensix (Blackhole p300c, TT-QuietBox 2 y, por la mención a Wormhole en la model card, presumiblemente también esa familia; sólo Blackhole p300c tiene benchmarks).
- Huella en disco de los pesos: 7,164 GB (`bfp4-packed/`) y 9,881 GB (`bfp8-packed/`), sobre un repositorio total de 14,5 GB.
- No es requisito una GPU: la inferencia se ejecuta sobre las NPU Tensix mediante `tensix-runner` v0.4.0+.
- Para convertir la salida a `bf16` y usarla con Transformers (por ejemplo, en una GPU) hace falta descomprimir con `tensix-bfp-gptq`; el requisito de VRAM equivaldría entonces al de un Qwen3-8B en bf16 (aprox. 16 GB), aunque la model card no lo confirma.
- Despliegue: `tensix-runner` con kernels `tensix-kernels` v0.4.0; la primera ejecución compila los kernels y tarda más.
- Opciones de paralelismo: tensor paralelo TP2 y TP4 en Blackhole. Con TP2 el rendimiento de generación sube (68,86 → 109,79 tok/s en BFP4) a costa de potencia (80,8 → 147,9 W).
- Semántica de consumo: la mejor relación energía/token con un chip (1,109 J/tok en BFP4). A partir de TP4 la relación empeora.
- No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI para este export.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Calidad / rendimiento destacado |
|---|---:|---:|---|---|---|
| Xylolabs Qwen3-8B-Tenstorrent-Tensix (BFP4) | 8,2 B (6,95 B sin embeddings) | 32.768 (131.072 con YaRN) | Apache 2.0 | NPU Tenstorrent Tensix (Blackhole p300c) | 68,86 tok/s/tg en 1 chip, 1,109 J/tok; KL 0,0342 |
| Xylolabs Qwen3-8B-Tenstorrent-Tensix (BFP8) | 8,2 B | 32.768 (131.072 con YaRN) | Apache 2.0 | NPU Tenstorrent Tensix | 53,64 tok/s/tg en 1 chip, 1,503 J/tok; KL 0,0010 |
| Qwen/Qwen3-8B (base en bf16) | 8,2 B | 32.768 (131.072 con YaRN) | Apache 2.0 | GPU o CPU convencionales con Transformers | Rendimiento de referencia en calidad; no publica milisegundos por token en la información disponible |
| Alternativas del mismo tamaño en otros formatos (p. ej. cuantizaciones GGUF/AWQ de Qwen3-8B) | 8,2 B | 32.768 (131.072 con YaRN) | Apache 2.0 | GPU con llama.cpp / vLLM | No disponible en la información proporcionada |

El export de Xylolabs no compite en calidad con el modelo base (introduce divergencia KL de 0,0010 a 0,0342), pero aporta un valor diferencial: ejecutar un 8B en hardware Tenstorrent sin GPU. Los benchmarks cuantitativos de los modelos alternativos no están en la información disponible, por lo que no se puede hacer una comparación detallada de throughput en GPU.

## Limitaciones y advertencias

- Divergencia de cuantización: BFP4 introduce un KL medio de 0,0342 (frente al 0,0010 de BFP8). El modo razonamiento, más sensible a errores de tokens, puede verse más afectado.
- La evaluación de la cuantización solo cubrió 16.240 posiciones en inglés y coreano (WikiText-2 y Wikipedia coreana); no hay datos para castellano ni para la ventana larga (131.072 tokens con YaRN).
- Licencia: Apache 2.0 heredada del modelo base. Es preciso respetar las obligaciones de atribución y conservar el fichero `NOTICE`.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc. Las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Dependencia fuerte de un runtime concreto: requiere `tensix-runner` v0.4.0 o superior y los kernels `tensix-kernels`; no se ha validado con vLLM, llama.cpp, Ollama ni TGI.
- La primera ejecución compila los kernels y tarda más; no hay datos de latencia en arranque en frío.
- Rendimiento con TP4: la decodificación en `bfp4-packed/` baja de 109,79 tok/s (TP2) a 86,46 tok/s (TP4), y la potencia sube a 207,8 W (2,106 J/tok), por lo que TP4 es peor en eficiencia.
- Modelo base no vision-capable ni audio; solo texto.
- La model card no documenta sesgos específicos, riesgos de alucinación ni listado completo de idiomas; se deben asumir los del Qwen3-8B base.
- En la ficha no se incluyen mediciones en GPU, por lo que no se puede garantizar rendimiento comparativo fuera de Tenstorrent.
- El modelo tiene 36 capas y 8.200 millones de parámetros, con calidad apta para producción pero sin datos públicos de benchmarks estándar (MMLU, HumanEval, GSM8K) en este export.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Tenstorrent-Tensix
- Modelo base Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- README original del modelo base: https://huggingface.co/Qwen/Qwen3-8B/blob/b968826d9c46dd6066d109eabc6255188de91218/README.md
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-8b-tenstorrent-tensix/
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla completa de benchmarks del export: https://huggingface.co/Xylolabs/Qwen3-8B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Artículo arXiv 2309.00071 (referencia técnica del repositorio): https://arxiv.org/abs/2309.00071
- Artículo arXiv 2505.09388 (referencia técnica del repositorio): https://arxiv.org/abs/2505.09388
