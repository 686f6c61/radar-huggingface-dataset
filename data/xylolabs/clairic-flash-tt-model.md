# Xylolabs/clairic-flash-tt-model

## Resumen

`Xylolabs/clairic-flash-tt-model` es un bundle de despliegue optimizado para hardware Tenstorrent que ejecuta el modelo `Cloudflare/clairic-flash` sobre un chip Blackhole `P150` (o configuraciones multi-chip `p300` y `p300x2`). Lo desarrolla Xylolabs Inc. como proyecto comunitario independiente, sin afiliación con Tenstorrent Inc., y combina el runtime `tensix-runner`, los kernels `tensix-kernels` y `ttnn==0.83.0` para exponer un servidor HTTP compatible con la API de OpenAI.

El problema que resuelve es la portabilidad de un modelo de generación de texto a aceleradores Tensix: los pesos se almacenan en formato `bfp8-packed` (block floating point de 8 bits empaquetado) y se cargan desde el repositorio `Xylolabs/clairic-flash-Tenstorrent-Tensix` (11,44 GB, revisión `97da6934864f`). El bundle se distribuye con manifiesto y scripts bajo Apache-2.0, mientras que los pesos heredan la licencia del modelo base, también Apache-2.0.

Es relevante porque demuestra una ruta completa de cuantización (`tensix-bfp-gptq`) y servicio para hardware no-GPU, con métricas de rendimiento publicadas por perfil de chip (hasta 101,97 tokens/s de generación en 4 chips) y soporte de tool calling verificado mediante `tt-model check --tools`. No obstante, las restricciones del servidor (`max_num_seqs = 1`, `max_model_len = 4224`) lo orientan a evaluación y prototipado más que a producción multiusuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `Cloudflare/clairic-flash`, transformer de texto; detalles no publicados en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224` en el servidor) |
| Tipos de cuantizacion | `bfp8-packed` (block floating point 8 bits empaquetado, generado con `tensix-bfp-gptq`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y manifiesto: Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.; pesos: Apache-2.0 según `Cloudflare/clairic-flash`) |
| Formato de pesos | `bfp8-packed/` (11,44 GB), cargados desde `Xylolabs/clairic-flash-Tenstorrent-Tensix` (rev. `97da6934864f`) |

## Arquitectura y entrenamiento

La ficha describe un bundle de inferencia, no el entrenamiento del modelo. El modelo subyacente es `Cloudflare/clairic-flash`, un modelo de generación de texto afinado (tag `base_model:finetune:Cloudflare/clairic-flash`) del que no se proporcionan datos de arquitectura, número de parámetros, tokens de entrenamiento ni método de alineación (RLHF/DPO) en la información disponible.

La innovación técnica destacable está en la capa de despliegue: cuantización a `bfp8-packed` mediante `tensix-bfp-gptq`, ejecución sobre Tensix con `tensix-runner` y `tensix-kernels` bajo `ttnn==0.83.0`, y compilación de kernels TT-NN por longitud de prompt en `.tt-cache` durante el primer arranque. El servidor HTTP es compatible con OpenAI y soporta tool calling. El bundle requiere Linux x86_64, Blackhole `P150`, TT-KMD >= 2.11 y `tt-model-manager`; `install.sh` provisiona SFPI `7.96.0` en el venv del bundle si es necesario.

## Capacidades

- Generación de texto en modo chat/completions mediante servidor HTTP compatible con OpenAI.
- Tool calling / function calling, verificable con `tt-model check --tools`.
- Ejecución de un único request simultáneo (`max_num_seqs = 1`), sin batching concurrente.
- Ventana de contexto efectiva de 4224 tokens.
- Cuantización `bfp8-packed` para reducir huella de memoria y habilitar ejecución en aceleradores Tensix.
- Despliegue en tres perfiles de hardware: `p150` (1 chip), `p300` (2 chips) y `p300x2` (4 chips).
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido, visión o audio: no disponible.

## Casos de uso

- Evaluación de modelos en hardware Tensix: el bundle permite servir `Cloudflare/clairic-flash` en un Blackhole `P150` con `tt-model serve` y medir TTFT, throughput y consumo (74,6 W en `p150`) sin montar una pila GPU.
- Prototipado de asistentes con tool calling: `tt-model check --tools` y el servidor compatible con OpenAI permiten validar integraciones de function calling en un entorno de bajo consumo energético.
- Despliegue en entornos con restricción de potencia: el perfil `p150` consume 74,6 W con 45,31 tokens/s de generación, adecuado para cajas edge o laboratorios con presupuesto térmico limitado.
- Investigación en cuantización block floating point: el formato `bfp8-packed` y el pipeline `tensix-bfp-gptq` sirven para estudiar el impacto de la cuantización en calidad (KL divergence y answer-check accuracy publicados en el repo de pesos).
- Servicio de generación de texto de un solo usuario para demos internas: con `max_num_seqs = 1` y contexto de 4224 tokens, encaja en asistentes personales o pruebas de aceptación.
- Benchmarking comparativo de escalado multi-chip: los perfiles `p300` y `p300x2` permiten medir el escalado de TTFT (de 183,8 ms a 98,9 ms) y de throughput (de 45,31 a 101,97 tokens/s) al añadir chips.
- Integración en pipelines de CI para validar prompts y herramientas: el servidor OpenAI-compatible facilita tests automatizados de respuestas y llamadas a funciones.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card (QuietBox 2, 4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`, ISL 512, OSL 128, 1 usuario):

