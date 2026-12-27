# Xylolabs/Sophon-Realtime-32B-Flash-tt-model

## Resumen

Sophon-Realtime-32B-Flash-tt-model es un bundle de despliegue publicado por Xylolabs que permite ejecutar el modelo de texto adventists-ai/Sophon-Realtime-32B-Flash-BF16 sobre aceleradores Tenstorrent Blackhole. No se trata de un modelo nuevo, sino de un paquete de scripts, manifiesto y pesos cuantizados en formato bfp4d-packed (28,16 GB) optimizados para el stack TT-NN (ttnn 0.83.0), con un servidor HTTP compatible con la API de OpenAI.

La relevancia de este bundle radica en que traslada un modelo de 32.000 millones de parametros a hardware no NVIDIA (Blackhole P150 de un solo chip, o configuraciones multi-chip p300 y p300x2 en QuietBox 2), con metricas de rendimiento publicadas de principio a fin: TTFT, tokens prefill por segundo (pp), tokens generados por segundo (tg) y consumo energetico.

El modelo base es de tipo instruct/chat con soporte para tool calling, segun el propio bundle, y se sirve con un enfoque de peticion unica (`max_num_seqs = 1`) y longitud maxima de modelo de 4224 tokens. La licencia del bundle es Apache-2.0 y la de los pesos sigue la del modelo base, tambien Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura detallada no disponible; derivada de Sophon-Realtime-32B-Flash-BF16) |
| Parametros totales | 32B (indicado en el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224`) |
| Tipos de cuantizacion | bfp4d-packed (formato nativo Tensix Blackhole) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | bfp4d-packed (28,16 GB) y BF16 en el modelo base |

## Arquitectura y entrenamiento

El bundle no documenta la arquitectura interna ni el proceso de entrenamiento del modelo base, adventists-ai/Sophon-Realtime-32B-Flash-BF16. Se sabe que el modelo base se distribuye en BF16 y que este repositorio contiene una conversion a bfp4d-packed, un formato de bloque flotante de 4 bits implementado por Xylolabs (repo tensix-bfp-gptq) para las unidades Tensix de Blackhole.

En la parte de despliegue, el bundle utiliza tensix-runner y tensix-kernels (commits fijados en `install.sh`) sobre ttnn 0.83.0. La primera ejecucion compila kernels TT-NN por longitud de prompt en un directorio `.tt-cache`. El informe de fidelidad (divergencia KL y tasa de acierto de respuestas) se publica en el repositorio de pesos Xylolabs/Sophon-Realtime-32B-Flash-Tenstorrent-Tensix, no en este bundle.

## Capacidades

- Generacion de texto mediante servidor HTTP compatible con OpenAI.
- Soporte de tool calling (verificado con `tt-model check --tools`).
- Modo chat/instruct heredado del modelo base.
- Uso mediante agentes de codigo: el README propone que un agente ejecute la instalacion y el arranque directamente.
- Capacidades multilingues: no disponibles.
- Razonamiento, codigo, matematicas o vision especificos: no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado en hardware Tenstorrent: evaluar el rendimiento real de un modelo de 32B sobre Blackhole P150 sin depender de GPU NVIDIA, usando `tt-model pull` y `tt-model serve`.
- Servicio local de un solo usuario: el servidor opera con `max_num_seqs = 1`, lo que encaja en asistentes interactivos individuales con baja concurrencia.
- Automatizacion con tool calling en bucle cerrado: ejecutar tareas donde el modelo llama a funciones definidas por el usuario (por ejemplo, consultas a bases de datos internas) con latencia interactiva de ~17 tokens/s en un chip.
- Investigacion sobre cuantizacion bfp4 en silicio: comparar calidad (KL, acierto de respuestas) frente al modelo BF16 original para validar formatos de bloque de 4 bits.
- Inferencia en entornos con presupuesto energetico restringido: el perfil p150 consume 88,9 W con 5,086 J/tok, adecuado para despliegues donde el consumo importa mas que el throughput.
- Despliegue multi-chip en QuietBox 2: escalar de 1 a 4 chips (p150 a p300x2) para mejorar throughput de 17,31 a 37,65 tokens/s con el mismo modelo y cuantizacion.
- Evaluacion de stacks alternativos a CUDA/vLLM en entornos documentados como parte del ecosistema `tt-model-catalog`, `tt-model-manager` y `tt-model-cache`.

## Benchmarks y rendimiento

Datos publicados en el README del bundle (QuietBox 2, 4x Blackhole p300c, 180 W TDP, ttnn 0.83.0; ISL 512, OSL 128, 1 usuario):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 538,6 | 950,7 | 17,31 | 88,9 | 5,086 | 1 chip bfp4d-packed |
| p300 | 512 | 128 | 1 | 312,9 | 1636,4 | 28,94 | 165,9 | 5,542 | 2 chips bfp4d-packed |
| p300x2 | 512 | 128 | 1 | 232,3 | 2203,6 | 37,65 | 280,6 | 7,144 | 4 chips bfp4d-packed |

Con longitud de secuencia de 4096 (d4096) los valores de generacion son 16,28 (p150), 26,67 (p300) y 34,77 (p300x2) tokens/s. No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Acelerador: Tenstorrent Blackhole P150 (1 chip) o configuraciones p300/p300x2 en QuietBox 2 (hasta 4 chips p300c, 180 W TDP). No funciona en GPU convencional.
- Sistema operativo: Linux x86_64.
- Stack: TT-KMD >= 2.11, ttnn 0.83.0, tt-model (tenstorrent/tt-model-manager), SFPI 7.96.0 provisionado por `install.sh` si es necesario.
- Almacenamiento: pesos bfp4d-packed de 28,16 GB, mas cache de compilacion de kernels en `.tt-cache`.
- Memoria: no se indica VRAM/HBM especifica; el modelo cabe en un unico Blackhole P150 segun el perfil publicado.
- Despliegue: servidor HTTP OpenAI-compatible incluido en el bundle (`tt-model serve ... --port 20000`).
- Latencia y throughput: TTFT de 232,3-538,6 ms y 17,31-37,65 tokens/s segun numero de chips (tabla anterior).
- Compilacion inicial: la primera ejecucion compila kernels TT-NN por longitud de prompt, por lo que el arranque en frio es mas lento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Estado |
|---|---|---|---|---|---|
| Sophon-Realtime-32B-Flash-tt-model | 32B (bfp4d-packed) | 4224 | Blackhole P150 / p300 / p300x2 | Apache-2.0 | Publicado (2026-12-20) |
| Sophon-Realtime-32B-Flash-BF16 (base, adventists-ai) | 32B | no disponible | GPU CUDA convencional (no verificado) | Apache-2.0 | Distribucion en BF16 |
| Sophon-Realtime-32B-Flash-Tenstorrent-Tensix (Xylolabs) | 32B (bfp4d-packed) | no disponible | Tenstorrent Tensix | Apache-2.0 | Repositorio de pesos con datos de fidelidad |

No se dispone de datos de comparacion con modelos de la misma categoria fuera de la familia Sophon-Realtime-32B-Flash.

## Limitaciones y advertencias

- Servidor de peticion unica: `max_num_seqs = 1` impide atender peticiones concurrentes; no adecuado para cargas multi-usuario.
- Ventana de contexto reducida a 4224 tokens, por debajo de modelos de 32B tipicos (32k-128k).
- La primera arranque compila kernels TT-NN por longitud de prompt; prompts de longitudes no vistas anaden latencia.
- Dependencia de un hardware muy especifico (Blackhole P150), kernel driver TT-KMD >= 2.11 y ttnn 0.83.0 fijado; versiones distintas pueden romper la ejecucion.
- Idiomas soportados y sesgos no documentados: no se ha publicado ninguna informacion al respecto.
- Riesgo de alucinacion y calidad de cuantizacion bfp4: los datos de KL y acierto de respuestas estan en el repositorio de pesos, no en este bundle; hay que consultarlos antes de usar en produccion.
- Licencia Apache-2.0 para scripts y pesos; los scripts llevan aviso de copyright de Jiyong Youn (hletrd) y Xylolabs Inc.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de esa compania.
- Cero descargas y cero likes en Hugging Face en el momento de la ficha (actualizado 2026-12-27): comunidad practicamente inexistente, sin validacion externa.

## Enlaces

- Hugging Face (bundle): https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-tt-model
- Modelo base (BF16): https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash-BF16
- Pesos Tenstorrent Tensix (bfp4d-packed): https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-Tenstorrent-Tensix
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
