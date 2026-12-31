# Xylolabs/gemma-4-12B-Tenstorrent-Tensix-BFP4

## Resumen
Xylolabs/gemma-4-12B-Tenstorrent-Tensix-BFP4 es una cuantización empaquetada de google/gemma-4-12B en formatos de bloque flotante propietarios de Tensix (`bfloat4_b` y `bfloat8_b`), preparada por Xylolabs para ejecutarse en hardware Tenstorrent (Blackhole p300c, TT-QuietBox 2) mediante el stack `tt-metal`/`ttnn` y el runtime `tensix-runner`. El objetivo es reducir la huella de pesos (10,3 GB en BFP4 y 15,7 GB en BFP8 frente a ~21,9 GB del repositorio) manteniendo la fidelidad respecto al modelo base, medida con divergencia KL sobre 8.184 posiciones de texto plano en inglés y coreano.

La relevancia radica en que es una de las pocas conversiones publicadas de un modelo de 12B a aritmética de bloque flotante para aceleradores no GPU, con datos empíricos de throughput, consumo (vatios) y energía por token en configuraciones de 1, 2 y 4 chips. La licencia declarada es Apache 2.0, heredada del modelo base, aunque el proyecto es una iniciativa comunitaria independiente sin afiliación con Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/gemma-4-12B); pesos cuantizados en formatos de bloque flotante Tensix |
| Parametros totales | 12B (según el nombre del modelo base); recuento exacto no disponible |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8) en atenciones y MLP; resto en BF16 |
| Idiomas soportados | No disponible a nivel de lista; la validación de KL cubre inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados (`bfp4-packed/`, `bfp8-packed/`); desempaquetado a BF16 con `tensix_bfp.packed unpack` |

Tamaños de las carpetas (valores declarados en la model card):

