# Xylolabs/Qwen3-VL-8B-Instruct-tt-model

## Resumen

Qwen3-VL-8B-Instruct-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo Qwen3-VL-8B-Instruct de Qwen en hardware Tenstorrent Blackhole P150 (un chip, 32 GB de GDDR6). No se trata de un entrenamiento nuevo, sino de un bundle con scripts, servidor compatible con la API de OpenAI y pesos cuantizados en bfp4 (8,32 GB) para el stack tensix-runner/tensix-kernels sobre ttnn 0.83.0.

El modelo base es un transformer de 8.000 millones de parametros con capacidades de vision-lenguaje y 4.224 tokens de contexto por defecto en este despliegue. La relevancia de esta ficha es que demuestra la inferencia de un modelo de 8B en un acelerador no-GPU (ASIC Tenstorrent), con metricas de throughput (hasta 106 tok/s de generacion y 7.547 tok/s de prefill en configuracion de 4 chips) y consumo (83,7-223,8 W) que permiten evaluar alternativas de silicio para servir LLM en local.

Es un proyecto comunitario independiente, no afiliado a Tenstorrent, con licencia Apache-2.0 y orientado a despliegue single-user (max_num_seqs=1) y solo texto por el endpoint HTTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-VL-8B-Instruct); cuantizacion bfp4-packed para Tenstorrent |
| Parametros totales | 8B (segun nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.224 tokens por defecto en este despliegue |
| Tipos de cuantizacion | bfp4-packed (8,32 GB de pesos) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts, servidor y pesos; pesos conservan licencia upstream apache-2.0) |
| Formato de pesos | bfp4-packed, cargados desde Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix (revision f985ec5ea9a2) |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct es un transformer multimodal de 8.000 millones de parametros desarrollado por Qwen (Alibaba), orientado a instrucciones con soporte de vision-lenguaje. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

Este paquete concreto no reentrena el modelo: lo cuantiza a bfp4 y provee el runtime para ejecutarlo en Tenstorrent Blackhole. El stack incluye tensix-runner y tensix-kernels con commits fijados en install.sh, sobre ttnn 0.83.0, y expone un servidor HTTP compatible con OpenAI. La cuantizacion bfp4-packed reduce los pesos a 8,32 GB para caber en un chip P150 de 32 GB GDDR6. El despliegue opera sin MTP (multi-token prediction) y con compilacion de kernels TT-NN por longitud de prompt en la primera ejecucion.

## Capacidades

- Generacion de texto autoregresiva con plantilla indicada para instrucciones (Instruct).
- Tool calling y function calling, con soporte verificado via `tt-model check --tools`.
- Capacidades de vision-lenguaje en el modelo base, aunque no enrutadas por el endpoint HTTP de este bundle (solo texto servido).
- Razonamiento multi-paso y modo agente, heredado de Qwen3-VL.
- Capacidades multilingues del modelo base (idiomas exactos no disponibles en la informacion).
- Servidor HTTP compatible con OpenAI para integracion directa con clientes y SDK estandar.
- Gestion de ciclo de vida del modelo con tt-model (pull, serve, check, stop).

## Casos de uso

- Servicio de generacion de texto en local sobre ASIC Tenstorrent: usar `tt-model serve` para exponer un endpoint compatible con OpenAI y consumir desde aplicaciones existentes sin adaptar SDK.
- Prototipado de agentes con tool calling: `tt-model check --tools` valida el soporte de herramientas; suitable para flujos agente-invocacion en entornos de baja concurrencia.
- Evaluacion de silicio alternativo a GPU: medir TTFT (67,8-129 ms), throughput de prefill (3.970-7.547 tok/s) y consumo (83,7-223,8 W) frente a GPUs comerciales para decidir compras de hardware.
- Despliegue en entornos academicos o de investigacion con requisito de consumo bajo: configuracion P150 un chip a 83,7 W permite inferencia 8B en laboratorio.
- Generacion de codigo asistida en estacion de trabajo local: con tool calling y modelo Instruct, util para completar y explicar fragmentos en IDE siempre que la ventana de 4.224 tokens sea suficiente.
- Servicio single-user de resumen o transformacion de texto en entornos con datos sensibles que no pueden salir a la nube: al ejecutarse en Blackhole local, los datos no salen del host.
- Banco de pruebas para desarrolladores de kernels Tenstorrent: el bundle fija commits y versiones (ttnn 0.83.0, SFPI 7.96.0), util como base reproducible para experimentar con tensix-kernels.

