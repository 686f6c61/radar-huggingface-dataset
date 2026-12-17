# Xylolabs/Mistral-7B-Instruct-v0.3-Tensix-BFP8

## Resumen

Mistral-7B-Instruct-v0.3-Tensix-BFP8 es una cuantización en bloque de punto flotante (block floating point) del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, publicada por Xylolabs y empaquetada específicamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El objetivo no es otro que ofrecer una versión del modelo base con pesos comprimidos en formato `bfloat8_b` (y una variante alternativa en `bfloat4_b`) que pueda ejecutarse directamente sobre aceleradores Tensix mediante el stack `tt-metal`/`ttnn`, reduciendo el espacio de pesos de 7,956 GB empaquetados en la variante BFP8 frente a un BF16 completo.

El modelo conserva la arquitectura y el comportamiento del Mistral-7B-Instruct-v0.3 original: transformer denso de aproximadamente 7.000 millones de parámetros, ventana de contexto de 32.000 tokens, licencia Apache 2.0 y soporte de plantilla de chat instructiva. La cuantización afecta únicamente a las capas de atención y MLP (en `bfloat8_b`), manteniendo el resto en `bf16`, con una divergencia media KL de 0,00070 respecto al modelo BF16, lo que indica una degradación muy baja de la distribución de salida.

Es relevante ahora porque el ecosistema de inferencia sobre NPU de Tenstorrent está madurando (TT-NN 0.83.0, tensix-runner, tensix-kernels) y este tipo de paquetes permite desplegar modelos de 7B en hardware de bajo consumo (una placa Blackhole p300c con límite de 180 W) con throughput de decodificación de 43-54 tok/s en un solo chip y más de 125 tok/s con dos chips en tensor parallel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-7B-Instruct-v0.3) |
| Parametros totales | Aproximadamente 7.000 millones (modelo base; no verificado en este repo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.000 tokens (heredada del modelo base Mistral-7B-Instruct-v0.3) |
| Tipos de cuantizacion | Block floating point: `bfloat8_b` en atención y MLP (variante BFP8); `bfloat4_b` en atención y MLP (variante BFP4); resto en `bf16` |
| Idiomas soportados | No disponible en la información proporcionada (el modelo base soporta principalmente inglés y varios idiomas europeos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (carpetas `bfp8-packed/` y `bfp4-packed/`); convertible a BF16 mediante `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Mistral-7B-Instruct-v0.3: un transformer decoder-only denso con atención de ventana deslizante y RoPE, entrenado por Mistral AI y posteriormente ajustado con instrucciones. Xylolabs no reentrena el modelo; aplica una cuantización post-entrenamiento en formato block floating point sobre las capas de atención y MLP, dejando el resto de los tensores en `bf16`. El empaquetado resultante se organiza en tiles Tensix que coinciden con el layout de memoria de las NPU Wormhole y Blackhole.

La cuantización se evalúa con una métrica de divergencia KL media sobre 16.288 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano, en formato plano y con plantilla de chat). La variante BFP8 alcanza una KL media de 0,00070 frente a BF16, mientras que la BFP4 sube a 0,03221. En pruebas de generación greedy de 32 tokens, la variante BFP8 en un chip coincide 32/32 con `transformers`, y la BFP4 en dos chips también 32/32 (en un chip, 31+1/32). La correlación PCC por capa se mantiene en 0,999987 o superior.

## Capacidades

- Generación de texto en inglés y otros idiomas europeos (heredadas del modelo base Mistral-7B-Instruct-v0.3).
- Razonamiento de propósito general y respuesta a instrucciones mediante plantilla de chat.
- Generación de código y matemáticas básicas, con el nivel típico de un modelo de 7B.
- Soporte de tool calling y function calling (heredado del modelo base v0.3, que añadió esta capacidad).
- Capacidades multilingües limitadas al conjunto de idiomas del modelo base.
- Ejecución optimizada sobre NPU Tensix (Wormhole y Blackhole) mediante `tensix-runner` y `tensix-kernels`.
- No incluye visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Inferencia de bajo consumo en edge: desplegar un modelo de 7B en una placa Blackhole p300c con límite de 180 W, obteniendo 43-54 tok/s de decodificación sostenida en un solo chip con la variante BFP8 y 82 tok/s con BFP4, adecuado para entornos donde la eficiencia energética es crítica (0,995-1,605 J/tok).
- Servicio de chat multi-turno con contexto largo: la ventana de 32.000 tokens permite gestionar conversaciones extensas o documentos largos en un asistente de atención al cliente o de soporte interno, con la fidelidad de la variante BFP8 (KL 0,00070).
- Escalado horizontal con tensor parallel: usar dos o cuatro chips Blackhole en TP2/TP4 para alcanzar 125 tok/s de decodificación (tg128) y 5.706 tok/s de prefill (pp512) con dos chips, útil para servir a varios usuarios concurrentes en un nodo TT-QuietBox 2.
- Evaluación e investigación sobre NPU: comparar el comportamiento de BFP8 frente a BFP4 en tareas reales de generación, usando las métricas KL y PCC por capa como referencia para calibrar futuras cuantizaciones.
- Prototipado de pipelines de agentes con tool calling: aprovechar el soporte de function calling del modelo base v0.3 para construir agentes que consulten APIs o ejecuten herramientas, ejecutándose íntegramente en hardware Tenstorrent sin GPU.
- Generación de código en entornos con restricciones de memoria: la variante BFP8 empaquetada ocupa 7,956 GB (frente a los aproximadamente 14-15 GB de un BF16), lo que facilita su carga en memoria de NPU con margen para el KV cache de contexto largo.
- Benchmarking de kernels y compiladores: usar el modelo como carga de trabajo de referencia para validar versiones de TT-NN, tensix-kernels y tensix-runner, ya que el repositorio documenta hashes concretos de cada componente.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole (TT-QuietBox 2), batch 1, decodificación trazada en modo plano (MTP desactivado), con `tensix-runner` y `tensix-kernels` sobre TT-NN 0.83.0:

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.276,13 | 72,07 | 69,33 | 82,47 | 82,0 | 0,995 |
| `bfp8-packed/` | 1 | 2.160,43 | 43,47 | 38,73 | 53,81 | 86,3 | 1,605 |
| `bfp4-packed/` | 2 | 5.706,69 | 125,54 | 108,36 | 133,62 | 149,3 | 1,118 |
| `bfp4-packed/` | 4 | 8.029,99 | 124,11 | 119,51 | 126,84 | 208,0 | 1,640 |

Fidelidad respecto a BF16:

| Carpeta | Formato | Tamaño empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | Atención y MLP en `bfloat4_b`, resto `bf16` | 4,466 | 0,03221 |
| `bfp8-packed/` | Atención y MLP en `bfloat8_b`, resto `bf16` | 7,956 | 0,00070 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM equivalente en NPU: 7,956 GB empaquetados para la variante BFP8 y 4,466 GB para la BFP4, más el espacio de KV cache para el contexto deseado (hasta 32.000 tokens).
- GPU recomendadas: no aplica; el paquete está pensado para NPU Tensix de Tenstorrent (Wormhole y Blackhole). No se documenta ejecución en GPU NVIDIA/AMD con estos pesos empaquetados.
- Hardware objetivo: una o varias placas Blackhole p300c (límite de 180 W por placa); el repositorio cita TT-QuietBox 2 como plataforma de referencia.
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; conversión a BF16 mediante `python -m tensix_bfp.packed unpack` de `tensix-bfp-gptq` para su uso con `transformers` u otros runners.
- Latencia y throughput: ver la tabla de benchmarks; en un chip, 43,47 tok/s (BFP8) o 72,07 tok/s (BFP4) en tg128; en dos chips en TP2, 125,54 tok/s con BFP4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Rendimiento |
|---|---:|---:|---|---|---|
| Mistral-7B-Instruct-v0.3-Tensix-BFP8 (este) | ~7B | 32.000 | Apache 2.0 | NPU Tensix (Wormhole/Blackhole) | 43,47 tok/s tg128 en 1 chip; KL 0,00070 vs BF16 |
| Mistral-7B-Instruct-v0.3-Tensix-BFP4 (misma familia) | ~7B | 32.000 | Apache 2.0 | NPU Tensix | 72,07 tok/s tg128 en 1 chip; KL 0,03221 vs BF16 |
| mistralai/Mistral-7B-Instruct-v0.3 (base sin cuantizar) | ~7B | 32.000 | Apache 2.0 | GPU/NPU genérica | Depende del runtime; referencia de fidelidad |
| Mistral-7B-Instruct-v0.3 en GGUF (p. ej. Q4_K_M) | ~7B | 32.000 | Apache 2.0 | CPU/GPU con llama.cpp | No comparable directamente; orientado a CPU y GPU consumer |

## Limitaciones y advertencias

- El paquete está orientado exclusivamente a NPU Tensix; no es un formato estándar de `transformers` ni GGUF, por lo que requiere el stack de Tenstorrent o desempaquetado previo a BF16.
- La variante BFP4 introduce una divergencia KL de 0,03221 frente a BF16, notablemente mayor que la BFP8 (0,00070); para tareas sensibles a la fidelidad conviene usar BFP8.
- El modelo base Mistral-7B-Instruct-v0.3 tiene sesgos conocidos de su corpus de entrenamiento y riesgo de alucinación típico de un modelo de 7B; la cuantización no corrige estos problemas.
- La evaluación de fidelidad se limita a 16.288 posiciones en inglés y coreano; el comportamiento en otros idiomas o dominios no está documentado.
- El repositorio tiene 103 descargas y 0 likes, y la model card menciona un nombre de repo (`Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix`) distinto del ID publicado; conviene verificar las rutas de descarga antes de integrarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria no afiliada a Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- El rendimiento medido depende de versiones concretas de `tensix-runner`, `tensix-kernels` y TT-NN 0.83.0; cambios de versión pueden alterar los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tensix-BFP8
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md (referenciado en la model card): ./BENCHMARKS.md dentro del repositorio de Hugging Face
