# Xylolabs/Phi-4-reasoning-plus-tt-model

## Resumen

`Xylolabs/Phi-4-reasoning-plus-tt-model` es un paquete de despliegue (bundle) que permite ejecutar el modelo de razonamiento `microsoft/Phi-4-reasoning-plus` sobre hardware Tenstorrent Blackhole, concretamente en una tarjeta `P150` (un chip Blackhole). Lo publica Xylolabs, un proyecto comunitario sin afiliacion con Tenstorrent Inc., y combina un servidor HTTP compatible con la API de OpenAI, el runtime `tensix-runner`, los kernels `tensix-kernels` y la version `ttnn==0.83.0`.

El problema que resuelve es la ejecucion de un modelo de razonamiento de nivel frontera en aceleradores Tensix en lugar de GPU convencionales, empleando pesos cuantizados en formato `bfp4-packed` (11,04 GB) cargados desde el repositorio `Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix` con commit fijado `ff9ee70fc952`. El paquete se gestiona con `tt-model` (tt-model-manager) mediante los comandos `pull`, `serve`, `check` y `stop`.

Es relevante porque ofrece una via de inferencia de Phi-4-reasoning-plus fuera del ecosistema CUDA, con metricas publicadas de TTFT, throughput de prefill y generacion, y consumo energetico (vatios y julios por token) sobre QuietBox 2 (4x Blackhole `p300c`, 180 W TDP). La arquitectura y el tamano subyacentes corresponden al modelo base de Microsoft, no a una modificacion propia de Xylolabs: el bundle empaqueta pesos cuantizados y scripts de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base transformer de Microsoft (Phi-4-reasoning-plus); el bundle aporta runtime y kernels Tensix sobre `ttnn==0.83.0` |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (no se indica que el modelo base sea MoE) |
| Longitud de contexto | `max_model_len = 4224` tokens en el servidor HTTP del bundle |
| Tipos de cuantizacion | `bfp4-packed` (pesos empaquetados en 11,04 GB) |
| Idiomas soportados | No disponible |
| Licencia | MIT (pesos, heredada de `microsoft/Phi-4-reasoning-plus`); scripts y manifiesto del bundle bajo Apache-2.0 |
| Formato de pesos | `bfp4-packed/` en el repositorio `Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix` |

Metadata adicional de Hugging Face: ID `Xylolabs/Phi-4-reasoning-plus-tt-model`, pipeline `text-generation`, 0 descargas y 0 likes en el momento de escribir esta ficha, creado el 2026-12-20 y actualizado el 2026-12-22. Tags: `bfp4`, `blackhole`, `p150`, `phi4`, `quietbox2`, `tenstorrent`, `thin`, `tt-model-cache`, `tt-model-catalog`, `tt-model-manager`, `vllm`.

## Arquitectura y entrenamiento

El modelo que se ejecuta es `microsoft/Phi-4-reasoning-plus`, desarrollado por Microsoft, del que este repositorio es un finetune/empaquetado para hardware Tenstorrent segun la metadata (`base_model:finetune:microsoft/Phi-4-reasoning-plus`). La arquitectura interna, el numero de parametros y el proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO) no se detallan en la informacion disponible de este repositorio; deben consultarse en la model card del modelo base.

Lo especifico de esta ficha es la capa de ejecucion: el bundle usa `tensix-runner` y `tensix-kernels` (commits fijados en `install.sh`) sobre Blackhole, con pesos cuantizados a `bfp4-packed` y un servidor HTTP compatible con OpenAI. `install.sh` aprovisiona SFPI `7.96.0` en el entorno virtual del bundle si es necesario. El servidor opera en modo de una sola peticion (`max_num_seqs = 1`). En el primer arranque se compilan los kernels TT-NN por longitud de prompt en la cache `.tt-cache`, lo que anade latencia inicial.

## Capacidades

- Generacion de texto con razonamiento explicito: el modelo base es un modelo de razonamiento de Microsoft (Phi-4-reasoning-plus).
- Servidor HTTP con API compatible con OpenAI, consumible por clientes estandar.
- Ejecucion sobre Blackhole `P150` (1 chip), `p300` (2 chips) y `p300x2` (4 chips) segun los perfiles medidos.
- Soporte de vLLM indicado en los tags del repositorio.
- Gestion del ciclo de vida con `tt-model` (`pull`, `serve`, `check`, `stop`).
- Capacidad de tool calling, agentes o multilingue: no disponible en la informacion proporcionada para este bundle (depende del modelo base).
- Modo de razonamiento con etiquetas think: se infiere del nombre del modelo base, pero no se documenta en la model card de este repositorio.

## Casos de uso

