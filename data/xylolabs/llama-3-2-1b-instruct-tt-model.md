# Xylolabs/Llama-3.2-1B-Instruct-tt-model

## Resumen

Llama-3.2-1B-Instruct-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo Meta Llama-3.2-1B-Instruct sobre aceleradores Tenstorrent Blackhole (`P150`, `p300` y `p300c`). No se trata de un modelo nuevo entrenado desde cero: es un bundle de configuracion, scripts y servidor compatible con la API de OpenAI que consume los pesos ya convertidos a formato `bfp8-packed` (2,09 GB) alojados en el repositorio Xylolabs/Llama-3.2-1B-Instruct-Tenstorrent-Tensix.

El modelo base, Llama-3.2-1B-Instruct, es un transformer decoder-only de 1,23 mil millones de parametros con ventana de contexto de 128K en su implementacion original. En este bundle la longitud de contexto servida esta limitada a 4224 tokens (`max_model_len = 4224`), con una unica secuencia concurrente (`max_num_seqs = 1`), lo que lo orienta a inferencia de baja concurrencia sobre hardware Tenstorrent en lugar de a produccion de alto throughput.

Su relevancia radica en que amplia el soporte de software para la familia Blackhole de Tenstorrent: usa `ttnn==0.83.0`, `tensix-runner` y `tensix-kernels` con commits fijados, e incluye un servidor HTTP compatible con OpenAI, gestionado mediante la herramienta `tt-model` de Tenstorrent. El bundle incluye tambien soporte de tool calling, verificado con `tt-model check --tools`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), pesos cuantizados a bfp8-packed |
| Parametros totales | 1,23 mil millones (modelo base Llama-3.2-1B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4224 tokens en este bundle (`max_model_len = 4224`); el modelo base soporta 128K |
| Tipos de cuantizacion | bfp8-packed (Block Floating Point de 8 bits); no se documentan otras (GGUF, AWQ, etc.) |
| Idiomas soportados | No disponible en la model card del bundle |
| Licencia | Llama 3.2 Community License (pesos); scripts y servidor bajo Apache-2.0 |
| Formato de pesos | `bfp8-packed/`, 2,09 GB (repositorio Xylolabs/Llama-3.2-1B-Instruct-Tenstorrent-Tensix) |

## Arquitectura y entrenamiento

El modelo subyacente es el Llama-3.2-1B-Instruct de Meta, un transformer decoder-only de 1,23 mil millones de parametros ajustado con instrucciones. El bundle de Xylolabs no entrena el modelo: los pesos se publican en formato `bfp8-packed` (2,09 GB) y se ejecutan sobre Blackhole mediante `ttnn==0.83.0`, `tensix-runner` y `tensix-kernels` con commits fijados en `install.sh`.

La innovacion tecnica del bundle es de despliegue, no de arquitectura: incluye un servidor HTTP compatible con OpenAI con `max_num_seqs = 1`, compilacion de kernels TT-NN por longitud de prompt en la primera ejecucion hacia `.tt-cache`, y gestion mediante `tt-model` (pull, serve, check, stop). Requiere Linux x86_64, Blackhole `P150`, TT-KMD >= 2.11 y aprovisiona SFPI 7.96.0 en el entorno virtual del bundle. No se documentan detalles de datasets de entrenamiento ni fases de RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de texto en modo instructivo sobre el modelo base Llama-3.2-1B-Instruct.
- Tool calling / function calling: soportado y verificable con `tt-model check --tools`; desde el changelog del 2026-12-30, las llamadas a herramientas conservan los tipos de los argumentos.
- Servidor HTTP compatible con OpenAI en modo de peticion unica (`max_num_seqs = 1`).
- Streaming de respuestas: el changelog indica que los streams mantienen listas y ocultan cadenas de parada.
- Capacidades multilingues: no disponibles en la documentacion del bundle (dependen del modelo base, que no se detalla aqui).
- Vision, audio, thinking mode y agentes multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Pruebas de integracion de Tenstorrent Blackhole: sirve para validar que un entorno con `tt-model-manager`, TT-KMD >= 2.11 y `ttnn==0.83.0` es capaz de levantar un servidor compatible con OpenAI y responder correctamente a `tt-model check "Say hello in one sentence."`.
- Evaluacion de tool calling en hardware Blackhole: el comando `tt-model check --tools` permite verificar de forma reproducible que las llamadas a funciones preservan tipos de argumentos antes de integrar el modelo en un agente.
- Prototipado de aplicaciones con API OpenAI sin depender de NVIDIA: cualquier cliente OpenAI puede apuntar al puerto 20000 del servidor del bundle para prototipar generacion de texto con un unico usuario concurrente.
- Comparativas de errores de cuantizacion bfp8: el repositorio de pesos Tenstorrent-Tensix publica metricas de divergencia KL y precision de answer-check, lo que permite medir el impacto de bfp8 frente al modelo original.
- Inferencia local de bajo consumo: con un TDP de 180 W por `p300c` en QuietBox 2, el bundle encaja en escenarios de laboratorio o edge con cargas de un solo usuario y contextos hasta 4224 tokens.
- Regresion de kernels TT-NN: la compilacion de kernels por longitud de prompt en `.tt-cache` invita a validar cambios de `tensix-kernels` con prompts de longitudes controladas y medir TTFT y tokens/s.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye medidas de rendimiento de inferencia sobre QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`) con ISL=512, OSL=128, 1 usuario:

| Profile | ISL | OSL | Users | TTFT | pp | tg | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 38.5 | 13.300,6 | 243,77 | 67,5 | 0,255 | 1 chip bfp8-packed (d4096: 212,08) |
| p300 | 512 | 128 | 1 | 26,0 | 19.729,8 | 353,80 | 125,1 | 0,327 | 2 chips bfp8-packed (d4096: 300,50) |
| p300x2 | 512 | 128 | 1 | 27,4 | 18.677,6 | 350,56 | 190,6 | 0,499 | 4 chips bfp8-packed (d4096: 300,34) |

Para divergencia KL y exactitud de answer-check se remite al repositorio de pesos Xylolabs/Llama-3.2-1B-Instruct-Tenstorrent-Tensix.

## Requisitos de hardware

- Hardware obligatorio: Blackhole `P150` (1 chip) para el perfil base; los perfiles `p300` (2 chips) y `p300x2` (4 chips) se miden en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP).
- VRAM: no aplica; el bundle no usa GPU NVIDIA. Los pesos bfp8-packed ocupan 2,09 GB y se alojan en la memoria del acelerador Tenstorrent.
- Sistema operativo y drivers: Linux x86_64, TT-KMD >= 2.11, `ttnn==0.83.0`, SFPI 7.96.0 (aprovisionado por `install.sh`) y `tt-model-manager`.
- Cabida en consumer GPU: no; el bundle esta dirigido exclusivamente a aceleradores Tenstorrent Blackhole.
- Opciones de despliegue: `tt-model pull ... --with-weights`, `tt-model serve ... --port 20000`, `tt-model check` y `tt-model stop`. El servidor es compatible con OpenAI, pero con `max_num_seqs = 1` y `max_model_len = 4224`.
- Latencia y throughput medidos (1 usuario, ISL 512, OSL 128): TTFT de 38,5 s en `p150` (pp 13.300,6 tok/s, tg 243,77 tok/s, 67,5 W, 0,255 J/tok) y TTFT de 26,0 s en `p300` (pp 19.729,8 tok/s, tg 353,80 tok/s, 125,1 W, 0,327 J/tok). La primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que anade latencia inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-Instruct-tt-model (Xylolabs) | 1,23B | 4224 en el bundle (128K en el base) | TTFT 26,0 s, tg 353,80 tok/s en p300; sin benchmarks de calidad publicados | Llama 3.2 Community License + Apache-2.0 (scripts) | Hugging Face, pesos bfp8-packed para Blackhole |
| meta-llama/Llama-3.2-1B-Instruct | 1,23B | 128K | No disponible en esta ficha | Llama 3.2 Community License | Hugging Face |
| Xylolabs/Llama-3.2-1B-Instruct-Tenstorrent-Tensix | 1,23B | No disponible | Incluye metricas KL y answer-check en su card | Llama 3.2 Community License | Hugging Face (pesos bfp8-packed) |

## Limitaciones y advertencias

- Concurrencia limitada a una unica secuencia (`max_num_seqs = 1`): no es adecuado para cargas multi-usuario sin desplegar varias instancias.
- Contexto efectivo de 4224 tokens, muy inferior a los 128K del modelo base; los prompts largos deben truncarse o dividirse.
- La primera ejecucion compila kernels TT-NN por longitud de prompt en `.tt-cache`, lo que provoca latencias de arranque elevadas (TTFT de 26-38,5 s en las medidas publicadas).
- La model card no documenta idiomas soportados, sesgos conocidos ni tasas de alucinacion para este bundle; como modelo de 1,23B, el riesgo de alucinacion es alto en tareas de conocimiento factual y razonamiento complejo.
- Requiere exclusivamente Blackhole `P150` o superiores con TT-KMD >= 2.11; no funciona en GPU NVIDIA ni en CPU.
- Restricciones de licencia: los pesos se rigen por la Llama 3.2 Community License y su Acceptable Use Policy, con obligaciones de atribucion y restricciones adicionales para usos y volumenes comerciales; los scripts y el servidor son Apache-2.0.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La informacion disponible no documenta resultados comparativos de calidad (MMLU, HumanEval, GSM8K), por lo que no se puede evaluar su degradacion frente al modelo original en tareas de razonamiento.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-tt-model
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Pesos bfp8-packed: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-Tenstorrent-Tensix
- Run guide en Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.2-1b-instruct-tt-model/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
