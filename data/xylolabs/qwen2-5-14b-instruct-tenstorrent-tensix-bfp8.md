# Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix-BFP8

## Resumen

Xylolabs Qwen2.5-14B-Instruct-Tenstorrent-Tensix-BFP8 es una cuantización del modelo Qwen/Qwen2.5-14B-Instruct publicada por Xylolabs, empaquetada en formato de tiles Tensix para su ejecución sobre NPUs de Tenstorrent (Wormhole y Blackhole). Se trata del modelo original de Qwen (un transformer de 14 000 millones de parámetros orientado a instrucciones) convertido a block floating point (BFP8 y BFP4) mediante el pipeline tensix-bfp-gptq, con el objetivo de desplegarlo en hardware de bajo consumo energético.

El repositorio distribuye dos carpetas de precisión: `bfp8-packed/`, donde attention y MLP usan `bfloat8_b` (17,161 GB empaquetados, KL media de 0,00248 frente a BF16), y `bfp4-packed/`, donde el gate/up del MLP usa `bfloat4_b` y el resto `bfloat8_b` (13,764 GB empaquetados, KL media de 0,10044). La cuantización permite ejecutar un modelo de 14B en tarjetas Blackhole p300c de 180 W TDP con rendimientos medidos de 22,55 a 44,65 tok/s en decodificación según el número de chips.

