# Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix-BFP4

## Resumen

Nanbeige4.3-33B-Tenstorrent-Tensix-BFP4 es una cuantización del modelo denso Nanbeige4.3-33B (33.000 millones de parámetros) publicada por Xylolabs, optimizada para ejecutarse sobre aceleradores NPU Tensix de Tenstorrent (Wormhole y Blackhole). El paquete no es un checkpoint estándar de transformers, sino un conjunto de pesos empaquetados en *tiles* Tensix (`bfp4-packed/`) con cuantización de bloque en punto flotante de 4 bits (`bfloat4_b`) aplicada a las capas de atención y MLP, manteniendo en `bf16` el resto de componentes.

La relevancia de esta release radica en que demuestra inferencia de un modelo de 33B en hardware NPU de consumo profesional con un tamaño empaquetado de 22,092 GB y una divergencia media (KL) de 0,0702 frente al BF16 en 16.220 posiciones evaluadas. Incluye además un runtime propio (`tensix-runner`), kernels (`tensix-kernels`) y una herramienta de desempaquetado a BF16 (`tensix-bfp-gptq`).

La ficha cubre únicamente la información disponible en la model card y en los metadatos de Hugging Face; los detalles de arquitectura y entrenamiento del modelo base no se detallan en la información proporcionada y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según etiqueta `llama`); detalles internos no disponibles |
| Parametros totales | 33B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point 4 bits (`bfloat4_b`) en atención y MLP; `bf16` en el resto |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensix packed tiles (`bfp4-packed/`) con safetensors; desempaquetado a BF16 mediante `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo base es Nanbeige4.3-33B, un transformer denso de 33.000 millones de parámetros etiquetado como familia Llama. Esta release concreta no entrena un modelo nuevo: aplica una cuantización GPTQ con formato de bloque en punto flotante (`bfloat4_b`) a las proyecciones de atención y MLP, y empaqueta los pesos resultantes como tiles Tensix compatibles con `tt-metal`, `ttnn` y `tt-forge`. El resto de tensores (embeddings, normalizaciones, cabezas) permanecen en `bf16`.

La cuantización preserva la calidad de forma medible: la divergencia KL media frente al modelo en BF16 es de 0,0702, calculada sobre 16.220 posiciones de WikiText-2 test y Wikipedia en coreano. El tamaño empaquetado es de 22,092 GB, y el repositorio completo ocupa 22,1 GB. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens vistos ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto en inglés y chino.
- Inferencia en aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante `tensix-runner`.
- Desempaquetado y conversión a BF16 para uso en frameworks estándar (transformers) con `tensix-bfp-gptq`.
- Ejecución en paralelo tensor (TP2 y TP4) sobre Blackhole, según los datos medidos en TT-QuietBox 2.
- Coincidencia con transformers en decodificación greedy: 30+2/32 en 1 chip y 4 chips, 31+1/32 en 2 chips, con PCC por capa mayor o igual que 0,999987.
- Capacidades de tool calling, agentes, razonamiento multi-paso o visión: no disponibles en la información proporcionada.

## Casos de uso

- Servicio de generación de texto en nodos Tenstorrent Blackhole: desplegando `bfp4-packed/` con `tensix-runner`, el modelo atiende peticiones de texto en inglés y chino con un consumo medido de 91,1 W y 3,976 J/token por chip.
- Inferencia de bajo consumo en edge con NPU Tensix: la cuantización a 4 bits en bloque reduce el espacio a 22,092 GB y permite ejecutar un 33B en un único dispositivo con límite de 180 W de placa.
- Escalado por paralelismo tensorial: en cargas con muchos usuarios concurrentes, el despliegue en 2 o 4 chips eleva el throughput de decodificación de 22,92 a 48,29 tok/s sostenidos, útil para entornos de producción con requisitos de latencia.
- Evaluación de modelos cuantizados: los investigadores pueden comparar la divergencia KL (0,0702) frente al BF16 para decidir si la cuantización BFP4 es aceptable en su dominio, usando WikiText-2 y Wikipedia en coreano como referencia.
- Prototipado de asistentes multilingües inglés-chino: el modelo base soporta ambos idiomas, adecuado para herramientas internas de generación de texto.
- Pipeline de validación de kernels y hardware: el modelo sirve como carga de referencia para comprobar la corrección numérica de nuevos kernels Tensix (PCC por capa ≥ 0,999987 y coincidencia greedy con transformers).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos medidos por el autor son de rendimiento físico y fidelidad de cuantización:

| Metrica | Valor |
|---|---|
| Media KL vs BF16 (16.220 posiciones) | 0,0702 |
| Tamaño empaquetado | 22,092 GB |
| Coincidencia greedy con transformers | 30+2/32 (1c y 4c), 31+1/32 (2c) |
| PCC mínimo por capa | ≥ 0,999987 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con límite de placa 180 W, batch 1, decodificación trazada simple, MTP desactivado):

| Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---|---|---|---|---|---|
| 1 | 711,76 | 22,62 | 21,18 | 22,92 | 91,1 | 3,976 |
| 2 | 702,24 | 37,48 | 34,59 | 38,51 | 167,5 | 4,350 |
| 4 | 627,00 | 46,05 | 42,48 | 48,29 | 285,8 | 5,918 |

No hay datos comparativos con otros modelos ni con GPU en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole y Blackhole); el paquete `bfp4-packed/` está empaquetado en tiles Tensix y no es directamente ejecutable por un framework CUDA.
- Memoria: el paquete empaquetado ocupa 22,092 GB; el desempaquetado a BF16 en el repositorio ocupa 22,1 GB en total. No hay estimación de VRAM para GPU disponible.
- Acelerador recomendado: Tenstorrent Blackhole, medido sobre TT-QuietBox 2 (p300c, 180 W); compatibilidad con Wormhole declarada en la descripción, sin datos de rendimiento.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole con paralelismo tensorial TP1, TP2 y TP4.
- Capacidad en GPU de consumo: no disponible; la cuantización está diseñada para NPU Tensix, no para GPU.
- Opciones de despliegue: `tensix-runner` (runtime de Xylolabs), `tensix-kernels`, `tensix-bfp-gptq` para desempaquetar a BF16 y enlazar con transformers; vLLM, llama.cpp, Ollama o TGI no aparecen en la información disponible.
- Latencia y throughput: 711,76 tok/s de prefill y 22,92 tok/s sostenidos en 1 chip; hasta 48,29 tok/s sostenidos en 4 chips; 3,976 a 5,918 J/token según número de chips.
- Versiones de referencia: `tensix-runner` de 2026-12-15 (1c) y 2026-12-16 (2c/4c), `tensix-kernels` de 2026-12-14, TT-NN 0.83.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-33B (base, BF16) | 33B | No disponible | Referencia de calidad (KL 0 frente a sí mismo) | Apache 2.0 | Hugging Face |
| Nanbeige4.3-33B-Tenstorrent-Tensix-BFP4 | 33B (cuantizado a 4 bits en atención/MLP) | No disponible | 22,92 tok/s sostenidos en 1 chip Blackhole; KL 0,0702 | Apache 2.0 | Hugging Face |
| Otros modelos de 33B o cuantizaciones para NPU Tensix | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada modelos rivales comparables con datos de rendimiento en Tenstorrent Tensix.

## Limitaciones y advertencias

- La release es específica de hardware Tenstorrent Tensix; no está pensada para su ejecución directa en GPU NVIDIA o AMD.
- La cuantización BFP4 introduce una divergencia media de KL de 0,0702 frente al BF16, lo que implica degradación numérica no nula.
- La evaluación de la cuantización se ha hecho sobre WikiText-2 test y Wikipedia en coreano; no hay validación en otros dominios, y además se menciona coreano pese a que los idiomas declarados son inglés y chino.
- Idiomas soportados limitados a inglés y chino; no hay información sobre otros idiomas.
- La longitud de contexto no está especificada, lo que impide planificar cargas con contexto largo.
- El nombre del modelo (33B) procede del identificador y los parámetros no están verificados; no debe inferirse VRAM ni tamaño de pesos a partir de él.
- Los datos de rendimiento son de batch 1, decodificación trazada sin MTP y con unos commits concretos de `tensix-runner` y `tensix-kernels`; no garantizan el rendimiento en otras versiones o configuraciones.
- Licencia Apache 2.0, igual que el modelo base, con modificaciones registradas en `NOTICE`; no hay restricciones comerciales adicionales declaradas, pero conviene revisar el `NOTICE` y la licencia del modelo base.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Riesgo de alucinación y sesgos del modelo base: no se documentan en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/nanbeige4.3-33b-tenstorrent-tensix/
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Kernels `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Herramienta `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks (ruta relativa en el repositorio): ./BENCHMARKS.md