| Perfil | Chips | TTFT (ms) | pp (tokens/s) | tg (tokens/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---|
| p150 | 1 | 183,8 | 2.786,3 | 45,31 | 74,6 | 1,637 | bfp8-packed (d4096: 44,41) |
| p300 | 2 | 128,5 | 3.985,2 | 68,81 | 138,8 | 1,907 | bfp8-packed (d4096: 66,67) |
| p300x2 | 4 | 98,9 | 5.178,3 | 101,97 | 247,9 | 2,273 | bfp8-packed (d4096: 100,40) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card remite a `Xylolabs/clairic-flash-Tenstorrent-Tensix` para KL divergence y answer-check accuracy.

## Requisitos de hardware

- Hardware obligatorio: chip Tenstorrent Blackhole `P150` (1 chip) o configuraciones `p300` (2 chips) y `p300x2` (4 chips, QuietBox 2 con 4x `p300c`). No se ejecuta en GPU convencionales.
- Sistema: Linux x86_64, TT-KMD >= 2.11, `tt-model-manager`, `ttnn==0.83.0`; SFPI `7.96.0` se provisiona automáticamente si falta.
- Memoria de pesos: 11,44 GB en `bfp8-packed/`.
- Consumo: 74,6 W (`p150`), 138,8 W (`p300`), 247,9 W (`p300x2`) en la medición publicada.
- Despliegue: `tt-model pull Xylolabs/clairic-flash-tt-model --with-weights`, `tt-model serve ... --port 20000`, `tt-model check`, `tt-model stop`. Servidor HTTP compatible con OpenAI.
- Latencia y throughput: TTFT de 183,8 ms (`p150`) a 98,9 ms (`p300x2`); generación de 45,31 a 101,97 tokens/s; eficiencia de 1,637 a 2,273 J/token.
- Primer arranque: compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que añade latencia inicial.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La comparativa natural sería entre los tres perfiles de hardware del propio bundle:

| Perfil | Chips | Contexto | tg (tokens/s) | W | Licencia |
|---|---:|---:|---:|---:|---|
| p150 | 1 | 4224 | 45,31 | 74,6 | Apache-2.0 |
| p300 | 2 | 4224 | 68,81 | 138,8 | Apache-2.0 |
| p300x2 | 4 | 4224 | 101,97 | 247,9 | Apache-2.0 |

## Limitaciones y advertencias

- Servidor de un solo request (`max_num_seqs = 1`): no soporta concurrencia ni batching, lo que limita su uso en producción multiusuario.
- Contexto máximo de 4224 tokens: insuficiente para tareas de contexto largo (documentos extensos, repositorios completos).
- Primer arranque lento por compilación de kernels TT-NN por longitud de prompt en `.tt-cache`.
- Dependencia estricta de hardware Tenstorrent Blackhole y de versiones concretas (`ttnn==0.83.0`, TT-KMD >= 2.11, SFPI `7.96.0`); no hay ruta de ejecución en GPU.
- La cuantización `bfp8-packed` puede degradar la calidad respecto al modelo base; la model card no publica métricas de calidad en este bundle.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación y sesgos del modelo base: no disponible en la información proporcionada.
- Licencia Apache-2.0 en scripts y pesos, pero el proyecto es comunitario e independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; "Tenstorrent", "Tensix", "Blackhole" y "Wormhole" son marcas de Tenstorrent Inc.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clairic-flash-tt-model
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Pesos en formato Tensix: https://huggingface.co/Xylolabs/clairic-flash-Tenstorrent-Tensix
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/a3c29e141217ef172358f0f30cc47465f9adde4d
- Kernels tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- Pipeline de cuantización tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Gestor de modelos tt-model-manager: https://github.com/tenstorrent/tt-model-manager
