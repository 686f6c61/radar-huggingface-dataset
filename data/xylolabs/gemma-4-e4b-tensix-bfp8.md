# Xylolabs/gemma-4-E4B-Tensix-BFP8

## Resumen

`Xylolabs/gemma-4-E4B-Tensix-BFP8` es una exportación cuantizada en formato block floating point del modelo base `google/gemma-4-E4B`, publicada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole, entre otros). No es un modelo entrenado desde cero: es un artefacto de cuantización y empaquetado en tiles específico para la pila de software `tt-metal`/`ttnn`/`tt-forge`, gestionado mediante la herramienta `tensix-runner`.

El repositorio ofrece dos variantes empaquetadas: `bfp4-packed/` (11,775 GB, atención y MLP en `bfloat4_b`, resto en `bf16`) y `bfp8-packed/` (13,720 GB, atención y MLP en `bfloat8_b`, resto en `bf16`). La variante BFP8 es la que da nombre al repo y presenta una divergencia mínima respecto a BF16 (KL media de 0,00186 sobre 8.176 posiciones de texto plano en inglés y coreano), lo que la convierte en la opción recomendada cuando la fidelidad numérica es prioritaria.

Su relevancia radica en que permite desplegar un modelo multimodal "any-to-any" (texto, imagen y audio según la model card) sobre hardware NPU alternativo a GPU, con métricas de rendimiento y consumo energético publicadas por el autor para chips Blackhole p300c.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base `google/gemma-4-E4B`; el repo es una cuantización/empaquetado, no una arquitectura nueva) |
| Parametros totales | No disponible (el recuento de parámetros de la model card no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point: `bfloat8_b` (BFP8) y `bfloat4_b` (BFP4) en atención y MLP; resto en `bf16` |
| Idiomas soportados | No disponibles (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (no safetensors estándar de HF pese al tag; se desempaquetan a `bf16` con `tensix_bfp.packed unpack`) |

## Arquitectura y entrenamiento

El artefacto no incluye entrenamiento propio: hereda el modelo base `google/gemma-4-E4B` y aplica una cuantización de tipo block floating point con empaquetado en tiles Tensix. La cuantización afecta a las capas de atención y MLP, que pasan a `bfloat4_b` o `bfloat8_b`, mientras que el resto de componentes permanece en `bf16`. El pipeline declarado es `any-to-any`, lo que implica soporte multimodal de entrada y salida según la model card del autor.

La innovación técnica principal es el formato de empaquetado en tiles compatible con `ttnn` y `tt-forge`, junto con kernels optimizados en `tensix-runner`. El autor publica métricas de fidelidad numérica frente a BF16 (KL media de 0,05101 para BFP4 y 0,00186 para BFP8) y verifica coincidencia de 32/32 tokens greedy con `transformers`. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO).

## Capacidades

- Generación de texto y pipeline multimodal "any-to-any" (texto, imagen y audio, según la model card y los flags `--image` y `--audio` de `tensix-runner`).
- Ejecución de inferencia en decodificación autoregresiva con coincidencia verificada frente a `transformers` en 32/32 tokens greedy.
- Soporte de cuantización dual: BFP4 (menor huella, mayor divergencia) y BFP8 (mayor fidelidad).
- Desempaquetado a `bf16` para inspección o reutilización fuera de Tensix.
- Capacidades multilingües: la evaluación KL cubre inglés y coreano; no se detalla la lista completa de idiomas.
- No se documentan en la información disponible capacidades de tool calling, agentes, modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Despliegue en NPU Tenstorrent Blackhole p300c: el modelo está empaquetado específicamente para chips Tensix, por lo que es adecuado para entornos con TT-QuietBox 2 u otras plataformas Blackhole donde no se dispone de GPU.
- Inferencia multimodal en el borde: el pipeline `any-to-any` con soporte de imagen y audio permite procesar entradas mixtas en hardware de bajo consumo (67 W en modo 1c traced para BFP4).
- Evaluación de cuantización block floating point: útil para investigadores que comparan BFP4 frente a BFP8 midiendo KL y coincidencia greedy con `transformers`.
- Servicio de generación de texto con restricciones energéticas: las métricas de energía por token (0,870 J/tok en BFP4 1c) permiten dimensionar despliegues con presupuesto térmico o eléctrico ajustado.
- Prototipado de pipelines `tt-forge`/`ttnn`: sirve como referencia funcional para validar kernels y operadores en la pila de software de Tenstorrent.
- Escalado con tensor parallelism: los modos TP2 y TP4 documentados (hasta 3.961 tok/s en pp512 con BFP8 4c) permiten ajustar throughput según el número de chips disponibles.
- Integración en entornos de investigación con `transformers`: el desempaquetado a `bf16` permite reutilizar los pesos en flujos estándar de Hugging Face.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, batch 1, decodificación plana, trazado, `ttnn 0.83.0`):

