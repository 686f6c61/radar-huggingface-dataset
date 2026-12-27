# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-tt-model

## Resumen

Bundle de despliegue que ejecuta el modelo NVIDIA Nemotron-3.5-Lightning-30B-A3B (arquitectura Mixture of Experts con 30 mil millones de parametros totales y 3B activos) sobre un chip Tenstorrent Blackhole P150. Lo publica Xylolabs, un proyecto comunitario no afiliado a Tenstorrent, empaquetando el modelo base BF16 de NVIDIA junto con los pesos cuantizados en `bfp4-packed/` (19,55 GB) y el stack de ejecucion `tensix-runner` / `tensix-kernels` sobre `ttnn==0.83.0`.

El paquete se gestiona con la herramienta `tt-model` de Tenstorrent y expone un servidor HTTP compatible con la API de OpenAI, con soporte de tool calling y modo "thinking" activable por peticion. Es relevante porque permite inferir un MoE de 30B en un acelerador no-NVIDIA con 1 a 4 chips Blackhole (perfiles p150, p300 y p300x2) y con un consumo energetico medido entre 67,4 W y 199,9 W segun el perfil.

No hay informacion sobre contexto completo del modelo base, idiomas soportados ni resultados de benchmarks academicos dentro del bundle; todos esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; inferencia sobre Tenstorrent Blackhole via TT-NN / tensix-kernels |
| Parametros totales | 30 mil millones (segun nombre del modelo y base NVIDIA-Nemotron-3.5-Lightning-30B-A3B) |
| Parametros activos | 3 mil millones (denominacion A3B) |
| Longitud de contexto | 4.224 tokens (limite del servidor empaquetado: `max_model_len = 4224`) |
| Tipos de cuantizacion | bfp4 (pesos en `bfp4-packed/`, 19,55 GB) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (pesos del modelo base); codigo del bundle Apache-2.0 |
| Formato de pesos | `bfp4-packed/` (formato propietario del stack Tenstorrent/TT-NN) |

## Arquitectura y entrenamiento

El modelo base NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 es un Mixture of Experts con 30B de parametros totales y 3B activos por token, lo que reduce el coste computacional por token frente a un transformer denso del mismo tamano. Este bundle no reentrena el modelo: redistribuye los pesos cuantizados a bfp4 (packed) y aporta los kernels TT-NN que ejecutan las operaciones del MoE sobre Tensix (Blackhole).

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO; esos datos pertenecen a la model card de NVIDIA y no se han incluido en este bundle. La innovacion tecnica concreta del paquete es el empaquetado bfp4 y la compilacion de kernels per-prompt-length via TT-NN 0.83.0, con cache local de MoE. El modo thinking se expone con `chat_template_kwargs.enable_thinking` y esta desactivado por defecto; la model card menciona etiquetas think en las respuestas.

## Capacidades

- Generacion de texto autoregresiva con pipeline `text-generation`.
- Tool calling / function calling habilitado y verificable con `tt-model check --tools`.
- Modo thinking activable por peticion (desactivado por defecto).
- Razonamiento de varios pasos soportado via prompts (el MoE con 3B activos es adecuado para cadenas de razonamiento medias).
- Capacidades multilingues: no disponibles en la informacion del bundle.
- Vision y audio: no disponibles.
- Servidor HTTP compatible con la API de OpenAI, apto para clientes estandar.

## Casos de uso

- Asistentes de codigo en entornos locales aislados: el servidor OpenAI-compatible permite conectar clientes tipo IDE o agentes sin GPU NVIDIA, siempre que se respete `max_model_len = 4224` y un unico request concurrente.
- Prototipado de agentes con tool calling: `tt-model check --tools` valida el bucle de herramientas; el MoE con 3B activos mantiene latencia de generacion de 91 a 130 tokens/s segun perfil.
- Evaluacion de hardware Tenstorrent en laboratorio: perfiles p150 (1 chip), p300 (2 chips) y p300x2 (4 chips) permiten medir throughput por vatio (J/tok entre 0,690 y 1,388).
- Inferencia energeticamente eficiente en borde: 67,4 W en p150 lo hace viable en despliegues con presupuesto termico bajo, aunque con solo una peticion concurrente.
- Servicio de razonamiento con modo thinking para tareas puntuales (clasificacion, resumen, resolucion de dudas): activando `enable_thinking` en la peticion, sin recompilar el modelo.
- Pipeline de evaluacion comparativa (KL divergence, answer-check accuracy) referida a la model card de pesos Tenstorrent-Tensix del mismo autor.
- Integracion en CI para verificar regresiones de kernels: `install.sh` fija commits de `tensix-runner` y `tensix-kernels`, permitiendo builds reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El paquete si reporta metricas de despliegue medidas en QuietBox 2 (4x Blackhole p300c, 180 W TDP, `ttnn==0.83.0`, ISL 512, OSL 128, 1 usuario):

