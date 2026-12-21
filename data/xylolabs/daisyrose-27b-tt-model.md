# Xylolabs/DaisyRose-27B-tt-model

## Resumen

DaisyRose-27B-tt-model es un paquete de despliegue publicado por Xylolabs para ejecutar el modelo RadixArk/DaisyRose-27B (27.000 millones de parametros) sobre hardware Tenstorrent Blackhole, concretamente en el chip P150 y en configuraciones multi-chip p300 y p300x2. No es un modelo entrenado desde cero, sino una adaptacion de inferencia: los pesos se sirven en formato bfp4 empaquetado (22,45 GB) y se ejecutan mediante el servidor HTTP compatible con OpenAI de tensix-runner y tensix-kernels sobre ttnn 0.83.0.

El problema que resuelve es la portabilidad de un LLM de 27B a aceleradores no-GPU con memoria limitada: el uso de cuantizacion bfp4 reduce el peso a 22,45 GB, lo que permite cargar el modelo completo en un unico chip Blackhole P150. El bundle incluye manifiesto y scripts de instalacion gestionados con tt-model-manager, de modo que el despliegue se reduce a tres comandos (`pull`, `serve`, `check`).

Es relevante ahora porque amplia el ecosistema de inferencia mas alla de CUDA y demuestra que un modelo de 27B puede servirse con una API compatible con OpenAI en hardware Tenstorrent, con metricas publicadas de TTFT, throughput y consumo energetico en QuietBox 2. La licencia es Apache-2.0 tanto para el bundle como para los pesos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base RadixArk/DaisyRose-27B); detalles internos no disponibles |
| Parametros totales | 27B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 4224 tokens (`max_model_len = 4224` en el servidor) |
| Tipos de cuantizacion | bfp4 empaquetado (`bfp4-packed`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (bundle y pesos base) |
| Formato de pesos | bfp4-packed, 22,45 GB, cargados desde Xylolabs/DaisyRose-27B-Tenstorrent-Tensix (revision `e54813924349`) |
| Hardware objetivo | Tenstorrent Blackhole P150, p300 (2 chips), p300x2 (4 chips) |
| Runtime | tensix-runner + tensix-kernels sobre `ttnn==0.83.0`, servidor HTTP compatible con OpenAI |
| Requisitos de sistema | Linux x86_64, TT-KMD >= 2.11, tt-model-manager, SFPI 7.96.0 |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base RadixArk/DaisyRose-27B, un transformer de 27.000 millones de parametros. La model card proporcionada no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO; estos datos deben consultarse en la ficha del modelo base.

La innovacion tecnica de este paquete reside en la capa de inferencia: los pesos se almacenan en bfp4 empaquetado y se ejecutan con kernels Tensix personalizados (tensix-kernels) y el runtime tensix-runner sobre ttnn 0.83.0. El servidor expone una API compatible con OpenAI y soporta tool calling (verificable con `tt-model check --tools`). La primera ejecucion compila los kernels TT-NN por longitud de prompt en un directorio `.tt-cache`, lo que introduce una latencia inicial de compilacion.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas (idiomas no declarados en la ficha).
- Soporte de tool calling / function calling, comprobable mediante `tt-model check --tools`.
- Servidor HTTP compatible con OpenAI, integrable con clientes y frameworks que hablan ese protocolo.
- Ejecucion en hardware Tenstorrent Blackhole con escalado multi-chip (1, 2 y 4 chips).
- Modo de un solo request concurrente (`max_num_seqs = 1`), adecuado para cargas secuenciales.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Inferencia local en hardware Tenstorrent: despliegue de un LLM de 27B en un chip Blackhole P150 con 22,45 GB de pesos bfp4, sin depender de GPUs NVIDIA.
- Evaluacion de modelos en entornos de bajo consumo: con 83,7 W medidos en P150 y 4,431 J/token, es adecuado para bancos de pruebas de eficiencia energetica.
- Servicio de generacion de texto compatible con OpenAI: el servidor HTTP permite conectar clientes existentes sin adaptadores propios, aunque con un solo request simultaneo.
- Prototipado de agentes con tool calling: la verificacion `--tools` confirma soporte de llamadas a funciones, util para pipelines de agentes en fase de desarrollo.
- Escalado horizontal en QuietBox 2: las configuraciones p300 (2 chips) y p300x2 (4 chips) multiplican el throughput (28,51 y 45,60 tokens/s) para cargas por lotes.
- Investigacion en cuantizacion bfp4: el paquete sirve como referencia reproducible para estudiar precision y divergencia KL frente al modelo base en fp16/bf16.
- Despliegue en entornos air-gapped: el bundle con manifiesto y scripts de instalacion permite instalar y servir el modelo sin acceso a repositorios externos una vez descargado.

## Benchmarks y rendimiento

Metricas publicadas en la model card, medidas en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0), con ISL 512 y OSL 128, un usuario:

