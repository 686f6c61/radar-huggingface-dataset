# Xylolabs/Qwen4-35B-A3B-tt-model

## Resumen

Xylolabs/Qwen4-35B-A3B-tt-model es un paquete de despliegue ("tt-model") que permite ejecutar el modelo Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros totales, sobre una unica chip Tenstorrent Blackhole P150. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y combina scripts de instalacion, un servidor HTTP compatible con la API de OpenAI y pesos cuantizados en formato BFP4 alojados en un repositorio separado (Xylolabs/Qwen4-35B-A3B-Tenstorrent-Tensix).

El modelo resuelve un problema de infraestructura: llevar un MoE grande a aceleradores Tensix (Blackhole) mediante el stack tensix-runner y tensix-kernels sobre ttnn 0.83.0, sin depender de GPUs NVIDIA. Es relevante para quienes evaluan alternativas de hardware para inferencia local o de borde con modelos de razonamiento y generacion de texto de ultima generacion.

La ficha se centra en el paquete de despliegue y en las capacidades heredadas del modelo base Qwen4-35B-A3B. La model card no detalla la arquitectura interna del modelo base ni sus datos de entrenamiento, por lo que esos apartados se marcan como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer; runtime tensix-runner + tensix-kernels sobre ttnn 0.83.0 |
| Parametros totales | 35.000 millones (segun el nombre del modelo; no se detalla desglose en la model card) |
| Parametros activos | No disponible (el sufijo A3B sugiere ~3.000 millones activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | 2.048 tokens por defecto en runtime monochip (`max_model_len: 2048`); el modelo base puede soportar mas, no disponible |
| Tipos de cuantizacion | BFP4 (block floating point de 4 bits) para pesos; caches MoE y PLE locales |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scripts y servidor); pesos con licencia upstream apache-2.0 |
| Formato de pesos | Pesos Tensix/BFP4 en Xylolabs/Qwen4-35B-A3B-Tenstorrent-Tensix (revision `e17c55cd6207`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) de 35.000 millones de parametros totales. La model card del paquete tt-model no describe la arquitectura interna del modelo base, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

El componente diferencial de este repositorio es el runtime: utiliza tensix-runner y tensix-kernels sobre ttnn 0.83.0 para ejecutar el modelo en una chip Blackhole P150 con pesos cuantizados en BFP4. El paquete construye caches locales de MoE y PLE en el primer arranque y compila kernels TT-NN (cada nueva longitud de prompt se compila una vez y queda en cache). El runtime usa decodificacion trazada simple (MTP desactivado), con batch 1 y un solo usuario concurrente (`max_num_seqs: 1`). La cabeza especulativa MTP y el codificador de vision no estan activos en esta configuracion monochip.

## Capacidades

- Generacion de texto en modo chat mediante servidor HTTP compatible con la API de OpenAI.
- Soporte de tool calling / function calling (la model card incluye el comando `tt-model check --tools`).
- Razonamiento y generacion de codigo como capacidades heredadas del modelo base Qwen4-35B-A3B (no se detallan en la model card del paquete).
- Capacidades multilingues: no disponible.
- Modo thinking: la model card no menciona etiquetas think para este paquete.
- Vision: el codificador de vision no esta activo en el runtime monochip; solo se aceptan prompts de texto.
- Decodificacion especulativa (MTP): desactivada en esta configuracion.

## Casos de uso

- Servidor de inferencia local en hardware Tenstorrent: desplegar el modelo con `tt-model serve` en una Blackhole P150 para exponer un endpoint compatible con OpenAI en el puerto 20000, util en entornos donde no se dispone de GPUs NVIDIA.
- Pruebas de integracion de tool calling: usar `tt-model check --tools` y el endpoint HTTP para validar pipelines de function calling antes de pasar a produccion.
- Evaluacion de modelos Qwen4 en aceleradores Tensix: comparar latencia y throughput reales (TTFT, tokens por segundo) frente a despliegues en GPU para decidir la plataforma de inferencia.
- Prototipado de asistentes conversacionales de un solo usuario: el limite de `max_num_seqs: 1` encaja en demos, estaciones de trabajo o entornos de desarrollo con un usuario activo.
- Generacion de codigo asistida en local: aprovechar las capacidades de codigo del modelo base Qwen4-35B-A3B en un entorno de desarrollo con contexto de hasta 2.048 tokens.
- Investigacion sobre cuantizacion BFP4 en silicio Tensix: el paquete sirve como referencia reproducible para medir precision y rendimiento de pesos en bloque de 4 bits.
- Validacion de pipelines CI/CD de despliegue: los comandos `tt-model pull`, `serve`, `check` y `stop` permiten automatizar arranque, verificacion y parada del servicio en scripts.

