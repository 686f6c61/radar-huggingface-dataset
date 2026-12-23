# Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4

## Resumen

Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4 es un empaquetado de pesos cuantizados en formato block floating point (BFP) del modelo Mistral AI Ministral-3-14B-Instruct-2512-BF16, publicado por Xylolabs y optimizado para la ejecución en NPUs de Tenstorrent (arquitectura Tensix, chips Wormhole y Blackhole). No es un modelo entrenado desde cero, sino una conversión de cuantización post-entrenamiento (GPTQ sobre bloques BFP) que mantiene el decodificador de texto en BF16 para el resto de capas y comprime atención y MLP a `bfloat8_b` o `bfloat4_b`.

El paquete incluye dos variantes: `text-bfp4-packed/` (MLP en `bfloat4_b`, atención en `bfloat8_b`, resto en BF16, 10,593 GB empaquetados, KL media de 0,01849) y `text-bfp8-packed/` (atención y MLP en `bfloat8_b`, resto en BF16, 15,627 GB, KL media de 0,00046). La KL se mide sobre 12.104 posiciones de inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como dentro de la plantilla de chat.

Es relevante porque demuestra una ruta práctica para servir un modelo de 14B parámetros en hardware NPU de Tenstorrent con cuantización de bloque de 4 y 8 bits, con resultados medidos de throughput y consumo energético en Blackhole p300c (hasta 4.238 tok/s de prefill y 28,86 tok/s de decodificación con 4 chips), y con licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (decodificador de texto del modelo base Ministral-3-14B-Instruct-2512; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere tamano de pesos ni VRAM a partir de el) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (MLP en variante BFP4), `bfloat8_b` (atencion y MLP en variante BFP8), BF16 para el resto de capas |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | apache-2.0 (con la restriccion adicional del modelo base sobre no infringir derechos de terceros) |
| Formato de pesos | safetensors empaquetados para Tensix (`text-bfp4-packed/`, `text-bfp8-packed/`); descompresion a BF16 mediante `python -m tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del decodificador de texto de `mistralai/Ministral-3-14B-Instruct-2512-BF16`. La cuantizacion se aplica por bloques en formato block floating point (BFP), con precisión `bfloat4_b` o `bfloat8_b` según la variante y la capa: en la variante BFP4 las capas MLP usan 4 bits de bloque y la atención 8 bits; en la variante BFP8 tanto atención como MLP usan 8 bits. El resto de capas permanece en BF16. Los pesos se empaquetan para su carga directa en la arquitectura Tensix de Tenstorrent mediante `tt-metal`, `ttnn` y `tt-forge`.

No se proporcionan datos sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información disponible. La innovación técnica destacable es el propio pipeline de cuantización BFP con GPTQ y el empaquetado específico para NPUs Tensix, junto con el runner `tensix-runner` (v0.2.0 o superior) que permite ejecutar el modelo en Wormhole y Blackhole. Las métricas de fidelidad se reportan como KL media frente a la referencia FP32 (0,01849 para BFP4 y 0,00046 para BFP8 sobre 12.104 posiciones de inglés y coreano).

## Capacidades

- Generación de texto en 11 idiomas: inglés, francés, español, alemán, italiano, portugués, neerlandés, chino, japonés, coreano y árabe.
- Razonamiento y generación de código y matemáticas heredados del modelo base Instruct (no se detallan capacidades específicas en la información proporcionada).
- Ejecución en NPUs Tenstorrent Wormhole y Blackhole mediante `tensix-runner`, con soporte de tensor parallelism (TP4 con `FABRIC_1D_RING`).
- Decodificación trazada (plain traced decode) con MTP desactivado en las mediciones reportadas.
- No se menciona soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información proporcionada.

## Casos de uso

- Servicio de generación de texto en infraestructura Tenstorrent: desplegar el modelo en chips Blackhole p300c o Wormhole usando `tensix-runner` para obtener decodificación de 20-29 tok/s por instancia con consumo de 70-203 W según el número de chips, adecuado para entornos con restricciones energéticas.
- Asistentes multilingües en producción: el modelo cubre 11 idiomas (incluidos español, francés, alemán, árabe y coreano), lo que permite atender consultas multilingües con un único checkpoint cuantizado.
- Despliegue con presupuesto de memoria ajustado: la variante `text-bfp4-packed/` ocupa 10,593 GB empaquetados frente a los 15,627 GB de BFP8, lo que facilita ejecutar el modelo en configuraciones de un solo chip o con menos memoria disponible.
- Evaluación de fidelidad de cuantización: usar la variante BFP8 (KL 0,00046) cuando se requiere máxima fidelidad respecto al BF16 original y la BFP4 (KL 0,01849) cuando prima el ahorro de memoria.
- Investigación en cuantización BFP: el paquete y las herramientas `tensix-bfp-gptq` permiten reproducir el pipeline de cuantización y comparar variantes sobre el mismo modelo base.
- Integración en pipelines de inferencia con `transformers`: el repo declara la librería `transformers` y formato safetensors, lo que permite cargar los pesos desempaquetados a BF16 para pruebas fuera de Tenstorrent.
- Benchmarking de hardware NPU: las métricas publicadas (pp512, tg128 con d=0 y d=4096, potencia y energía por token) sirven para comparar configuraciones de 1, 2 y 4 chips en Blackhole.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, `ttnn 0.83.0`, `tensix-runner` del 2026-12-19). Cada fila coincide con la referencia FP32 en 32/32 pasos greedy (`min layer PCC >= 0.999968`).

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `text-bfp8-packed/` | 1 | 3.173,27 | 20,77 | 19,78 | 20,66 | 70,6 | 3,420 |
| `text-bfp8-packed/` | 2 | 3.929,34 | 25,03 | 23,65 | 24,90 | 120,2 | 4,826 |
| `text-bfp8-packed/` | 4 | 4.211,81 | 28,72 | 26,89 | 28,55 | 203,3 | 7,123 |
| `text-bfp4-packed/` | 1 | 3.179,01 | 23,32 | 22,07 | 23,23 | 74,8 | 3,222 |
| `text-bfp4-packed/` | 2 | 3.955,53 | 25,42 | 24,00 | 25,27 | 117,9 | 4,665 |
| `text-bfp4-packed/` | 4 | 4.238,19 | 28,86 | 27,01 | 28,67 | 200,6 | 6,997 |

Fidelidad frente a FP32: KL media de 0,01849 para `text-bfp4-packed/` y 0,00046 para `text-bfp8-packed/`, sobre 12.104 posiciones de inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole (chips p300c de 180 W TDP en las mediciones).
- VRAM: no disponible. El tamaño empaquetado es de 10,593 GB (BFP4) y 15,627 GB (BFP8), pero no se especifica el requisito de memoria del dispositivo Tensix.
- GPU: no aplica; el paquete está orientado a NPUs Tensix, no a GPU convencionales. No se indica compatibilidad con CUDA.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole (TP4 con `FABRIC_1D_RING`).
- Despliegue: `tensix-runner` v0.2.0 o superior (`tensix-runner run <carpeta> "<prompt>" --chips N`); descompresión a BF16 con `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq`.
- Latencia y throughput: ver tabla de benchmarks (pp512 entre 3.173 y 4.238 tok/s; tg128 entre 20,77 y 28,86 tok/s; energía entre 3,222 y 7,123 J/tok).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4 (este) | No disponible (base 14B) | No disponible | KL 0,01849 (BFP4) / 0,00046 (BFP8); 20,77-28,86 tok/s en Blackhole | Apache 2.0 | Hugging Face (43 descargas) |
| `mistralai/Ministral-3-14B-Instruct-2512-BF16` (modelo base) | 14B (según nombre) | No disponible | Referencia BF16 | Apache 2.0 | Hugging Face |
| `text-bfp8-packed/` (variante del mismo repo) | Igual que el modelo base | No disponible | KL 0,00046; 20,77-28,72 tok/s | Apache 2.0 | Incluida en el repo |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una degradación medible (KL 0,01849 frente a 0,00046 en BFP8); para tareas sensibles a la fidelidad conviene usar la variante BFP8.
- El paquete está diseñado para NPUs Tenstorrent; no se indica soporte para GPU NVIDIA/AMD ni para llama.cpp, vLLM u Ollama.
- Requiere `tensix-runner` v0.2.0 o superior y, para descomprimir, las herramientas de `tensix-bfp-gptq`.
- El recuento de parámetros del repo no está verificado; no deben inferirse requisitos de VRAM a partir de él.
- La licencia Apache 2.0 hereda la restricción del modelo base: no usar el modelo de forma que infrinja, se apropie indebidamente o vulnere derechos de terceros, incluidos derechos de propiedad intelectual.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No se detallan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto o idioma específicas en la información proporcionada.
- El modelo es solo el decodificador de texto; no se mencionan capacidades de visión u otras modalidades.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/ministral-3-14b-instruct-2512-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramientas de cuantización BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