| Carpeta | Formato | Tamaño empaquetado (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | Atención y MLP `bfloat4_b`; resto BF16 | 10.297 | 0.07334 |
| `bfp8-packed/` | Atención y MLP `bfloat8_b`; resto BF16 | 15.746 | 0.00201 |

## Arquitectura y entrenamiento
No se ha publicado información sobre la arquitectura interna, el dataset ni el proceso de entrenamiento de google/gemma-4-12B en la información disponible. Lo que sí está documentado es la transformación aplicada por Xylolabs: se sustituyen las matrices de atención y MLP por representaciones de bloque flotante (`bfloat4_b` o `bfloat8_b`) propias de la unidad Tensix, manteniendo el resto de capas en BF16. El proceso de cuantización es GPTQ sobre bloques flotantes, según indica el repositorio `tensix-bfp-gptq`.

La fidelidad numérica se informa con dos métricas: la divergencia KL media (0,07334 en BFP4 y 0,00201 en BFP8 sobre 8.184 posiciones de inglés y coreano) y un emparejamiento de decodificación greedy de 32/32 con Transformers en todas las configuraciones probadas, con un PCC mínimo por capa de 0,999982. Los pesos se consumen a través de `ttnn`/`tt-metal` y del runtime `tensix-runner` (v0.4.0 o superior), que también admite entrada de imagen y texto con la opción `--image`. En oTensix el nombre corto es `gemma4:12b`.

## Capacidades
- Procesamiento any-to-any según la etiqueta de pipeline del repositorio; la model card confirma ejecución de imagen y texto (`--image`) en Blackhole con `tensix-runner` v0.4.0 o superior.
- Generación de texto autoregresiva con decodificación greedy verificada frente a Transformers (32/32 coincidencias).
- Modo de traza (`--trace`) para inspección de la ejecución en el runtime `tensix-runner`.
- Soporte de decodificación con MTP desactivado en los benchmarks publicados (el runtime lo contempla como opción, pero las cifras se midieron con MTP off).
- Capacidades específicas de razonamiento, código, matemáticas, tool calling, agentes o thinking mode del modelo base: no disponibles en la información proporcionada.
- Soporte multilingüe: no disponible más allá de la validación de KL en inglés y coreano.

## Casos de uso
- Inferencia en aceleradores Tenstorrent Blackhole: el modelo está empaquetado específicamente para `bfloat4_b`/`bfloat8_b`, de modo que se puede desplegar en TT-QuietBox 2 (1, 2 o 4 chips) con `tensix-runner` sin conversión adicional. El caso encaja cuando el objetivo es evitar GPU NVIDIA y operar con el stack `tt-metal`/`ttnn`.
- Optimización energética por token: con 1,687 J/tok en BFP4 a 1 chip y 2,957 J/tok a 4 chips, es adecuado para escenarios donde el coste energético es la métrica dominante, como despliegues en borde o centros de datos con presupuesto de vatios estricto.
- Evaluación de cuantización de bloque flotante: los datos de KL media (0,07334 frente a 0,00201) permiten usar el repositorio como referencia para estudiar el compromiso entre tamaño (10,297 GB frente a 15,746 GB) y degradación numérica en formatos `bfloat4_b`/`bfloat8_b`.
- Servicio de texto en producción con 2 o 4 chips: el throughput de generación sostenido (48,56 tok/s en 1 chip, 75,61 tok/s en 2 chips y 79,56 tok/s en 4 chips en BFP4) permite atender cargas interactivas de batch 1 con baja latencia por token.
- Procesamiento conjunto de imagen y texto: la opción `--image` de `tensix-runner` v0.4.0 o superior habilita tareas de descripción o pregunta-respuesta sobre imágenes en hardware Tenstorrent.
- Integración en pipelines de agentes de código: la model card incluye un flujo de arranque pensado para agentes (descarga con `hf download`, clonado de `tensix-kernels` v0.4.0 y ejecución con `tensix-runner`), útil para automatizar la puesta en marcha y las pruebas de humo del modelo.
- Investigación con modelos cuantizados en BF16 empaquetado: la utilidad `tensix_bfp.packed unpack` permite recuperar los pesos en BF16 para análisis offline o comparación con el modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos numéricos son de fidelidad y de rendimiento en hardware Tenstorrent Blackhole p300c (180 W TDP, relojes de stock, batch 1, decodificación trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2,475.90 | 46.30 | 42.04 | 48.56 | 81.9 | 1.687 |
| `bfp4-packed/` | 2 | 3,402.06 | 69.77 | 65.35 | 75.61 | 145.0 | 1.917 |
| `bfp4-packed/` | 4 | 4,836.00 | 72.02 | 58.81 | 79.56 | 235.2 | 2.957 |
| `bfp8-packed/` | 1 | 1,764.55 | 31.26 | 30.39 | 32.80 | 82.1 | 2.504 |
| `bfp8-packed/` | 2 | 3,258.12 | 52.48 | 50.02 | 55.52 | 148.1 | 2.667 |
| `bfp8-packed/` | 4 | 3,748.29 | 62.18 | 60.67 | 70.58 | 251.9 | 3.569 |

Notas de medición declaradas: fuente de `tensix-runner` del 2026-12-15 para 1 chip, del 2026-12-16 para BFP4 a 2 y 4 chips, y del 2026-12-17 a 2026-12-18 para BFP8 a 2 y 4 chips con `FABRIC_1D_RING`.

## Requisitos de hardware
- Hardware objetivo: Tenstorrent Blackhole `p300c` (TT-QuietBox 2), en configuraciones de 1, 2 o 4 chips según los benchmarks publicados.
- VRAM estimada para inferencia: no aplica GPU; la memoria requerida corresponde a los pesos empaquetados: 10,297 GB en BFP4 y 15,746 GB en BFP8 (más el overhead del runtime y las cachés).
- GPU recomendadas: no disponible; el modelo está empaquetado en formatos Tensix, no en CUDA. Para ejecutarlo en GPU habría que desempaquetar a BF16 con `tensix_bfp.packed unpack`.
- Compatibilidad con GPU de consumo: no disponible en el formato publicado; los pesos empaquetados no son directamente consumibles por llama.cpp ni por vLLM.
- Opciones de despliegue: `tensix-runner` (v0.4.0 o superior), `tt-metal`/`ttnn` (probado con `ttnn 0.83.0`), `tt-forge` como tag del repositorio y oTensix con el nombre corto `gemma4:12b`. No hay soporte declarado de vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: según la tabla anterior; el primer arranque compila los kernels y tarda más.
- Consumo: 81,9 W a 1 chip y 235,2 W a 4 chips en BFP4; 82,1 W a 1 chip y 251,9 W a 4 chips en BFP8 (en el rango declarado de 180 W TDP por chip p300c).

## Comparativa con modelos similares
No se dispone de información sobre alternativas cuantizadas para Tensix ni sobre resultados de calidad del modelo base frente a otros modelos de 12B. La comparación disponible se limita a las dos variantes publicadas en este mismo repositorio:

| Variante | Tamaño empaquetado | KL media | tg128 d0 (1 chip) | Steady (1 chip) | J/tok (1 chip) |
|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 10.297 GB | 0.07334 | 46.30 | 48.56 | 1.687 |
| `bfp8-packed/` | 15.746 GB | 0.00201 | 31.26 | 32.80 | 2.504 |

Con modelo base google/gemma-4-12B en BF16 y con otras conversiones comunitarias: no disponible.

## Limitaciones y advertencias
- El formato de pesos es propietario (`bfloat4_b`/`bfloat8_b` empaquetados con `tensix_bfp.packed`); no es cargable por transformers, llama.cpp ni vLLM sin desempaquetado previo a BF16.
- Dependencia estricta de versiones: `tensix-runner` v0.4.0 o superior, kernels `tensix-kernels` en la rama v0.4.0 y `ttnn 0.83.0` para reproducir los benchmarks.
- Las cifras de rendimiento se midieron con batch 1 y MTP desactivado; no representan escenarios de alta concurrencia.
- Los datos de fidelidad (KL y PCC) se calcularon sobre 8.184 posiciones de inglés y coreano; no hay evidencia publicada para otros idiomas, lo que limita las garantías multilingües.
- La degradación en BFP4 es notablemente mayor que en BFP8 (KL 0,07334 frente a 0,00201): en tareas sensibles a precisión conviene BFP8 o el modelo base.
- Riesgo de alucinación y sesgos: no evaluados en la información proporcionada; al ser una cuantización, hereda los sesgos del modelo base.
- Licencia Apache 2.0 según la declaración del modelo base, con cambios documentados en `NOTICE`; conviene revisar el `LICENSE` y el `NOTICE` del repositorio antes de uso comercial.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El repositorio declara un tamaño total de 21,9 GB, coherente con almacenar ambas carpetas empaquetadas más otros artefactos; la descarga selectiva con `--include` es necesaria para no traer todo el contenido.
- La primera ejecución compila los kernels y presenta latencia inicial elevada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-12b-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- Cuantización BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
