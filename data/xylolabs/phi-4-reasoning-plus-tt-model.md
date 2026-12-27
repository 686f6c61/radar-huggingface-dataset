# Xylolabs/Phi-4-reasoning-plus-tt-model

## Resumen

Phi-4-reasoning-plus-tt-model es un bundle de despliegue publicado por Xylolabs que empaqueta los pesos de microsoft/Phi-4-reasoning-plus en formato bfp4-packed (11,04 GB) para ejecutarlos sobre hardware Tenstorrent Blackhole `P150` mediante `tensix-runner` y `tensix-kernels` sobre `ttnn==0.83.0`, exponiendo un servidor HTTP compatible con la API de OpenAI. No es un modelo entrenado desde cero: es una adaptacion de inferencia del checkpoint de Microsoft, cuantizado a bfp4 (bloque de coma flotante de 4 bits empleado por la arquitectura Tensix) para caber en un unico chip Blackhole.

El problema que resuelve es la ejecucion local de un modelo de razonamiento de la familia Phi-4 sobre aceleradores Tenstorrent, sin depender de GPUs CUDA, con un flujo gestionado por `tt-model` (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`). Su relevancia actual es acotada pero especifica: es una de las pocas integraciones publicas de Phi-4-reasoning-plus sobre Blackhole, con mediciones de TTFT, throughput y energia (J/tok) sobre QuietBox 2 con cuatro `p300c` a 180 W TDP.

El bundle incluye scripts y manifiesto bajo Apache-2.0, mientras que los pesos heredan la licencia MIT de microsoft/Phi-4-reasoning-plus. Los parametros del modelo base, la longitud de contexto completa y los idiomas no se detallan en la informacion disponible; la unica restriccion de contexto documentada en el bundle es `max_model_len = 4224` en el servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: microsoft/Phi-4-reasoning-plus; inferencia sobre Tenstorrent Tensix con `tensix-runner`/`tensix-kernels`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens (limite impuesto por `max_model_len` en el servidor del bundle; la del modelo base no se detalla) |
| Tipos de cuantizacion | bfp4-packed (formato bloque de coma flotante de 4 bits de Tenstorrent) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); Apache-2.0 (scripts y manifiesto del bundle) |
| Formato de pesos | bfp4-packed (`bfp4-packed/`, 11,04 GB), cargados desde Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base (tipo de transformer, numero de capas, dimension de atencion o datos de entrenamiento). El checkpoint procede de microsoft/Phi-4-reasoning-plus, del que este bundle es una version de despliegue cuantizada para hardware Tenstorrent.

El componente tecnico relevante de esta publicacion es la pila de inferencia: `tensix-runner` y `tensix-kernels` con commits fijados en `install.sh`, sobre `ttnn==0.83.0`, con provisionado automatico de SFPI 7.96.0 en el entorno virtual del bundle. La cuantizacion bfp4-packed reduce el peso a 11,04 GB y habilita el reparto entre 1 chip (`p150`), 2 chips (`p300`) y 4 chips (`p300x2`). La primera ejecucion compila kernels TT-NN por longitud de prompt en el directorio `.tt-cache`.

## Capacidades

- Generacion de texto con la pipeline declarada `text-generation` y servidor HTTP compatible con OpenAI.
- Razonamiento y pensamiento extenso propios de la familia Phi-4-reasoning-plus, con etiquetas think en las respuestas segun la model card.
- Conservacion de etiquetas de tool calling en las respuestas: el bundle indica que, desde el 2026-12-27, las etiquetas de herramientas se mantienen en las respuestas.
- Gestion de errores explicitos ante peticiones mal formadas (mejora incluida en el changelog del 2026-12-27).
- Atencion a una sola peticion simultanea (`max_num_seqs = 1`).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o agentes multi-paso: no disponible.

## Casos de uso

- Inferencia local de razonamiento sobre Blackhole: ejecutar el modelo en un unico chip `P150` con un servidor OpenAI-compatible para aplicaciones que ya hablan la API de OpenAI, evitando dependencias CUDA y manteniendo los pesos en el nodo.
- Sustitucion de endpoints en herramientas de codigo: al conservar las etiquetas de tool calling en las respuestas, el bundle puede insertarse como backend alternativo en clientes que parsean bloques de herramienta, con la salvedad de que una sola peticion se atiende a la vez.
- Evaluacion de cuantizacion bfp4 en produccion: el bundle permite medir TTFT, throughput y consumo (J/tok) en escenarios reales de 512 tokens de entrada y 128 de salida, y compararlo con la version en GPU del modelo base.
- Prototipos en entornos sin GPU: despliegues con Linux x86_64 y TT-KMD >= 2.11 donde no hay aceleradores NVIDIA pero si uno o varios chips Blackhole; `tt-model pull --with-weights` y `tt-model serve` cubren la puesta en marcha.
- Escalado multi-chip controlado: las perfiles `p300` (2 chips) y `p300x2` (4 chips) ofrecen TTFT de 145,7 ms y 121,6 ms respectivamente frente a 216,9 ms en `p150`, lo que sirve para calibrar el coste energetico (2,331 y 3,122 J/tok frente a 1,951 J/tok) antes de fijar un despliegue.
- Banco de pruebas para desarrolladores de kernels: el bundle fija commits de `tensix-runner` y `tensix-kernels`, y obliga a compilar kernels por longitud de prompt en `.tt-cache`, lo que lo convierte en un caso reproducible para validar cambios en la pila TT-NN 0.83.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La unica medicion disponible es de rendimiento de inferencia sobre QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 216,9 | 2.360,4 | 41,10 | 85,5 | 1,951 | 1 chip bfp4-packed (d4096: 38,03) |
| p300 | 512 | 128 | 1 | 145,7 | 3.514,1 | 68,55 | 167,2 | 2,331 | 2 chips bfp4-packed (d4096: 61,74) |
| p300x2 | 512 | 128 | 1 | 121,6 | 4.210,7 | 79,44 | 263,4 | 3,122 | 4 chips bfp4-packed (d4096: 65,80) |

El autor remite a Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix para datos de divergencia KL y precision en comprobacion de respuestas.

## Requisitos de hardware

- Chips: Blackhole `P150` (1 chip), perfil `p300` (2 chips) y `p300x2` (4 chips); las mediciones se tomaron en QuietBox 2 con 4x Blackhole `p300c` a 180 W TDP.
- Requisitos de software y sistema: Linux x86_64, TT-KMD >= 2.11, `tt-model` (tt-model-manager), SFPI 7.96.0 (lo provisiona `install.sh`), `ttnn==0.83.0`.
- Memoria: los pesos bfp4-packed ocupan 11,04 GB; no se indican requisitos adicionales de memoria de host.
- GPU CUDA: no aplicable; este bundle esta orientado a Tenstorrent, no a A100, H100 ni RTX 4090.
- Despliegue: `tt-model pull Xylolabs/Phi-4-reasoning-plus-tt-model --with-weights`, `tt-model serve ... --port 20000`, `tt-model check "..."`, `tt-model stop ...`; servidor HTTP compatible con OpenAI.
- Latencia y throughput: TTFT de 216,9 ms (`p150`), 145,7 ms (`p300`) y 121,6 ms (`p300x2`) con ISL 512 y OSL 128 para un usuario; generacion de 41,10, 68,55 y 79,44 tok/s respectivamente; consumo de 1,951, 2,331 y 3,122 J/tok.
- Restriccion de concurrencia: `max_num_seqs = 1`.
- Arranque: la primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`, por lo que el primer prompt de cada longitud es mas lento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de inferencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-plus-tt-model | no disponible (pesos bfp4 de 11,04 GB) | 4224 tokens (`max_model_len`) | TTFT 121,6-216,9 ms; 41,10-79,44 tok/s; 1,951-3,122 J/tok | MIT (pesos), Apache-2.0 (bundle) | Hugging Face; requiere Blackhole `P150`, TT-KMD >= 2.11 |
| microsoft/Phi-4-reasoning-plus | no disponible en la informacion dada | no disponible | no disponible | MIT | Hugging Face (modelo base) |
| Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix | no disponible | no disponible | no disponible (remite aqui para KL y precision) | no disponible | Hugging Face; pesos bfp4-packed |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Servidor de una sola peticion simultanea (`max_num_seqs = 1`): no admite batching ni cargas concurrentes reales.
- Ventana de contexto limitada a 4224 tokens por `max_model_len`; el modelo base puede tener una longitud mayor, no documentada aqui.
- La primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que introduce latencia de arranque variable.
- Dependencias fragiles: commits fijados de `tensix-runner` y `tensix-kernels`, `ttnn==0.83.0`, SFPI 7.96.0 y TT-KMD >= 2.11 sobre Linux x86_64.
- El bundle no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; se heredan del modelo base no evaluado.
- Idiomas soportados: no disponible.
- Licencias: los scripts y el manifiesto son Apache-2.0 con copyright de Jiyong Youn (hletrd) y Xylolabs Inc.; los pesos siguen la licencia MIT de microsoft/Phi-4-reasoning-plus (`LICENSE-MODEL`).
- Modelo con 0 descargas y 0 likes en el momento de la consulta, creado el 2026-12-20: fiabilidad de mantenimiento no contrastada.
- No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K); la unica evidencia de rendimiento son las mediciones de inferencia del autor.

## Enlaces

- Hugging Face, bundle: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-tt-model
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Pesos bfp4-packed: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Gestor tt-model (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