## Benchmarks y rendimiento

Rendimiento medido en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion sin MTP, ttnn 0.83.0). ISL 512, OSL 128, 1 usuario:

| Perfil | Chips | TTFT (ms) | Prefill (tok/s) | Generacion (tok/s) | Consumo (W) | J/token |
|---|---:|---:|---:|---:|---:|---:|
| p150 | 1 | 129,0 | 3.970,4 | 64,04 | 83,7 | 1,261 |
| p300 | 2 | 92,6 | 5.529,5 | 87,09 | 131,6 | 1,450 |
| p300x2 | 4 | 67,8 | 7.547,1 | 106,02 | 223,8 | 1,942 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/nVRAM: pesos bfp4-packed de 8,32 GB; requiere un chip Tenstorrent Blackhole con 32 GB GDDR6.
- Hardware: Linux x86_64, chip Blackhole P150 (un chip), TT-KMD >= 2.11. Configuraciones multi-chip p300 (2 chips) y p300x2 (4 chips) con mejores prestaciones.
- No cabe en GPU consumer: este bundle esta disenado especificamente para ASIC Tenstorrent, no para CUDA.
- Opciones de despliegue: tt-model (pull/serve/check/stop), servidor HTTP compatible con OpenAI; los tags mencionan vllm, aunque la ejecucion principal es sobre tensix-runner/ttnn.
- Latencia y throughput: ver tabla de benchmarks (TTFT 67,8-129 ms; 64-106 tok/s de generacion; 3.970-7.547 tok/s de prefill).
- Otros requisitos: SFPI 7.96.0 (provisionado por install.sh); compilacion de kernels TT-NN en primer lanzamiento hacia `.tt-cache`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-8B-Instruct-tt-model | 8B | 4.224 tokens (por defecto) | Blackhole P150/P300 (Tenstorrent) | Apache-2.0 | HF (esta ficha) |
| Qwen/Qwen3-VL-8B-Instruct | 8B | no disponible en esta ficha | GPUs CUDA (referencia del modelo base) | Apache-2.0 | HF |
| Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix | 8B | no disponible | Tenstorrent Blackhole | Apache-2.0 | HF (fuente de pesos) |

La comparativa se limita a estas referencias obtenidas de la informacion disponible; no se dispone de datos de rendimiento de modelos alternativos en el mismo hardware.

## Limitaciones y advertencias

- Solo texto: las entradas de imagen y audio del modelo base no se enrutan por el endpoint HTTP de este bundle.
- Servicio single-user: `max_num_seqs: 1`; no apto para concurrencia alta sin cambios.
- Contexto limitado a 4.224 tokens por defecto.
- Primer lanzamiento lento: compila kernels TT-NN por longitud de prompt hacia `.tt-cache`.
- Requisitos estrictos: Linux x86_64, chip Blackhole con 32 GB GDDR6 y TT-KMD >= 2.11.
- Proyecto comunitario independiente: no afiliado ni patrocinado por Tenstorrent Inc.
- Riesgo de alucinacion y sesgos heredados del modelo base; no se documentan evaluaciones de seguridad en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero los pesos conservan la licencia upstream (apache-2.0); el despliegue en produccion esta limitado por el hardware propietario.
- Idiomas soportados no especificados en la ficha; verificar en el modelo base antes de produccion multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
