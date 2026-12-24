# Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4-MLP es una cuantización de los pesos de Qwen/Qwen2.5-7B-Instruct preparada por Xylolabs para su ejecución en aceleradores Tensix de Tenstorrent (Wormhole y Blackhole). El modelo no introduce cambios en la arquitectura del modelo base: es un transformer decoder-only de 7.000 millones de parámetros con 32.768 tokens de contexto, adaptado en su representación numérica y en el empaquetado de los pesos para aprovechar los bloques de precisión de los NPU Tensix (formatos `bfloat4_b` y `bfloat8_b` de block floating point).

La variante BFP4-MLP reduce el tamaño empaquetado a 6,269 GB (frente a los 9,121 GB de la variante BFP8) manteniendo la atención en `bfloat8_b` y el resto de capas en `bf16`, con una divergencia media de 0,0470 KL respecto al modelo en BF16 medida sobre 16.104 posiciones en inglés y coreano. Es relevante para equipos que despliegan inferencia de un modelo instructivo de 7B sobre hardware Tenstorrent sin GPU convencional, y para quienes investigan cuantización de bajo coste en formatos de bloque propietarios de la pila `tt-metal`/`ttnn`/`tt-forge`.

El proyecto es una iniciativa comunitaria independiente de Xylolabs, no afiliada ni respaldada por Tenstorrent Inc. La licencia se mantiene en Apache 2.0, igual que el modelo base, y las modificaciones se registran en un fichero `NOTICE`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Qwen2.5-7B-Instruct) |
| Parametros totales | 7B (según el modelo base; el repositorio no publica recuento verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (característica del modelo base; no se indica reconfiguración) |
| Tipos de cuantizacion | BFP4 (MLP en `bfloat4_b`, atención en `bfloat8_b`, resto `bf16`); BFP8 (atención y MLP en `bfloat8_b`, resto `bf16`) |
| Idiomas soportados | Etiquetado como `en`; la evaluación KL cubre inglés y coreano (WikiText-2 y Wikipedia coreana) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a BF16 |

Datos adicionales del repositorio: tamaño total del repo 13,2 GB; pipeline `text-generation`; librería `transformers` (solo para interoperabilidad de pesos, la ejecución real usa `tensix-runner`).

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (GPTQ) de Qwen2.5-7B-Instruct, un transformer decoder-only de 7B parámetros con atención de RoPE, GQA y una ventana de contexto de 32.768 tokens. Xylolabs no entrena el modelo desde cero: aplica cuantización GPTQ en los bloques MLP (a `bfloat4_b`) y en la atención (a `bfloat8_b`), deja el resto de módulos (embeddings, normalizaciones, cabezas) en `bf16` y reempaqueta los tensores como tiles Tensix de un solo formato por carpeta. El tamaño empaquetado por carpeta es de 6,269 GB para BFP4 y 9,121 GB para BFP8.

La evaluación de la cuantización se mide como divergencia KL respecto al backbone en BF16 sobre 16.104 posiciones, con resultados de 0,0470 (BFP4) y 0,00158 (BFP8). En Blackhole con la pila `tensix-runner` sobre `ttnn` 0.83.0 se reporta consenso de decodificación greedy en 31/32 (BFP4) y 32/32 (BFP8) frente a `transformers`, con un PCC mínimo por capa de 0,999813. El modelo base Qwen2.5-7B-Instruct fue entrenado por Alibaba Qwen con entrenamiento supervisado de instrucciones y optimización preferencial (RLHF/DPO), pero el repositorio no detalla recuentos de tokens ni mezcla del dataset del backbone; esos datos deben consultarse en la model card original de Qwen.

## Capacidades

- Generación de texto en inglés con seguimiento de instrucciones, condición heredada del modelo base instructivo.
- Razonamiento multi-turno y mantenimiento de contexto largo (hasta 32.768 tokens en el backbone).
- Generación de código y matemáticas básicas (capacidades del backbone Qwen2.5-7B-Instruct; no evaluadas específicamente en esta variante).
- Soporte de tool calling y function calling en el backbone; compatible a nivel de pesos con el chat template de Qwen2.5-Instruct.
- Multilingüismo: aunque la etiqueta de idioma es `en`, la evaluación KL cubre también texto en coreano, lo que indica cierta competencia multilingüe heredada.
- Ejecución en NPUs Tenstorrent (Wormhole, Blackhole) mediante `tensix-runner`, con soporte de prefill y decode trazados.
- Empaquetado por precisión: dos carpetas (`bfp4-packed/` y `bfp8-packed/`) seleccionables según el compromiso calidad/tamaño.
- Desempaquetado a BF16 con `tensix-bfp-gptq` para depuración o conversión posterior.

## Casos de uso

- Despliegue en TT-QuietBox 2 con Blackhole: útil cuando se dispone de 1, 2 o 4 chips Blackhole y se busca inferencia de un instructivo 7B sin GPU; con BFP4 a 1 chip se obtienen 57,32 tok/s en decode tg128 y 4.278 tok/s en prefill pp512, con solo 75,6 W de consumo.
- Asistentes conversacionales en inglés sobre hardware Tenstorrent: el backbone de 32.768 tokens de contexto permite mantener hilos multi-turno largos; el modelo mantiene fidelidad greedy 31/32 frente a `transformers` en BFP4.
- Generación de código en pipelines internos: el modelo base soporta tool calling y su uso en `tensix-runner` encaja en servidores de bajo TDP (180 W por p300c) para tareas de autocompletado o revisión.
- Experimentación en cuantización de bloque: BFP4 a 0,0470 KL y 6,269 GB sirve como banco de pruebas para investigadores que comparan formatos `bfloat4_b`/`bfloat8_b` en comparación con cuantizaciones GGUF o AWQ.
- Servicio de bajo consumo energético: 1,305 J/tok en BFP4 a 1 chip es una cifra útil en entornos con presupuesto térmico o eléctrico estricto.
- Sustitución de GPU en prototipos de agentes: la combinación de tool calling del backbone y la integración con `tt-forge` permite montar demos de agentes simples sin CUDA.
- Evaluación comparativa de instalaciones multi-chip: los datos publicados de escalado a 2 y 4 chips (77,46 y 99,10 tok/s en decode tg128 para BFP4) sirven para decidir el tamaño de despliegue.
- Fine-tuning posterior no está soportado por el formato empaquetado, pero el desempaquetado a BF16 permite reutilizar los pesos en otros flujos tras conversión.

## Benchmarks y rendimiento

Umbral de fidelidad y divergencia respecto al backbone BF16:

| Variante | KL media | Posiciones | Consenso greedy vs `transformers` | PCC mínimo por capa |
|---|---:|---:|---:|---:|
| BFP4 (`bfp4-packed/`) | 0,0470 | 16.104 | 31/32 | ≥ 0,999813 |
| BFP8 (`bfp8-packed/`) | 0,00158 | 16.104 | 32/32 | ≥ 0,999813 |

Rendimiento en Tenstorrent Blackhole p300c (180 W TDP), batch 1, decode trazado, MTP desactivado:

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.277,98 | 57,32 | 54,28 | 57,98 | 75,6 | 1,305 |
| `bfp4-packed/` | 2 | 6.781,93 | 77,46 | 71,05 | 79,50 | 122,5 | 1,540 |
| `bfp4-packed/` | 4 | 9.213,78 | 99,10 | 88,21 | 102,11 | 214,9 | 2,104 |
| `bfp8-packed/` | 1 | 3.901,02 | 44,58 | 41,66 | 44,11 | 68,0 | 1,542 |
| `bfp8-packed/` | 2 | 6.129,51 | 62,56 | 58,91 | 65,72 | 132,7 | 2,019 |
| `bfp8-packed/` | 4 | 7.534,28 | 86,60 | 76,21 | 87,88 | 225,2 | 2,562 |

No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de calidad del modelo base en la información proporcionada; los únicos datos de calidad son los de fidelidad frente al backbone BF16.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, Wormhole y Blackhole (probado en Blackhole p300c de 180 W TDP mediante TT-QuietBox 2).
- Tamaño de pesos empaquetados: 6,269 GB (BFP4) y 9,121 GB (BFP8); el repo completo ocupa 13,2 GB.
- No está pensado para GPU NVIDIA o AMD: el formato de tiles Tensix no es compatible directamente con `vLLM`, `llama.cpp`, `Ollama` ni `TGI` sin desempaquetado y reconversión.
- Ejecución: `tensix-runner` (código de 2026-12-15 a 2026-12-18) junto con `tensix-kernels` (2026-12-14 a 2026-12-17) sobre TT-NN 0.83.0.
- Desempaquetado a BF16: `python -m tensix_bfp.packed unpack` de `tensix-bfp-gptq`.
- Throughput y latencia medidos: ver tabla anterior; en 4 chips Blackhole BFP4 se alcanza 9.213,78 tok/s en prefill pp512 y 102,11 tok/s en tg sostenido, con 214,9 W.
- No se ofrecen cifras para Wormhole en la información disponible.
- No cabe en GPU de consumo porque no hay backend GPU publicado; cualquier uso en RTX 4090 u H100 requeriría desempaquetar, recargar en BF16 y reutilizar herramientas estándar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware objetivo | Tamaño pesos | Licencia | Notas |
|---|---|---|---|---|---|---|
| Xylolabs Qwen2.5-7B-Instruct Tensix BFP4-MLP (esta ficha) | 7B | 32.768 | Tensix Wormhole/Blackhole | 6,269 GB empaquetado | Apache 2.0 | KL 0,0470 vs BF16, 57,3 tok/s a 1 chip Blackhole |
| Xylolabs Qwen2.5-7B-Instruct Tensix BFP8 | 7B | 32.768 | Tensix Wormhole/Blackhole | 9,121 GB empaquetado | Apache 2.0 | KL 0,00158, fidelidad greedy 32/32, 44,6 tok/s a 1 chip |
| Qwen/Qwen2.5-7B-Instruct (base) | 7B | 32.768 | GPU/CPU | ~15 GB en BF16 | Apache 2.0 | Modelo de referencia, ejecutable en `transformers`, vLLM, TGI |
| Cuantizaciones GGUF/AWQ de Qwen2.5-7B-Instruct | 7B | 32.768 | GPU/CPU | 4-9 GB según formato | Apache 2.0 | No ejecutables en Tensix sin reconversión |

La comparativa con cuantizaciones de otros formatos no consta en la documentación proporcionada en cuanto a fidelidad exacta; solo BFP4 y BFP8 tienen KL medido. No se dispone de comparación directa con AWQ, GPTQ estándar ni EXL2 en las fuentes.

## Limitaciones y advertencias

- La etiqueta de idioma es `en`; aunque la evaluación incluye coreano, no hay datos formales de calidad multilingüe ni de idiomas distintos del inglés y coreano.
- BFP4 introduce una divergencia media de 0,0470 KL frente a BF16 y un consenso greedy de 31/32: en casos sensibles puede haber errores adicionales frente al modelo base.
- La cuantización es GPTQ sobre pesos, no hay entrenamiento de compensación más allá de la fase de cuantización; tareas complejas de razonamiento pueden degradarse más que en el backbone.
- Alucinaciones: son las heredadas del backbone Qwen2.5-7B-Instruct, no mitigadas ni medidas en esta variante.
- La ejecución está condicionada a `tensix-runner` y a la pila `tt-metal`/`ttnn`/`tt-forge` con versiones concretas; se recomienda fijar versiones (TT-NN 0.83.0 y commits indicados) para reproducir los resultados.
- No es compatible con `vLLM`, `llama.cpp`, `Ollama` ni `TGI`; para esos stack habría que desempaquetar a BF16 y recargar.
- El repositorio es un proyecto comunitario de Xylolabs, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Wormhole, Blackhole y Tensix pertenecen a Tenstorrent Inc.
- Licencia Apache 2.0 sin restricciones de uso comercial, pero se exige conservar `LICENSE` y `NOTICE` con las modificaciones.
- No se proporcionan cifras de rendimiento en Wormhole; los datos de throughput corresponden únicamente a Blackhole p300c.
- El número de descargas (22) y "me gusta" (0) indica adopción muy baja; el soporte y la estabilidad de la integración no están contrastados por una comunidad amplia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Cuantización/empaquetado GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `./BENCHMARKS.md` en el repositorio del modelo