| Carpeta | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1c traced (`--kernels`) | 2.028 | 58,83 | 63,24 | 67,0 | 0,870 |
| `bfp4-packed/` | 2c TP2 (`--kernels`) | 3.449 | 74,98 | 71,49 | 106,6 | 1,212 |
| `bfp4-packed/` | 4c TP4 (`--kernels`) | 3.812 | 76,81 | 66,96 | 193,8 | 2,173 |
| `bfp8-packed/` | 1c traced (`--kernels`) | 3.174 | 54,84 | 54,40 | 64,4 | 1,091 |
| `bfp8-packed/` | 2c TP2 (`--kernels`) | 2.833 | 62,05 | 64,45 | 116,2 | 1,506 |
| `bfp8-packed/` | 4c TP4 (`--kernels`) | 3.961 | 72,93 | 71,22 | 202,8 | 2,439 |
| `bfp4-packed/` | 1c traced (stock) | 4.776 | 26,8 | 26,4 | 55,4 | 2,09 |
| `bfp8-packed/` | 1c traced (stock) | 4.865 | 26,0 | 25,4 | 54,5 | 2,13 |

Fidelidad frente a BF16 (KL media sobre 8.176 posiciones de WikiText-2 test y Wikipedia en coreano):

| Carpeta | Formato | Tamaño (GB) | KL media vs BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | Atención y MLP `bfloat4_b`, resto `bf16` | 11,775 | 0,05101 |
| `bfp8-packed/` | Atención y MLP `bfloat8_b`, resto `bf16` | 13,720 | 0,00186 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo está diseñado para NPU Tenstorrent Tensix, no para GPU. El tamaño en disco es de 11,775 GB (BFP4) y 13,720 GB (BFP8), y el repositorio completo ocupa 16,0 GB.
- GPU recomendadas: no disponibles; el artefacto no está pensado para GPU. Para GPU sería necesario desempaquetar a `bf16` y usar el modelo base `google/gemma-4-E4B`.
- Cabe en consumer GPU: no disponible (no se documenta ejecución en GPU).
- Opciones de despliegue: `tensix-runner` (requiere commit `e4361257` o superior; imagen y audio con `75a66da`+), pila `tt-metal`/`ttnn`/`tt-forge`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; en Blackhole p300c 1c traced con kernels, entre 54 y 63 tok/s en generación y hasta 3.174 tok/s en prefill (BFP8); con TP4 se alcanza 3.961 tok/s en pp512 (BFP8).
- Consumo: entre 54,5 W y 202,8 W según configuración.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-E4B-Tensix-BFP8` | No disponible | No disponible | KL 0,00186 vs BF16; 54,84–72,93 tok/s tg128 en Blackhole p300c | Apache 2.0 | Hugging Face, requiere `tensix-runner` |
| `google/gemma-4-E4B` (base) | No disponible | No disponible | Referencia BF16 para la KL anterior | No disponible en la información | Hugging Face |
| `Xylolabs/gemma-4-E4B-Tensix-BFP4` (variante `bfp4-packed/`) | No disponible | No disponible | KL 0,05101 vs BF16; 58,83–76,81 tok/s tg128 en Blackhole p300c | Apache 2.0 | Incluida en el mismo repo |

No se dispone de datos de otros modelos comparables de la misma categoría (cuantizaciones block floating point para NPU Tensix) en la información proporcionada.

## Limitaciones y advertencias

- El artefacto está acoplado a hardware Tenstorrent Tensix y a la pila `tensix-runner`/`ttnn`; no es un checkpoint utilizable directamente en GPU sin desempaquetado previo.
- La cuantización BFP4 introduce una divergencia notablemente mayor frente a BF16 (KL 0,05101 frente a 0,00186 en BFP8); para tareas sensibles a la precisión conviene BFP8.
- No se han publicado benchmarks de calidad estándar (MMLU, HumanEval, GSM8K), por lo que el impacto de la cuantización en tareas downstream no está cuantificado.
- La lista de idiomas soportados no está disponible; la evaluación de fidelidad solo cubre inglés y coreano.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; heredados del modelo base.
- Licencia Apache 2.0 en el repositorio, con cambios listados en `NOTICE`; conviene revisar las condiciones del modelo base `google/gemma-4-E4B` antes de uso comercial.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Los recuentos de parámetros de la model card no están verificados; no deben inferirse tamaños de pesos ni VRAM a partir de ellos.
- El comando de descarga de la model card referencia `Xylolabs/gemma-4-E4B-Tenstorrent-Tensix`, distinto del ID del repositorio (`Xylolabs/gemma-4-E4B-Tensix-BFP8`); verificar el identificador antes de descargar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-e4b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas de benchmarks: `BENCHMARKS.md` en el repositorio
- Licencia: `LICENSE` y `NOTICE` en el repositorio
