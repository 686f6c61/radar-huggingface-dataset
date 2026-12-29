# Xylolabs/gpt-oss-20b-tt-model

## Resumen

`Xylolabs/gpt-oss-20b-tt-model` es un bundle de despliegue publicado por Xylolabs que permite ejecutar el modelo `openai/gpt-oss-20b` (un transformer MoE de 20 000 millones de parametros) sobre aceleradores Tenstorrent Blackhole, en concreto una o dos chips `P150`/`P300` y el sistema TT-QuietBox 2. No se trata de un modelo entrenado desde cero: es una cuantizacion y empaquetado del modelo base de OpenAI, con pesos en formato bfp4-packed (o bfp8-packed en la variante de dos chips) y un servidor HTTP compatible con la API de OpenAI.

El bundle resuelve un problema concreto de infraestructura: llevar un MoE de 20B a hardware no-GPU (Tensix/Blackhole) con un flujo reproducible de instalacion y servicio (`tt-model pull`, `tt-model serve`, `tt-model check`), usando `tensix-runner`, `tensix-kernels` y `ttnn==0.83.0`. Es relevante ahora porque ofrece una alternativa de inferencia fuera del ecosistema CUDA con metricas publicadas de latencia y consumo: 123,38 tokens/s en una chip P150 (59,5 W) y 156,27 tokens/s en configuracion TP2 de dos chips (110,2 W).

La licencia del bundle de scripts y servidor es Apache-2.0, y los pesos conservan la licencia upstream del modelo base (Apache-2.0). El contexto por defecto en la configuracion P150 es de 4 352 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base `openai/gpt-oss-20b`), empaquetado para Tensix/Blackhole |
| Parametros totales | 20 000 millones (segun nombre del modelo base; no se detalla en la ficha del bundle) |
| Parametros activos | no disponible |
| Longitud de contexto | 4 352 tokens en la configuracion P150 por defecto |
| Tipos de cuantizacion | bfp4-packed (por defecto en P150 y P300 TP2), bfp8-packed (variante P300 TP2) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (bundle de scripts/servidor y pesos upstream) |
| Formato de pesos | Pesos cargados desde `Xylolabs/gpt-oss-20b-Tenstorrent-Tensix` (revision `6d2411575a78`), en formato bfp4/bfp8 packed para TT-NN; no se indica safetensors ni GGUF |
| Hardware objetivo | Blackhole P150 (1 chip) y P300 (2 chips, TP2); TT-QuietBox 2 (p300c) |
| Runtime | `ttnn==0.83.0`, `tensix-runner`, `tensix-kernels`, `tt-model-manager` |
| Servidor | HTTP compatible con API de OpenAI, `max_num_seqs: 1` |

## Arquitectura y entrenamiento

El bundle no incluye entrenamiento propio: es una cuantizacion del modelo base `openai/gpt-oss-20b`, que es un transformer con arquitectura Mixture of Experts. Los pesos se cargan desde `Xylolabs/gpt-oss-20b-Tenstorrent-Tensix` (revision `6d2411575a78`) y se ejecutan con los kernels de Tensix sobre `ttnn==0.83.0`. El empaquetado usa formatos de bloque de punto flotante propios de Tensix, bfp4-packed y bfp8-packed, que reducen el ancho de bits por peso para encajar el modelo en la memoria de una o dos chips.

El flujo de ejecucion tiene dos particularidades tecnicas destacables. Primero, la primera ejecucion reempaqueta los expertos y compila los kernels de TT-NN; los arranques posteriores tardan aproximadamente 48 segundos medidos en 4 nucleos de un Ryzen 9 9950X. Segundo, la decodificacion es greedy en dispositivo (los parametros de muestreo adicionales caen a greedy), con decodificacion trazada simple y MTP desactivado en las mediciones publicadas. El servidor atiende a un unico usuario (`max_num_seqs: 1`); las peticiones concurrentes se encolan.

## Capacidades

- Generacion de texto autoregresiva en ingles u otros idiomas (los idiomas no estan documentados en el bundle; depende del modelo base).
- Soporte de tool calling / function calling: el bundle incluye la comprobacion `tt-model check --tools`, y el changelog del 2026-12-27 indica que los resultados de herramientas se devuelven en el formato propio del modelo, que se emiten errores claros ante peticiones invalidas y que se conservan las etiquetas de herramienta en las respuestas.
- Servidor HTTP compatible con la API de OpenAI, lo que permite conectar clientes existentes sin adaptadores.
- Despliegue en una chip (P150) o en dos chips con tensor parallelism TP2 (P300) mediante `-- --chips 2`.
- Decodificacion greedy determinista en dispositivo.
- No se documentan capacidades de vision, audio, agentes multi-paso propios ni modo de razonamiento explicito mas alla de lo que herede el modelo base.

## Casos de uso

