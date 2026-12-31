# oneiron-dev/Qwen3.5-9B-DFlash2-EXL3

## Resumen

Qwen3.5-9B-DFlash2-EXL3 es un modelo borrador (drafter) para decodificación especulativa publicado por oneiron-dev, diseñado para acelerar la inferencia de Qwen/Qwen3.5-9B en ExLlamaV3. No es un modelo de propósito general, sino un componente auxiliar que propone hasta 7 tokens por paso que el modelo objetivo verifica en una sola pasada. El repositorio ocupa 0,8 GB y sus pesos declaran 380.655.104 parámetros con cuantización EXL3 de 3,0 bits por peso (bpw).

El interés del modelo reside en que reduce el coste de memoria del borrador frente a la alternativa en BF16 manteniendo (y mejorando) la velocidad: según el autor, alcanza 274,05 tok/s en decodificación greedy sobre una NVIDIA GeForce RTX 5090, frente a los 192,85 tok/s del objetivo EXL3 sin borrador (1,421x), con un pico de 5282,7 MiB de memoria GPU para objetivo, borrador y cachés. Frente al borrador BF16 del que fue convertido, reporta 1,289x de velocidad con menor pico de memoria.

Es relevante ahora porque las arquitecturas de decodificación especulativa de tipo DFlash-2 están integradas de forma nativa en ExLlamaV3 a partir de la versión 1.7.6, lo que permite acelerar el despliegue local monousuario de un modelo de 9B en GPUs de consumo (RTX 5090) sin sacrificar demasiado espacio de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (borrador DFlash-2 para decodificación especulativa; modelo base Qwen/Qwen3.5-9B) |
| Parametros totales | 380.655.104 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para el borrador; el ejemplo del autor usa 4096 tokens de contexto en el objetivo |
| Tipos de cuantizacion | EXL3, 3,0 bpw (cuantización de 3 bits de ExLlamaV3) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (ExLlamaV3 / ExL3) |

Otros datos del repositorio: librería `exllamav3`, pipeline `text-generation`, tamaño del repo 0,8 GB, etiquetas `drafter`, `draft-model`, `dflash2`, `speculative-decoding`, `qwen3.5`, `3-bit`.

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa basado en DFlash-2, derivado de Qwen/Qwen3.5-9B (relación `base_model_relation: drafter` en los metadatos). En la decodificación especulativa el borrador propone una secuencia corta de tokens (en este caso hasta 7 por paso, con profundidad de borrador 7) que el modelo objetivo, Qwen3.5 9B, valida en una única pasada de forward; los tokens aceptados se conservan y el resto se descartan. DFlash-2 cuenta con soporte nativo en ExLlamaV3 desde la versión 1.7.6.

El autor indica que este modelo fue convertido desde un borrador BF16 equivalente mediante cuantización EXL3 a 3,0 bpw. No se proporciona en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el borrador se entrenó con RLHF o DPO; ese tipo de detalles de proceso no figura en la model card. La innovación destacable es precisamente la combinación DFlash-2 + EXL3 3,0 bpw: mantiene una longitud media de aceptación (tau) de 2,271 tokens por paso de verificación frente a 2,285 del borrador BF16, con menor consumo de memoria.

## Capacidades

- Decodificación especulativa de bajo coste para Qwen/Qwen3.5-9B: propone hasta 7 tokens por paso que el objetivo verifica en una pasada.
- Aceleración de la generación de texto en ExLlamaV3 v1.7.6 o superior con soporte nativo de DFlash-2.
- Funcionamiento en modo `qwen35` con muestreo top-k 1 (greedy) según el ejemplo oficial de `exllamav3/examples/chat.py`.
- Uso con contexto configurable en el objetivo (el ejemplo emplea `-cs 4096`).
- No es un modelo de chat ni de generación autónoma: no tiene capacidades de tool calling, agentes, visión, audio ni razonamiento propio; su única función es asistir al modelo objetivo.
- Soporte de idiomas: inglés (declarado en la model card); el borrador no tiene cobertura multilingüe propia documentada.

## Casos de uso

