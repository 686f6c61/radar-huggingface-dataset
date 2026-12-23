# Xylolabs/Qwen3.8-Flash-Next-Strata-tt-model

## Resumen

Qwen3.8-Flash-Next-Strata-tt-model es un bundle de despliegue publicado por Xylolabs que empaqueta el modelo base Qwen/Qwen3.8-Flash-Next (una arquitectura MoE de la familia Qwen) para ejecutarse sobre hardware Tenstorrent Blackhole, concretamente en configuraciones P300x2 con cuatro chips en anillo 1x4 (TT-QuietBox 2). No se trata de un modelo entrenado desde cero, sino de una adaptación cuantizada y empaquetada para el stack tt-strata / tensix-runner sobre ttnn 0.83.0, con un servidor HTTP compatible con la API de OpenAI.

El problema que resuelve es la puesta en marcha reproducible de un modelo MoE grande en aceleradores no-GPU: el repositorio incluye scripts de instalación con commits fijados, gestión de pesos mediante tt-model-manager y una tienda de pesos EP4 en NVMe de unos 242 GB. Es relevante porque demuestra inferencia de un MoE de la clase Qwen3.8-Flash-Next con paralelismo tensor y experto (TP4+EP4) fuera del ecosistema CUDA, con métricas de rendimiento publicadas.

La información disponible es limitada en cuanto a especificaciones del modelo base (parámetros, contexto nativo, idiomas); la model card se centra en el despliegue en Blackhole. Los datos que no aparecen se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) del modelo base Qwen/Qwen3.8-Flash-Next; bundle de despliegue para Tenstorrent Blackhole con TP4+EP4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4.224 tokens por defecto en el servidor incluido |
| Tipos de cuantizacion | no disponible (empaquetado EP4 Strata; el tag indica base_model_relation: quantized) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (pesos, heredada de Qwen/Qwen3.8-Flash-Next); scripts y servidor del bundle: Apache-2.0 |
| Formato de pesos | Tienda de pesos EP4 Strata en NVMe (~242 GB); los pesos se cargan desde Qwen/Qwen3.8-Flash-Next (revision 812d96e10a0d) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-Flash-Next, un modelo de lenguaje de tipo mixture of experts de la familia Qwen. Este repositorio no entrena nada: es un bundle de inferencia que ejecuta ese modelo sobre cuatro chips Tenstorrent Blackhole p300c en un anillo 1x4 (FABRIC_1D_RING) mediante tt-strata tensix-runner (fuente del 2026-12-13), tensix-runner y tensix-kernels, con ttnn 0.83.0. La paralelización es TP4+EP4 (tensor paralelo 4 y experto paralelo 4), con 25,39 GiB por chip en la configuración medida.

El flujo de puesta en marcha construye una tienda local de pesos EP4 Strata de aproximadamente 242 GB en NVMe a partir de los pesos originales, salvo que se proporcione un directorio `--store` ya existente. La carga en frío de pesos en la GDDR6 de los cuatro chips tarda unos 136 segundos una vez empaquetada la tienda. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en modo texto únicamente (sin visión ni audio).
- Servidor HTTP compatible con OpenAI, con soporte de tool calling verificado mediante `tt-model check --tools`.
- Razonamiento en varios pasos y uso como agente, siempre que se respete el límite de un usuario concurrente.
- Capacidades multilingües: no disponibles en la información publicada.
- Modo thinking: la información disponible no lo detalla; no se confirma ni se descarta.
- Decodificación trazada simple (plain traced decode) con MTP desactivado en las mediciones publicadas.

## Casos de uso