## Benchmarks y rendimiento

La model card publica mediciones de rendimiento del runtime en una chip Blackhole p300c (TT-QuietBox 2, limite de 125 W TDP, batch 1, decodificacion trazada simple con MTP desactivado, ttnn 0.83.0, telemetria de potencia a 4 Hz):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tokens/s) | tg (tokens/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 351,5 | 1.456,4 | 74,33 | 59,9 | 0,803 | tg128 en profundidad 0 (tg512: 74,54) |
| p150 | 1536 | 128 | 1 | 1.054,7 | 1.456,4 | 74,44 | 59,9 | 0,803 | tg128 en profundidad 1536 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Acelerador: una chip Tenstorrent Blackhole P150 (el benchmark usa una p300c en TT-QuietBox 2 con limite de 125 W TDP).
- Memoria: 32 GB GDDR6 en la chip, lo que limita el contexto por defecto a 2.048 tokens.
- Sistema operativo y controladores: Linux x86_64, TT-KMD >= 2.11; SFPI 7.96.0 se aprovisiona automaticamente durante la instalacion si es necesario.
- Software: ttnn 0.83.0, tensix-runner, tensix-kernels y tt-model (tt-model-manager de Tenstorrent).
- Despliegue: `tt-model pull Xylolabs/Qwen4-35B-A3B-tt-model --with-weights` y `tt-model serve ... --port 20000`; servidor HTTP compatible con OpenAI.
- No cabe en GPU consumer ni en GPUs NVIDIA: el runtime es especifico de silicio Tensix Blackhole.
- Latencia y throughput medidos: TTFT de 351,5 ms con ISL 512 y 1.054,7 ms con ISL 1536; generacion de ~74,3-74,4 tokens/s; prefill de 1.456,4 tokens/s; 0,803 J/token.
- Primer arranque: construye caches locales de MoE y PLE y compila kernels TT-NN; cada nueva longitud de prompt se compila una vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-tt-model | 35B totales (MoE) | 2.048 tokens en runtime monochip | Blackhole P150 via tt-model / ttnn | Apache-2.0 | Hugging Face, 0 descargas, 0 likes en el momento de la consulta |
| Qwen/Qwen4-35B-A3B (base) | 35B totales (MoE) | No disponible en la informacion proporcionada | GPU / otros runtimes | Apache-2.0 (segun el paquete) | Hugging Face |
| Xylolabs/Qwen4-35B-A3B-Tenstorrent-Tensix | 35B totales (MoE) | No disponible | Pesos Tensix BFP4 | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento de calidad del modelo base ni de otros modelos comparables en la informacion proporcionada; la comparativa se limita a parametros, contexto, runtime y licencia.

## Limitaciones y advertencias

- Solo acepta prompts de texto: el codificador de vision y la cabeza especulativa MTP no estan activos en este runtime monochip.
- El contexto por defecto esta limitado a 2.048 tokens por la memoria de 32 GB GDDR6 de la chip; prompts mas largos no estan soportados por defecto.
- Un solo usuario concurrente (`max_num_seqs: 1`); las peticiones concurrentes se encolan.
- El primer arranque es lento: construye caches de MoE y PLE y compila kernels TT-NN; cada nueva longitud de prompt se compila una vez.
- Requiere Linux x86_64, una chip Tenstorrent Blackhole y TT-KMD >= 2.11; no es portable a GPUs NVIDIA ni a hardware consumer convencional.
- Licencia Apache-2.0 en scripts y servidor; los pesos conservan la licencia upstream apache-2.0. No se indican restricciones adicionales de uso comercial en la model card.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada; al ser un modelo de generacion de texto, aplican los riesgos habituales de alucinacion del modelo base.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El repositorio tenia 0 descargas y 0 likes en el momento de la consulta, lo que indica un proyecto muy reciente o poco adoptado; el soporte y la madurez en produccion no estan garantizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos Tensix: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/4643e3a330d8e5e4f9b9e2ecf6ba9015f36c9fa6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/d402c27338b8f267a45f9dcf790f3bef5800e62b
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
