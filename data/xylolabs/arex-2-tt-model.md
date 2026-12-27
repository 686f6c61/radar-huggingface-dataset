# Xylolabs/AREX-2-tt-model

## Resumen

AREX-2-tt-model es un bundle de despliegue creado por Xylolabs que permite ejecutar el modelo BAAI/AREX-2 sobre aceleradores Tenstorrent Blackhole (chip P150). No se trata de un modelo entrenado desde cero, sino de una adaptación de pesos y un paquete de scripts para servir el modelo base en hardware no convencional mediante el stack nativo de Tenstorrent (ttnn 0.83.0) y un servidor HTTP compatible con la API de OpenAI.

El modelo base BAAI/AREX-2 procede del Beijing Academy of Artificial Intelligence (BAAI). El bundle de Xylolabs aplica cuantización bfp4 empaquetada y kernels específicos de Tensix (tensix-runner y tensix-kernels) para reducir los pesos a 18,57 GB y hacer viable la inferencia en una o varias chips Blackhole. Los pesos cuantizados se publican aparte en Xylolabs/AREX-2-Tenstorrent-Tensix.

Su relevancia reside en que demuestra el despliegue de un LLM de gran tamaño sobre ASIC de Tenstorrent con un flujo reproducible de tt-model-manager, y aporta mediciones concretas de rendimiento por perfil (P150, P300, P300x2). El soporte es experimental y de un único usuario simultáneo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de BAAI/AREX-2; detalles finos no disponibles) |
| Parametros totales | No disponible en la ficha (pesos bfp4 empaquetados: 18,57 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | 4224 tokens (límite del servidor, max_model_len) |
| Tipos de cuantizacion | bfp4 (bfp4-packed) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (scripts del bundle y pesos, según BAAI/AREX-2) |
| Formato de pesos | Formato propio Tenstorrent (bfp4-packed), cargado mediante tensix-runner sobre ttnn 0.83.0 |

## Arquitectura y entrenamiento

El bundle no documenta la arquitectura ni el proceso de entrenamiento del modelo base: esos datos corresponden a BAAI/AREX-2 y no se reproducen en esta ficha. Lo que sí se especifica es el pipeline de despliegue: los pesos originales se cuantizan a bfp4 empaquetado y se ejecutan con kernels Tensix personalizados (tensix-runner y tensix-kernels, con commits fijados en install.sh) sobre ttnn 0.83.0. El servidor expone una API HTTP compatible con OpenAI.

En el aspecto técnico de inferencia, la primera ejecución compila kernels TT-NN por longitud de prompt hacia el directorio `.tt-cache`, lo que introduce latencia inicial. El bundle también incluye soporte de tool calling (`tt-model check --tools`) y un modo de razonamiento opcional activado mediante `chat_template_kwargs` con `enable_thinking: true`; por defecto está desactivado. El changelog del 27-12-2026 añade gestión de resultados de herramientas en el formato propio del modelo y mensajes de error más claros para peticiones inválidas.

## Capacidades

- Generación de texto (pipeline text-generation).
- Soporte de tool calling y function calling, con formato de resultados de herramientas documentado en el bundle.
- Modo de razonamiento opcional (etiquetas think) activable por petición.
- Servidor HTTP compatible con OpenAI para integración directa con clientes existentes.
- Ejecución multi-chip (P150, P300 con 2 chips, P300x2 con 4 chips).
- No se ofrece vision ni audio en este bundle: el endpoint HTTP solo enruta texto.

## Casos de uso

- Integración en pipelines existentes compatibles con OpenAI: al exponer una API OpenAI-compatible en el puerto 20000, cualquier cliente OpenAI puede apuntar a un Blackhole local sin cambios de código.
- Experimentación con aceleradores Tenstorrent: investigadores que quieran evaluar el rendimiento de LLMs sobre ASIC Blackhole disponen de mediciones por perfil y de un flujo reproducible con tt-model-manager.
- Prototipos de asistentes con tool calling: el soporte de function calling y el modo think opcional permiten construir agentes simples con un único usuario y contexto de hasta 4224 tokens.
- Procesamiento de texto offline en entornos locales: el tamaño de pesos (18,57 GB) y la cuantización bfp4 lo hacen viable en estaciones equipadas con Blackhole P150.
- Análisis de prompts cortos con cold-start controlado: workloads que toleran la compilación inicial de kernels TT-NN en `.tt-cache` se benefician del arranque posterior más rápido.
- Evaluación comparativa de cuantización: bfp4-packed frente a bfp4 sin empaquetar puede medirse usando los perfiles d4096 documentados (20,99 frente a 21,45 tok/s en P150).

## Benchmarks y rendimiento

| Profile | ISL | OSL | Users | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p150 | 512 | 128 | 1 | 507,9 | 1.008,1 | 21,45 | 77,9 | 3,529 |
| p300 | 512 | 128 | 1 | 320,0 | 1.599,8 | 31,85 | 143,4 | 4,270 |
| p300x2 | 512 | 128 | 1 | 286,8 | 1.785,2 | 45,73 | 264,6 | 5,020 |

Mediciones en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0). Los valores d4096 entre paréntesis en la model card (20,99/31,36/45,41) indican la variante sin empaquetar. Los datos de divergencia KL y precisión de respuestas están en la ficha de Xylolabs/AREX-2-Tenstorrent-Tensix.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/storage: pesos bfp4-packed de 18,57 GB; requiere almacenamiento local para la caché TT-NN (`.tt-cache`).
- GPU/ASIC recomendadas: Tenstorrent Blackhole P150 (1 chip), P300 (2 chips) o P300x2 (4 chips, p. ej. QuietBox 2 con 4x p300c a 180 W TDP).
- Consumer GPU: no aplica; el bundle depende de Tenstorrent Blackhole y tt-kmd >= 2.11 sobre Linux x86_64.
- Despliegue: tt-model-manager (`tt-model pull`, `tt-model serve`, `tt-model check`), con commits fijados de tensix-runner y tensix-kernels y SFPI 7.96.0 en el venv.
- Latencia y throughput: 508 ms de TTFT y ~21 tok/s en P150; ~320 ms y ~32 tok/s en P300; ~287 ms y ~46 tok/s en P300x2, con una única secuencia concurrente.

