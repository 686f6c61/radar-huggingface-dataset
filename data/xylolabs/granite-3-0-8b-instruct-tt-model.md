# Xylolabs/granite-3.0-8b-instruct-tt-model

## Resumen

Xylolabs/granite-3.0-8b-instruct-tt-model es un bundle de despliegue que permite ejecutar el modelo ibm-granite/granite-3.0-8b-instruct sobre aceleradores Tenstorrent Blackhole `P150` (un chip) mediante el servidor HTTP compatible con OpenAI de `tensix-runner` y la pila `ttnn==0.83.0`. Lo desarrolla Xylolabs y se publica como proyecto comunitario independiente, sin afiliación con Tenstorrent Inc. Su funcionamiento se apoya en los pesos cuantizados a bfp8-packed (9,28 GB) alojados en el repositorio Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix.

El objetivo es llevar un modelo instructivo de 8 mil millones de parámetros y contexto de 4.096 tokens a silicio no-GPU de bajo consumo (68 W medidos en `P150`), ofreciendo una API compatible con OpenAI para integrarlo en aplicaciones existentes. La versión actual (30 de diciembre de 2026) mantiene las llamadas a herramientas con tipos de argumento correctos y oculta las cadenas de parada en modo streaming.

Su relevancia radica en ser una alternativa de inferencia en hardware dedicado con una licencia permisiva (Apache-2.0) tanto en scripts como en pesos, y con cifras de rendimiento publicadas: 4.314,4 tokens/s de prefilling y 28,62 tokens/s de generación en `P150` con ISL 512 y OSL 128.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (según modelo base ibm-granite/granite-3.0-8b-instruct; el bundle no detalla más) |
| Parámetros totales | 8 mil millones (modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantización | bfp8-packed (cuantización Tenstorrent en bloques; pesos en 9,28 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | bfp8-packed (carpeta `bfp8-packed/`), servido vía `tt-model-manager` / `tensix-runner` |

## Arquitectura y entrenamiento

El bundle no entrena ningún modelo desde cero: redistribuye los pesos de ibm-granite/granite-3.0-8b-instruct en el formato bfp8-packed de Tenstorrent y añade scripts de instalación, manifiesto y configuración para `tt-model-manager`. La ejecución se hace con `tensix-runner` sobre la ruta estándar TT-NN (`ttnn==0.83.0`), con un servidor HTTP compatible con OpenAI limitado a `max_num_seqs = 1` y `max_model_len = 4096`.

El único elemento técnico propio del bundle es la cuantización a bfp8-packed: el repositorio menciona una comprobación mediante divergencia KL y precisión de respuestas (answer-check accuracy) documentada en el repositorio de pesos. No se indican datos de entrenamiento, número de tokens ni procedimientos de RLHF/DPO propios de este bundle.

## Capacidades

- Generación de texto con instrucciones, en base al modelo instructivo de Granite 3.0.
- Soporte de llamadas a herramientas (verificado con `tt-model check --tools`), con conservación de los tipos de argumento.
- Streaming de respuestas con ocultación de las cadenas de parada.
- Servidor HTTP compatible con OpenAI en el puerto indicado (por defecto 20000).
- Contexto de hasta 4.096 tokens.
- Sin capacidades de visión, audio ni modo de razonamiento extendido documentadas en la información disponible.

## Casos de uso

- Asistentes de texto en entornos con restricciones energéticas: con 68 W medidos en `P150` y 28,62 tokens/s de generación, cabe en despliegues de borde o en laboratorios con presupuesto térmico limitado.
- Prototipado de aplicaciones con API OpenAI: el servidor es compatible con OpenAI y permite cambiar el backend sin reescribir clientes, usando `max_model_len = 4096`.
- Automatización con agentes y herramientas: las llamadas a herramientas conservan los tipos de argumento, lo que resulta adecuado para pipelines que generan JSON estructurado.
- Investigación en inferencia no-GPU: permite medir TTFT, tokens por segundo y consumo en Blackhole frente a GPU, con perfiles documentados de 1, 2 y 4 chips (`p150`, `p300`, `p300x2`).
- Generación de resúmenes o respuestas sobre documentos breves (hasta 4.096 tokens): el prefilling de 4.314,4 tokens/s en `P150`reduce la latencia de entrada.
- Servicios internos de bajo tráfico concurrente: con `max_num_seqs = 1` solo es adecuado cuando se atiende una petición a la vez.

## Benchmarks y rendimiento

Rendimiento medido en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`) con ISL 512, OSL 128 y 1 usuario:

| Perfil | Chips | TTFT (ms) | Prefilling (tok/s) | Generación (tok/s) | Potencia (W) | J/tok |
|---|---:|---:|---:|---:|---:|---:|
| p150 | 1 | 118,7 | 4.314,4 | 28,62 | 68,0 | 2,372 |
| p300 | 2 | 96,4 | 5.310,0 | 30,80 | 100,6 | 3,296 |
| p300x2 | 4 | 98,3 | 5.207,0 | 33,51 | 182,5 | 5,492 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El repositorio de pesos referencia métricas de divergencia KL y precisión de respuestas.

## Requisitos de hardware

- Acelerador: Tenstorrent Blackhole `P150` (1 chip) mínimo; perfiles `p300` (2 chips) y `p300x2` (4 chips) para mayor rendimiento.
- Memoria: los pesos bfp8-packed ocupan 9,28 GB.
- Sistema: Linux x86_64, TT-KMD >= 2.11, `ttnn==0.83.0`.
- Compilación: la primera ejecución compila los kernels TT-NN; el arranque posterior tardó 48 segundos en 4 núcleos de un Ryzen 9 9950X.
- Despliegue: `tt-model pull` con `--with-weights`, `tt-model serve` y `tt-model check`; `install.sh` aprovisiona SFPI 7.96.0 si es necesario.
- Latencia y throughput: ver tabla de rendimiento (TTFT de 96,4 a 118,7 ms; generación de 28,62 a 33,51 tokens/s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Plataforma |
|---|---:|---:|---|---|---|
| Xylolabs/granite-3.0-8b-instruct-tt-model | 8B | 4.096 | bfp8-packed | Apache-2.0 | Blackhole `P150`+ |
| ibm-granite/granite-3.0-8b-instruct | 8B | 4.096 | safetensors | Apache-2.0 | GPU/CPU genéricos |
| Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix | 8B | 4.096 | bfp8-packed | Apache-2.0 | Blackhole |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Contexto reducido a 4.096 tokens; no apto para documentos largos sin troceado.
- Concurrencia limitada a una secuencia (`max_num_seqs = 1`), pensado para uso de un único usuario.
- Hardware muy específico (Blackhole `P150`, TT-KMD >= 2.11, Linux x86_64), con un proceso de compilación inicial de kernels TT-NN.
- Proyecto comunitario independiente: no está respaldado por Tenstorrent Inc., lo que implica soporte y mantenimiento no oficiales.
- Riesgo de alucinación no cuantificado en la documentación; el modelo base es un instructivo de 8B sin evaluación de seguridad detallada en este bundle.
- Sesgos e idiomas soportados: no disponibles en la información proporcionada.
- Licencia Apache-2.0 permisiva para uso comercial, pero el bundle solo incluye explícitamente licencia para scripts y manifiesto; los pesos heredan la del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-tt-model
- Pesos cuantizados: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Guía de ejecución: https://modelzoo.xylolabs.com/m/granite-3.0-8b-instruct-tt-model/
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
