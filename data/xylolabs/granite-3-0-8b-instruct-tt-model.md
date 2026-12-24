# Xylolabs/granite-3.0-8b-instruct-tt-model

## Resumen

`Xylolabs/granite-3.0-8b-instruct-tt-model` es un paquete de despliegue (bundle) que permite ejecutar el modelo `ibm-granite/granite-3.0-8b-instruct` de IBM sobre aceleradores Tenstorrent Blackhole, concretamente una única chip P150. Lo publica Xylolabs Inc. como proyecto comunitario independiente, sin afiliación con Tenstorrent Inc. No es un modelo entrenado desde cero: es una adaptación de inferencia con pesos cuantizados en formato bfp8 (block floating point de 8 bits) empaquetados, de 9,28 GB.

El problema que resuelve es la portabilidad: permite servir un LLM de 8.000 millones de parámetros con una API HTTP compatible con OpenAI sobre hardware Tenstorrent, usando `tensix-runner` con la ruta estándar TT-NN sobre `ttnn==0.83.0`. El bundle incluye scripts y manifiesto bajo Apache-2.0, mientras que los pesos heredan la licencia Apache-2.0 del modelo base de IBM.

Es relevante ahora porque amplía el ecosistema de inferencia más allá de GPU NVIDIA/AMD: ofrece métricas medidas en QuietBox 2 (4x Blackhole p300c, 180 W TDP) con TTFT de 118,7 ms para 512 tokens de entrada y 128 de salida en una sola chip. El contexto efectivo del servidor está limitado a `max_model_len = 4224`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de granite-3.0-8b-instruct; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 8.000 millones (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4224 tokens en el servidor OpenAI (`max_model_len = 4224`) |
| Tipos de cuantizacion | bfp8 empaquetado (`bfp8-packed/`) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (scripts y manifiesto Apache-2.0; pesos heredan Apache-2.0 de ibm-granite/granite-3.0-8b-instruct) |
| Formato de pesos | bfp8-packed, 9,28 GB (cargados desde Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix, revision `4cc835b5d93c`) |

## Arquitectura y entrenamiento

El bundle no define un entrenamiento nuevo: envuelve `ibm-granite/granite-3.0-8b-instruct` para ejecutarse sobre Blackhole P150 mediante `tensix-runner` (ruta stock TT-NN) y `ttnn==0.83.0`, exponiendo un servidor HTTP compatible con OpenAI. Los pesos se almacenan en formato bfp8 empaquetado (9,28 GB), lo que reduce el tamaño respecto a precisión completa y permite cargarlos en el acelerador. La información proporcionada no detalla la composición del dataset de entrenamiento del modelo base, datos de RLHF o DPO, ni innovaciones de atención.

El despliegue requiere Linux x86_64, Blackhole P150, TT-KMD ≥ 2.11 y `tt-model` (tt-model-manager). `install.sh` provisiona SFPI 7.96.0 en el entorno virtual del bundle si es necesario. El primer arranque compiló los kernels TT-NN en unos 5 minutos (4 núcleos de un Ryzen 9 9950X); los arranques posteriores tardaron 48 segundos.

## Capacidades

- Generacion de texto autoregresiva con pipeline `text-generation`.
- Servidor HTTP compatible con OpenAI, consumible con clientes estándar.
- Prueba de soporte de tool calling: el quickstart incluye `tt-model check --tools`, lo que indica que el bundle expone comprobación de llamada a herramientas.
- Soporte de peticiones de inferencia con TTFT y throughput medidos (ver benchmarks).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido, visión o audio: no disponibles.
- Funcionamiento mono-petición (`max_num_seqs = 1`).

## Casos de uso

- Servicio de inferencia interno sobre hardware Tenstorrent: se despliega con `tt-model serve` y una API compatible con OpenAI para un equipo que ya dispone de QuietBox 2 o un acelerador Blackhole P150 y quiere ejecutar un modelo de 8B sin GPU NVIDIA.
- Prototipado de asistentes de chat en contexto corto: con 4224 tokens de ventana, encaja en conversaciones acotadas, resúmenes de documentos breves y clasificación con prompt incluido.
- Evaluación de tool calling en entornos de laboratorio: el bundle incluye `tt-model check --tools` para validar la integración de llamadas a herramientas antes de conectar el modelo a un orquestador.
- Validación de rendimiento hardware-software: las cifras de TTFT, pp, tg y J/tok publicadas permiten comparar configuraciones (p150, p300, p300x2) en laboratorio con cargas de 512/128 tokens.
- Inferencia de baja concurrencia en entornos embebidos o de borde con presupuesto energético: las mediciones indican 68 W en una chip P150 y 100,6 W en p300 para la prueba de referencia, lo que facilita planificar despliegues con límites térmicos.
- Base para reempaquetar otros modelos de la familia Granite o cuantizaciones alternativas: los scripts del bundle (Apache-2.0) sirven de plantilla para adaptar modelos al formato bfp8-packed de Tenstorrent.
- Pruebas de regresión de cuantización: el bundle remite al repositorio de pesos de Xylolabs para consultar divergencia KL y precisión de verificación de respuestas, útil como referencia en pipelines de evaluación.

## Benchmarks y rendimiento

| Profile | ISL | OSL | Users | TTFT (ms) | pp (tokens/s) | tg (tokens/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 118,7 | 4.314,4 | 28,62 | 68,0 | 2,372 | 1 chip bfp8-packed (d4096: 26,77) |
| p300 | 512 | 128 | 1 | 96,4 | 5.310,0 | 30,80 | 100,6 | 3,296 | 2 chips bfp8-packed (d4096: 28,70) |
| p300x2 | 512 | 128 | 1 | 98,3 | 5.207,0 | 33,51 | 182,5 | 5,492 | 4 chips bfp8-packed (d4096: 31,05) |

Medido en QuietBox 2 (4x Blackhole p300c, 180 W TDP, `ttnn==0.83.0`). No se han publicado resultados de benchmarks de calidad de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible; el author remite a `Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix` para la divergencia KL y la precisión de verificación de respuestas.

## Requisitos de hardware

- VRAM/acelerador: requiere una chip Tenstorrent Blackhole P150 como mínimo; los pesos bfp8-packed ocupan 9,28 GB en almacenamiento.
- Perfiles validados: P150 (1 chip), p300 (2 chips) y p300x2 (4 chips); el entorno de medición fue QuietBox 2 (4x Blackhole p300c, 180 W TDP).
- Consumo medido en la prueba de referencia: 68,0 W en p150; 100,6 W en p300; 182,5 W en p300x2.
- No es compatible con GPU consumer NVIDIA/AMD: no se menciona soporte para CUDA, ROCm ni Metal.
- Software: Linux x86_64, TT-KMD ≥ 2.11, `tt-model` (tt-model-manager), `ttnn==0.83.0`, SFPI 7.96.0 (provisionado por `install.sh`).
- Despliegue: `tt-model pull ... --with-weights`, `tt-model serve ... --port 20000`, `tt-model check`, `tt-model stop`. Servidor HTTP compatible con OpenAI.
- Latencia y throughput: TTFT de 96,4–118,7 ms y generación de 28,62–33,51 tokens/s para 512/128 tokens con un usuario.
- Tiempo de arranque: ~5 minutos la primera vez (compilación de kernels TT-NN en 4 núcleos de Ryzen 9 9950X) y 48 segundos en arranques posteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Hardware |
|---|---|---|---|---|---|
| Xylolabs/granite-3.0-8b-instruct-tt-model | 8B | 4224 en servidor | 28,62–33,51 tg tokens/s; TTFT 96,4–118,7 ms | Apache-2.0 | Blackhole P150 (y p300/p300x2) |
| ibm-granite/granite-3.0-8b-instruct | 8B | no disponible en la informacion proporcionada | no disponible | Apache-2.0 | GPU NVIDIA/AMD con backends habituales |
| Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix | 8B (bfp8-packed, 9,28 GB) | no disponible | Referencia de KL y answer-check | Apache-2.0 | Blackhole P150 |

Las cifras de rendimiento de los modelos comparables no se han incluido porque la información disponible no les asigna métricas equivalentes.

## Limitaciones y advertencias

- Servidor mono-petición: `max_num_seqs = 1`, por lo que no soporta concurrencia real. No sirve como backend de producción multiusuario sin añadir colas o réplicas.
- Ventana de contexto limitada a 4224 tokens (`max_model_len`), inferior a la del modelo base probablemente configurable en otros backends.
- Primer arranque lento (~5 minutos) por compilación de kernels TT-NN; el tiempo de arranque debe contemplarse en despliegues con reinicios frecuentes.
- Licencia: los scripts y el manifiesto son Apache-2.0, y los pesos heredan Apache-2.0 del modelo base. Es obligatorio conservar avisos de licencia y copyright.
- Proyecto comunitario independiente: no afiliado, avalado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Riesgo de alucinación del modelo base Granite-3.0-8b-instruct: no hay evaluación de calidad publicada en esta ficha que acote su tasa de errores en tareas abiertas.
- Idiomas soportados no documentados en la información disponible: conviene validar el comportamiento en castellano antes de usarlo en producción.
- Dependencias rígidas de versiones (`ttnn==0.83.0`, TT-KMD ≥ 2.11, SFPI 7.96.0): incompatibilidades de versión pueden impedir la carga del bundle.
- Sin datos de soporte de visión, audio ni modo de razonamiento extendido.

## Enlaces

- Hugging Face (bundle): https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-tt-model
- Pesos cuantizados: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Proyecto tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
