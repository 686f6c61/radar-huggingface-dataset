# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tensix-BFP4-Attn8-MambaOut8

## Resumen

Esta ficha describe la exportación cuantizada de `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16` realizada por Xylolabs para el hardware Tenstorrent Tensix. Se trata de un modelo de lenguaje de tipo mezcla de expertos (MoE, por sus siglas en inglés) con 30 000 millones de parámetros totales y 3 000 millones de parámetros activos por token, según la nomenclatura del modelo base. La exportación aplica cuantización en bloque de coma flotante (block floating point, BFP) con formato `bfloat4_b` y `bfloat8_b`, reduciendo el repositorio a 19,0 GB empaquetados.

La relevancia de esta versión radica en que permite ejecutar un modelo de 30B con activación de 3B sobre aceleradores Tenstorrent Blackhole, con un consumo medido de 61,8 W a un solo chip y un rendimiento de 132,84 tokens/s en decodificación con contexto de 4 096 tokens. El modelo está orientado a generación de texto y soporta seis idiomas: inglés, español, francés, alemán, japonés e italiano.

El proyecto es una iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc., y se distribuye bajo la NVIDIA Nemotron Open Model License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con capas Mamba-2 y atención; el detalle exacto del modelo base no está disponible en la información proporcionada |
| Parametros totales | 30 000 millones (30B, según nomenclatura del modelo base) |
| Parametros activos | 3 000 millones (3B, según nomenclatura del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` en entrada de Mamba-2 y en up/down de expertos enrutados y compartidos; `bfloat8_b` en atención y salida de Mamba-2; resto en `bf16`/`fp32` |
| Idiomas soportados | Inglés, español, francés, alemán, japonés, italiano |
| Licencia | NVIDIA Nemotron Open Model License (código auxiliar bajo Apache 2.0) |
| Formato de pesos | safetensors, empaquetados en la carpeta `bfp4-packed/` (19,006 GB) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura híbrida de mezcla de expertos que combina capas Mamba-2 (state space model) con capas de atención. La cuantización aplicada por Xylolabs es selectiva por tipo de capa: los tensores de entrada de Mamba-2 y las proyecciones up/down de los expertos enrutados y compartidos se cuantizan a `bfloat4_b`, mientras que las capas de atención y la salida de Mamba-2 se mantienen en `bfloat8_b`, y el resto de tensores permanecen en `bf16` o `fp32`. Esta estrategia de precisión mixta busca preservar la calidad de las capas más sensibles.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La métrica de calidad publicada para la cuantización es una divergencia KL media de 0,0543, calculada sobre 8 188 posiciones de texto plano en inglés y coreano (WikiText-2 y Wikipedia en coreano). La verificación en hardware reporta un PCC por capa de 0,999989 y una paridad greedy de 31/32.

## Capacidades

- Generación de texto en seis idiomas (inglés, español, francés, alemán, japonés, italiano).
- Razonamiento y respuesta a preguntas en texto plano, según la evaluación de divergencia KL sobre WikiText-2 y Wikipedia.
- Ejecución optimizada en hardware Tenstorrent Tensix mediante `tt-metal`, `ttnn` y `tt-forge`.
- Decodificación trazada con kernels optimizados (`--kernels`) en el runner `tensix-runner`.
- Soporte de paralelismo de tensor (TP2 y TP4) para escalar en múltiples chips Blackhole.
- No se ha documentado en la información disponible soporte de tool calling, function calling, agentes, modo de razonamiento extendido, visión ni audio.

## Casos de uso

- Inferencia de bajo consumo en edge: el modelo se ejecuta en un solo chip Blackhole p300c con 61,8 W de consumo y 0,459 J/token, lo que lo hace adecuado para despliegues donde la eficiencia energética es crítica.
- Servicio de generación de texto en inglés y español: el modelo cubre ambos idiomas y puede atender tareas de redacción, resumen y respuesta a preguntas en entornos con hardware Tenstorrent.
- Escalado horizontal con TP2: en configuraciones de dos chips se alcanzan 185,60 tokens/s en decodificación con contexto de 4 096 tokens, útil para servir cargas concurrentes moderadas.
- Evaluación de cuantización BFP: la carpeta `bfp4-packed/` y la métrica KL publicada permiten a investigadores comparar el impacto de la cuantización en bloque frente al modelo BF16 original.
- Prototipado en TT-QuietBox 2: el runner `tensix-runner` permite lanzar consultas directamente desde línea de comandos, adecuado para pruebas de concepto y validación de pipelines.
- Investigación en arquitecturas híbridas Mamba-2 + atención: al preservar las capas de atención en `bfloat8_b` y las de Mamba-2 en `bfloat4_b`, el modelo sirve como banco de pruebas para estudiar sensibilidad por tipo de capa.
- Despliegue multilingüe en mercados europeos y japonés: los seis idiomas soportados cubren casos de atención al cliente y generación de contenido en esos mercados.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados, `ttnn 0.83.0`):

| Configuración | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 365 | 132,84 | 130,04 | 61,8 | 0,459 |
| bfp4-packed | 2 (TP2) | No disponible | 185,60 | 182,76 | 111,1 | 0,599 |
| bfp4-packed | 4 (TP4) | No disponible | 127,17 | 127,11 | 177,8 | 1,398 |

Métricas de calidad de la cuantización:

| Métrica | Valor |
|---|---|
| Divergencia KL media | 0,0543 (8 188 posiciones, WikiText-2 y Wikipedia en coreano) |
| PCC por capa | 0,999989 |
| Paridad greedy | 31/32 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria: el repositorio empaquetado ocupa 19,006 GB; no se dispone de estimación de VRAM para GPU convencional.
- Hardware objetivo: Tenstorrent Blackhole p300c, en configuraciones de 1, 2 (TP2) y 4 (TP4) chips.
- No está diseñado para GPU NVIDIA, AMD ni Apple Silicon; el formato BFP y las dependencias `tt-metal`/`ttnn` son específicos de Tenstorrent.
- Despliegue: mediante `tensix-runner` (repositorio `XylolabsInc/tensix-runner`) y descarga con `hf download` incluyendo la carpeta `bfp4-packed/*`.
- Throughput medido: 132,84 tok/s en decodificación con un chip; 185,60 tok/s con TP2; 127,17 tok/s con TP4.
- Prefill (pp512): 365 tok/s con un chip.
- Latencia y throughput en otras plataformas: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tensix-BFP4-Attn8-MambaOut8 | 30B totales / 3B activos | No disponible | Tenstorrent Blackhole | NVIDIA Nemotron Open Model License | Hugging Face (58 descargas) |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B totales / 3B activos | No disponible | GPU convencional (BF16) | NVIDIA Nemotron Open Model License | Hugging Face (modelo base) |
| Otras cuantizaciones del mismo modelo base (GGUF, AWQ, GPTQ) | 30B totales / 3B activos | No disponible | GPU convencional | Según el autor de cada cuantización | No disponible en la información proporcionada |

La comparativa con modelos de otros fabricantes del mismo tamaño no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP introduce una divergencia KL media de 0,0543 respecto al modelo BF16; no es una réplica exacta del original.
- La paridad greedy es de 31/32, lo que implica que aproximadamente un 3 % de las generaciones pueden diferir del modelo base.
- La evaluación de calidad se ha realizado sobre texto plano en inglés y coreano; no hay datos de evaluación en español, francés, alemán, japonés ni italiano.
- El modelo está restringido al hardware Tenstorrent Tensix; no es ejecutable en GPU convencional sin reconversión.
- La licencia NVIDIA Nemotron Open Model License impone condiciones adicionales al uso comercial; es necesario revisar el archivo `LICENSE` antes de desplegar en producción.
- El proyecto es comunitario e independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.
- No se dispone de información sobre sesgos, riesgo de alucinación ni longitud de contexto máxima.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- El rendimiento con TP4 (127,17 tok/s) es inferior al de un solo chip (132,84 tok/s), por lo que el escalado no es lineal y el consumo energético por token aumenta.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tensix-BFP4-Attn8-MambaOut8
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Runner: https://github.com/XylolabsInc/tensix-runner
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3-nano-30b-a3b-tenstorrent-tensix/
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla completa de benchmarks: `BENCHMARKS.md` (en el repositorio de Hugging Face)
