# Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix-BFP4

## Resumen

GLM-4.7-Flash-Tenstorrent-Tensix-BFP4 es una cuantización en punto flotante de bloque de 4 bits (`bfloat4_b`) del modelo base `zai-org/GLM-4.7-Flash`, publicada por Xylolabs y empaquetada específicamente para aceleradores Tensix de Tenstorrent mediante la pila `tt-metal`/`ttnn` y el runner `tensix-runner`. Se distribuye en formato safetensors dentro de la carpeta `bfp4-packed/`, con un tamaño de repositorio de 20,7 GB, y conserva en `bf16`/`float32` las capas no cuantificadas.

El modelo está pensado para ejecución en hardware Tenstorrent Blackhole (`p300c`, TT-QuietBox 2) con 1, 2 o 4 chips, y también puede desempaquetarse a BF16 para su uso con Transformers (`>= 5.22.2`) mediante la utilidad `tensix_bfp.packed unpack`. Su relevancia radica en que ofrece una vía de despliegue de un modelo MoE de la familia GLM-4.7 sobre hardware no-GPU con cuantización de baja precisión validada mediante divergencia KL frente a la referencia BF16 (0,093059 sobre 16.288 posiciones en inglés y coreano).

La información disponible no detalla el número de parámetros totales ni activos, la longitud de contexto original del modelo base, ni datos de entrenamiento; la ficha se limita a los datos publicados por el autor de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de la familia GLM-4.7 (etiqueta `glm4_moe_lite`); cuantización en punto flotante de bloque sobre Tensix |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura MoE; el número de parámetros activos no se publica) |
| Longitud de contexto | no disponible (las mediciones de rendimiento usan `max_seq=4224`) |
| Tipos de cuantizacion | `bfloat4_b` en MLA, MLP denso, MLP enrutado y MLP compartido; resto en `bf16`/`float32` |
| Idiomas soportados | inglés, chino (tags de la model card); la evaluación KL cubre inglés y coreano |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`); desempaquetables a BF16 para Transformers |

## Arquitectura y entrenamiento

El modelo base `zai-org/GLM-4.7-Flash` sigue una arquitectura de mezcla de expertos (MoE), identificada en las etiquetas como `glm4_moe_lite`. Esta publicación no entrena el modelo desde cero: aplica una cuantización en punto flotante de bloque (`bfloat4_b`, 4 bits) a los componentes MLA (multi-head latent attention), MLP denso, MLP enrutado y MLP compartido, manteniendo el resto de tensores en `bf16` o `float32`. Los pesos se empaquetan en tiles nativos Tensix para su ejecución en `ttnn`/`tt-metal`.

La única validación numérica publicada es la divergencia KL media respecto a la versión BF16: 0,093059 medida sobre 16.288 posiciones de inglés y coreano (WikiText-2 test y Wikipedia en coreano). No se publican datos sobre corpus de entrenamiento, número de tokens, ajuste por RLHF/DPO ni innovaciones de decodificación del modelo base.

## Capacidades

- Generación de texto en inglés y chino, en modalidad únicamente de texto (`pipeline: text-generation`).
- Ejecución sobre aceleradores Tenstorrent Tensix (Blackhole `p300c`) mediante `tensix-runner`, con soporte de trazado de decodificación (`--trace`) a partir de la versión v0.5.3.
- Escalado a 1, 2 o 4 chips con paralelismo de tensores (TP4) documentado.
- Desempaquetado de tiles a BF16 para su uso con Transformers `>= 5.22.2` mediante `python -m tensix_bfp.packed unpack`.
- Integración con `oTensix` bajo el nombre corto `glm4.7:flash`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Servicio de generación de texto sobre TT-QuietBox 2: con 2 chips Blackhole en modo traced se alcanzan 2.665,8 tok/s en prefill (pp512) y 92,66 tok/s en decodificación con contexto 0 token, suficiente para atender peticiones interactivas de un equipo pequeño sin GPUs.
- Evaluación comparativa de hardware alternativo a GPU: permite medir coste energético y rendimiento de un MoE cuantizado a 4 bits sobre Tenstorrent frente a despliegues en GPU, gracias a las métricas publicadas de potencia (90,7 W y 0,930 J/token con 2 chips).
- Prototipado de inferencia en locales con restricciones térmicas o de consumo: el modo de 1 chip entrega 75,64 tok/s en decodificación con un consumo medio de 48,8 W, adecuado para bancos de pruebas o entornos embebidos de mesa.
- Investigación en cuantización de baja precisión: el par de model cards (pesos empaquetados y referencia BF16) permite reproducir la divergencia KL y estudiar el impacto de `bfloat4_b` en capas MLA y MLP de un MoE.
- Despliegue de un chatbot bilingüe inglés/chino en entornos con hardware Tenstorrent, usando el runner `tensix-runner` o `oTensix` como backend de servicio.
- Integración en pipelines de desarrollo de software sobre Transformers: el desempaquetado a BF16 permite cargar el modelo con la librería estándar para pruebas de regresión, generación de texto en batch o evaluación automática, sin necesidad de hardware Tenstorrent.
- Experimentación con despliegues multipastilla (TP4): el reparto en 4 chips permite estudiar escalado de latencia y compromisos de energía por token (2,926 J/token en modo traced).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad lingüística (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos numéricos son de inferencia y fidelidad de cuantización:

| Metrica | Valor |
|---|---|
| Divergencia KL media frente a BF16 (16.288 posiciones, inglés y coreano) | 0,093059 |

Rendimiento en Blackhole `p300c` a 180 W TDP, batch 1, `max_seq=4224`:

| Carpeta | Chips | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 2 | traced | 2.665,8 | 92,66 | 74,01 | 90,7 | 0,930 |
| `bfp4-packed/` | 1 | traced | 1.900,6 | 75,64 | 59,33 | 48,8 | 0,633 |
| `bfp4-packed/` | 4 | eager | 531,96 | 8,12 | 8,05 | 149,8 | 18,341 |
| `bfp4` (TP4) | 4 | traced | 616,40 | 56,52 | 46,78 | 164,3 | 2,926 |

Nota: la coherencia numérica del modo eager TP4 (PCC mínima 0,999934) se verificó con código fuente del 2026-12-19; el modo traced TP4, con código del 2026-12-13.

## Requisitos de hardware

- Hardware objetivo: chips Tenstorrent Blackhole `p300c` (TT-QuietBox 2), con configuraciones validadas de 1, 2 y 4 chips.
- VRAM no aplica: el modelo se ejecuta en memoria de los aceleradores Tensix, no en GPU CUDA. No es compatible con GPUs convencionales mediante este paquete empaquetado.
- Consumo medido: 48,8 W (1 chip), 90,7 W (2 chips traced), 149,8 W (4 chips eager) y 164,3 W (4 chips traced).
- Software requerido: `tensix-runner` v0.5.3 o superior (necesario para decodificación trazada), `tensix-kernels` en la rama v0.5.3, `tt-metal`/`ttnn` con descriptores de malla `p300_mesh_graph_descriptor.textproto`, y Python con `ttnn` disponible.
- Despliegue alternativo en GPU/CPU: desempaquetando a BF16 con `tensix_bfp.packed unpack` y ejecutando con Transformers `>= 5.22.2`. El requisito de memoria en este caso no se publica, aunque el repositorio pesa 20,7 GB en formato empaquetado.
- La primera ejecución compila los kernels, por lo que la latencia inicial es mayor que en ejecuciones posteriores.
- Throughput y latencia: los detallados en la tabla de benchmarks (por ejemplo, 92,66 tok/s en decodificación a contexto 0 con 2 chips en modo traced).

## Comparativa con modelos similares

| Modelo | Relacion | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix-BFP4 | Cuantización BFP4 para Tensix del GLM-4.7-Flash | no disponible | no disponible | MIT | Hugging Face, safetensors empaquetados |
| zai-org/GLM-4.7-Flash | Modelo base sin cuantizar | no disponible | no disponible | MIT | Hugging Face |
| GLM-4.7-Flash para Transformers en BF16 | Resultado de desempaquetar los tiles a BF16 | no disponible | no disponible | MIT | Hugging Face, Transformers >= 5.22.2 |

No se han publicado en la información disponible comparativas de rendimiento con otros modelos de la misma categoría.

## Limitaciones y advertencias

- La cuantización introduce degradación: la divergencia KL media de 0,093059 frente a BF16 sobre 16.288 posiciones indica pérdida de fidelidad frente al modelo base.
- La evaluación de calidad de la cuantización solo cubre inglés y coreano, mientras que la model card declara soporte para inglés y chino; el comportamiento en chino no está validado en los materiales publicados.
- El proyecto es independiente y no está afiliado a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole son propiedad de Tenstorrent Inc.
- El repositorio todavía tiene un uso muy bajo (12 descargas, 0 me gusta), por lo que el ecosistema de usuarios y el soporte comunitario son muy reducidos.
- Los modos de ejecución tienen rendimientos muy dispares: el modo eager TP4 cae a 8,12 tok/s en decodificación frente a 56,52 tok/s del modo traced TP4, un factor de aproximadamente 7.
- La primera ejecución compila kernels, lo que puede provocar tiempos de arranque elevados y fallos si la versión de `tensix-runner` es anterior a v0.5.3.
- No se publican datos sobre sesgos, tasas de alucinación, límites de contexto efectivos ni requisitos de memoria en BF16.
- La licencia MIT del upstream se traslada a este repositorio, pero el archivo `NOTICE` listará la revisión de origen y los cambios aplicados; conviene revisarlo para conocer el alcance de las modificaciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/glm-4.7-flash-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels (rama v0.5.3): https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Repositorio oTensix: https://github.com/XylolabsInc/oTensix
- Archivo de benchmarks mencionado en la model card: `BENCHMARKS.md` dentro del repositorio de Hugging Face.
