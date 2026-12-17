# Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix

## Resumen

`Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix` es una exportación cuantizada y empaquetada en tiles del modelo `google/gemma-4-E2B-it`, publicada por Xylolabs para su ejecución sobre NPUs Tenstorrent Tensix (línea Blackhole) mediante el runtime `tensix-runner` y la pila `tt-metal`/`ttnn`/`tt-forge`. No se trata de un modelo entrenado desde cero, sino de una conversión de pesos a formatos de bloque en coma flotante (`bfloat4_b` y `bfloat8_b`) con empaquetado específico de la microarquitectura Tensix.

El repositorio ofrece dos variantes: `bfp4-mlp-packed/` (MLP en `bfloat4_b`, atención en `bfloat8_b`, y cabeza, embeddings, audio y visión en `bf16`) de 8,585 GB, y `bfp8-packed/` (atención y MLP en `bfloat8_b`, resto en `bf16`) de 9,364 GB. La variante `bfp8` conserva una fidelidad muy alta respecto al modelo original (KL medio de 0,00239 y top-1 del 98,29 % sobre 7.968 posiciones de chat en inglés y coreano), mientras que `bfp4-mlp` reduce el tamaño a costa de una degradación medida (KL medio de 0,12669, top-1 del 86,22 %).

Su relevancia radica en que demuestra un flujo reproducible de cuantización de bloque orientado a aceleradores Tenstorrent, con benchmarks de latencia, consumo y energía sobre Blackhole p300c, y con utilidades para desempaquetar los pesos de vuelta a `bf16` para su uso en Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `google/gemma-4-E2B-it`; exportación en tiles Tensix) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (MLP) y `bfloat8_b` (atención/MLP) en formato block-floating-point de Tensix; `bf16` para cabeza, embeddings, audio y visión; utilidad de desempaquetado a `bf16` |
| Idiomas soportados | no disponible (los benchmarks de fidelidad cubren inglés y coreano) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-mlp-packed/`, `bfp8-packed/`); desempaquetables a `bf16` para Transformers |
| Tamano del repositorio | 10,6 GB |
| Tamano por variante | `bfp4-mlp-packed/`: 8,585 GB; `bfp8-packed/`: 9,364 GB |
| Pipeline | any-to-any |
| Libreria | transformers |
| Modelo base | `google/gemma-4-E2B-it` (relación: quantized) |
| Runtime requerido | `tensix-runner` `e4361257` o posterior (imagen y audio desde `75a66da`) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E2B-it`, una variante instruct de la familia Gemma 4 con pipeline `any-to-any`, lo que implica soporte multimodal de entrada y salida (texto, imagen y audio, según se deduce de los módulos que la exportación mantiene en `bf16`). No se dispone en la información proporcionada de detalles sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de alineación como RLHF o DPO.

La innovación técnica de esta ficha no está en el entrenamiento, sino en la cuantización: Xylolabs aplica un esquema de block floating point con formatos `bfloat4_b` y `bfloat8_b` propios de la unidad Tensix, empaquetando los tensores en tiles nativos del acelerador. La variante `bfp4-mlp-packed` cuantiza únicamente las capas MLP a 4 bits de bloque y mantiene la atención en 8 bits, mientras que `bfp8-packed` cuantiza atención y MLP a 8 bits. En ambos casos, la cabeza de salida, los embeddings y las torres de audio y visión permanecen en `bf16`, lo que preserva la fidelidad de las partes más sensibles del modelo. El repositorio incluye la herramienta `tensix_bfp.packed unpack` (proyecto `tensix-bfp-gptq`) para reconstruir los pesos en `bf16` y ejecutarlos con Transformers.

## Capacidades

- Generación de texto conversacional en modo instruct, con fidelidad verificada frente a `transformers` en 32 de 32 tokens greedy.
- Procesamiento multimodal `any-to-any`: el pipeline declara entrada y salida de imagen y audio, con torres de visión y audio conservadas en `bf16`; la ejecución de imagen y audio (`--image`, `--audio`) está soportada en Blackhole con `tensix-runner` `75a66da` o posterior.
- Razonamiento y matemáticas: capacidades heredadas del modelo base, sin métricas específicas publicadas en esta ficha.
- Generación de código: heredada del modelo base, sin benchmarks publicados en la información disponible.
- Soporte multilingüe: los benchmarks de fidelidad cubren inglés y coreano; el conjunto completo de idiomas del modelo base no está disponible.
- Ejecución en aceleradores Tenstorrent Tensix con decodificación trazada (`traced`) y kernels optimizados (`--kernels`), además de paralelismo tensorial TP2 y TP4.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni modos de razonamiento extendido (etiquetas think).

