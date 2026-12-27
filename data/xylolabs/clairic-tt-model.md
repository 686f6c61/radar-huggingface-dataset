# Xylolabs/clairic-tt-model

## Resumen

Xylolabs/clairic-tt-model es un paquete de despliegue que permite ejecutar el modelo de lenguaje Cloudflare/clairic sobre hardware Tenstorrent Blackhole, en concreto sobre una o varias tarjetas P150 y p300c. El repositorio no publica un modelo nuevo, sino un bundle con scripts, manifiesto y kernels que sirven los pesos cuantizados en formato bfp4-packed (22,45 GB) a traves de un servidor HTTP compatible con la API de OpenAI montado sobre ttnn 0.83.0.

La relevancia de este paquete es que lleva un modelo de texto de gran tamano a aceleradores no convencionales (ASIC Tensix de Tenstorrent) con un flujo de trabajo gestionado por tt-model-manager, incluyendo soporte de tool calling y un modo de razonamiento opcional activado mediante la etiqueta think. El modelo base Cloudflare/clairic se distribuye bajo licencia Apache 2.0, por lo que el bundle tambien se publica bajo Apache 2.0.

El repositorio es un proyecto comunitario independiente, sin afiliacion con Tenstorrent Inc., y esta orientado a Linux x86_64 con Blackhole P150, TT-KMD 2.11 o superior y ttnn 0.83.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Cloudflare/clairic; el bundle solo documenta el backend Tensix/ttnn) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens (max_model_len configurado en el servidor) |
| Tipos de cuantizacion | bfp4 (bfp4-packed) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (scripts, manifiesto y pesos, siguiendo Cloudflare/clairic) |
| Formato de pesos | bfp4-packed (carpeta bfp4-packed/, 22,45 GB) |

## Arquitectura y entrenamiento

El bundle no especifica la arquitectura interna del modelo base (transformer, MoE u otra); la unica informacion disponible es que Cloudflare/clairic es el modelo base y que aqui se sirve en formato bfp4-packed, cuantizado para ejecutarse con kernels Tensix propios (tensix-kernels) y el runtime tensix-runner, ambos fijados a commits concretos en install.sh. El backend expone un servidor HTTP compatible con OpenAI sobre ttnn 0.83.0.

No hay datos publicados sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. La innovacion tecnica destacable es la propia integracion con el hardware Blackhole P150/p300c y la gestion del despliegue mediante tt-model-manager, que compila kernels TT-NN por longitud de prompt en la cache .tt-cache durante el primer arranque.

## Capacidades

- Generacion de texto via la pipeline text-generation del modelo base.
- Soporte de tool calling / function calling (verificable con tt-model check --tools).
- Modo de razonamiento opcional: desactivado por defecto y activable con chat_template_kwargs.enable_thinking = true en la peticion (etiquetas think).
- Servidor HTTP compatible con la API de OpenAI (endpoint de chat completions) para integrarse en clientes existentes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Inferencia desacoplada de GPUs de gran formato: ejecutar un modelo de texto de 22,45 GB en una Blackhole P150 (77,5 W) para prototipos de IA local donde no se quiere depender de CUDA.
- Prototipado de agentes con tool calling: el servidor compatible con OpenAI permite conectar frameworks de agentes mediante la interfaz standar y usar tt-model check --tools para validar la integracion.
- Evaluacion de hardware Tenstorrent: las metricas del bundle (TTFT, pp, tg, W, J/tok) permiten comparar configuraciones de 1, 2 y 4 chips bajo el mismo modelo y carga (ISL 512 / OSL 128).
- Despliegue en entorno controlado con un solo usuario: el servidor limita max_num_seqs = 1 y max_model_len = 4224, adecuado para drones de investigacion o pruebas unitarias secuenciales.
- Reproduccion de articulos o experimentos: los commits de tensix-runner y tensix-kernels estan fijados en install.sh, lo que permite reproducir la configuracion exacta.
- Integracion CI para validar bundles: tt-model pull --with-weights, tt-model serve y tt-model check se pueden encadenar en scripts automatizados.
- Evaluacion energetica por token: los datos de J/tok (4,132 en p150, 5,529 en p300x2) permiten analizar eficiencia energetica frente a alternativas GPU.

