# Xylolabs/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP

## Resumen

Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP es un empaquetado de pesos cuantizados de mistralai/Ministral-3-14B-Instruct-2512-BF16 preparado por Xylolabs para su ejecución sobre aceleradores Tenstorrent Wormhole y Blackhole (NPUs con núcleos Tensix). El modelo cubre únicamente el decodificador de texto del modelo base y se distribuye en dos variantes empaquetadas: una con el MLP en `bfloat4_b` y la atención en `bfloat8_b`, y otra con atención y MLP en `bfloat8_b`. No es un modelo entrenado desde cero, sino una cuantización con formato block floating point (BFP) orientada al stack de software `tt-metal`/`ttnn` y a la herramienta `tensix-runner`.

La relevancia de esta ficha es práctica: permite ejecutar un modelo de 14.000 millones de parámetros en hardware Tenstorrent con un formato de pesos propio del acelerador y con métricas medidas de latencia, potencia y consumo energético. El autor reporta KL medio frente a la referencia en 12.104 posiciones de texto en inglés y coreano (0,01849 para la variante BFP4-MLP y 0,00046 para la BFP8) y coincidencia exacta con la referencia FP32 en 32 de 32 pasos greedy en sus pruebas.

La licencia es Apache 2.0, heredada del modelo base, e incluye los idiomas declarados por el autor: inglés, francés, español, alemán, italiano, portugués, neerlandés, chino, japonés, coreano y árabe. El repositorio ocupa 23,5 GB y el modelo se publicó en noviembre de 2026, con la última actualización de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador de texto (derivado del modelo base); pesos en formatos block floating point Tensix (`bfloat4_b`, `bfloat8_b`) combinados con BF16 |
| Parametros totales | 14B (según el nombre del modelo base; no verificado en el recuento de parámetros del repo) |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` para MLP y `bfloat8_b` para atención en la variante BFP4-MLP; `bfloat8_b` para atención y MLP en la variante BFP8; resto de capas en BF16 |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | Apache 2.0 (con la restricción adicional del modelo base sobre derechos de terceros) |
| Formato de pesos | safetensors; carpetas empaquetadas `text-bfp4-packed/` y `text-bfp8-packed/` |

Tamaños empaquetados declarados por el autor: 10,593 GB para `text-bfp4-packed/` y 15,627 GB para `text-bfp8-packed/`. El repositorio completo suma 23,5 GB.

## Arquitectura y entrenamiento

El modelo es una cuantización del decodificador de texto de mistralai/Ministral-3-14B-Instruct-2512-BF16, empaquetada mediante la herramienta `tensix-bfp-gptq` de Xylolabs para los NPUs Tensix de Tenstorrent. La cuantización emplea formatos block floating point nativos del acelerador: el MLP se almacena en `bfloat4_b` (bloque de 4 bits con exponente compartido) en la variante BFP4, mientras que la atención y, en la variante BFP8, el MLP completo se almacenan en `bfloat8_b`. El resto de las capas permanece en BF16. Los pesos empaquetados se pueden desempaquetar a BF16 con `python -m tensix_bfp.packed unpack`.

La model card no documenta el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF, DPO u otras fases) ni innovaciones de inferencia como decodificación especulativa; el texto solo describe el proceso de cuantización y empaquetado. Las métricas de fidelidad publicadas son de tipo divergencia KL: 0,01849 para la variante BFP4 y 0,00046 para la variante BFP8, calculadas sobre 12.104 posiciones de texto en inglés y coreano (WikiText-2 de test y Wikipedia en coreano), con y sin plantilla de chat. En Blackhole, el autor indica coincidencia con la referencia FP32 en 32/32 pasos greedy y un mínimo de PCC por capa de 0,999968.

## Capacidades

- Generación de texto condicionada por chat template, en el decodificador de texto del modelo base.
- Multilingüismo declarado para 11 idiomas: en, fr, es, de, it, pt, nl, zh, ja, ko, ar.
- Ejecución en NPUs Tenstorrent Wormhole y Blackhole mediante `tensix-runner` (v0.2.0 o superior) y el stack `tt-metal`/`ttnn`.
- Inferencia en paralelismo de tensor TP1, TP2 y TP4 con `FABRIC_1D_RING` en configuración TP4.
- Modo de decodificación trazada simple (plain traced decode) con batch 1; el MTP aparece desactivado en las mediciones.
- Capacidades de tool calling, agentes, visión o audio: no disponibles en la información proporcionada (solo se describe el decodificador de texto).

## Casos de uso

- Despliegue de un modelo de 14B en infraestructura Tenstorrent: el paquete permite ejecutar una generación de texto de calidad cercana a la referencia BF16 sobre Blackhole o Wormhole usando `tensix-runner`, sin depender de GPU NVIDIA.
- Inferencia energéticamente contenida en borde o centro de datos: las mediciones del autor (70,6 W y 3,420 J/token para un chip BFP8; 74,8 W y 3,222 J/token para BFP4) permiten planificar presupuestos de potencia y consumo por token en despliegues con TDP de 180 W por chip `p300c`.
- Servicio multilingüe para 11 idiomas: con soporte declarado de español, francés, alemán, italiano, portugués, neerlandés, chino, japonés, coreano y árabe, el modelo puede atender consultas y resúmenes en entornos con usuarios de distintos idiomas.
- Evaluación de fidelidad de cuantización: la variante BFP8 (KL 0,00046) es adecuada para experimentos donde se necesita un comportamiento casi idéntico al BF16; la variante BFP4 (KL 0,01849) reduce el peso de 15,627 a 10,593 GB con una degradación medible.
- Pruebas de preproducción en paralelismo multi-chip: con TP2 y TP4 el modelo escala el throughput de decodificación (de 20,77 a 28,72 tok/s en tg128 d=0 para BFP8), lo que sirve para caracterizar arquitecturas de despliegue antes de pasar a producción.
- Reproducción de referencias numéricas: la coincidencia reportada en 32/32 pasos greedy permite usar el modelo como caso de prueba para validar nuevos kernels `ttnn`, compiladores o versiones de `tensix-runner`.
- Experimentación comunitaria en NPUs de código abierto: el proyecto se declara independiente y no afiliado a Tenstorrent, por lo que encaja en flujos de evaluación de comunidades y laboratorios que prueban hardware alternativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las mediciones publicadas son de rendimiento de inferencia y fidelidad de cuantización en Tenstorrent Blackhole (`p300c`, 180 W TDP, reloj de fábrica, batch 1, decodificación trazada simple, MTP desactivado, `ttnn 0.83.0`, `tensix-runner` a fecha 2026-12-19):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `text-bfp8-packed/` | 1 | 3.173,27 | 20,77 | 19,78 | 20,66 | 70,6 | 3,420 |
| `text-bfp8-packed/` | 2 | 3.929,34 | 25,03 | 23,65 | 24,90 | 120,2 | 4,826 |
| `text-bfp8-packed/` | 4 | 4.211,81 | 28,72 | 26,89 | 28,55 | 203,3 | 7,123 |
| `text-bfp4-packed/` | 1 | 3.179,01 | 23,32 | 22,07 | 23,23 | 74,8 | 3,222 |
| `text-bfp4-packed/` | 2 | 3.955,53 | 25,42 | 24,00 | 25,27 | 117,9 | 4,665 |
| `text-bfp4-packed/` | 4 | 4.238,19 | 28,86 | 27,01 | 28,67 | 200,6 | 6,997 |

Métricas de fidelidad:

| Carpeta | Formato | Tamaño empaquetado (GB) | KL medio |
|---|---|---:|---:|
| `text-bfp4-packed/` | MLP `bfloat4_b`, atención `bfloat8_b`, resto BF16 | 10,593 | 0,01849 |
| `text-bfp8-packed/` | Atención y MLP `bfloat8_b`, resto BF16 | 15,627 | 0,00046 |

El KL se calcula sobre 12.104 posiciones de inglés y coreano (WikiText-2 de test y Wikipedia en coreano), en texto plano y con plantilla de chat.

## Requisitos de hardware

- Hardware de destino: NPUs Tenstorrent Wormhole y Blackhole con núcleos Tensix; las mediciones publicadas se hicieron sobre Blackhole `p300c` con 180 W de TDP, en configuraciones de 1, 2 y 4 chips (referencia a TT-QuietBox 2).
- No se proporcionan requisitos de VRAM en GPU convencional; el paquete está pensado para el stack `tt-metal`/`ttnn`, no para CUDA.
- VRAM estimada para inferencia en GPU: no disponible.
- Tamaño en disco: 10,593 GB (BFP4) y 15,627 GB (BFP8) empaquetados; 23,5 GB para el repositorio completo.
- Software: `tensix-runner` v0.2.0 o superior, `ttnn 0.83.0` en las mediciones, y `tensix-bfp-gptq` para desempaquetar a BF16.
- Opciones de despliegue: `tensix-runner run <carpeta> "<prompt>" --chips <N>` con N entre 1 y 4; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill (pp512) entre 3.173 y 4.238 tok/s; decodificación (tg128 d=0) entre 20,77 y 28,86 tok/s; decodificación con d=4096 entre 19,78 y 27,01 tok/s; throughput sostenido entre 20,66 y 28,67 tok/s; potencia entre 70,6 y 203,3 W; energía entre 3,222 y 7,123 J por token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware de destino | Notas |
|---|---|---|---|---|---|
| Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP | 14B (según nombre del base) | no disponible | Apache 2.0 | Tenstorrent Wormhole/Blackhole | Variante BFP4-MLP; KL 0,01849; 28,86 tok/s en 4 chips |
| Ministral-3-14B-Instruct-2512-Tensix (BFP8) | 14B | no disponible | Apache 2.0 | Tenstorrent Wormhole/Blackhole | Variante BFP8; KL 0,00046; 28,72 tok/s en 4 chips; 15,627 GB |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 | 14B | no disponible | Apache 2.0 | GPU convencional | Modelo base sin cuantizar; referencia de fidelidad |
| Otros modelos de 14B comparables | no disponible | no disponible | no disponible | no disponible | No se aportan datos en la información proporcionada |

## Limitaciones y advertencias

- El paquete está atado al stack de Tenstorrent (`tt-metal`, `ttnn`, `tensix-runner` y `tensix-bfp-gptq`); no es un artefacto portable a GPU sin desempaquetar a BF16 y perder las ventajas del formato BFP.
- Las mediciones de rendimiento son de batch 1, decodificación trazada simple y MTP desactivado; no reflejan escenarios de alto batch o agentes con muchas llamadas.
- La variante BFP4 introduce una divergencia frente al BF16 medible (KL 0,01849 frente a 0,00046); en tareas sensibles a la precisión numérica conviene optar por la variante BFP8.
- El KL se ha medido solo sobre 12.104 posiciones de inglés y coreano; no hay evaluación de fidelidad en los otros nueve idiomas declarados.
- Riesgo de sesgos y alucinaciones del modelo base: no disponible en la información proporcionada; se recomienda revisar la model card de mistralai/Ministral-3-14B-Instruct-2512-BF16.
- Longitud de contexto: no disponible; no se debe asumir una ventana concreta sin consultar la ficha del modelo base.
- Licencia Apache 2.0, con la restricción heredada del modelo base: no usar el modelo de forma que infrinja, se apropie indebidamente o vulnere derechos de terceros, incluidos derechos de propiedad intelectual.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Advertencia del repositorio: el recuento de parámetros no está verificado; no se deben inferir tamaños de pesos ni requisitos de VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/ministral-3-14b-instruct-2512-tenstorrent-tensix/
- Repositorio de tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repositorio: ./BENCHMARKS.md
- Variante BFP8 citada en la model card: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix
