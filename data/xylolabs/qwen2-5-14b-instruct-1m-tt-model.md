# Xylolabs/Qwen2.5-14B-Instruct-1M-tt-model

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-1M-tt-model es un bundle de despliegue para ejecutar Qwen/Qwen2.5-14B-Instruct-1M sobre hardware Tenstorrent Blackhole, en concreto una chip P150 (o dos chips en configuración p300). Lo desarrolla Xylolabs como proyecto comunitario independiente, sin afiliación con Tenstorrent Inc. El paquete no contiene un modelo nuevo: empaqueta scripts, manifiesto y configuración para servir el modelo base de Qwen mediante un servidor HTTP compatible con OpenAI.

El problema que resuelve es la puesta en marcha de un LLM de 14.000 millones de parámetros y contexto nominal de 1M tokens sobre aceleradores Blackhole con pesos cuantizados en bfp4-packed (13,76 GB), usando tensix-runner, tensix-kernels, ttnn 0.83.0 y tt-model-manager. Es relevante para quienes evalúan alternativas no GPU a la inferencia local de modelos instructivos de tamaño medio.

El bundle apunta a Linux x86_64 con TT-KMD >= 2.11 y, según la model card, un servidor de una sola petición simultánea con `max_num_seqs = 1` y `max_model_len = 4224`, muy por debajo del contexto de 1M que sugiere el nombre del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-14B-Instruct-1M); empaquetado para ejecución en Tensix/Blackhole con ttnn |
| Parametros totales | 14.000 millones (modelo base Qwen2.5-14B-Instruct-1M); tamaño de pesos bfp4-packed: 13,76 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1M tokens en el modelo base; el servidor del bundle limita a `max_model_len = 4224` |
| Tipos de cuantizacion | bfp4-packed (formato propietario de tensores para Tensix) |
| Idiomas soportados | No disponible en la model card del bundle (el modelo base Qwen2.5 soporta múltiples idiomas) |
| Licencia | Apache-2.0 (scripts y manifiesto Apache-2.0; pesos sujetos a la licencia del modelo base Qwen/Qwen2.5-14B-Instruct-1M, también Apache-2.0) |
| Formato de pesos | Directorio `bfp4-packed/` descargado desde Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix (commit `af368a88c74d`); no es safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El bundle no entrena un modelo propio: reutiliza Qwen2.5-14B-Instruct-1M, un transformer decoder-only de 14.000 millones de parámetros, y lo adapta para su ejecución sobre Blackhole. La implementación se apoya en tensix-runner y tensix-kernels (commits fijados en `install.sh`) sobre ttnn 0.83.0, con pesos preempaquetados en bfp4-packed y un servidor HTTP compatible con la API de OpenAI.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni si el modelo base empleó RLHF o DPO en la model card del bundle; estos datos corresponden al modelo original Qwen2.5-14B-Instruct-1M y no aparecen aquí. Como innovación técnica del bundle cabe destacar la compilación de kernels TT-NN por longitud de prompt en `.tt-cache` en el primer arranque, lo que permite amortizar el coste en ejecuciones posteriores.

## Capacidades

- Generación de texto en inglés y otros idiomas heredados del modelo base Qwen2.5-14B-Instruct-1M (la model card del bundle no detalla el listado de idiomas).
- Razonamiento, código y matemáticas inherentes a un modelo instructivo de 14B de base.
- Soporte de tool calling: el bundle incluye el comando `tt-model check --tools`, que ejercita la capacidad de llamadas a herramientas.
- Despliegue como servidor HTTP compatible con OpenAI, apto para integración en clientes que usen esa API.
- Ejecución sobre hardware Tenstorrent Blackhole (P150 o p300) sin depender de GPUs NVIDIA.
- Ventana efectiva de 4.224 tokens en la puesta en marcha actual (`max_model_len = 4224`), inferior al millón nominal del modelo base.

## Casos de uso

- Evaluación de hardware Blackhole: probar el rendimiento real de un LLM de 14B sobre un chips Tenstorrent antes de comprometerse con una infraestructura, usando `tt-model serve` y el endpoint compatible con OpenAI.
- Laboratorio de inferencia local sin GPU NVIDIA: equipos con QuietBox 2 o una tarjeta Blackhole P150 pueden servir un modelo instructivo de 14B cuantizado a bfp4 en un entorno arequitectura Tenstorrent.
- Prototipado de herramientas (tool calling): validar la integración de un agente en cliente usando `tt-model check --tools` y el endpoint OpenAI-compatible, antes de pasar a producción.
- Benchmarking de eficiencia energética: con 78,1 W medidos en el perfil p150 y 2,749 J/token, este bundle permite medir coste energético por token en un escenario reproducible (ISL 512, OSL 128, 1 usuario).
- Aplicaciones monolíticas con una sola sesión secuencial, como asistentes de línea de comandos o resúmenes de documentos cortos (< 4.000 tokens), donde `max_num_seqs = 1` no es limitante.
- Comparativa de cuantización bfp4 frente a formatos tradicionales: los pesos `bfp4-packed/` sirven como referencia para medir la pérdida frente al modelo base (la model card remite a divergencia KL y precisión de verificación en el repositorio de pesos).
- Investigación sobre kernels Tensix: el código de tensix-runner y tensix-kernels, con commits fijados, permite reproducir experimentos de compilación de kernels TT-NN por longitud de prompt.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la model card son los del bundle (no hay benchmarks de calidad tipo MMLU o HumanEval):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 236,5 | 2.164,6 | 27,75 | 78,1 | 2,749 | 1 chip, bfp4-packed (d4096: 25,73) |
| p300 | 512 | 128 | 1 | 297,2 | 1.722,5 | 36,61 | no disponible | no disponible | 2 chips, bfp4-packed (d4096: 33,21) |

Medidas realizadas sobre QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Acelerador Tenstorrent Blackhole: 1 chip P150 (perfil p150) o 2 chips (perfil p300); el bundle no está orientado a GPUs.
- Memoria: pesos bfp4-packed de 13,76 GB; requisitos adicionales de memoria del dispositivo no detallados en la model card.
- Entorno: Linux x86_64, TT-KMD >= 2.11, `tt-model-manager` y SFPI 7.96.0 (este último se instala automáticamente en el entorno virtual del bundle si hace falta).
- Software: ttnn 0.83.0, tensix-runner y tensix-kernels con commits fijados en `install.sh`.
- Despliegue: mediante tt-model-manager (`tt-model pull` con `--with-weights`, `tt-model serve --port 20000`, `tt-model check`, `tt-model stop`), con servidor HTTP compatible con OpenAI.
- No cabe en GPUs de consumo (RTX 4090, etc.): el formato bfp4-packed es específico de la arquitectura Tensix.
- Latencia y throughput: TTFT de 236,5 ms en p150 y 297,2 ms en p300 para ISL 512/OSL 128 con un usuario; generación de 27,75 tok/s en p150 y 36,61 tok/s en p300.
- Restricción importante: el primer arranque compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que introduce una espera inicial no cuantificada en la model card.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad para comparar directamente con otros modelos; se ofrece una comparación estructural frente a alternativas de la misma familia de tamaño y de hardware.

| Modelo | Parámetros | Contexto efectivo en despliegue | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-1M-tt-model | 14B | 4.224 tokens (`max_model_len`) | bfp4-packed | Apache-2.0 | Blackhole P150 / p300 |
| Qwen/Qwen2.5-14B-Instruct-1M | 14B | 1M tokens (según model card del base) | safetensors (bf16/fp16) | Apache-2.0 | GPU NVIDIA/AMD |
| Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix | 14B | no disponible | bfp4-packed | Apache-2.0 | Blackhole (repositorio de pesos) |

La diferencia clave frente al modelo base no es la calidad, sino el soporte de hardware y la ventana efectiva: el bundle restringe el despliegue a 4.224 tokens y a una única sesión concurrente, mientras que el base está pensado para contextos de 1M sobre GPU.

## Limitaciones y advertencias

- Servidor de una sola petición concurrente (`max_num_seqs = 1`): no apto para cargas multi-usuario sin encolar previamente.
- Ventana efectiva limitada a 4.224 tokens en la configuración servida, pese a que el modelo base tenga 1M; no asumir contextos largos en este despliegue.
- Hardware muy específico: requiere Blackhole P150/p300, TT-KMD >= 2.11 y Linux x86_64; no hay soporte documentado para GPU ni otros entornos.
- Primer arranque lento por compilación de kernels TT-NN por longitud de prompt en `.tt-cache`; hay que reservar tiempo en despliegues automatizados.
- Riesgo de alucinación inherente a un modelo instructivo de 14B y de la cuantización bfp4-packed, que introduce pérdida respecto a bf16/fp16; la model card no cuantifica esa pérdida en el bundle, solo remite al repositorio de pesos.
- Sesgos: la model card no documenta sesgos; corresponden al modelo base Qwen/Qwen2.5-14B-Instruct-1M.
- Idiomas: no hay listado en la model card del bundle; debe consultarse la del modelo base antes de asumir cobertura multilingüe.
- Licencia: pesos bajo Apache-2.0 (heredada del modelo base) y scripts/manifiesto Apache-2.0; el proyecto es comunitario y no está respaldado por Tenstorrent Inc., cuyas marcas (Tenstorrent, Tensix, Blackhole, Wormhole) no deben usarse de forma que sugiera patrocinio.
- Fecha de creación 21/12/2026 con 0 descargas y 0 likes: sin validación de la comunidad ni histórico de incidencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Pesos Tenstorrent Tensix del mismo modelo: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio de cuantización bfp4 (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