- Aceleración de inferencia local monousuario: en un escritorio con una RTX 5090, usar este borrador junto a `turboderp/Qwen3.5-9B-exl3` (rama `4.00bpw`) en ExLlamaV3 v1.7.6+ para pasar de 192,85 a 274,05 tok/s en decodificación greedy, reduciendo el tiempo de respuesta percibido en asistentes de código y chat.
- Asistente de código interactivo en el editor: gracias a la tasa de decodificación reportada (274,05 tok/s) y a la verificación en una sola pasada, reduce la latencia de completados largos (hasta 128 tokens nuevos por petición de ejemplo) en un IDE con el modelo objetivo Qwen3.5 9B cuantizado a 4,00 bpw.
- Prototipado e investigación en decodificación especulativa: permite medir el efecto de un borrador EXL3 3,0 bpw frente a BF16 en experimentos controlados (tau de aceptación, tasa de coincidencia de tokens, memoria pico), usando el protocolo de los 80 prompts de IFEval descrito por el autor.
- Generación de documentación técnica local: con instrucciones like "explica coalescencia de memoria GPU y conflictos de bancos" (ejemplo de la model card), el sistema objetivo + borrador produce texto sin dependencia de la nube con memoria GPU pico de 5282,7 MiB, apta para estaciones con 8-12 GB de VRAM disponibles.
- Validación de memoria en planes de despliegue: el pico medido de 5282,7 MiB (objetivo + borrador + cachés, contexto de 4096) sirve para dimensionar estaciones de trabajo antes de fijar la longitud de contexto o el tamaño de lote.
- Pruebas de calidad y fidelidad de decodificación: comparar las filas greedy del brazo EXL3 (132/160 con los mismos token IDs que la decodificación plana) y del borrador BF16 (133/160) para cuantificar el impacto de la cuantización del borrador en la salida final.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente; métrica `verified: false`):

| Tarea | Dataset | Métrica | Valor | Contexto |
|---|---|---|---|---|
| Text generation | google/IFEval (80 prompts) | tokens_per_second | 274,05 | Pooled greedy decode rate con borrador EXL3 3,0 bpw, RTX 5090 |
| Text generation | google/IFEval (80 prompts) | speedup | 1,421 | vs Qwen3.5 9B EXL3 plano (192,85 tok/s) |
| Text generation | google/IFEval (80 prompts) | speedup | 1,289 | vs borrador BF16 del que fue convertido |

Datos adicionales de la model card:

| Medición | Resultado |
|---|---|
| Tasa base (Qwen3.5 9B EXL3 sin borrador) | 192,85 tok/s |
| Tasa con borrador | 274,05 tok/s |
| Intervalo de confianza al 95% emparejado del speedup | [1,345; 1,504] |
| Memoria GPU pico (objetivo + borrador + cachés) | 5282,7 MiB |
| Tokens propuestos por paso | 7 (profundidad de borrador 7) |
| Longitud de aceptación (tau) con borrador EXL3 | 2,271 tokens por paso de verificación |
| Longitud de aceptación (tau) con borrador BF16 | 2,285 tokens por paso de verificación |
| Coincidencia con decodificación plana (EXL3) | 132/160 filas greedy |
| Coincidencia con decodificación plana (BF16 drafter) | 133/160 filas greedy |
| Coincidencia EXL3 vs brazo BF16 | 136/160 filas greedy |

Configuración de medida: ExLlamaV3 1.7.6, una sola NVIDIA GeForce RTX 5090, un único usuario, greedy decoding (top-k 1), `-rs32`, hasta 128 tokens nuevos, 80 prompts de IFEval; tasas pooled sin prefill. Objetivo emparejado: `turboderp/Qwen3.5-9B-exl3` rama `4.00bpw`.

## Requisitos de hardware