## Casos de uso

- Inferencia de bajo consumo en el borde: la variante `bfp4-mlp-packed` ejecuta decodificación a 89,95 tok/s con 51,0 W en un solo chip Blackhole p300c (0,516 J/token), lo que la hace adecuada para despliegues con restricciones energéticas estrictas donde el throughput no es el cuello de botella.
- Servicio de chat multimodal en hardware Tenstorrent: con `--image` y `--audio` habilitados, el modelo puede atender consultas que combinen texto, imagen y audio en un TT-QuietBox 2, aprovechando que las torres de visión y audio se mantienen en `bf16` para no degradar la percepción.
- Escalado por paralelismo tensorial: en configuraciones TP2 y TP4 sobre Blackhole, `bfp4-mlp-packed` alcanza 99,42 y 103,04 tok/s en `tg128 d0`, útil para servir varios usuarios concurrentes en un mismo chasis con un presupuesto de 101,2 W o 176,0 W respectivamente.
- Evaluación de precisión de cuantización: el par `bfp4-mlp-packed`/`bfp8-packed` permite comparar en producción el compromiso entre tamaño (8,585 GB frente a 9,364 GB), fidelidad (top-1 del 86,22 % frente al 98,29 %) y velocidad, y elegir la variante según el caso de uso.
- Prototipado y validación con Transformers: el flujo de desempaquetado a `bf16` mediante `tensix_bfp.packed unpack` permite ejecutar el mismo modelo en GPU o CPU con la librería `transformers` y comparar salidas token a token contra la ejecución en Tensix.
- Investigación en formatos de bloque: el repositorio y su proyecto asociado `tensix-bfp-gptq` sirven como referencia reproducible para estudiar el impacto de `bfloat4_b` y `bfloat8_b` en capas MLP frente a atención, con métricas KL y top-1 publicadas.
- Prellenado de contexto largo en servidores de documentación: con 4.676 tok/s en `pp512` (1 chip, `--kernels`), el modelo puede procesar prompts largos con latencia de prellenado contenida antes de pasar a decodificación.

## Benchmarks y rendimiento

Fidelidad respecto al modelo base (7.968 posiciones de chat en inglés y coreano; WikiText-2 y Wikipedia en coreano):

| Carpeta | Precisión | Tamaño (GB) | KL medio | Top-1 (%) |
|---|---|---:|---:|---:|
| `bfp4-mlp-packed/` | MLP `bfloat4_b`; atención `bfloat8_b`; cabeza, embeddings, audio, visión `bf16` | 8,585 | 0,12669 | 86,22 |
| `bfp8-packed/` | Atención y MLP `bfloat8_b`; cabeza, embeddings, audio, visión `bf16` | 9,364 | 0,00239 | 98,29 |

Rendimiento en Tenstorrent Blackhole p300c (TT-QuietBox 2, batch 1, decodificación simple, trazada, `ttnn 0.83.0`; todas las filas coinciden con `transformers` en 32/32 tokens greedy):

