# Xylolabs/phi-4-Tenstorrent-Tensix

## Resumen

Xylolabs/phi-4-Tenstorrent-Tensix es un paquete de pesos cuantizados de microsoft/phi-4 en formato block floating point (BFP), empaquetados específicamente para su ejecución en aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante la pila tt-metal/ttnn/tt-forge. No es un modelo entrenado desde cero, sino una redistribución optimizada del phi-4 original (14.700 millones de parámetros, arquitectura transformer densa) con licencia MIT, orientada a despliegues en NPU en lugar de GPU.

El repositorio ofrece dos variantes: `bfp4-packed/` (11,563 GB, atención y MLP gate/up en `bfloat4_b`, MLP down en `bfloat8_b`, resto en `bf16`) y `bfp8-packed/` (16,544 GB, atención y MLP en `bfloat8_b`, resto en `bf16`). La variante BFP4 reduce el peso a menos de la mitad respecto a `bf16` con una divergencia KL media de 0,02224 sobre 16.280 posiciones, mientras que BFP8 mantiene una KL de 0,00071, prácticamente indistinguible del modelo base.

Su relevancia radica en habilitar inferencia de un modelo de 14B en hardware Tenstorrent con límites de consumo de 180 W por placa, con cifras medidas de 40,36 tokens/s en decodificación (1 chip, BFP4) y hasta 65,25 tokens/s con 4 chips en TP4. Es un proyecto comunitario independiente, no afiliado a Tenstorrent Inc.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: microsoft/phi-4) |
| Parámetros totales | 14,7 mil millones (heredados de phi-4; no se indica recuento propio en la ficha) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | Block floating point: `bfloat4_b` y `bfloat8_b` (empaquetado Tensix); el resto en `bf16` |
| Idiomas soportados | Inglés (`en` declarado en la model card) |
| Licencia | MIT |
| Formato de pesos | Safetensors empaquetados en carpetas `bfp4-packed/` y `bfp8-packed/`; desembalables a `bf16` con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo subyacente es microsoft/phi-4, un transformer denso de 14,7 mil millones de parámetros. Sobre esa base, Xylolabs aplica una cuantización de tipo block floating point con GPTQ (repo `tensix-bfp-gptq`) para adaptar los pesos al formato nativo de los núcleos Tensix de Tenstorrent. La cuantización es selectiva: en BFP4, las proyecciones de atención y las gate/up del MLP usan `bfloat4_b`, la proyección down del MLP usa `bfloat8_b` y el resto permanece en `bf16`; en BFP8, atención y MLP completos pasan a `bfloat8_b` con el resto en `bf16`.

Los pesos se empaquetan en carpetas listas para cargar con `tensix-runner` y los kernels `tensix-kernels`, sobre TT-NN 0.83.0. La ficha no documenta detalles del entrenamiento original de phi-4 (número de tokens, composición del dataset, RLHF/DPO), por lo que esos datos deben consultarse en la model card de microsoft/phi-4. La validación reportada incluye coincidencia de decodificación greedy-32 con `transformers` (`31+1/32` en BFP4, `32/32` en BFP8) y una correlación de Pearson por capa (PCC) ≥ 0,999992.

## Capacidades

- Generación de texto en inglés, heredada de phi-4.
- Razonamiento matemático y de sentido común (capacidades del modelo base).
- Generación y comprensión de código (capacidades del modelo base).
- Inferencia en aceleradores Tenstorrent Wormhole y Blackhole mediante tt-metal/ttnn/tt-forge.
- Ejecución con decodificación trazada (traced decode) en batch 1; MTP desactivado en las mediciones publicadas.
- Soporte de tensor parallelism (TP2 y TP4) en Blackhole.
- Desembalaje a `bf16` para inspección o ejecución fuera de Tenstorrent.
- No se documenta soporte de tool calling, agentes, visión ni modo think en la información disponible.

## Casos de uso

