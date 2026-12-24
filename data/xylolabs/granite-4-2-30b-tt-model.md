# Xylolabs/granite-4.2-30b-tt-model

## Resumen

`Xylolabs/granite-4.2-30b-tt-model` es un paquete de despliegue (bundle) que permite ejecutar el modelo de texto `ibm-granite/granite-4.2-30b` de IBM sobre aceleradores Tenstorrent Blackhole, en concreto sobre una única chip `P150` mediante la ruta TT-NN estándar de `tensix-runner` con `ttnn==0.83.0`. No es un modelo nuevo: es una integración de inferencia con pesos cuantizados en formato `bfp4-packed` (17,66 GB) alojados en `Xylolabs/granite-4.2-30b-Tenstorrent-Tensix` y expuestos a través de un servidor HTTP compatible con la API de OpenAI.

El paquete está pensado para desarrolladores que quieren servir un modelo de 30 mil millones de parámetros en hardware Tenstorrent sin pasar por GPUs NVIDIA, usando el gestor `tt-model` de Tenstorrent (`tt-model pull`, `tt-model serve`, `tt-model check`). Incluye manifiesto, scripts de instalación (que provisionan SFPI 7.96.0 en el entorno virtual del bundle) y configuración de compilación de kernels TT-NN en caché `.tt-cache`.

Su relevancia es doble: por un lado demuestra que un modelo denso de 30B puede ejecutarse en una sola chip Blackhole con cuantización de 4 bits en bloque (bfp4), con un TTFT de 382,7 ms y 10,20 tokens/s en el perfil `p150`; por otro, sirve como referencia reproducible de portabilidad de modelos open source a aceleradores alternativos. El proyecto es una iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `ibm-granite/granite-4.2-30b`); el bundle usa la ruta TT-NN (`tensix-runner`) sobre Blackhole |
| Parametros totales | 30B (segun el nombre y el modelo base); numero exacto no disponible en la informacion proporcionada |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4224 tokens en el servidor incluido (`max_model_len = 4224`); el contexto nativo del modelo base no se detalla en la informacion disponible |
| Tipos de cuantizacion | `bfp4` / `bfp4-packed` (4 bits en bloque, formato Tenstorrent Blackhole); pesos en 17,66 GB |
| Idiomas soportados | No disponible (la model card no lista idiomas; los del modelo base no se detallan aqui) |
| Licencia | Apache-2.0 (scripts y manifiesto del bundle; pesos bajo la licencia del modelo base, Apache-2.0) |
| Formato de pesos | `bfp4-packed` en el repositorio de pesos `Xylolabs/granite-4.2-30b-Tenstorrent-Tensix` (rev `ff99400f244c`); no es safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo subyacente es `ibm-granite/granite-4.2-30b`, un transformer denso de 30B parámetros de la familia Granite de IBM. Esta ficha no cubre su entrenamiento original: la model card del bundle no describe datos de entrenamiento, tokens vistos, composición del dataset ni fases de RLHF/DPO, por lo que esos datos se consideran no disponibles en la información proporcionada.

