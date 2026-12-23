# Xylolabs/gpt-oss-20b-tt-model

## Resumen

`Xylolabs/gpt-oss-20b-tt-model` es un paquete de despliegue y cuantizacion del modelo `openai/gpt-oss-20b` (arquitectura MoE de 20 000 millones de parametros) preparado por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Blackhole. No se trata de un modelo entrenado desde cero, sino de una variante cuantizada a `bfp4-packed` (y opcionalmente `bfp8-packed`) con kernels compilados para TT-NN, distribuida como bundle gestionable mediante `tt-model-manager`.

El interes practico esta en que permite servir el modelo con una API HTTP compatible con OpenAI sobre hardware Tenstorrent, sin GPU convencional. En un chip Blackhole P150 alcanza unos 123 tokens por segundo en decodificacion en regimen estable; con dos chips en paralelo de tensor (P300 TP2) sube a unos 151-156 tokens por segundo, con un TTFT de 445 ms para una entrada de 512 tokens.

Es un proyecto comunitario independiente, no afiliado a Tenstorrent Inc., con licencia Apache-2.0 tanto para los scripts como para los pesos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada de `openai/gpt-oss-20b` |
| Parametros totales | 20 000 millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 4 352 tokens por defecto en perfil `p150` con `bfp4-packed`; no disponible para otros perfiles |
| Tipos de cuantizacion | `bfp4-packed`, `bfp8-packed` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y pesos derivados; pesos originales bajo Apache-2.0) |
| Formato de pesos | pesos Tenstorrent Tensix cargados desde `Xylolabs/gpt-oss-20b-Tenstorrent-Tensix` (revision `6d2411575a78`), empaquetados para TT-NN |

## Arquitectura y entrenamiento

El modelo subyacente es `openai/gpt-oss-20b`, una arquitectura de mezcla de expertos (MoE) de 20 000 millones de parametros. Esta ficha no dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO: esos datos corresponden al modelo base y no se reproducen en la model card del bundle.

Lo relevante de esta variante es el flujo de cuantizacion y compilacion. Xylolabs aplica una cuantizacion `bfp4-packed` (formato de bloque de punto flotante propio de Tenstorrent) o `bfp8-packed`, reempaqueta los expertos y compila los kernels TT-NN para el chip Blackhole. El primer arranque tarda unos 25 minutos en un Ryzen 9 9950X con 4 nucleos (reempaquetado de expertos y compilacion de kernels); los arranques posteriores bajan a 48 segundos. El servidor expone una API compatible con OpenAI sobre `ttnn==0.83.0`, ejecutado con `tensix-runner` y `tensix-kernels`.

## Capacidades