- Despliegue en NPU Tenstorrent en entornos con restricción energética: con un límite de 180 W por placa Blackhole p300c, el modelo BFP4 alcanza 40,36 tokens/s en decodificación en un solo chip, lo que lo hace apto para servidores de inferencia de bajo consumo donde no se dispone de GPU.
- Servicio de generación de texto en inglés con contexto conversacional: phi-4 es un modelo de 14B con buen rendimiento en tareas de razonamiento; el paquete permite servirlo en TT-QuietBox 2 sin reentrenar ni reconvertir pesos.
- Escalado horizontal con tensor parallelism: la variante BFP4 en TP2 duplica el throughput (61,64 tokens/s de `tg128`) y en TP4 llega a 65,25 tokens/s, útil para atender varias peticiones concurrentes en un rack Tenstorrent.
- Evaluación e investigación de cuantización block floating point: el repositorio publica métricas de KL (0,02224 en BFP4, 0,00071 en BFP8) sobre 16.280 posiciones en inglés y coreano, lo que permite estudiar el impacto de `bfloat4_b`/`bfloat8_b` en modelos de 14B.
- Prototipado de pipelines tt-forge/tensix-runner: los comandos de descarga y ejecución incluidos permiten integrar el modelo en flujos de CI o demos sobre hardware Tenstorrent con kernels versionados (`ce67aea`, `f80b900`, `c8ea506`).
- Conversión y reempaquetado a `bf16`: el comando `python -m tensix_bfp.packed unpack` permite recuperar pesos en `bf16` para su uso con `transformers` u otras herramientas, útil como paso intermedio en pipelines de validación.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole (TT-QuietBox 2, p300c con límite de 180 W, batch 1, decodificación trazada sin MTP):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.484,35 | 40,36 | 37,10 | 41,12 | 87,0 | 2,115 |
| `bfp8-packed/` | 1 | 1.916,99 | 30,12 | 27,82 | 29,52 | 88,8 | 3,007 |
| `bfp4-packed/` | 2 | 3.433,64 | 61,64 | 58,84 | 67,15 | 159,2 | 2,371 |
| `bfp4-packed/` | 4 | 4.381,77 | 65,25 | 54,18 | 64,36 | 234,2 | 3,639 |

Calidad de cuantización (KL media sobre 16.280 posiciones en WikiText-2 test y Wikipedia en coreano, texto plano y con plantilla de chat):

| Carpeta | Tamaño empaquetado (GB) | KL media |
|---|---:|---:|
| `bfp4-packed/` | 11,563 | 0,02224 |
| `bfp8-packed/` | 16,544 | 0,00071 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole (TT-QuietBox 2 con p300c de 180 W por placa).
- Tamaño en disco: 11,563 GB para `bfp4-packed/` y 16,544 GB para `bfp8-packed/`; el repositorio completo ocupa 26,0 GB.
- Memoria: no se especifica el requisito de memoria del dispositivo en la información disponible; el tamaño empaquetado da una cota inferior.
- Escalado: configuraciones de 1, 2 y 4 chips con tensor parallelism (TP2 y TP4) validadas en Blackhole.
- Consumo medido: 87,0 W (1 chip BFP4), 88,8 W (1 chip BFP8), 159,2 W (2 chips BFP4), 234,2 W (4 chips BFP4).
- Eficiencia: 2,115 J/token en 1 chip BFP4 frente a 3,007 J/token en BFP8.
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- No cabe en GPU consumer: el formato está empaquetado para Tensix y requiere desembalaje a `bf16` (≈29 GB) para su uso en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/phi-4-Tenstorrent-Tensix (BFP4) | 14,7B (heredados) | No disponible | BFP empaquetado, Tenstorrent | MIT | Hugging Face (91 descargas) |
| microsoft/phi-4 | 14,7B | No disponible en esta ficha | Safetensors `bf16`, GPU/CPU | MIT | Hugging Face |
| Xylolabs/phi-4-Tenstorrent-Tensix (BFP8) | 14,7B (heredados) | No disponible | BFP empaquetado, Tenstorrent | MIT | Hugging Face |

La comparativa con otros modelos de 14B (por ejemplo, Qwen2.5-14B o Gemma-2-9B) no está disponible en la información proporcionada. Frente al phi-4 original, la ventaja es el menor tamaño (11,563 GB frente a ~29 GB en `bf16`) y la ejecución nativa en NPU Tenstorrent; la contrapartida es la pérdida de calidad medida por KL (0,02224 en BFP4) y la dependencia de la pila tt-metal/ttnn.

## Limitaciones y advertencias

- Solo inglés declarado en la model card, aunque las métricas de KL se calcularon también sobre texto en coreano.
- La cuantización BFP4 introduce una divergencia KL media de 0,02224, mayor que la de BFP8 (0,00071); para tareas sensibles a la precisión conviene evaluar BFP8.
- Requiere hardware Tenstorrent (Wormhole o Blackhole) y la pila tt-metal/ttnn/tt-forge; no es ejecutable directamente en GPU con `transformers` sin desembalar a `bf16`.
- Las mediciones publicadas son en batch 1 y con decodificación trazada sin MTP; el throughput en otros escenarios puede diferir.
- El proyecto es comunitario e independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No se documentan sesgos, tasas de alucinación ni límites de contexto en la información disponible; deben consultarse en la model card de microsoft/phi-4.
- La licencia MIT permite uso comercial, pero las modificaciones deben reflejarse en el archivo `NOTICE` y se recomienda citar microsoft/phi-4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/phi-4-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/phi-4
- Repositorio de cuantización/desembalaje: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio del modelo