## Comparativa con modelos similares

| Modelo | Hardware objetivo | Cuantizacion | Contexto | Licencia | Concurrencia |
|---|---|---|---|---|---|
| Xylolabs/AREX-2-tt-model | Tenstorrent Blackhole | bfp4-packed | 4224 (servidor) | Apache-2.0 | 1 |
| Xylolabs/AREX-2-Tenstorrent-Tensix | Tenstorrent Blackhole | bfp4 (pesos) | No disponible | Apache-2.0 (según BAAI) | No disponible |
| BAAI/AREX-2 | Ampere/Hopper/CPU (con vLLM, llama.cpp...) | bf16, GGUF, etc. | Según despliegue | Apache-2.0 | N/A |

La única comparativa directa documentada es con BAAI/AREX-2 y con la distribución de pesos sin bundle (AREX-2-Tenstorrent-Tensix). No hay comparación frente a modelos de tamaño equivalente en otros hardwares en la información disponible.

## Limitaciones y advertencias

- Servidor de una sola petición concurrente (`max_num_seqs = 1`) y contexto limitado a 4224 tokens: no apto para producción multi-usuario.
- Solo texto: las entradas de imagen y audio no se enrutan por el endpoint HTTP del bundle.
- Cold-start: la primera petición compila kernels TT-NN por longitud de prompt, con la latencia asociada.
- Requiere hardware específico Tenstorrent Blackhole (P150/P300/P300x2), Linux x86_64 y tt-kmd >= 2.11; no funciona en GPU NVIDIA/AMD con este bundle.
- El proyecto es una iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc.
- Riesgo de alucinación del modelo base no cuantificado en la ficha; revisar los datos de KL y precisión en Xylolabs/AREX-2-Tenstorrent-Tensix.
- Licencia Apache-2.0 heredada del modelo base; no hay restricciones adicionales documentadas en el bundle.
- Idiomas soportados no disponibles; capacidades lingüísticas no verificadas en esta fuente.

## Enlaces

- [Hugging Face: Xylolabs/AREX-2-tt-model](https://huggingface.co/Xylolabs/AREX-2-tt-model)
- [Hugging Face: BAAI/AREX-2](https://huggingface.co/BAAI/AREX-2)
- [Hugging Face: Xylolabs/AREX-2-Tenstorrent-Tensix](https://huggingface.co/Xylolabs/AREX-2-Tenstorrent-Tensix)
- [Repositorio: tensix-runner](https://github.com/XylolabsInc/tensix-runner)
- [Repositorio: tensix-kernels](https://github.com/XylolabsInc/tensix-kernels)
- [Repositorio: tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Repositorio: tt-model-manager](https://github.com/tenstorrent/tt-model-manager)