- Generacion de texto con el modelo base `gpt-oss-20b`.
- Soporte de tool calling / function calling, verificable con `tt-model check --tools`.
- Ejecucion en modo de un solo usuario (`max_num_seqs: 1`): las peticiones concurrentes se encolan.
- Decodificacion greedy en dispositivo; otros parametros de muestreo caen a greedy.
- Servidor HTTP compatible con OpenAI para integracion con clientes existentes.
- Ejecucion en un chip (P150) o en dos chips con paralelismo de tensor (P300 TP2).
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Servicio de inferencia local sobre hardware Tenstorrent: desplegar `gpt-oss-20b` en un Blackhole P150 con `tt-model serve` y consumirlo desde cualquier cliente compatible con OpenAI, sin depender de GPU NVIDIA.
- Prototipado de agentes con tool calling: el bundle pasa la comprobacion `--tools`, por lo que puede integrarse en flujos de funcion llamada en entornos de desarrollo con hardware Tenstorrent.
- Evaluacion de cuantizacion bfp4 en produccion: comparar el perfil `p150` (bfp4, 123 tok/s, 59,5 W) frente a `p300` (bfp4 TP2, 151 tok/s, 110,2 W) y `p300` bfp8 (125,66 tok/s) para decidir el compromiso entre precision, consumo y rendimiento.
- Despliegue en entornos con restricciones termicas o de consumo: el perfil de un chip consume 59,5 W con 0,470 J/token, adecuado para cajas con TDP limitado como TT-QuietBox 2 (125 W TDP por chip).
- Generacion de texto en lote pequeno o uso interactivo de un unico usuario: dado que `max_num_seqs: 1`, encaja en escenarios de un solo operador o demo, no en servidores multiusuario.
- Investigacion sobre kernels TT-NN: el bundle fija commits de `tensix-runner` y `tensix-kernels` en `install.sh`, lo que permite reproducir experimentos de compilacion y rendimiento sobre `ttnn==0.83.0`.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card (Blackhole p300c / TT-QuietBox 2, batch 1, decodificacion trazada simple con MTP desactivado, `ttnn 0.83.0`, hwmon a 4 Hz):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 709,4 | 721,8 | 123,38 | 59,5 | 0,470 | 1 chip, bfp4-packed (tg512: 126,55; d4096: 118,86) |
| p300 | 512 | 128 | 1 | 445,4 | 1 149,7 | 151,60 | 110,2 | 0,705 | 2 chips TP2, bfp4-packed (tg512: 156,27; d4096: 144,76) |
| p300 | 512 | 128 | 1 | 480,5 | 1 065,6 | 125,66 | 105,1 | 0,860 | 2 chips TP2, bfp8-packed (d4096: 115,11) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Acelerador Tenstorrent Blackhole: un chip `P150` para el perfil por defecto, o dos chips (`P300` / TT-QuietBox 2) para TP2 con `-- --chips 2`.
- Requisitos de software: Linux x86_64, TT-KMD >= 2.11, `tt-model` de `tenstorrent/tt-model-manager`, `ttnn==0.83.0` y SFPI 7.96.0 (provisionado por `install.sh` en el venv del bundle).
- No cabe en GPU de consumo: el bundle esta compilado especificamente para el backend Tenstorrent Tensix y no se documenta ejecucion en CUDA, ROCm ni CPU.
- Despliegue: `tt-model pull`, `tt-model serve` (API HTTP compatible con OpenAI en el puerto indicado) y `tt-model check` para validacion; el tag incluye `vllm` como referencia de compatibilidad de interfaz.
- Consumo: 59,5 W en P150 y 110,2 W en P300 TP2 (bfp4); 105,1 W en P300 TP2 con bfp8.
- Latencia y throughput: TTFT de 709,4 ms (P150) y 445,4 ms (P300 TP2) con ISL 512; decodificacion de 123,38 tok/s (P150) y 151,60 tok/s (P300 TP2, bfp4).
- Tiempo de arranque: 25 minutos en el primer lanzamiento (reempaquetado de expertos y compilacion de kernels) y 48 segundos en lanzamientos posteriores, medido en 4 nucleos de un Ryzen 9 9950X.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-tt-model | 20 000 M (MoE, base) | 4 352 tokens (perfil p150) | 123,38 tok/s en P150; 151,60 tok/s en P300 TP2 | Apache-2.0 | Hugging Face, bundle para Tenstorrent |
| openai/gpt-oss-20b | 20 000 M (MoE) | no disponible en esta ficha | no disponible en esta ficha | Apache-2.0 | Hugging Face (modelo base) |
| Xylolabs/gpt-oss-20b-Tenstorrent-Tensix | 20 000 M (MoE, cuantizado) | no disponible | no disponible | Apache-2.0 | Hugging Face (pesos de origen del bundle) |

La comparativa se limita a las variantes del mismo modelo base presentes en la informacion disponible; no se han encontrado datos de modelos alternativos de la misma categoria en la busqueda.

## Limitaciones y advertencias

- Modo de un solo usuario (`max_num_seqs: 1`): las peticiones concurrentes se encolan, lo que impide servir a varios clientes en paralelo.
- Decodificacion greedy en dispositivo: los parametros de muestreo adicionales (temperatura, top-p, etc.) se ignoran y caen a greedy, lo que reduce el control sobre la diversidad de las respuestas.
- Contexto limitado a 4 352 tokens en el perfil `p150` con `bfp4-packed`; no se documenta la longitud de contexto para los perfiles `p300` ni para `bfp8-packed`.
- La cuantizacion bfp4 puede degradar la calidad frente al modelo base en tareas sensibles a precision numerica; no se publican benchmarks de calidad que cuantifiquen esa perdida.
- Primer arranque muy lento (25 minutos) por reempaquetado de expertos y compilacion de kernels; requiere planificacion en despliegues automatizados.
- Dependencia estricta de versiones: `ttnn==0.83.0`, TT-KMD >= 2.11 y SFPI 7.96.0; cambios de version pueden romper la compatibilidad.
- Requiere hardware Tenstorrent Blackhole; no hay soporte documentado para GPU o CPU.
- Riesgo de alucinacion inherente al modelo base `gpt-oss-20b`; no se documentan mitigaciones especificas en el bundle.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Idiomas soportados no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-tt-model
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Pesos de origen: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/gpt-oss-20b-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