- Asistente de chat en local sobre hardware Tenstorrent: el bundle expone un servidor OpenAI-compatible en el puerto 20000 que puede consumirse desde cualquier cliente que hable ese protocolo, útil para entornos donde no se quiere depender de CUDA.
- Integración con agentes y tool calling: la comprobación `tt-model check --tools` confirma soporte de llamadas a herramientas, lo que permite conectar el modelo a funciones externas en flujos de automatización.
- Evaluación de hardware Blackhole: el perfil P300x2 con TP4+EP4 y las métricas publicadas (TTFT 1.151,2 ms, 444,76 tokens/s de prefill, 61,34 tokens/s de decodificación con ISL 512 y OSL 128) sirven para validar rendimiento real de un MoE en cuatro chips.
- Prototipado de pipelines de texto con contexto moderado: el límite por defecto de 4.224 tokens encaja en tareas de resumen, clasificación, extracción de entidades y generación de respuestas cortas.
- Banco de pruebas para desarrolladores de kernels: al fijar commits de tensix-runner y tensix-kernels y requerir ttnn 0.83.0, el bundle permite reproducir experimentos de inferencia MoE en Tenstorrent sin montar el stack desde cero.
- Despliegue en entornos de un solo usuario: con `max_num_seqs: 1`, es adecuado para estaciones de trabajo individuales o demos interactivas, no para servicios multiinquilino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Sí se publican métricas de rendimiento de inferencia en hardware Blackhole:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p300x2 | 512 | 128 | 1 | 1.151,2 | 444,76 | 61,34 | 196,4 | 3,202 | 4 chips TP4+EP4 d0; d4096: 60,07 tok/s; 25,39 GiB/chip |

Medido en TT-QuietBox 2 (4 x Blackhole p300c, 1x4 FABRIC_1D_RING, TDP de 125 W por chip), batch 1, decodificación trazada simple con MTP desactivado, ttnn 0.83.0, potencia sumada de los cuatro chips a 4 Hz.

## Requisitos de hardware

- Hardware obligatorio: 4 chips Tenstorrent Blackhole p300c en anillo 1x4 (TT-QuietBox 2 o 2 x P300x2). No funciona en GPU convencionales ni en CPU.
- Sistema: Linux x86_64, TT-KMD >= 2.11 y tt-model-manager; el script de instalación aprovisiona SFPI 7.96.0 en el venv del bundle si hace falta.
- Almacenamiento: unos 242 GB en NVMe para la tienda de pesos EP4 Strata.
- Memoria por chip: 25,39 GiB en la configuración medida.
- Carga en frío de pesos: aproximadamente 136 segundos tras empaquetar la tienda.
- Despliegue: tt-model-manager (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`); servidor HTTP compatible con OpenAI en el puerto configurado (ejemplo: 20000).
- Latencia y throughput: TTFT 1.151,2 ms con ISL 512, prefill 444,76 tok/s y decodificación 61,34 tok/s con un usuario y OSL 128.
- Consumo: 196,4 W totales en el perfil medido (4 chips a 125 W TDP nominal).

## Comparativa con modelos similares

No hay información suficiente para comparar con alternativas concretas: la model card no menciona otros modelos ni resultados de calidad. Como referencia estructural, el bundle ejecuta Qwen/Qwen3.8-Flash-Next, por lo que cualquier comparación de calidad debería hacerse contra ese modelo base y sus variantes de cuantización para otras plataformas, datos que no están disponibles aquí.

| Modelo | Parametros | Contexto | Licencia | Plataforma |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-Strata-tt-model | no disponible | 4.224 (por defecto en el servidor) | qwen-community-1.0 (pesos) / Apache-2.0 (bundle) | Tenstorrent Blackhole 4 chips |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | qwen-community-1.0 | GPU (no especificado) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere exactamente 4 chips Blackhole en anillo 1x4; no es portable a otras configuraciones de hardware.
- Texto únicamente; sin capacidades de visión ni audio.
- Un solo usuario concurrente (`max_num_seqs: 1`), lo que impide servir cargas multiinquilino.
- Contexto por defecto de 4.224 tokens, muy por debajo de los modelos actuales de ventana larga.
- La primera puesta en marcha construye una tienda de ~242 GB en NVMe; hay que prever espacio y tiempo.
- La carga en frío tarda unos 136 s, lo que afecta a arranques y reinicios.
- Licencia de pesos qwen-community-1.0: conviene revisar sus términos antes de uso comercial; el bundle en sí es Apache-2.0.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Riesgo de alucinación y sesgos: no hay información publicada específica para este bundle; aplican los del modelo base.
- No se han publicado datos de calidad (benchmarks) para este empaquetado, por lo que no se puede garantizar que la cuantización no degrade el rendimiento respecto al modelo original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-Flash-Next-Strata-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.8-flash-next-strata-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tt-strata: https://github.com/XylolabsInc/tt-strata
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (assets e instalación): https://github.com/XylolabsInc/tensix-bfp-gptq
