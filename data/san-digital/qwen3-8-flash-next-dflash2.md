# san-digital/Qwen3.8-Flash-Next-DFlash2

## Resumen

DFlash2 for Qwen3.8 Flash-Next es un modelo borrador (drafter) para decodificacion especulativa, desarrollado por san-digital y publicado dentro del ecosistema tokspur. No es un modelo generativo autonomo: su funcion es proponer bloques de hasta 7 tokens por iteracion que el verificador Qwen3.8 Flash-Next (177B parametros) valida en paralelo en la GPU, acelerando la generacion sin alterar la distribucion de salida del modelo base.

El checkpoint parte del drafter de incoai (Qwen3.8-Flash-Next-DFlash2) y se reentrena en dos fases: primero con 2.013 conversaciones (~1,75 millones de tokens generados de japones, razonamiento y codigo) y despues durante 500 pasos con 248 conversaciones usando los estados ocultos del verificador Q4_K de tokspur. El resultado eleva la media de propuestas aceptadas por ronda de 2,45 a 2,73 en 32 prompts de codigo reservados.

Su relevancia actual es practica: con el preset de velocidad, el borrador de 1,21 GB reduce la latencia de respuestas cacheadas a 435 ms de mediana en un test de contexto de un millon de tokens sobre un M5 Max de 128 GB, y sostiene 232,4 tokens/s en generacion de codigo Rust con todas las peticiones compilando y pasando tests. El modelo esta orientado a Apple Silicon con Metal y al runtime tokspur v0.13.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador para decodificacion especulativa (dflash2), bloque de 16 tokens, propone hasta 7 tokens por ronda |
| Parametros totales | 603.065.600 (81 tensores BF16 en `model.safetensors`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma independiente; hereda la ventana del verificador Qwen3.8 Flash-Next (soporta ventanas de un millon de tokens en tokspur) |
| Tipos de cuantizacion | BF16 en disco (1,21 GB); ~788 MB al cuantizar en carga; vocabulario de borrador de 32K y 8K; opcion `cjk64k` para chino, japones y coreano |
| Idiomas soportados | Multilingue; entrenamiento destacado en japones; opcion especifica para CJK |
| Licencia | qwen-community-license-1.0-and-apache-2.0 (componentes derivados de Qwen bajo Qwen Community License 1.0; componentes derivados de incoai bajo Apache 2.0) |
| Formato de pesos | safetensors (`model.safetensors`, `config.json`) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa disenado para emparejarse con el verificador Qwen3.8 Flash-Next de 177B parametros. El `config.json` define un tamano de bloque de 16 tokens; en modo `--speed-preset` el borrador sugiere hasta 7 tokens por ronda y el verificador los comprueba conjuntamente en la GPU. La decodificacion especulativa de este tipo mantiene la salida identica a la del verificador (en la release firmada v0.13.0, 50 prompts repetidos tras reiniciar el servidor dieron las mismas 50 respuestas byte a byte a temperatura cero).

El entrenamiento se hizo en dos etapas sobre el drafter de incoai: una primera fase con 2.013 conversaciones (~1,75 millones de tokens generados de japones, razonamiento y codigo) y una segunda de 500 pasos con 248 conversaciones que utilizan los estados ocultos del verificador Q4_K de tokspur. Con este checkpoint y el horizon schedule, las propuestas aceptadas por ronda subieron de 2,45 a 2,73 de media en 32 prompts de codigo reservados. El repo ocupa 3,6 GB, aunque el fichero de pesos del drafter son 1,21 GB en disco (81 tensores BF16) y unos 788 MB tras cuantizar en carga.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Qwen3.8 Flash-Next; no genera texto final por si mismo.
- Propuesta de hasta 7 tokens por ronda con bloque de 16 tokens en el preset de velocidad.
- Soporte de vocabulario de borrador configurable: 32K, 8K y `cjk64k` para chino, japones y coreano.
- Integracion con cache de prefijo compartido (`--shared-prefix-cache`) para reutilizar prompts comunes entre hasta 8 agentes.
- Entrenado especificamente con datos de japones, razonamiento y codigo, lo que favorece la aceptacion de propuestas en esos dominios.
- Compatibilidad con el runtime tokspur v0.13.0 sobre Apple Silicon (Metal) y macOS 26 o posterior.
- No dispone de tool calling, vision, audio ni modo de razonamiento propios: esas capacidades pertenecen al verificador Qwen3.8 Flash-Next.

## Casos de uso

- Consultas repetidas sobre un mismo codebase: con cache de prefijo compartido y el drafter DFlash2, el modelo base responde preguntas de seguimiento sobre archivos ya leidos sin releerlos; en el test de un millon de tokens la mediana de respuesta cacheada fue de 435 ms frente a 931 ms sin este checkpoint.
- Generacion de codigo Rust en produccion: el par verificador mas drafter alcanzo 232,4 tokens/s en peticiones completas con prompt cacheado de 2.048 tokens, y los 4 programas generados compilaron y pasaron tests de ejecucion, lo que lo hace apto para pipelines de generacion de codigo con validacion automatica.
- Agentes multiples sobre contexto compartido: hasta 8 agentes pueden reutilizar el mismo prompt comun gracias a `--shared-prefix-cache`, util en flujos de analisis de repositorios o revision de documentacion con varias consultas paralelas.
- Procesamiento de archivos largos (un millon de tokens) en local: el par permite leer un archivo completo en unos 11 minutos y responder despues decenas de preguntas de seguimiento con latencia subsegundo en un M5 Max de 128 GB.
- Flujos multilingues con foco en japones y CJK: la opcion `--dflash2-vocab-gather cjk64k` y el entrenamiento con datos de japones lo hacen adecuado para asistentes de codigo o documentacion en esos idiomas.
- Despliegue local en estaciones de trabajo Apple Silicon: al ser un borrador de 1,21 GB (788 MB cuantizado) que acompana a un verificador grande, encaja en Macs con 128 GB o mas de memoria unificada para inferencia privada sin GPU dedicada.
- Evaluacion de tecnicas de decodificacion especulativa: sirve como referencia reproducible para medir tasas de aceptacion por ronda (2,73 propuestas aceptadas en codigo) y comparar configuraciones de vocabulario de borrador.

## Benchmarks y rendimiento

| Prueba | Configuracion | Resultado |
|---|---|---|
| Test de archivo de un millon de tokens (v0.12.0) | M5 Max 128 GB, DFlash2 | 55m 10s total, mediana cacheada 931 ms, 122/208 respuestas exactas |
| Test de archivo de un millon de tokens (v0.13.0 candidate, 17 dic 2026) | M5 Max 128 GB, DFlash2 | 24m 24s total, mediana cacheada 435 ms, 136/208 respuestas exactas |
| Primera lectura y respuesta por archivo | M5 Max 128 GB | ~11 minutos |
| Repetibilidad a temperatura cero | Release firmada v0.13.0, 50 prompts tras reinicio | 50/50 respuestas identicas byte a byte |
| Generacion de codigo Rust | tokspur v0.11.0, M5 Max 128 GB, vocabulario 32K, prompt cacheado 2.048 tokens | 232,4 tokens/s; 4/4 programas compilan y pasan tests |
| Generacion de codigo Rust (variante 8K) | Igual, vocabulario 8K | 233,4 tokens/s |
| Aceptacion de propuestas | 32 prompts de codigo reservados, horizon schedule | 2,73 propuestas aceptadas por ronda (frente a 2,45 del drafter upstream) |

## Requisitos de hardware

- Memoria unificada: al menos 128 GB en Apple Silicon para ejecutar el par completo con ventana de un millon de tokens; el drafter en si ocupa 1,21 GB en disco y ~788 MB cuantizado en carga.
- GPU recomendadas: Apple M5 Max de 128 GB (configuracion usada en todas las mediciones); no hay datos publicados para A100, H100 ni RTX 4090.
- GPU de consumo: no se documenta soporte para GPUs consumer NVIDIA; el runtime tokspur esta orientado a Metal y Apple Silicon.
- Sistema operativo: macOS 26 o posterior para uso general; macOS 27 o posterior para la ventana de un millon de tokens.
- Opciones de despliegue: tokspur v0.13.0 (`tokspur --model flash-next serve --speed-preset --drafter dflash2 --shared-prefix-cache`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 435 ms en respuestas cacheadas sobre contexto de un millon de tokens; 232,4 tokens/s en generacion de codigo Rust con prompt cacheado de 2.048 tokens; ~11 minutos para la primera lectura y respuesta de un archivo de un millon de tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlash2 for Qwen3.8 Flash-Next (este) | 603M (borrador) | Hereda ventana del verificador; probado a 1M tokens | 2,73 propuestas aceptadas/ronda; 435 ms mediana cacheada; 232,4 tok/s en Rust | Qwen Community License 1.0 + Apache 2.0 | Hugging Face, runtime tokspur v0.13.0 |
| incoai/Qwen3.8-Flash-Next-DFlash2 (drafter upstream) | no disponible | no disponible | 2,45 propuestas aceptadas/ronda en la misma prueba | Apache 2.0 (segun la model card del checkpoint derivado) | Hugging Face |
| Qwen/Qwen3.8-Flash-Next (verificador) | 177B | Ventana de un millon de tokens en tokspur | Es el modelo base; sin drafter la mediana cacheada fue 931 ms (v0.12.0) | Qwen Community License 1.0 | Hugging Face, tokspur |

## Limitaciones y advertencias

- No es un modelo autonomo: sin el verificador Qwen3.8 Flash-Next y el runtime tokspur no produce texto utilizable; la calidad de las respuestas depende integramente del verificador.
- Dependencia fuerte de plataforma: requiere Apple Silicon con Metal, macOS 26+ (27+ para contexto de un millon de tokens) y tokspur v0.13.0; no hay soporte documentado para CUDA ni para otros runtimes.
- Requisito de memoria elevado para el caso de uso principal (128 GB de memoria unificada en el M5 Max), lo que excluye la mayoria de equipos consumer.
- La licencia es mixta y no es estandar: los componentes derivados de Qwen se rigen por la Qwen Community License 1.0, cuyas secciones 1 y 2 condicionan el uso comercial; hay que revisarlas antes de desplegar en produccion.
- El entrenamiento esta sesgado hacia japones, razonamiento y codigo; el rendimiento en otros dominios o idiomas no esta medido y puede reducir la tasa de aceptacion de propuestas.
- Los benchmarks publicados provienen del propio autor (san-digital) y de un unico hardware (M5 Max de 128 GB); no hay evaluaciones independientes.
- En el test de un millon de tokens, la version v0.13.0 corrigio 16 respuestas erroneas de v0.12.0 pero fallo 2 que la version anterior acerto, lo que indica variabilidad en respuestas exactas segun la configuracion.
- No se dispone de datos sobre sesgos, tasas de alucinacion del par completo ni comportamiento fuera de los escenarios medidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/tree/34567a4712bc9766c4449e2e98e4468bfa24d915
- Drafter upstream de incoai: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2/tree/a22a1744e85c17364dcc54a6a420af7135d4c7f6
- Coleccion Flash-Next: https://huggingface.co/collections/san-digital/tokspur-qwen38-flash-next-6b1d7dbea2ab3355fd489f56
- Repositorio tokspur en GitHub: https://github.com/san-digital/tokspur
- Release v0.12.0: https://github.com/san-digital/tokspur/releases/tag/v0.12.0
- Pull request v0.13.0 candidate: https://github.com/san-digital/tokspur/pull/42
- Resultados del test de un millon de tokens: https://tokspur.com/results/#flash-archive
- Resultados de generacion de codigo Rust: https://tokspur.com/results/#flash-next-rust
- Resultados de repetibilidad: https://tokspur.com/results/#repeatability
- Guia de contexto largo: https://tokspur.com/guides/flash-next/#long-context
- Documentacion de configuracion de agentes y cache: https://tokspur.com/docs/configuration/#memory
- Instalacion de tokspur: https://tokspur.com/get-started/
- Licencia Qwen Community License 1.0: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2/blob/main/LICENSE
- Licencia Apache 2.0: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2/blob/main/LICENSE-APACHE
- Creditos: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2/blob/main/NOTICE
- Modelo GGUF relacionado: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF
- Servicios de ingenieria: https://tokspur.com/consulting/