| Perfil | Chips | TTFT (ms) | pp (tok/s) | tg (tok/s) | Vatios | J/tok |
|---|---:|---:|---:|---:|---:|---:|
| p150 | 1 | 598,9 | 854,9 | 91,09 | 67,4 | 0,690 |
| p300 | 2 | 500,8 | 1.022,4 | 110,59 | 113,5 | 0,977 |
| p300x2 | 4 | 477,9 | 1.071,3 | 130,11 | 199,9 | 1,388 |

Mediciones de d4096 (tg): 89,80 (p150), 110,94 (p300), 128,05 (p300x2). Los datos de KL divergence y answer-check accuracy se remiten a la model card de Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix.

## Requisitos de hardware

- Acelerador obligatorio: Tenstorrent Blackhole (P150 para perfil de 1 chip; p300c para los perfiles multi-chip), con TT-KMD >= 2.11.
- Host: Linux x86_64. El `install.sh` aprovisiona SFPI 7.96.0 en el venv del bundle si falta.
- Memoria de pesos: 19,55 GB en `bfp4-packed/`. No es compatible con GPU NVIDIA/AMD; la ejecucion esta acoplada a Tensix.
- No cabe en consumer GPU: no hay backend CUDA/ROCm en este bundle.
- Despliegue: `tt-model` (tt-model-manager) con `tt-model pull ... --with-weights` y `tt-model serve --port 20000`; servidor HTTP compatible con OpenAI.
- Concurrencia: `max_num_seqs = 1` (una peticion a la vez).
- Latencia y throughput: ver tabla de benchmarks (TTFT 477,9-598,9 ms; tg 91,09-130,11 tokens/s; consumo 67,4-199,9 W).
- Primer arranque lento: empaqueta caches locales de MoE y compila kernels TT-NN por longitud de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Ejecucion |
|---|---|---|---|---|
| Este bundle (Xylolabs, Nemotron-3.5-Lightning-30B-A3B-tt-model) | 30B totales / 3B activos | 4.224 tokens (servidor) | openmdw-1.1 + Apache-2.0 | Tenstorrent Blackhole |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales / 3B activos | no disponible en este bundle | openmdw-1.1 | GPU NVIDIA (BF16) |
| Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix | 30B totales / 3B activos | no disponible | openmdw-1.1 | Tenstorrent (pesos) |
| Alternativas de otros fabricantes con MoE ~30B/3B activos | no disponible | no disponible | no disponible | no disponible |

La comparativa directa se limita a las variantes del propio Nemotron-3.5-Lightning publicadas por NVIDIA y por Xylolabs; no se dispone en la informacion de modelos de terceros con especificaciones confirmadas para cruzarlos.

## Limitaciones y advertencias

- El servidor empaquetado es de una sola peticion concurrente (`max_num_seqs = 1`) y ventana maxima de 4.224 tokens; no apto para cargas multi-usuario sin ampliacion.
- El primer arranque es lento por compilacion de kernels TT-NN y empaquetado de caches MoE; hay que provisionar tiempo y disco.
- Requiere hardware Tenstorrent Blackhole; no existe backend GPU en este bundle, por lo que no es portable sin reempaquetar.
- Riesgo de alucinacion: no se aportan datos de evaluacion en este bundle; los pesos del modelo base de NVIDIA son los responsables del comportamiento linguistico.
- Idioma: no hay informacion sobre cobertura multilingue; asumir uso principal en ingles hasta validar.
- Restricciones de licencia: los pesos siguen openmdw-1.1 (NVIDIA); consultar `LICENSE-MODEL` para uso comercial. El codigo del bundle es Apache-2.0 (`LICENSE`, `NOTICE`), copyright 2026 Jiyong Youn (hletrd) y Xylolabs Inc.
- Proyecto comunitario: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Cambios recientes (2026-12-27) modifican el formato de resultados de herramientas y la gestion de errores; se recomienda hacer pull de nuevo antes de desplegar.
- No hay forma de activar thinking por defecto sin tocar el cliente: debe enviarse `chat_template_kwargs.enable_thinking: true` en cada peticion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-tt-model
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Pesos Tenstorrent-Tensix del mismo autor: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq (assets del README): https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
