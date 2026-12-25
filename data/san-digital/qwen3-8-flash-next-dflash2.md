# san-digital/Qwen3.8-Flash-Next-DFlash2

## Resumen

Qwen3.8-Flash-Next-DFlash2 es un drafter de decodificación especulativa (speculative decoding) publicado por san-digital sobre el modelo base Qwen/Qwen3.8-Flash-Next, a su vez un fine-tune del drafter original de incoai. No es un modelo generativo autonomo: es un componente auxiliar de 603 millones de parametros que propone varios tokens a la vez para que el modelo verificador (el Flash-Next completo, de 177B) los valide en paralelo en GPU.

El modelo resuelve el cuello de botella de latencia en inferencia de modelos muy grandes en Apple Silicon. Con el drafter activado en tokspur v0.13.0 sobre un Mac M5 Max de 128 GB de memoria unificada, la mediana de respuestas cortas con cache reutilizada baja de 931 ms a 435 ms, y el throughput en generacion de codigo alcanza 232,4 tokens/s con vocabulario de draft de 32K.

Su relevancia actual radica en que combina tres piezas poco frecuentes: un drafter especializado con bloques de 16 tokens, una integracion con el motor tokspur (Metal 3.2/4, cache de prefijo compartida, live KV forks) y un entrenamiento en dos fases que incluye estados ocultos del verificador cuantizado Q4_K. El checkpoint ocupa 1,21 GB en disco (unos 788 MB cuantizado en carga) y requiere al menos 128 GB de memoria unificada junto al modelo principal (unos 119,4 GB en total).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa DFlash2 (basado en Qwen3, bloques de 16 tokens) |
| Parametros totales | 603.065.600 (~603 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Depende del verificador: 262.144 tokens con presupuesto estandar de 96 GiB; ventana experimental de 1 millon de tokens en M5 Max de 128 GB con macOS 27+ |
| Tipos de cuantizacion | BF16 nativo (81 tensores); ~788 MB al cuantizar en tiempo de carga (el verificador usa Q4_K) |
| Idiomas soportados | No disponible en metadatos; el entrenamiento incluye japones, razonamiento y codigo, y se mencionan opciones CJK (`--dflash2-vocab-gather cjk64k`) para chino, japones y coreano |
| Licencia | Qwen Community License 1.0 y Apache 2.0 (componentes derivados de Qwen bajo Qwen Community License) |
| Formato de pesos | safetensors (81 tensores BF16, 1,21 GB en disco) |

## Arquitectura y entrenamiento

El drafter hereda la arquitectura DFlash2 de incoai y se apoya en el verificador Qwen3.8-Flash-Next (177B). DFlash2 propone multiples tokens por ronda en bloques de 16 tokens, que el verificador valida conjuntamente en GPU; el checkpoint fue entrenado con un schedule de horizonte. El fine-tune se realizo en dos fases: primero sobre 2.013 conversaciones (~1,75 millones de tokens generados de japones, razonamiento y codigo) y despues durante 500 pasos sobre 248 conversaciones utilizando estados ocultos del verificador Q4_K de tokspur.

El resultado medido en 32 prompts de codigo retenidos es un aumento de la media de propuestas aceptadas por ronda de 2,45 a 2,73. El configuracion incluye el tamano de bloque de 16 tokens y parametros especificos del drafter. No hay informacion sobre datos de RLHF o DPO para este checkpoint.

## Capacidades

- Decodificacion especulativa de alta velocidad para el modelo verificador Flash-Next (token drafting por bloques de 16 tokens).
- Integracion con el motor tokspur en Apple Silicon (Metal 3.2 en M1-M4, Metal 4 en M5 con macOS 27+), con preset de velocidad y cache de prefijo compartida.
- Reutilizacion de tramos largos de codigo identico a temperatura cero mediante la cache de tokspur.
- Soporte de live KV forks: hasta 3 respuestas adicionales iniciadas en el mismo punto de la conversacion (4 en paralelo total), compartiendo tiempo de GPU.
- Vocabulario de draft configurable (32K por defecto; 8K disponible) y gather de vocabulario CJK64K para chino, japones y coreano.
- Compatible con prompts de codigo en Rust con decodificacion greedy y muestreada.
- No es un modelo de proposito general: no genera respuestas finales por si mismo, ni tiene capacidades de vision, audio ni tool calling propias.

## Casos de uso

- Aceleracion de agentes de codigo en Apple Silicon: el drafter reduce la latencia mediana de respuestas cortas con cache reutilizada a 435 ms en un M5 Max de 128 GB, lo que permite ciclos de pregunta-respuesta continuos sobre un modelo de 177B.
- Revision de archivos de mas de un millon de tokens: combinado con el verificador, lee cada archivo en unos 11 minutos y despues responde preguntas cortas en cientos de milisegundos; util para auditoria de registros o busqueda de reglas en repositorios gigantes.
- Generacion de codigo compilable en pipelines: con 232,4 tokens/s en 4 peticiones HTTP completas y respuestas que compilan y pasan tests, sirve para refactorizaciones asistidas y generacion de pruebas de regresion.
- Tests de regresion derivados de preguntas sobre una funcion: usando live KV forks, la aplicacion lanza ramas paralelas (hasta 4 en curso) que proponen tests mientras el verificador sigue explicando el codigo.
- Agentes multi-prompt con prefijo compartido: con `--agents 4` u `--agents 8` y sin checkpoints en SSD, varios agentes reutilizan el mismo prompt largo, algo habitual en sistemas de revision de documentos.
- Generacion multilingue CJK: con `--dflash2-vocab-gather cjk64k` se mejora el rendimiento en chino, japones y coreano, util en pipelines de documentacion o soporte en esos idiomas.
- Reproducibilidad en produccion: a temperatura cero, 50 prompts repetidos tras reiniciar el servidor devolvieron respuestas identicas byte a byte, lo que facilita tests de regresion deterministas.

## Benchmarks y rendimiento

Resultados publicados por el autor en tokspur v0.13.0 candidate (17 de diciembre de 2026) sobre M5 Max de 128 GB, con DFlash2 y dos archivos sinteticos de algo mas de un millon de tokens:

| Build | Tiempo total | Mediana de respuesta cacheada | Respuestas exactas |
|---|---:|---:|---:|
| v0.12.0 | 55 m 10 s | 931 ms | 122/208 |
| v0.13.0 candidate | 24 m 24 s | 435 ms | 136/208 |

Otros datos de rendimiento:

| Metrica | Valor |
|---|---|
| Throughput en 4 peticiones HTTP (vocabulario 32K, greedy y muestreado, 2.048 tokens de prefijo reutilizados) | 232,4 tokens/s |
| Throughput con vocabulario 8K | 233,4 tokens/s |
| Propuestas aceptadas por ronda (32 prompts de codigo retenidos) | 2,45 (base) -> 2,73 (este checkpoint) |
| Reproducibilidad a temperatura cero | 50/50 respuestas identicas byte a byte |
| Live forks | 9/9 ramas devolvieron texto antes de finalizar la respuesta original |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este drafter en la informacion disponible; los datos anteriores son sobre el sistema completo con el verificador.

## Requisitos de hardware

- Memoria: al menos 128 GB de memoria unificada en Apple Silicon; el conjunto Flash-Next + DFlash2 necesita unos 119,4 GB. El presupuesto estandar de 96 GiB soporta 262.144 tokens; la ventana experimental de 1 millon de tokens requiere M5 Max de 128 GB o superior con macOS 27+.
- GPU: Apple Silicon M1 a M4 (Metal 3.2) y M5 (Metal 4 con macOS 27 o posterior). No se documenta soporte para GPUs NVIDIA ni AMD.
- Tarjeta consumer: no cabe en GPUs consumer de 24 GB; es un despliegue exclusivo de memoria unificada de Mac de gama alta.
- Despliegue: motor tokspur v1.1.0 (comandos `tokspur --model flash-next pull --dflash2` y `serve --speed-preset --drafter dflash2 --shared-prefix-cache`). No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: 1,21 GB para el checkpoint del drafter (788 MB cuantizado en carga); el verificador se descarga aparte.
- Latencia y throughput estimados: mediana de 435 ms en respuestas cortas cacheadas; 232,4 tokens/s en generacion de codigo; ~11 minutos para la primera lectura y respuesta sobre un archivo de un millon de tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Qwen3.8-Flash-Next-DFlash2 (este) | 603 M (drafter) | Limitado por el verificador (262K estandar, 1M experimental) | 2,73 propuestas aceptadas/ronda; 232,4 tokens/s con verificador | Qwen Community License 1.0 + Apache 2.0 | Hugging Face, 1.183 descargas |
| incoai/Qwen3.8-Flash-Next-DFlash2 (upstream) | No disponible | No disponible | 2,45 propuestas aceptadas/ronda (base del fine-tune) | No disponible | Hugging Face |
| Qwen/Qwen3.8-Flash-Next (verificador) | 177B | 262.144 tokens con presupuesto estandar | Sin drafter: mediana de 931 ms en v0.12.0 | Qwen Community License 1.0 | Hugging Face |
| Alternativas de drafter para otros motores | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay modelos comparables publicados con las mismas metricas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el verificador Flash-Next de 177B no genera respuestas utiles; no debe evaluarse como modelo base.
- Dependencia de hardware muy restrictiva: requiere Apple Silicon con 128 GB de memoria unificada, macOS 26 o superior (27 para Metal 4) y el motor tokspur; no funciona en GPUs NVIDIA, AMD ni en Macs de 64 GB o menos.
- Las live forks solo admiten texto con Chat Completions a temperatura cero, sin razonamiento activado, sin herramientas y sin cadenas de parada personalizadas; para agentes de codigo o revision de documentos hay que usar el servidor estandar.
- El rendimiento de aceptacion depende del dominio: los 2,73 tokens aceptados por ronda se midieron en prompts de codigo; en otros dominios los valores pueden ser inferiores.
- El preset de velocidad delega la validacion de argumentos de herramientas al agente, lo que puede degradar la fiabilidad en flujos con tool calling.
- Licencia compuesta (Qwen Community License 1.0 y Apache 2.0): los componentes derivados de Qwen estan sujetos a la Qwen Community License, que puede imponer condiciones adicionales al uso comercial; conviene revisar el archivo LICENSE del repositorio.
- En el test de archivos de un millon de tokens, el modelo corrigio 16 errores pero fallo 2 que la version anterior acerto (136/208 frente a 122/208), por lo que no hay garantia de mejora uniforme en todas las consultas.
- La experimentacion sobre ventana de 1 millon de tokens es experimental y solo esta documentada en M5 Max de 128 GB con macOS 27.
- No se dispone de informacion sobre sesgos, tasas de alucinacion, idiomas exactos soportados ni evaluaciones de seguridad para este drafter.

## Enlaces

- Hugging Face: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Drafter upstream: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Verificador cuantizado: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF
- Licencia: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2/blob/main/LICENSE
- Documentacion de tokspur: https://tokspur.com/docs/configuration/#cache
- Guia de inicio: https://tokspur.com/get-started/#prepare
- Guia de live forks: https://tokspur.com/guides/live-forks/#example
- Guia de contexto largo: https://tokspur.com/guides/flash-next/#long-context
- Resultados (archivos): https://tokspur.com/results/#flash-archive
- Resultados (live forks): https://tokspur.com/results/#live-forks
- Resultados (Rust): https://tokspur.com/results/#flash-next-rust
- Resultados (repetibilidad): https://tokspur.com/results/#repeatability
- Release v0.12.0: https://github.com/san-digital/tokspur/releases/tag/v0.12.0
- PR v0.13.0: https://github.com/san-digital/tokspur/pull/42