## Benchmarks y rendimiento

| Perfil | Chips | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| p150 | 1 | 512 | 128 | 1 | 529,3 | 967,2 | 17,91 | 77,5 | 4,132 |
| p300 | 2 | 512 | 128 | 1 | 360,4 | 1.420,5 | 28,45 | 144,9 | 4,858 |
| p300x2 | 4 | 512 | 128 | 1 | 244,4 | 2.095,0 | 45,52 | 267,7 | 5,529 |

Medidas en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0). d4096 (prefill largo) reporta 17,64 / 28,08 / 44,99 tok/s de tg en p150 / p300 / p300x2. Para divergencia KL y precision de respuestas, el bundle remite a Xylolabs/clairic-Tenstorrent-Tensix. No hay resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: Linux x86_64, tarjeta Tenstorrent Blackhole P150 (o p300c / QuietBox 2 para escalar a 2 y 4 chips), TT-KMD >= 2.11.
- VRAM equivalente: 22,45 GB de pesos en bfp4-packed; no se documenta uso de memoria adicional del runtime ttnn.
- No cabe en GPU consumer: el paquete no ejecuta en CUDA, sino sobre ASIC Tensix.
- Despliegue: tt-model-manager (tt-model pull, tt-model serve, tt-model check, tt-model stop), ttnn 0.83.0, tensix-runner y tensix-kernels con commits fijados. El instalador aprovisiona SFPI 7.96.0 en el venv si hace falta.
- Latencia y rendimiento: ver tabla anterior; limite de un solo usuario simultaneo (max_num_seqs = 1) y contexto maximo 4224 tokens.
- Primer arranque: compila kernels TT-NN por longitud de prompt en .tt-cache, lo que anade latencia inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/clairic-tt-model | no disponible | 4224 | Tenstorrent Blackhole P150/p300c | Apache 2.0 | Bundle de despliegue del base Cloudflare/clairic en formato bfp4-packed |
| Cloudflare/clairic | no disponible | no disponible | GPU (no documentado aqui) | Apache 2.0 | Modelo base del bundle |
| Xylolabs/clairic-Tenstorrent-Tensix | no disponible | no disponible | Tenstorrent Blackhole | no disponible | Contiene los pesos bfp4-packed y metricas KL/precision de respuestas |

No hay modelos comparables adicionales documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Servidor con un solo usuario: max_num_seqs = 1 impide atender peticiones concurrentes.
- Contexto corto: max_model_len = 4224 tokens, insuficiente para prompts o documentos largos.
- Primer arranque lento por la compilacion de kernels TT-NN en .tt-cache para cada longitud de prompt.
- Cuantizacion agresiva en bfp4-packed: puede degradar la fidelidad frente a los pesos originales; el bundle recomienda revisar KL y precision de respuestas en el repo de pesos.
- Requiere Linux x86_64, Blackhole P150, TT-KMD >= 2.11 y ttnn 0.83.0; no funciona en GPU o CPU.
- Proyecto comunitario: no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Idiomas soportados no disponibles: conviene validar el rendimiento en castellano antes de produccion.
- No se publican datos de sesgos ni de riesgo de alucinacion en la informacion disponible.
- Restricciones de licencia: licencia Apache 2.0, sin restricciones documentadas para uso comercial, siempre que se respeten los avisos de copyright de LICENSE y NOTICE.

## Enlaces

- Repositorio del paquete: https://huggingface.co/Xylolabs/clairic-tt-model
- Modelo base: https://huggingface.co/Cloudflare/clairic
- Pesos bfp4-packed y metricas: https://huggingface.co/Xylolabs/clairic-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
