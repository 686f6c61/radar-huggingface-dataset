# san-digital/Qwen3.8-Flash-Next-DFlash2

## Resumen

Qwen3.8-Flash-Next-DFlash2 es un modelo drafter (borrador) de decodificacion especulativa publicado por san-digital, disenado para acelerar la inferencia de Qwen/Qwen3.8-Flash-Next, un modelo objetivo de 177B parametros. Con 603.065.600 parametros en pesos completos (4,8 GB de repositorio, 1,21 GB en el checkpoint por defecto) y un vocabulario de borrador de 98.304 tokens, propone hasta 7 tokens por paso que el modelo objetivo verifica en bloque en la GPU. La innovacion clave es que no altera la salida greedy del modelo objetivo: acelera sin comprometer la fidelidad de la generacion.

El modelo esta orientado a Apple Silicon: se ejecuta con tokspur v1.4.0 o superior sobre Metal (Metal 3.2 en M1-M4, Metal 4 en M5) y requiere al menos 128 GB de memoria unificada para alojar conjuntamente el objetivo de 177B y el drafter (unos 119,4 GB). Los datos publicados por el autor son principalmente de rendimiento medido en un M5 Max de 128 GB, no de calidad de tareas: 169 ms de arranque al cambiar la pregunta sobre un documento de 26K tokens con live forks, y 435 ms de mediana en respuestas cacheadas en archivos de mas de un millon de tokens.