- Inferencia local sin GPU en entornos con hardware Tenstorrent: el bundle arranca un servidor compatible con OpenAI sobre una chip P150 y permite integrar el modelo en aplicaciones existentes sin reescribir el cliente.
- Servicio de un solo usuario para desarrollo y pruebas: con `max_num_seqs: 1`, encaja en escenarios de prototipado, evaluacion de prompts o generacion de codigo asistida en una estacion de trabajo equipada con Blackhole.
- Asistentes con tool calling: la verificacion `tt-model check --tools` y el manejo de resultados de herramientas en el formato del modelo permiten construir flujos donde el modelo invoca funciones locales (consultas a bases de datos, ejecucion de scripts) mediante el chat completions API.
- Despliegue en borde o laboratorio con restricciones de consumo: en P150 el modelo consume 59,5 W a 123,38 tokens/s y 0,470 J/token, lo que lo hace adecuado para entornos con presupuesto energetico y termico reducido.
- Escalado horizontal con tensor parallelism: con `--chips 2` en un TT-QuietBox 2 (p300c, 125 W TDP por chip) se obtienen 156,27 tokens/s en decodificacion sostenida, util para cargas de una sola peticion que requieren mayor velocidad.
- Investigacion en cuantizacion de bajo bit ancho: las variantes bfp4-packed y bfp8-packed con metricas de latencia, potencia y J/token sirven para comparar el impacto de la precision en el rendimiento del MoE sobre Tensix.
- Evaluacion de compatibilidad OpenAI: al exponer una API compatible, se puede conectar a frameworks de orquestacion de prompts existentes para medir calidad del modelo base en este sustrato frente a GPU.

## Benchmarks y rendimiento

Los datos publicados en la model card son de rendimiento de inferencia, no de calidad de tarea (no hay MMLU, HumanEval ni GSM8K):

| Perfil | ISL | OSL | Usuarios | TTFT | pp | tg | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 709.4 | 721.8 | 123.38 | 59.5 | 0.470 | 1 chip, bfp4-packed (tg512: 126.55; d4096: 118.86) |
| p300 | 512 | 128 | 1 | 445.4 | 1 149.7 | 151.60 | 110.2 | 0.705 | 2 chips TP2, bfp4-packed (tg512: 156.27; d4096: 144.76) |
| p300 | 512 | 128 | 1 | 480.5 | 1 065.6 | 125.66 | 105.1 | 0.860 | 2 chips TP2, bfp8-packed (d4096: 115.11) |

Mediciones en Blackhole p300c (TT-QuietBox 2, 125 W TDP por chip), batch 1, decodificacion trazada simple con MTP desactivado, `ttnn 0.83.0`, muestreo de hardware a 4 Hz.

## Requisitos de hardware

- Una chip Tenstorrent Blackhole P150 como minimo; dos chips P300 o un TT-QuietBox 2 en configuracion TP2.
- Linux x86_64, TT-KMD >= 2.11 y `tt-model-manager`; `install.sh` provisiona SFPI 7.96.0 en el entorno virtual del bundle si es necesario.
- VRAM estimada: no disponible (el despliegue es sobre memoria de chip Blackhole, no sobre VRAM de GPU; el modelo base tiene 20B parametros en bfp4/bfp8 packed).
- GPU NVIDIA/AMD: no soportadas por este bundle; el flujo descrito usa exclusivamente Tensix/Blackhole.
- Despliegue: `tt-model pull Xylolabs/gpt-oss-20b-tt-model --with-weights`, `tt-model serve ... --port 20000`, `tt-model check`.
- Latencia y throughput: TTFT de 709,4 ms en P150 y 445,4 ms en P300 TP2 con ISL 512 y OSL 128; peticiones procesadas a 721,8 y 1 149,7 tokens/s respectivamente; generacion a 123,38 y 151,60 tokens/s.
- Arranque en caliente: aproximadamente 48 segundos en 4 nucleos de Ryzen 9 9950X tras la primera compilacion.
- Concurrencia: un usuario simultaneo; las peticiones adicionales se encolan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-tt-model | 20B (MoE, base) | 4 352 tokens en P150 | 123,38 tg/s en P150; 156,27 tg/s en P300 TP2 | Apache-2.0 | Hugging Face + tt-model-manager |
| openai/gpt-oss-20b | 20B (MoE) | no disponible en esta ficha | no disponible en esta ficha | Apache-2.0 | Hugging Face (modelo base) |
| Xylolabs/gpt-oss-20b-Tenstorrent-Tensix | 20B (MoE) | no disponible | no disponible | Apache-2.0 | Hugging Face (pesos cuantizados) |

No se dispone de datos de calidad de tarea (benchmarks academicos) para comparar el rendimiento del modelo en este sustrato frente a sus alternativas.

## Limitaciones y advertencias

- Un solo usuario concurrente (`max_num_seqs: 1`): no es adecuado para cargas multiusuario sin encolar peticiones.
- Decodificacion greedy forzada: los parametros de muestreo adicionales se ignoran y caen a greedy, lo que limita la variabilidad creativa y el control fino de la generacion.
- Contexto reducido en P150: 4 352 tokens por defecto, muy por debajo de los contextos habituales de los modelos de su clase.
- Idiomas soportados no documentados en el bundle; la calidad multilingue depende del modelo base y no se ha verificado aqui.
- Primera ejecucion lenta: reempaquetado de expertos y compilacion de kernels de TT-NN; los arranques posteriores tardan alrededor de 48 segundos.
- Hardware muy especifico: requiere Blackhole P150/P300, TT-KMD >= 2.11 y Linux x86_64; no es portable a GPU sin otro pipeline.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Riesgo de alucinacion del modelo base: no hay evaluaciones de fiabilidad publicadas en esta informacion.
- Las mediciones de rendimiento se han realizado con MTP desactivado y decodificacion trazada simple; condiciones distintas pueden variar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-tt-model
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Pesos cuantizados: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/gpt-oss-20b-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