| Perfil | Chips | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/token | Notas |
|---|---:|---:|---:|---:|---:|---:|---|
| p150 | 1 | 526,0 | 973,3 | 18,08 | 83,7 | 4,431 | bfp4-packed (d4096: 17,47 tok/s) |
| p300 | 2 | 358,8 | 1.427,2 | 28,51 | 141,9 | 4,761 | bfp4-packed (d4096: 28,07 tok/s) |
| p300x2 | 4 | 244,4 | 2.094,7 | 45,60 | 271,0 | 5,596 | bfp4-packed (d4096: 44,95 tok/s) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card remite a Xylolabs/DaisyRose-27B-Tenstorrent-Tensix para datos de divergencia KL y precision de respuesta.

## Requisitos de hardware

- VRAM equivalente: 22,45 GB de pesos en bfp4 empaquetado; no aplica VRAM de GPU, sino memoria del chip Blackhole.
- GPU recomendadas: no aplica; el bundle esta disenado para Tenstorrent Blackhole P150 (1 chip), p300 (2 chips) y p300x2 (4 chips).
- No cabe en GPU de consumo: el runtime es especifico de Tensix/ttnn y no se distribuye en formato GGUF ni safetensors estandar para CUDA.
- Opciones de despliegue: tt-model-manager (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`), servidor HTTP compatible con OpenAI en el puerto 20000 por defecto.
- Requisitos de sistema: Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 (instalado por `install.sh` en el venv del bundle), ttnn 0.83.0.
- Latencia y throughput: TTFT de 526,0 ms (p150) a 244,4 ms (p300x2); generacion de 18,08 a 45,60 tokens/s segun numero de chips.
- Consumo: 83,7 W (p150), 141,9 W (p300) y 271,0 W (p300x2).
- Nota de arranque: la primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que anade latencia inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DaisyRose-27B-tt-model | 27B | 4224 tokens | Tenstorrent Blackhole P150/p300/p300x2 | Apache-2.0 | Hugging Face (Xylolabs) |
| RadixArk/DaisyRose-27B | 27B | no disponible | GPU (formato estandar) | Apache-2.0 | Hugging Face (RadixArk) |
| Xylolabs/DaisyRose-27B-Tenstorrent-Tensix | 27B | no disponible | Tenstorrent Blackhole | Apache-2.0 | Hugging Face (Xylolabs) |

La comparativa con alternativas de otros fabricantes (por ejemplo, modelos de 27B en GPU) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Servidor de un solo request concurrente (`max_num_seqs = 1`): no apto para cargas con alta concurrencia sin escalado horizontal.
- Contexto efectivo limitado a 4224 tokens en el servidor, muy por debajo de lo habitual en modelos de 27B.
- Primera ejecucion con compilacion de kernels TT-NN por longitud de prompt en `.tt-cache`, lo que incrementa la latencia de arranque.
- Riesgo de alucinacion y sesgos del modelo base no evaluados en la informacion disponible.
- Idiomas soportados no declarados; no se garantiza cobertura multilingue.
- Dependencia de versiones concretas: TT-KMD >= 2.11, SFPI 7.96.0 y ttnn 0.83.0; incompatibilidades de version pueden impedir el arranque.
- Proyecto comunitario independiente: no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache-2.0 permisiva para uso comercial, pero los pesos siguen la licencia del modelo base RadixArk/DaisyRose-27B (Apache-2.0), que debe verificarse antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/DaisyRose-27B-tt-model
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/DaisyRose-27B-Tenstorrent-Tensix
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/a3c29e141217ef172358f0f30cc47465f9adde4d
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
