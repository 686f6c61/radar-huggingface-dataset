# Xylolabs/phi-4-tt-model

## Resumen

`phi-4-tt-model` es un paquete de despliegue preparado por Xylolabs para ejecutar el modelo `microsoft/phi-4` sobre aceleradores Tenstorrent Blackhole (chip `P150` y configuraciones multi-chip `p300` y `p300x2`) mediante el software `ttnn==0.83.0` y un servidor HTTP compatible con la API de OpenAI. No es un modelo entrenado desde cero: es un empaquetado de inferencia con pesos ya cuantizados en formato `bfp8-packed` (16,54 GB) alojados en el repositorio `Xylolabs/phi-4-Tenstorrent-Tensix`.

El objetivo es acercar phi-4 al hardware de Tenstorrent, plataforma de aceleradores RISC-V/Tensix alternativa a las GPU convencionales. El bundle incluye scripts (`install.sh`), manifiesto, dependencias fijadas de `tensix-runner` y `tensix-kernels`, y soporte de gestión con `tt-model-manager`.

Es relevante ahora por la escasa disponibilidad de modelos abiertos optimizados para hardware no NVIDIA: permite ejecutar un modelo de 14.000 millones de parametros en un chip Blackhole con 88,8 W medidos y unos 30 tokens por segundo en generacion, con opciones de escalado a 2 y 4 chips. El repositorio se creo el 20 de diciembre de 2026 y se actualizo el 27 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de microsoft/phi-4) |
| Parametros totales | 14.000 millones (modelo base microsoft/phi-4); empaquetado bfp8-packed de 16,54 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | `max_model_len = 4224` en el servidor incluido |
| Tipos de cuantizacion | bfp8-packed (block floating point de 8 bits empaquetado) |
| Idiomas soportados | no disponible en la model card |
| Licencia | MIT (pesos: MIT de microsoft/phi-4; scripts y manifiesto: Apache-2.0) |
| Formato de pesos | bfp8-packed (directorio `bfp8-packed/`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base `microsoft/phi-4`, un transformer denso de aproximadamente 14.000 millones de parametros. Este repositorio no entrena ni afina el modelo: se limita a redistribuir pesos convertidos a `bfp8-packed` y a proporcionar los artefactos de ejecucion sobre Blackhole. La cuantizacion a bfp8 se realizo con la herramienta `tensix-bfp-gptq` de Xylolabs y los pesos se cargan desde `Xylolabs/phi-4-Tenstorrent-Tensix` (revision `5110f4be40b7`).

El software de inferencia es `tensix-runner` y `tensix-kernels` sobre `ttnn==0.83.0`, con commits fijados en `install.sh` para reproducibilidad. El servidor expone una API HTTP compatible con OpenAI. En el primer arranque se compilan kernels TT-NN por longitud de prompt en el directorio `.tt-cache`. Los detalles de entrenamiento del modelo base (numero de tokens, mezcla del dataset, RLHF/DPO) no se documentan en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva con pipeline `text-generation`.
- Exponente como servidor HTTP compatible con la API de OpenAI, consumible por clientes estandar.
- Razonamiento, generacion de codigo y matematicas heredados del modelo base phi-4 (sin datos concretos en esta ficha).
- Soporte de etiquetas de herramienta (tool tags) en las respuestas, segun el changelog del 27 de diciembre de 2026.
- Gestor de configuracion con `tt-model-manager` (`tt-model pull`, `serve`, `check`, `stop`).
- Compatibilidad con agentes de programacion via instrucciones de arranque rapido en la model card.
- No se documentan capacidades de vision, audio ni modo de pensamiento explicito en la informacion disponible.

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar phi-4 en un chip Blackhole `P150` o en configuraciones `p300`/`p300x2` dentro de un QuietBox 2, aprovechando el consumo medido (88,8 W en 1 chip, 162,2 W en 2 chips, 271,0 W en 4 chips).
- Servicio local compatible con OpenAI: exponer un endpoint HTTP en el puerto 20000 para integrarlo con clientes y frameworks que ya hablan el protocolo de OpenAI, sin dependencias de GPU NVIDIA.
- Prototipado de agentes de programacion: la model card incluye un prompt listo para lanzar un agente de codigo que instala y arranca el bundle.
- Evaluacion energética por token: con 3,007 J/tok en `p150`, 3,086 J/tok en `p300` y 3,884 J/tok en `p300x2`, permite comparar eficiencia energética frente a alternativas GPU.
- Inferencia en entornos de laboratorio o borde: adecuado donde no hay acceso a CUDA pero si a aceleradores Blackhole con Linux x86_64, TT-KMD >= 2.11 y `tt-model-manager`.
- Reproducibilidad de kernels: util para equipos que trabajen sobre `tensix-runner`/`tensix-kernels` con commits fijados y quieran medir KL divergence o answer-check accuracy (documentados en el repositorio hermano).
- Punto de partida para desarrolladores que quieran empaquetar otros modelos de phi-4 con el mismo formato `bfp8-packed`.

## Benchmarks y rendimiento

Rendimiento medido en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`). Perfil con ISL=512, OSL=128 y 1 usuario concurrente.

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 267,1 | 1.917,0 | 30,12 | 88,8 | 3,007 | 1 chip, bfp8-packed (d4096: 27,82) |
| p300 | 512 | 128 | 1 | 160,7 | 3.185,3 | 51,14 | 162,2 | 3,086 | 2 chips, bfp8-packed (d4096: 47,16) |
| p300x2 | 512 | 128 | 1 | 126,0 | 4.063,3 | 65,97 | 271,0 | 3,884 | 4 chips, bfp8-packed (d4096: 56,17) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite a `Xylolabs/phi-4-Tenstorrent-Tensix` para KL divergence y answer-check accuracy.

## Requisitos de hardware

- Acelerador obligatorio: Blackhole `P150` (1 chip), `p300` (2 chips) o `p300x2` (4 chips, QuietBox 2).
- Software: Linux x86_64, TT-KMD >= 2.11, `tt-model-manager`, `ttnn==0.83.0`; `install.sh` provisiona SFPI `7.96.0` en el venv del bundle si es necesario.
- VRAM: no aplica; el bundle ocupa 16,54 GB de pesos en formato `bfp8-packed` sobre memoria del acelerador Tenstorrent.
- GPU convencionales: no soportadas por este bundle (no se documenta despliegue en A100, H100 o RTX 4090).
- Despliegue: `tt-model pull`, `tt-model serve` y `tt-model check`; servidor HTTP unico con `max_num_seqs = 1` y `max_model_len = 4224`.
- Latencia y throughput: TTFT de 267,1 ms (p150), 160,7 ms (p300), 126,0 ms (p300x2); throughput de generacion de 30,12, 51,14 y 65,97 tok/s respectivamente; prestaciones de prefill (pp) de 1.917,0, 3.185,3 y 4.063,3 tok/s.
- Consideracion extra: el primer arranque compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que anade latencia inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo | Rendimiento publicado |
|---|---|---|---|---|---|---|
| microsoft/phi-4 | 14.000 millones | no disponible en la ficha | safetensors (estandar) | MIT | GPU convencionales | no disponible |
| Xylolabs/phi-4-tt-model | 14.000 millones (16,54 GB bfp8) | 4224 | bfp8-packed | MIT (pesos) / Apache-2.0 (bundle) | Tenstorrent Blackhole P150/p300/p300x2 | 30,12 / 51,14 / 65,97 tok/s y 267,1 / 160,7 / 126,0 ms TTFT |
| Xylolabs/phi-4-Tenstorrent-Tensix | 14.000 millones | no disponible | bfp8-packed | no disponible | Tenstorrent Blackhole | KL divergence y answer-check accuracy (no detallados) |

No se dispone de datos de otros empaquetados de phi-4 para hardware no GPU en la informacion proporcionada.

## Limitaciones y advertencias

- Servidor de una sola peticion concurrente (`max_num_seqs = 1`): no es adecuado para cargas multi-usuario simultaneas en una instancia.
- Longitud maxima de contexto de 4224 tokens en el servidor incluido, inferior a la del modelo base; restringe escenarios de contexto largo.
- La primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`, con costes de arranque iniciales.
- Los benchmarks publicados solo cubren ISL=512 y OSL=128 con 1 usuario; no hay datos para contextos largos, batches mayores ni otras configuraciones.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: ecosistema incipiente y menor validacion comunitaria.
- Dependencia fuerte del stack Tenstorrent (`ttnn==0.83.0`, TT-KMD >= 2.11) y de commits concretos de `tensix-runner`/`tensix-kernels`.
- No se publican datos de sesgos, alucinacion ni evaluaciones de seguridad especificas del empaquetado; hereda los riesgos de microsoft/phi-4.
- Idiomas soportados no documentados en esta ficha.
- Licencia: pesos MIT (segmento de microsoft/phi-4, con `LICENSE-MODEL`), scripts y manifiesto Apache-2.0; verificar las condiciones exactas antes de uso comercial.
- Proyecto comunitario independiente, sin afiliacion ni respaldo de Tenstorrent Inc.
- Cambio reciente en el changelog (27/12/2026): las respuestas conservan las etiquetas de herramienta y hay nuevos errores claros para peticiones mal formadas; conviene recargar el bundle tras la actualizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/phi-4-tt-model
- Pesos bfp8-packed: https://huggingface.co/Xylolabs/phi-4-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/phi-4
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Gestor tt-model-manager: https://github.com/tenstorrent/tt-model-manager