La innovación técnica del bundle es de despliegue, no de entrenamiento: los pesos se almacenan en formato `bfp4-packed` (cuantización de 4 bits en bloque propia de Blackhole) y se ejecutan mediante los kernels TT-NN de `tensix-runner` sobre `ttnn==0.83.0`. La primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`; `install.sh` provisiona SFPI 7.96.0 en el entorno virtual del bundle si es necesario. El servidor expone una API compatible con OpenAI en el puerto configurado (20000 por defecto) y soporta comprobación de tool calling con `tt-model check --tools`.

## Capacidades

- Generación de texto autoregresiva en inglés y otros idiomas del modelo base (idiomas exactos no disponibles en la información proporcionada).
- Razonamiento y respuesta a instrucciones heredados de Granite 4.2 30B.
- Tool calling / function calling: el bundle incluye la comprobación `tt-model check --tools`.
- Servidor HTTP compatible con OpenAI (`tt-model serve`), lo que facilita integración con clientes estándar.
- Ejecución en aceleradores Tenstorrent Blackhole `P150` (1 chip), con perfiles multi-chip `p300` (2 chips) y `p300x2` (4 chips) medidos en QuietBox 2.
- Modo de compilación en caché por longitud de prompt (`.tt-cache`) para reducir latencia en arranques posteriores.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Inferencia de texto en hardware Tenstorrent: servir Granite 4.2 30B en una chip Blackhole P150 mediante `tt-model pull` y `tt-model serve`, útil para equipos que quieren evaluar alternativas a GPU NVIDIA en entornos de borde o laboratorio.
- Asistentes de código en local para un único usuario: con 4224 tokens de contexto y 10,20 tokens/s en `p150`, encaja en flujos interactivos de autocompletado y explicación de código donde la concurrencia no es crítica.
- Pruebas de integración con API OpenAI: el servidor compatible permite apuntar clientes existentes (SDKs de OpenAI, LangChain, etc.) al puerto 20000 sin cambios de código, ideal para validar pipelines de agentes en hardware alternativo.
- Evaluación de tool calling en pipelines de agentes: `tt-model check --tools` permite verificar el soporte de llamadas a funciones antes de desplegar un agente de un solo paso o multi-paso en el entorno.
- Benchmarking de cuantización bfp4: el bundle y los perfiles `p150`, `p300` y `p300x2` sirven para medir TTFT, throughput y consumo (65,2 W en `p150`) y comparar con implementaciones GPU del mismo modelo base.
- Prototipado de despliegues multi-chip: los perfiles `p300` (2 chips, 13,38 tokens/s) y `p300x2` (4 chips, 14,16 tokens/s) permiten estudiar el escalado en QuietBox 2 antes de decidir una arquitectura de despliegue.
- Docencia y experimentación con aceleradores abiertos: el repositorio documenta requisitos (Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0) y comandos de ciclo de vida (`pull`, `serve`, `check`, `stop`), lo que facilita reproducir el entorno en un aula o laboratorio.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card (medidos en QuietBox 2 con 4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`, ISL 512, OSL 128, 1 usuario):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Consumo (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 382,7 | 1.338,0 | 10,20 | 65,2 | 6,410 | 1 chip bfp4 (d4096: 9,80) |
| p300 | 512 | 128 | 1 | 268,7 | 1.905,2 | 13,38 | 103,4 | 7,772 | 2 chips bfp4-packed (d4096: 12,73) |
| p300x2 | 512 | 128 | 1 | 266,0 | 1.924,9 | 14,16 | 183,7 | 13,030 | 4 chips bfp4-packed (d4096: 13,44) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card remite a `Xylolabs/granite-4.2-30b-Tenstorrent-Tensix` para divergencia KL y precisión de comprobación de respuestas, pero no se incluyen cifras en esta fuente.

## Requisitos de hardware

- Acelerador: Tenstorrent Blackhole `P150` (1 chip) como mínimo; perfiles opcionales `p300` (2 chips) y `p300x2` (4 chips) en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP).
- Sistema: Linux x86_64, TT-KMD >= 2.11 y `tt-model-manager` instalado.
- Software: `ttnn==0.83.0`, SFPI 7.96.0 (lo provisiona `install.sh` en el entorno virtual del bundle) y `tensix-runner`.
- Espacio en disco: pesos `bfp4-packed` de 17,66 GB, más caché de compilación `.tt-cache`.
- Memoria: no se especifica VRAM/HBM necesaria; el dato disponible es el tamaño de los pesos (17,66 GB) y los perfiles de consumo (65,2 W en `p150`, 103,4 W en `p300`, 183,7 W en `p300x2`).
- No es compatible con GPU consumer NVIDIA/AMD: la ruta de ejecución es exclusiva de Tenstorrent Blackhole con TT-NN.
- Despliegue: `tt-model pull`, `tt-model serve --port 20000`, `tt-model check`, `tt-model stop`; servidor HTTP compatible con OpenAI.
- Latencia y throughput: TTFT de 382,7 ms y 10,20 tokens/s en `p150` para ISL 512 / OSL 128; hasta 14,16 tokens/s en `p300x2`. La primera petición de cada longitud de prompt compila kernels TT-NN.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-30b-tt-model | 30B (denso) | 4224 tokens en el servidor | tt 10,20 tok/s (p150); TTFT 382,7 ms | Apache-2.0 | Bundle para Blackhole P150 |
| ibm-granite/granite-4.2-30b | 30B (denso) | No disponible en esta fuente | No disponible en esta fuente | Apache-2.0 | Pesos estándar en Hugging Face |
| Xylolabs/granite-4.2-30b-Tenstorrent-Tensix | 30B (denso) | No disponible | Incluye KL y precisión de respuesta (no detalladas) | Apache-2.0 (pesos del base) | Repositorio de pesos bfp4-packed |

No se dispone de datos de rendimiento de alternativas GPU en la información proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Servidor de una sola petición simultánea: `max_num_seqs = 1`, no apto para cargas con concurrencia real sin encolar peticiones.
- Ventana de contexto limitada a 4224 tokens en el servidor incluido, inferior a la del modelo base si este la amplía.
- La primera ejecución compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que añade latencia inicial.
- Dependencia estricta de hardware y software: Blackhole P150, TT-KMD >= 2.11, `ttnn==0.83.0` y SFPI 7.96.0; sin soporte para GPU convencionales.
- Riesgo de alucinación y sesgos heredados del modelo base Granite 4.2 30B; la model card no documenta evaluaciones de sesgo ni de seguridad.
- Idiomas soportados no documentados en esta ficha; conviene verificar el comportamiento multilingüe en el modelo base antes de producción.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc. (marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.).
- Licencia Apache-2.0 en scripts y manifiesto del bundle; los pesos siguen la licencia Apache-2.0 declarada por `ibm-granite/granite-4.2-30b`. Verificar el NOTICE y las condiciones del modelo base antes de uso comercial.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/granite-4.2-30b-tt-model
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Pesos bfp4-packed: https://huggingface.co/Xylolabs/granite-4.2-30b-Tenstorrent-Tensix
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tt-model-manager`: https://github.com/tenstorrent/tt-model-manager
- Repositorio `tensix-bfp-gptq` (referenciado en los recursos gráficos de la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