- Memoria: 5282,7 MiB de GPU asignada en pico (objetivo + borrador + cachés) con contexto de 4096 y configuración de prueba; hay que dejar margen adicional para el contexto propio del usuario. El repositorio del borrador ocupa 0,8 GB en disco.
- GPU recomendada: una NVIDIA GeForce RTX 5090 según la medición del autor; el modelo no se ha validado en otras GPU.
- ¿Cabe en GPU de consumidor? Sí, el borrador en EXL3 3,0 bpw está pensado para ejecutarse junto a un objetivo EXL3 4,00 bpw en una GPU de consumo como la RTX 5090; con tarjetas de menor VRAM no hay datos disponibles.
- Opciones de despliegue: ExLlamaV3 1.7.6 o superior con soporte nativo DFlash-2 (API Python de ExLlamaV3 y `exllamav3/examples/chat.py` del checkout v1.7.6). Debe adjuntarse el objetivo `turboderp/Qwen3.5-9B-exl3` rama `4.00bpw`. Otros motores (llama.cpp, vLLM, TGI, Ollama) no están soportados según la información disponible.
- Rendimiento estimado: 274,05 tok/s greedy con un usuario y hasta 128 tokens nuevos en la RTX 5090; latencia no reportada. Para servicio por lotes (varios usuarios concurrentes), el autor indica que puede ser más rápido usar decodificación batched plana sin borrador.
- Comando de ejemplo del autor: `python exllamav3/examples/chat.py -m ./Qwen3.5-9B-exl3 -dm ./Qwen3.5-9B-DFlash2-EXL3 -ndt 7 -cs 4096 -rs32 -mode qwen35 -topk 1 -maxr 128 -tps -prompt "..."`.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-9B-DFlash2-EXL3 (este) | Byteaitor DFlash-2, EXL3 3,0 bpw | 380.655.104 | No disponible (ejemplo con 4096 en el objetivo) | 274,05 tok/s; tau 2,271; 1,421x vs EXL3 plano; 1,289x vs borrador BF16 | Apache-2.0 | Hub de Hugging Face; librería exllamav3; 0 descargas, 0 likes |
| Borrador BF16 equivalente (origen de la conversión) | Drafter DFlash-2 en BF16 | No disponible | No disponible | Tasa inferior en 1,289x; tau 2,285; mayor pico de memoria GPU | No disponible | No disponible (referido en la model card) |
| Borrador EXL3 3,0 bpw (pareja de `turboderp/Qwen3.5-9B-exl3`) | Byteaitor DFlash-2, EXL3 3,0 bpw | 380.655.104 | No disponible | 274,05 tok/s (dato de este repositorio) | Apache-2.0 | No disponible |
| Otros borradores DFlash-2 para Qwen3.5 9B (~3,0 bpw EXL3) | Borrador especulativo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han encontrado en la información disponible otros borradores de decodificación especulativa comparables con métricas publicadas; la comparación más directa es con el borrador BF16 del que fue convertido y con la decodificación plana del objetivo EXL3.

## Limitaciones y advertencias

- El borrador no genera respuestas por sí mismo: solo sirve acoplado a Qwen/Qwen3.5-9B, y el autor solo ha validado el emparejamiento con `turboderp/Qwen3.5-9B-exl3` rama `4.00bpw`; otros builds del objetivo no están probados.
- La salida puede diferir de la decodificación plana del mismo objetivo: 132/160 filas greedy coincidieron con la decodificación EXL3 plana (28 filas distintas), frente a 133/160 con el borrador BF16. La release se aceptó bajo una regla relativa emparejada al borrador BF16, no bajo una prueba de exactitud.
- Requiere ExLlamaV3 1.7.6 o superior con soporte nativo DFlash-2; no es compatible con llama.cpp, vLLM, TGI ni Ollama según la información disponible.
- Solo aporta ventaja en escenarios monousuario (un usuario a la vez); para servicio concurrente o por lotes el propio autor recomienda decodificación batched plana.
- Memoria: el pico de 5282,7 MiB corresponde a contexto 4096 y configuración de prueba; contextos mayores o configuraciones distintas requieren más VRAM no cuantificada en la model card.
- Idiomas: solo inglés declarado; no hay certificación multilingüe del borrador.
- Licencia Apache-2.0: permisiva para uso comercial, pero el uso debe respetar también la licencia y condiciones del modelo objetivo Qwen/Qwen3.5-9B.
- Riesgo de alucinación y sesgos: la model card no reporta evaluación de sesgos ni de alucinación del borrador; al ser un acelerador, su calidad depende del objetivo y de la tasa de aceptación (tau 2,271), no de una evaluación propia.
- Métricas no verificadas (`verified: false` en el model-index), obtenidas por el autor en una sola GPU y con un conjunto de 80 prompts de IFEval; la reproducibilidad en otros equipos no está garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-9B-DFlash2-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Objetivo EXL3 emparejado (rama `4.00bpw`): https://huggingface.co/turboderp/Qwen3.5-9B-exl3/tree/4.00bpw
- Metadatos de la release: https://huggingface.co/oneiron-dev/Qwen3.5-9B-DFlash2-EXL3/resolve/main/oneiron-release.json
- ExLlamaV3 (librería): no disponible en la información proporcionada