Su relevancia actual reside en que aborda el cuello de botella de latencia en contextos muy largos sobre hardware de consumo con memoria unificada, combinando decodificacion especulativa, cache de prefijos compartidos y live KV forks para servir hasta 4 ramas desde un mismo prompt sin duplicar el coste de prefill.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer drafter de decodificacion especulativa (DFlash2) sobre Qwen/Qwen3.8-Flash-Next |
| Parametros totales | 603.065.600 (pesos completos en metadatos del Hub) |
| Parametros activos | no disponible (no indicado como MoE) |
| Longitud de contexto | hasta 262.144 tokens con presupuesto estandar de trabajador de 96 GiB; ventana experimental de mas de un millon de tokens en M5 de 128 GB o mas |
| Tipos de cuantizacion | no disponible para el drafter; el modelo objetivo se ofrece en Q4_K via GGUF |
| Idiomas soportados | multilingue, con soporte explicito de japones (tag `japanese`) y opcion `cjk64k` para chino, japones y coreano |
| Licencia | qwen-community-license-1.0-and-apache-2.0 (campo `license: other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DFlash2 es un checkpoint drafter de tipo speculative decoding que se empareja con Qwen3.8-Flash-Next como modelo verificador. El checkpoint por defecto incorpora un blend WiSE-FT 50/50 de bloque 8 para contexto largo (sha256 `3ea8b9ce...`), emparejado con un vocabulario de borrador de 98.304 tokens y verificacion mediante `--dflash2-verify-rows budget8` sobre Metal 4. El drafter propone hasta 7 tokens por iteracion y el modelo principal los valida conjuntamente en la GPU, de modo que la salida greedy resultante es identica a la del modelo objetivo sin asistencia.

Los datos de entrenamiento del drafter no se detallan en la informacion disponible. Si se documenta la relacion con su modelo base: el modelo deriva por fine-tuning de Qwen/Qwen3.8-Flash-Next y de incoai/Qwen3.8-Flash-Next-DFlash2. La version `v0.6.0-block16` corresponde a un checkpoint anterior con bloque 16 y puede cargarse explicitamente con `--dflash2-variant v0.6.0-block16`. Para prompt largo compartido entre agentes se recomienda el modo `--agents 4` u 8 sin checkpoints en SSD, y para CJK la opcion `--dflash2-vocab-gather cjk64k`.

## Capacidades

- Generacion de texto asistida por decodificacion especulativa, manteniendo la salida greedy identica a la del modelo objetivo.
- Razonamiento y trabajo sobre documentos largos: ventanas de hasta 262.144 tokens en el presupuesto estandar y mas de un millon de tokens en modo experimental.
- Generacion de codigo: los resultados reportados incluyen prompts en Rust cuyas cuatro respuestas compilaron y pasaron ejecucion.
- Live KV forks: hasta 3 respuestas adicionales arrancando desde el mismo punto de una conversacion, en un maximo de 4 ramas.
- Cache de prefijos compartidos (`--shared-prefix-cache`) y reutilizacion de tramos identicos de codigo a temperatura cero (`--live-forks`).
- Agrupacion de verificaciones: verificacion agrupada de 16 filas (`4x4`) para servir multiples ramas.
- Multilingue con enfasis en japones y opcion especifica para chino, japones y coreano.
- Integracion con herramientas de agente cuando el servidor no usa el preset de velocidad; el preset `--speed-preset` delega la comprobacion de argumentos de herramientas en el agente.

## Casos de uso

- Analisis de documentacion tecnica extensa: con la ventana de 262.144 tokens del presupuesto estandar, el modelo puede cargar un repositorio o un archivo largo y responder preguntas posteriores con mediana de 435 ms en respuestas cacheadas.
- Revision de codigo con pregunta cambiante: el patron documentado pide explicar donde se usa una funcion y luego solicitar un test de regresion, manteniendo el codigo y cambiando la pregunta final; el arranque fue de 169 ms sobre un documento de 26K tokens.
- Cache de prompts repetidos en pipelines de desarrollo: a temperatura cero los tramos identicos de codigo se reutilizan entre slots, con 6 ms en repeticiones exactas de 26K tokens, lo que reduce el coste de evaluaciones repetidas.
- Atencion sobre archivos de mas de un millon de tokens: en dos archivos sinteticos de un millon de tokens, la version candidata v0.13.0 completo el trabajo en 24 minutos 24 segundos con 136/208 respuestas exactas.
- Serving multiusuario con ramas paralelas: con `--agents 4` y `--live-forks` se sirven 4 chats independientes de 2K con 49,2 tokens/s, un 21,3 % mas rapido que 4 slots estandar, manteniendo 416/416 respuestas identicas y 16/16 pares repetidos byte a byte.
- Preguntas derivadas durante una explicacion: mientras el modelo explica una funcion, la aplicacion puede lanzar hasta 3 respuestas adicionales que comparten el contexto original o el ultimo estado, utiles para generar tests o revisar casos límite sin repetir el prefill.
- Desarrollo asistido en equipos con Mac de memoria unificada de 128 GB o superior, evitando GPU dedicadas mediante Metal y el runtime tokspur.

## Benchmarks y rendimiento

Los datos disponibles son de rendimiento y velocidad, no de calidad en benchmarks academicos como MMLU o HumanEval.

| Escenario | Version | Resultado |
|---|---|---|
| Serial con prompts cambiados, corto a 26K, M5 Max 128 GB | tokspur v1.4.0, preset `--speed-preset` | 73,6 tokens/s |
| Repeticiones exactas, corto a 26K, M5 Max 128 GB | tokspur v1.4.0, preset `--speed-preset` | 80,6 tokens/s |
| 4 peticiones HTTP completas, prompts Rust, vocabulario de 32K | tokspur v0.11.0, M5 Max 128 GB | 232,4 tokens/s |
| Arranque al cambiar la pregunta sobre 26K con `--live-forks` | 29 de diciembre de 2026, M5 Max 128 GB | 169 ms |
| Arranque al cambiar la pregunta sobre 26K con 4 slots estandar (25.600 tokens reutilizados) | 29 de diciembre de 2026, M5 Max 128 GB | 178 ms |
| Repeticiones exactas de 26K | 29 de diciembre de 2026, M5 Max 128 GB | 6 ms |
| Grupos compartidos de 2K, verificacion 16 filas (4x4) | 29 de diciembre de 2026, M5 Max 128 GB | 62,1 tokens/s |
| Grupos compartidos de 9K, verificacion 16 filas (4x4) | 29 de diciembre de 2026, M5 Max 128 GB | 40,5 tokens/s |
| 4 chats independientes de 2K | 29 de diciembre de 2026, M5 Max 128 GB | 49,2 tokens/s (+21,3 % frente a 4 slots estandar) |
| Archivo sintetico de mas de un millon de tokens, build v0.12.0 | tokspur v0.12.0, M5 Max 128 GB | 55m 10s totales, mediana cacheada 931 ms, 122/208 exactas |
| Archivo sintetico de mas de un millon de tokens, candidato v0.13.0 | candidato de 17 de diciembre de 2026, M5 Max 128 GB | 24m 24s totales, mediana cacheada 435 ms, 136/208 exactas |

Consistencia verificada en el test de live forks de v1.4.0: 416/416 respuestas y digests de logits finales identicos frente a serving estandar de 4 slots, y 16/16 pares de repeticiones byte a byte.

## Requisitos de hardware

- Memoria: minimo 128 GB de memoria unificada en Mac Apple Silicon; unos 119,4 GB reservados para Flash-Next y DFlash2 juntos. El presupuesto estandar de trabajador de 96 GiB soporta 262.144 tokens con DFlash2.
- GPU: Mac Apple Silicon. M1 a M4 usan Metal 3.2 (macOS 26 o posterior); el rendimiento con Metal 4 y preset de velocidad corresponde a M5 (macOS 27 o posterior).
- GPU de consumo dedicada: no disponible; el despliegue documentado es exclusivamente Apple Silicon con Metal.
- Software: tokspur v1.4.0 (documentado) o v1.4.1 (instalacion recomendada). Comandos: `tokspur --model flash-next pull --dflash2` y `tokspur --model flash-next serve --speed-preset --drafter dflash2 --shared-prefix-cache`.
- Modo de agentes: `--agents 4` u 8 con checkpoints en SSD desactivados; opcion `--context-length 32768 --live-forks` para un contexto de 32.768 tokens.
- Rendimiento y latencia: entre 40,5 y 80,6 tokens/s en los escenarios de la tabla anterior y medianas de 435 ms en respuestas cacheadas, medidos en un M5 Max de 128 GB sin swap.
- Otros runtimes (vLLM, llama.cpp, Ollama, TGI): no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-DFlash2 (este) | 603.065.600 (drafter) | 262.144 estandar; mas de 1M experimental | Decodificacion especulativa para Flash-Next | qwen-community-license-1.0-and-apache-2.0 | Hugging Face, via tokspur en Apple Silicon |
| incoai/Qwen3.8-Flash-Next-DFlash2 | no disponible | no disponible | Drafter alternativo del mismo objetivo | no disponible | Hugging Face (modelo base declarado) |
| Qwen/Qwen3.8-Flash-Next | 177B (objetivo) | no disponible en la informacion proporcionada | Modelo objetivo de generacion de texto | no disponible | Hugging Face |
| Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF | no disponible | no disponible | Variante cuantizada Q4_K del modelo objetivo para tokspur | no disponible | Hugging Face (enlace desde la model card) |

No se han identificado en la informacion disponible otros drafters de decodificacion especulativa comparables en la misma categoria.

## Limitaciones y advertencias

- El modelo es un drafter: no genera por si solo la respuesta final, sino propuestas que el objetivo de 177B valida. Su utilidad depende de emparejarlo con Qwen3.8-Flash-Next.
- Los datos de calidad (benchmarks academicos) no estan publicados; las cifras disponibles son exclusivamente de velocidad, latencia y exactitud de replicacion de salida.
- Live forks exige texto plano en Chat Completions, temperatura cero y modo de razonamiento desactivado, sin herramientas ni cadenas de parada personalizadas. Para agentes de codigo o revision de documentos hay que volver al servidor estandar.
- El preset de velocidad delega la comprobacion de argumentos de herramientas en el agente, lo que traslada responsabilidad de validacion al consumidor del modelo.
- El despliegue documentado requiere macOS 26 o posterior, Apple Silicon y al menos 128 GB de memoria unificada; no hay soporte documentado para CUDA ni para GPU de consumo con VRAM inferior.
- La licencia es compuesta (qwen-community-license-1.0 y Apache 2.0) y el campo del Hub indica `other`; es necesario revisar los terminos y condiciones de uso comercial del objetivo Qwen, que no se detallan aqui.
- Los resultados de mas de un millon de tokens son experimentales y solo se recomiendan en M5 de 128 GB o mas con macOS 27 o posterior.
- Riesgo de alucinacion y sesgos conocidos: no disponible; el drafter no altera la salida greedy del objetivo, pero la calidad final depende del modelo base, cuyas limitaciones no se documentan en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2
- Licencia: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2/blob/main/LICENSE
- Variante cuantizada del objetivo: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Documentacion de cache y configuracion de tokspur: https://tokspur.com/docs/configuration/#cache
- Modo de agentes: https://tokspur.com/docs/configuration/#agents
- Live KV forks (API): https://tokspur.com/docs/api/#live-forks
- Guia de live forks con ejemplo en Python: https://tokspur.com/guides/live-forks/#example
- Guia de contexto largo: https://tokspur.com/guides/flash-next/#long-context
- Resultados de live forks: https://tokspur.com/results/#live-forks
- Resultados de archivos de un millon de tokens: https://tokspur.com/results/#flash-archive
- Notas de version de tokspur: https://tokspur.com/releases/#changes
- Instalacion de tokspur: https://tokspur.com/get-started/#prepare
- Distribucion binaria: https://tokspur.com/get-started/#first-request
- Repositorio del runtime: https://github.com/san-digital/tokspur
- Release v0.12.0: https://github.com/san-digital/tokspur/releases/tag/v0.12.0
- Pull request 42 (candidato v0.13.0): https://github.com/san-digital/tokspur/pull/42
