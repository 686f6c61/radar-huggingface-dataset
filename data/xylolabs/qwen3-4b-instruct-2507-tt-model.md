# Xylolabs/Qwen3-4B-Instruct-2507-tt-model

## Resumen

`Xylolabs/Qwen3-4B-Instruct-2507-tt-model` es un paquete de despliegue (bundle) que permite ejecutar el modelo `Qwen/Qwen3-4B-Instruct-2507` sobre aceleradores Tenstorrent Blackhole, concretamente en la tarjeta P150 de un solo chip (32 GB de GDDR6). Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y combina scripts de servicio, kernels propios (`tensix-runner`, `tensix-kernels`) y pesos cuantizados en bfp8-packed alojados en un repositorio separado.

El modelo subyacente es un transformer denso de 4.000 millones de parametros de la familia Qwen3 Instruct, en su revision 2507. La aportacion de este repositorio no es el modelo en si, sino la portabilidad a hardware no-GPU: expone un servidor HTTP compatible con la API de OpenAI sobre `ttnn==0.83.0`, lo que permite integrarlo en pipelines existentes que ya hablan el protocolo de OpenAI sin reescribir el cliente.

Es relevante ahora porque demuestra inferencia LLM funcional en silicio Tenstorrent con cuantizacion de 8 bits en bloque (bfp8), con metricas publicadas de latencia y consumo energetico (78,6 W en un chip P150, 0,903 J/token), lo que abre la evaluacion de alternativas de bajo consumo frente a GPU para despliegues de un solo usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Instruct-2507) |
| Parametros totales | 4 000 millones (4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4 224 tokens por defecto en este despliegue |
| Tipos de cuantizacion | bfp8-packed (8 bits en bloque, formato Tensix) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y servidor: Apache-2.0, Copyright 2026 Jiyong Youn (hletrd), Xylolabs Inc.; pesos con licencia upstream Apache-2.0) |
| Formato de pesos | bfp8-packed (5,43 GB), cargados desde `Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix` (revision `6f9fea42478d`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B-Instruct-2507, un transformer denso de 4B parametros. Este repositorio no reentrena ni afina el modelo: es un bundle de ejecucion que empaqueta los pesos ya convertidos a bfp8-packed junto con los kernels Tensix necesarios para ejecutarlos en el stack `ttnn==0.83.0`. La pila de software incluye `tensix-runner` y `tensix-kernels`, y el servicio se gestiona con `tt-model-manager` (`tt-model pull`, `tt-model serve`, `tt-model check`).

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se documentan en la informacion disponible. Si se indica que el bundle compila kernels TT-NN por longitud de prompt en `.tt-cache` en el primer arranque, y que la decodificacion se mide en modo "plain decode without MTP" (sin decodificacion especulativa multi-token prediction). El despliegue usa `max_num_seqs: 1`, es decir, servicio de un solo usuario simultaneo.

## Capacidades

- Generacion de texto en modo instruct, heredada de Qwen3-4B-Instruct-2507.
- Soporte de tool calling / function calling, verificable con el comando `tt-model check --tools`.
- Razonamiento y generacion de codigo y matematicas segun las capacidades del modelo base (no se detallan en la informacion disponible).
- Servidor HTTP compatible con la API de OpenAI, lo que facilita la integracion con clientes y frameworks existentes.
- Capacidades multilingues: no disponibles en la documentacion del bundle.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistente conversacional de un solo usuario en entornos de bajo consumo: con `max_num_seqs: 1` y 4 224 tokens de contexto, el despliegue esta pensado para un unico interlocutor activo, por ejemplo un asistente local en escritorio o en un nodo edge con un chip Blackhole P150.
- Automatizacion con tool calling en pipelines internos: el soporte de function calling permite conectar el modelo a herramientas externas (consultas a bases de datos, ejecucion de comandos controlados) mediante un cliente compatible con la API de OpenAI.
- Prototipado de agentes multi-paso en hardware Tenstorrent: util para equipos que quieren evaluar razonamiento encadenado y uso de herramientas sobre Blackhole antes de escalar a configuraciones p300 o p300x2.
- Servicio de inferencia en entornos con restricciones termicas o de presupuesto electrico: las metricas publicadas (78,6 W en P150, 138,6 W en p300, 218,8 W en p300x2) permiten dimensionar despliegues con limite de potencia.
- Generacion de codigo asistida en IDE o CLI local: el modelo base Qwen3-4B-Instruct-2507 esta orientado a instrucciones y el servidor OpenAI-compatible se integra con extensiones que hablan ese protocolo.
- Evaluacion comparativa de hardware: el bundle sirve como banco de pruebas reproducible (TTFT, pp, tg, J/token) para comparar Blackhole frente a GPU en cargas de batch 1.

## Benchmarks y rendimiento

Rendimiento del bundle sobre Blackhole (TT-QuietBox 2, p300c, 180 W TDP, batch 1, decodificacion plana sin MTP, ttnn 0.83.0, telemetria hwmon a 4 Hz):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 119,0 | 4 302,3 | 84,06 | 78,6 | 0,903 | 1 chip, bfp8-packed (d4096: 72,02) |
| p300 | 512 | 128 | 1 | 77,5 | 6 604,3 | 124,29 | 138,6 | 1,024 | 2 chips, bfp8-packed (d4096: 106,53) |
| p300x2 | 512 | 128 | 1 | 65,0 | 7 877,7 | 132,95 | 218,8 | 1,517 | 4 chips, bfp8-packed (d4096: 114,50) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el despliegue usa GDDR6 integrada en el chip Tenstorrent Blackhole (32 GB por chip). Los pesos bfp8-packed ocupan 5,43 GB.
- GPU recomendadas: no aplica; el bundle esta dirigido a aceleradores Tenstorrent Blackhole P150 (1 chip), p300 (2 chips) y p300x2 (4 chips).
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no soportada por este bundle; para GPU habria que usar el modelo base Qwen3-4B-Instruct-2507 con otro runtime.
- Software requerido: Linux x86_64, TT-KMD >= 2.11, `ttnn==0.83.0`, `tt-model-manager`; `install.sh` instala SFPI 7.96.0 en el venv del bundle si es necesario.
- Opciones de despliegue: `tt-model pull` / `tt-model serve` (servidor HTTP compatible con OpenAI en el puerto configurado, por ejemplo 20000); el tag `vllm` aparece en el repositorio, aunque la informacion disponible no detalla la configuracion de vLLM.
- Latencia y throughput: TTFT de 65,0 a 119,0 ms y generacion de 84,06 a 132,95 tok/s segun el perfil, con consumo de 78,6 a 218,8 W y 0,903 a 1,517 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-tt-model | 4B | 4 224 tokens (despliegue) | 84,06-132,95 tok/s en Blackhole, 78,6-218,8 W | Apache-2.0 | Bundle para Tenstorrent Blackhole |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible en esta ficha | no disponible en esta ficha | Apache-2.0 | Pesos originales para GPU/CPU |
| Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix | 4B | no disponible | no disponible | Apache-2.0 (upstream) | Pesos bfp8-packed (5,43 GB) |

No se dispone de datos de benchmarks de calidad para comparar frente a alternativas de la misma categoria; la comparativa se limita a parametros, licencia y formato de despliegue.

## Limitaciones y advertencias

- Servicio de un solo usuario (`max_num_seqs: 1`): no apto para cargas concurrentes sin redisenar el despliegue.
- Contexto por defecto de 4 224 tokens, inferior al contexto nativo del modelo base; las peticiones largas requieren ajuste o truncado.
- El primer arranque compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que anade latencia inicial y consumo de disco.
- Requiere Linux x86_64, un chip Tenstorrent Blackhole (32 GB GDDR6) y TT-KMD >= 2.11; no funciona en GPU ni en CPU.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; deben evaluarse con el modelo base Qwen3-4B-Instruct-2507.
- Idiomas soportados no documentados en el bundle.
- Proyecto comunitario independiente: no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache-2.0 en scripts, servidor y pesos (upstream), lo que permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Pesos bfp8-packed: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Recursos graficos del proyecto: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