- Inferencia de razonamiento en hardware Tenstorrent: desplegar Phi-4-reasoning-plus en una `P150` unica para escenarios donde no hay GPU NVIDIA disponible. El bundle incluye kernel y runtime listos para `ttnn==0.83.0`.
- Evaluacion comparativa de rendimiento energetico: usar los perfiles `p150`, `p300` y `p300x2` para medir TTFT, tokens por segundo y julios por token (1,951 J/tok en `p150` con d4096: 38,03) y decidir el numero de chips por servicio.
- Prototipos de servidor compatible con OpenAI: exponer el modelo en el puerto 20000 y apuntar clientes existentes a `http://localhost:20000`, evitando reescribir integraciones.
- Estudio de cuantizacion `bfp4`: comparar precision y divergencia KL frente al modelo en punto flotante usando los datos publicados en el repositorio de pesos.
- Uberacion de respuestas tecnicas con razonamiento: tareas de analisis y depuracion con prompts que requieren pasos intermedios, siempre que la longitud total no supere los 4224 tokens.
- Entornos de desarrollo locales en QuietBox 2: servir un modelo de razonamiento sobre 4x Blackhole `p300c` con presupuesto termico de 180 W TDP para talleres o demos.
- Validacion de pipelines CI sobre hardware no CUDA: ejecutar `tt-model check` para comprobar disponibilidad del endpoint como paso de smoke test.

## Benchmarks y rendimiento

El repositorio publica metricas de inferencia sobre QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`), no benchmarks de calidad como MMLU o HumanEval:

| Perfil | ISL | OSL | Usuarios | TTFT | pp (tok/s) | tg (tok/s) | Vatios | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 216,9 | 2.360,4 | 41,10 | 85,5 | 1,951 | 1 chip `bfp4-packed`; d4096: 38,03 |
| p300 | 512 | 128 | 1 | 145,7 | 3.514,1 | 68,55 | 167,2 | 2,331 | 2 chips `bfp4-packed`; d4096: 61,74 |
| p300x2 | 512 | 128 | 1 | 121,6 | 4.210,7 | 79,44 | 263,4 | 3,122 | 4 chips `bfp4-packed`; d4096: 65,80 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor remite a `Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix` para divergencia KL y precision en comprobacion de respuestas.

## Requisitos de hardware

- Hardware objetivo: una placa Tenstorrent Blackhole `P150` (1 chip). Requiere Linux x86_64 y TT-KMD >= 2.11.
- Perfiles escalados: `p300` (2 chips) y `p300x2` (4 chips), medidos en QuietBox 2 con 4x Blackhole `p300c` y 180 W TDP.
- Memoria de pesos: 11,04 GB en `bfp4-packed/`; el empaquetado cuantizado es necesario para cargar en un solo chip.
- Consumo: 85,5 W en `p150`, 167,2 W en `p300` y 263,4 W en `p300x2` para el perfil ISL 512 / OSL 128.
- Software: `ttnn==0.83.0`, `tt-model` (tt-model-manager), `tensix-runner`, `tensix-kernels`, SFPI `7.96.0` aprovisionado por `install.sh`.
- No compatible con GPU CUDA en este bundle: es especifico de Tensix/Blackhole.
- Opciones de despliegue: `tt-model serve` sobre el puerto 20000 con API compatible con OpenAI; los tags mencionan `vllm`.
- Limitaciones de concurrencia: servidor de una sola peticion (`max_num_seqs = 1`) y `max_model_len = 4224`.
- Latencia inicial: la primera ejecucion compila kernels por longitud de prompt en `.tt-cache`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Estado |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-plus-tt-model | No disponible (heredado de Phi-4-reasoning-plus) | 4224 tokens en el servidor del bundle | MIT (pesos) / Apache-2.0 (scripts) | Blackhole `P150`, `p300`, `p300x2` | 0 descargas, 0 likes |
| microsoft/Phi-4-reasoning-plus | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | MIT | GPUs convencionales | Modelo base original |
| Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix | No disponible | No disponible | No disponible en esta ficha | Blackhole | Repositorio de pesos |

No se identifican comparables directos de un bundle Tensix de otro autor en la informacion proporcionada.

## Limitaciones y advertencias

- Servidor de una sola peticion (`max_num_seqs = 1`): no apto para cargas concurrentes sin replicacion.
- Ventana de contexto limitada a 4224 tokens en el servidor del bundle, inferior a lo que puede ofrecer el modelo base.
- La primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que introduce latencia y espacio en disco.
- Requisitos estrictos de plataforma: Linux x86_64, Blackhole `P150`, TT-KMD >= 2.11 y `ttnn==0.83.0`.
- Riesgo de sesgos y alucinacion: no documentado en la model card del bundle; debe evaluarse sobre el modelo base.
- Idiomas soportados no disponibles en la ficha; la calidad multilingue no esta certificada.
- Licencia MIT en los pesos (heredada del modelo base) y Apache-2.0 en scripts y manifiesto; se debe conservar el aviso de copyright correspondiente.
- Proyecto comunitario independiente: no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Sin descargas ni likes registrados en el momento del analisis: madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-tt-model
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Repositorio de pesos: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Kernels tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Proyecto tensix-bfp-gptq (activos e imagenes): https://github.com/XylolabsInc/tensix-bfp-gptq
- Gestor tt-model-manager: https://github.com/tenstorrent/tt-model-manager