| Carpeta | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---|---:|---:|---:|---:|---:|
| `bfp4-mlp-packed/` | 1c traced (`--kernels`, `836ea8b`, 125 W) | 4.676 | 89,95 | 91,79 | 51,0 | 0,516 |
| `bfp4-mlp-packed/` | 2c TP2 (`--kernels`, `f80b900`, 180 W) | 5.142 | 99,42 | 89,32 | 101,2 | 0,858 |
| `bfp4-mlp-packed/` | 4c TP4 (`--kernels`, `f80b900`, 180 W) | 5.129 | 103,04 | 97,69 | 176,0 | 1,660 |
| `bfp8-packed/` | 1c traced (`--kernels`, `fc5416c`) | 4.527 | 73,05 | 71,25 | 55,0 | 0,597 |
| `bfp4-mlp-packed/` | 1c traced (stock, `5fd3503`) | 7.725 | 43,7 | 42,5 | 45,9 | 1,063 |
| `bfp8-packed/` | 1c traced (stock, `5fd3503`) | 7.878 | 43,0 | 41,8 | 51,9 | 1,207 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Acelerador obligatorio: NPU Tenstorrent Tensix (Blackhole p300c para los benchmarks publicados); la ejecución con `tensix-runner` no está pensada para GPU convencional.
- Memoria: los pesos ocupan 8,585 GB (`bfp4-mlp-packed`) y 9,364 GB (`bfp8-packed`); el repositorio completo son 10,6 GB. No se especifica el presupuesto de memoria de activaciones ni de KV cache.
- Configuraciones validadas: 1 chip (1c), 2 chips con paralelismo tensorial TP2 y 4 chips con TP4, sobre TT-QuietBox 2.
- Consumo medido: 45,9 a 55,0 W en configuraciones de 1 chip; 101,2 W en TP2; 176,0 W en TP4.
- No hay datos de ejecución en GPU de consumo (RTX 4090 u otras); para ese escenario sería necesario desempaquetar a `bf16` y usar la pila estándar de Transformers.
- Despliegue: `tensix-runner` `e4361257` o posterior (imagen y audio desde `75a66da`); descarga con `hf download`; desempaquetado con `python -m tensix_bfp.packed unpack` del proyecto `tensix-bfp-gptq`.
- Throughput y latencia: ver tabla de benchmarks; en 1 chip con `--kernels`, 89,95 tok/s en `tg128 d0` y 91,79 tok/s en `tg128 d4096` para `bfp4-mlp-packed`, frente a 43,7 y 42,5 tok/s en la configuración stock.
- No hay información sobre soporte en vLLM, llama.cpp, Ollama o TGI para estos pesos empaquetados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix` (`bfp4-mlp-packed`) | no disponible | no disponible | KL 0,12669; top-1 86,22 %; 89,95 tok/s en 1 chip Blackhole | Apache 2.0 | Hugging Face, requiere Tensix |
| `Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix` (`bfp8-packed`) | no disponible | no disponible | KL 0,00239; top-1 98,29 %; 73,05 tok/s en 1 chip Blackhole | Apache 2.0 | Hugging Face, requiere Tensix |
| `google/gemma-4-E2B-it` (modelo base) | no disponible | no disponible | referencia de fidelidad; rendimiento en GPU no disponible | no disponible en esta ficha | Hugging Face |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de modelos comparables de terceros, por lo que la comparativa se limita a las dos variantes cuantizadas y al modelo base.

## Limitaciones y advertencias

- La variante `bfp4-mlp-packed` degrada notablemente la fidelidad: top-1 del 86,22 % y KL medio de 0,12669 frente al 98,29 % y 0,00239 de `bfp8-packed`; para tareas sensibles a la precisión conviene usar `bfp8-packed` o desempaquetar a `bf16`.
- Las métricas de fidelidad solo cubren 7.968 posiciones de chat en inglés y coreano (WikiText-2 y Wikipedia en coreano); no hay evaluación en otros idiomas ni en tareas de razonamiento, código o matemáticas.
- Los pesos están empaquetados en tiles Tensix y no son cargables directamente por Transformers sin el paso de desempaquetado a `bf16`.
- Dependencia estricta de versiones: se requiere `tensix-runner` `e4361257` o posterior, y `75a66da` o posterior para imagen y audio; los benchmarks usan `ttnn 0.83.0`.
- Los benchmarks publicados son de batch 1 y decodificación simple; no hay datos de concurrencia, batch mayor ni latencias de cola en producción.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No se dispone de información sobre sesgos, tasas de alucinación ni restricciones adicionales de uso comercial más allá de la licencia Apache 2.0 declarada.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni de validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Proyecto de cuantización `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla completa de benchmarks: `BENCHMARKS.md` en el repositorio del modelo
- Licencia: `LICENSE` en el repositorio del modelo
- Cambios respecto al modelo base: `NOTICE` en el repositorio del modelo