Es relevante ahora porque abre la vía de inferencia de modelos de tamaño mediano sobre aceleradores Tensix, una alternativa a GPU CUDA con métricas energéticas explícitas (2,809 a 5,061 J/tok) y paridad numérica verificada frente a transformers (32/32 coincidencias greedy en 1 y 2 chips, 31+1/32 en 4 chips).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen2.5-14B-Instruct), pesos cuantizados en tiles Tensix |
| Parametros totales | 14 000 millones (modelo base); recuento no verificado |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Block floating point: BFP8 (`bfloat8_b`) y BFP4 (`bfloat4_b`); resto en BF16 |
| Idiomas soportados | Inglés (`en` declarado); la evaluación KL incluye coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp8-packed`, `bfp4-packed`); unpack a BF16 con tensix-bfp-gptq |
| Tamano del repo | 27,8 GB |
| Hardware objetivo | Tenstorrent Wormhole y Blackhole (Tensix NPU) |
| Software | tt-metal, TT-NN 0.83.0, tt-forge, tensix-runner, tensix-kernels |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-14B-Instruct, un transformer denso de 14 000 millones de parámetros entrenado por Alibaba Cloud (Qwen) y ajustado a instrucciones. Este repositorio no entrena el modelo: aplica un proceso de cuantización block-floating-point (GPTQ-based, según el nombre del proyecto tensix-bfp-gptq) sobre los pesos del modelo base y los reagrupa en tiles Tensix de 32x32, con una precisión asignada por tipo de capa y por carpeta.

La asignación de precisión es selectiva: en `bfp8-packed/` las proyecciones de atención y MLP se cuantizan a `bfloat8_b` y el resto permanece en `bf16`; en `bfp4-packed/` se baja a `bfloat4_b` el gate y up del MLP, manteniendo `bfloat8_b` en atención y down del MLP y `bf16` en el resto. El coste medido en fidelidad es una divergencia KL media sobre 16 104 posiciones (WikiText-2 test y Wikipedia coreana) de 0,00248 para BFP8 y 0,10044 para BFP4 respecto a BF16. La verificación de paridad con transformers en decodificación greedy arroja coincidencias 32/32 con 1 y 2 chips y 31+1/32 con 4 chips, con un PCC mínimo por capa de 0,999957. No se proporcionan datos sobre el dataset ni el procedimiento de alineación (RLHF/DPO) del modelo base en esta fuente.

## Capacidades

- Generación de texto e instrucciones en inglés (idioma declarado en la model card).
- Razonamiento y matemáticas: heredadas del modelo base Qwen2.5-14B-Instruct, aunque no se documentan en esta ficha.
- Generación de código: heredada del modelo base, sin verificación específica en los datos disponibles.
- Tool calling y function calling: disponibles en el modelo base; no se confirma el soporte en el runtime Tensix.
- Capacidades multilingües: inglés declarado; el KL se evalúa también sobre coreano.
- Modo de razonamiento extendido: no disponible en esta fuente.
- Visión o audio: no disponible; el pipeline es text-generation.

## Casos de uso

- Inferencia en NPU Tenstorrent con bajo consumo: despliegue de chat y generación textual sobre Wormhole o Blackhole usando `bfp8-packed/` cuando la fidelidad importa y `bfp4-packed/` cuando prima la reducción de 3,4 GB de pesos y el consumo (70,3 W frente a 78,3 W en un solo chip).
- Servicios de atención al cliente en inglés: conversaciones multi-turno con un modelo de 14B que cabe en una TT-QuietBox 2 de 4 chips con ~42-45 tok/s en decodificación.
- Prototipado de agentes con razonamiento encadenado: el modelo base soporta instrucciones complejas y un contexto largo, aprovechable en flujos de agentes siempre que el runtime exponga esa ventana.
- Evaluación de precisión BFP4 frente a BFP8: este repositorio permite medir el impacto de la cuantización a 4 bits en capas específicas mediante la métrica KL y la paridad greedy frente a transformers.
- Investigación sobre eficiencia energética en inferencia: con datos de J/tok por configuración (2,8-5,0 J/tok) el modelo sirve de punto de comparación frente a despliegues en GPU.
- Integración en pipelines de generación de código o texto en entornos sin GPU CUDA: alternativa con soporte Apache 2.0 y pesos reproducibles (unpack a BF16 documentado).

## Benchmarks y rendimiento

Rendimiento medido en Blackhole p300c (180 W TDP, batch 1, decode trazado sin MTP):

| Precisión | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2 176,35 | 28,08 | 25,81 | 27,89 | 78,3 | 2,809 |
| `bfp4-packed/` | 2 | 656,57 | 36,57 | 33,09 | 37,40 | 123,1 | 3,291 |
| `bfp4-packed/` | 4 | 4 440,57 | 44,65 | 39,87 | 44,84 | 216,7 | 4,834 |
| `bfp8-packed/` | 1 | 1 881,53 | 22,55 | 21,73 | 23,46 | 70,3 | 2,996 |
| `bfp8-packed/` | 2 | 608,54 | 32,91 | 30,23 | 33,60 | 126,6 | 3,770 |
| `bfp8-packed/` | 4 | 3 709,43 | 42,06 | 37,90 | 43,41 | 219,7 | 5,061 |

Calidad numérica: KL media respecto a BF16 de 0,00248 (BFP8) y 0,10044 (BFP4) sobre 16 104 posiciones en inglés y coreano; PCC mínimo por capa de 0,999957; coincidencia greedy de 32/32 con 1 y 2 chips y 31+1/32 con 4 chips. No hay resultados publicados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole y Blackhole), no GPUs CUDA. La latencia y los formatos de pesos están adaptados exclusivamente a tt-metal/TT-NN.
- Tamaño de pesos empaquetados: 17,161 GB (BFP8) y 13,764 GB (BFP4); el repo completo ocupa 27,8 GB.
- Configuración mínima probada: 2 chips Blackhole para 33-37 tok/s sostenidos; 1 chip funciona con 23-28 tok/s; 4 chips alcanzan 43-45 tok/s.
- Consumo: 70,3 W (1 chip, BFP8) a 219,7 W (4 chips, BFP8).
- Compatibilidad con GPU de consumo: no disponible; estos pesos no están empaquetados para RTX ni CUDA.
- Despliegue: tensix-runner con tensix-kernels; unpack a BF16 mediante `python -m tensix_bfp.packed unpack`; TT-NN 0.83.0 en las mediciones de referencia.
- El modelo base Qwen2.5-14B-Instruct sí puede desplegarse en GPU con vLLM, llama.cpp, Ollama o TGI, pero estas herramientas no consumen directamente los formatos BFP empaquetados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-14B-Instruct-Tenstorrent-Tensix-BFP8 (este) | 14B (denso) | No disponible | 22,55-44,65 tok/s decode en Blackhole; KL 0,00248 (BFP8) | Apache 2.0 | Hugging Face |
| Qwen2.5-14B-Instruct-Tenstorrent-Tensix-BFP4 (mismo autor) | 14B (denso) | No disponible | 25,81-44,65 tok/s; 13,764 GB; KL 0,10044 | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-14B-Instruct (base) | 14B (denso) | No disponible en esta fuente | Sin cuantización; requiere BF16 (~28 GB) | Apache 2.0 | Hugging Face |
| Otros modelos de 14B cuantizados para GPU | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de modelos equivalentes quantizados para Tensix de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La model card solo declara inglés (`en`); aunque la cuantización se evaluó sobre coreano, el rendimiento fuera del inglés no está verificado.
- El repositorio empaqueta los pesos en formato propietario Tensix; sin `tensix-runner` y `tensix-kernels` no se pueden cargar en transformers directamente en formato BFP.
- `bfp4-packed/` introduce una divergencia KL de 0,10044 frente a BF16, considerablemente mayor que BFP8; en producción con tareas sensibles se recomienda BFP8 o verificación específica.
- El reempaquetado BFP no reproduce el pipeline estándar de transformers; no se garantiza compatibilidad con code bases que esperan safetensors estándar.
- La inferencia está limitada a hardware Tenstorrent; no hay soporte CUDA documentado ni se puede desplegar en GPU con vLLM, TGI u Ollama en estos formatos.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- No se documentan sesgos, riesgos de alucinación ni política de uso seguro del modelo base en esta fuente, por lo que deben asumirse los del Qwen2.5-14B-Instruct original.
- Los datos de rendimiento corresponden a versiones concretas de software (tensix-runner 2026-12-15/18, tensix-kernels 2026-12-14/17, TT-NN 0.83.0) y pueden variar con actualizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Guía de ejecución: https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Blog Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
