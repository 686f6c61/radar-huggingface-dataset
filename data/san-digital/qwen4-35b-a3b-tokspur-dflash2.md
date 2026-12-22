# san-digital/Qwen4-35B-A3B-tokspur-DFlash2

## Resumen

DFlash2 para Qwen4-35B-A3B es un modelo borrador (*drafter*) de decodificacion especulativa publicado por el usuario san-digital sobre el checkpoint base de Chris0105, que a su vez deriva del drafter original de RadixArk para la familia Qwen4-35B-A3B. No es un modelo generativo autonomo: su funcion es proponer hasta 7 tokens candidatos por paso que el modelo objetivo Qwen4-35B-A3B verifica en paralelo en la GPU, acelerando la generacion sin alterar la salida final del modelo grande.

El artefacto se distribuye en dos formatos: un checkpoint BF16 en `safetensors` (790 MB junto con `config.json`) pensado para el runtime tokspur en Apple Silicon, y un GGUF cuantizado Q8_0 de 431 MB para llama.cpp. El repositorio ocupa 2,9 GB en total y acumula 2.716 descargas. Su relevancia actual radica en que, segun el autor, con este borrador y pesos Q4_K del modelo objetivo se alcanzaron 194,26 tokens/s en un Mac con M5 Max de 128 GB, y una aceleracion de 8,1x frente a la generacion sin borrador en 11 pruebas con tokspur v0.7.0, manteniendo identicos los 484 tokens de salida.

La ficha describe el borrador y el ecosistema de ejecucion asociado (tokspur, llama.cpp, Metal), no el modelo Qwen4-35B-A3B completo, cuyos pesos se enlazan desde el repositorio oficial de ggml-org.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (borrador de decodificacion especulativa DFlash2 para Qwen4-35B-A3B; se infiere arquitectura transformer, sin detalle en la model card) |
| Parametros totales | 395.158.784 (metadatos del Hub para los pesos completos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible para el borrador; el modelo objetivo se ejecuta con `-c 65536` en el ejemplo de llama.cpp y el autor reporta una prueba con prompt de 65.447 tokens |
| Tipos de cuantizacion | BF16 (safetensors) y Q8_0 (GGUF); el modelo objetivo usa Q4_K |
| Idiomas soportados | Ingles (`en` en metadatos); existe una variante de borrador para japones en la rama `japanese` |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (BF16) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa del tipo DFlash2, disenado para sugerir hasta 7 tokens por paso que Qwen4-35B-A3B verifica conjuntamente en la GPU. El vocabulario de borrador por defecto cubre 98.000 tokens en el preset de velocidad, con cobertura completa de 248.320 tokens disponible mediante `--drafter dflash2 --shared-prefix-cache` en tokspur. El checkpoint BF16 y el borrador comparten un espacio de trabajo de 50 MiB en tokspur v0.13.0 sobre M5 con Metal 4.

El entrenamiento parte del checkpoint de RadixArk, adaptado por Chris0105 para Surgical Loop, y desde ahi san-digital ejecuto un piloto de 256 pasos seguido de 1.536 pasos de entrenamiento usando como profesor al objetivo Qwen4-35B-A3B en Q4_K. Se anadieron 576 conversaciones que cubren codigo, matematicas, llamadas a herramientas, datos estructurados e instrucciones multilingues, manteniendo fuera del entrenamiento los 11 prompts de evaluacion y la peticion Rust en cache. Los datasets declarados en metadatos son `google-research-datasets/mbpp` y `openai/gsm8k`. No se detalla el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Decodificacion especulativa: propone hasta 7 tokens candidatos por paso para verificacion paralela por el modelo objetivo.
- Aceleracion de generacion de texto: 8,1x frente a generacion sin borrador en 11 pruebas con tokspur v0.7.0, con coincidencia byte a byte en los 484 tokens de salida.
- Soporte de vocabulario de borrador reducido (98K) para el preset de velocidad orientado a codigo y respuestas en ingles.
- Cobertura completa de vocabulario (248.320 tokens) para uso multilingue mediante configuracion de tokspur.
- Variante especifica para japones en la rama `japanese`, con un 6,4% de mejora de velocidad en una revision de contrato de 12 turnos.
- Integracion con llama.cpp mediante `--spec-type draft-dflash2` y `--spec-draft-n-max 7`.
- Integracion con tokspur en Apple Silicon (Metal 3.2 en M1-M4, Metal 4 en M5 con macOS 27 o posterior).
- No es un modelo generativo autonomo: no produce respuestas por si mismo, solo borradores para el modelo objetivo.

## Casos de uso

- Aceleracion de inferencia en Mac Apple Silicon: el borrador se empareja con los pesos Q4_K de Qwen4-35B-A3B en tokspur para reducir latencia en generacion de codigo y respuestas en ingles; el autor reporta 194,26 tokens/s en un M5 Max de 128 GB.
- Asistentes de programacion en terminal: mediante la integracion documentada con Claude Code y Codex CLI, el borrador acelera las respuestas del modelo objetivo en flujos de edicion de codigo, donde el preset de 98K de vocabulario esta optimizado.
- Revision de contratos y documentos: el autor documenta un flujo que genera un DOCX con comentarios y cambios registrados a partir de un original de Word; la variante japonesa mejora un 6,4% la velocidad en revisiones de contrato de 12 turnos.
- Servidores locales con llama.cpp: el ejemplo oficial levanta `llama-server` con contexto de 65.536 tokens y un solo slot (`-np 1`), adecuado para uso individual o equipos pequenos con una GPU o un Mac de memoria unificada amplia.
- Procesamiento de prompts largos: el autor reporta la lectura de un prompt nuevo de 65.447 tokens con respuesta correcta de 3 tokens en 72,3 segundos con un limite de worker de 25 GiB en un M5 Max de 128 GB.
- Flujos con cache de prompt: con un prompt Rust de 2.059 tokens en cache, el primer payload llego en 38 ms y los 256 tokens completos en 0,71 segundos (tokspur 0.11.0 en M5 Max de 128 GB).
- Evaluacion reproducible de decodificacion especulativa: el borrador sirve para comparar configuraciones de vocabulario (98K frente a completo) y variantes linguisticas sobre un objetivo fijo, con pruebas de repetibilidad documentadas (50 prompts ejecutados dos veces con reinicio del servidor y salidas identicas a temperatura cero).

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a mediciones de velocidad, no a benchmarks de calidad del modelo objetivo.

| Metrica | Resultado | Condiciones |
|---|---|---|
| Throughput en Anubis (tarea de palindromos en Python) | 194,26 tokens/s; media de 5 ejecuciones: 195,42 tokens/s incluyendo tokens de razonamiento | tokspur 0.11.0, vocabulario de borrador 98K, M5 Max de 128 GB, 14 de diciembre de 2026; primer puesto entre 18 entradas de Qwen4-35B-A3B |
| Aceleracion frente a generacion sin borrador | 8,1x | 11 pruebas con tokspur v0.7.0 en el mismo Mac; 484 tokens de salida identicos |
| Throughput solo de generacion | 343,93 tokens/s con 98K; 42,59 tokens/s sin borrador | 11 pruebas en tokspur v0.7.0 |
| Throughput en los 6 prompts puntuados | 405 tokens/s | Ajuste 98K, tokspur v0.7.0 |
| Latencia al primer payload | 38 ms con prompt Rust de 2.059 tokens en cache; 2,10 s con prompt nuevo | tokspur 0.11.0, M5 Max de 128 GB |
| Tiempo para 256 tokens | 0,71 s | Prompt Rust en cache, tokspur 0.11.0 |
| Prompt largo | 65.447 tokens leidos, respuesta correcta de 3 tokens en 72,3 s | Limite de worker de 25 GiB en M5 Max de 128 GB, version candidata v0.13.0 |
| Repetibilidad | 50 prompts identicos byte a byte a temperatura cero | Release firmada v0.13.0, dos ejecuciones con reinicio del servidor |
| Revision de contrato en japones | +6,4% de velocidad frente al borrador por defecto | 12 turnos, M5 Max de 128 GB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: tokspur requiere un Mac Apple Silicon con al menos 32 GB de memoria unificada y macOS 26 o posterior; M1 a M4 usan Metal 3.2 y M5 con Metal 4 requiere macOS 27 o posterior.
- Espacio para el borrador: 790 MB (BF16 con `config.json`) o 431 MB (GGUF Q8_0).
- Espacio para el modelo objetivo: el ejemplo de llama.cpp indica reservar 33,33 GB para el modelo Q4_K de tres shards mas el borrador Q8_0.
- GPU recomendadas: el autor solo documenta Apple Silicon (M5 Max de 128 GB como referencia principal, con pruebas adicionales en configuracion equivalente a un Mac de 32 GB mediante un limite de worker de 25 GiB). No hay datos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en Mac con 32 GB o mas de memoria unificada segun el autor; no hay datos para RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: tokspur v0.13.0 (comandos `pull` y `serve`, con `--speed-preset`, `--drafter dflash2`, `--shared-prefix-cache` y `--dflash2-variant japanese`) y llama.cpp con soporte de Qwen4 DFlash2 (probado en la revision `8e86d543` sobre Metal, con `--spec-type draft-dflash2` y `--spec-draft-n-max 7`).
- Latencia y throughput: ver la seccion de benchmarks; los valores mas altos reportados son 194,26 tokens/s en Anubis y 405 tokens/s en los 6 prompts puntuados bajo condiciones especificas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| san-digital/Qwen4-35B-A3B-tokspur-DFlash2 (este) | Borrador DFlash2 para Qwen4-35B-A3B | 395.158.784 | No disponible (objetivo a 65.536) | 194,26 tokens/s en Anubis; 8,1x de aceleracion | Apache 2.0 | Hugging Face, safetensors y GGUF Q8_0 |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Borrador DFlash2 original | No disponible | No disponible | No disponible | No disponible | Hugging Face (checkpoint `162f0a55...`) |
| Chris0105/Qwen4-35B-A3B-Loop-DFlash2 | Borrador adaptado para Surgical Loop | No disponible | No disponible | No disponible | No disponible | Hugging Face (checkpoint `523cc924...`) |
| ggml-org/Qwen4-35B-A3B-GGUF | Modelo objetivo Qwen4-35B-A3B en GGUF | No disponible (nombre indica 35B totales, A3B activos) | No disponible | 42,59 tokens/s sin borrador en las pruebas del autor | Apache 2.0 | Hugging Face |

La comparativa se limita a los artefactos enlazados en la model card; no se dispone de datos de otros borradores de decodificacion especulativa para establecer una comparacion mas amplia.

## Limitaciones y advertencias

- El modelo no genera texto de forma autonoma: requiere siempre un modelo objetivo Qwen4-35B-A3B y un runtime con soporte de DFlash2 (tokspur o una build reciente de llama.cpp).
- La aceleracion depende del hardware y del runtime; las cifras publicadas se midieron exclusivamente en Apple Silicon con Metal y pueden no trasladarse a otras plataformas.
- El preset de velocidad usa un vocabulario de borrador de 98K optimizado para codigo e ingles; para cobertura multilingue completa hay que activar el vocabulario de 248.320 tokens.
- El idioma declarado en metadatos es solo ingles; el soporte para japones depende de una variante separada en la rama `japanese`.
- La calidad de la decodificacion especulativa depende de la tasa de aceptacion del borrador; no se publican metricas de aceptacion por dominio.
- No hay datos publicados de sesgos, tasas de alucinacion ni evaluaciones de seguridad del borrador; al no generar contenido propio, estos riesgos recaen en el modelo objetivo.
- Las cifras de rendimiento provienen del propio autor y de su leaderboard (Anubis); no se han verificado de forma independiente en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el objetivo tienen sus propias condiciones que deben revisarse antes de desplegar en produccion.
- El repositorio se creo en diciembre de 2026 y tiene un solo like; el ecosistema de soporte (tokspur, builds de llama.cpp con DFlash2) es reciente y puede cambiar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/san-digital/Qwen4-35B-A3B-tokspur-DFlash2
- Rama japonesa: https://huggingface.co/san-digital/Qwen4-35B-A3B-tokspur-DFlash2/tree/japanese
- Checksums: https://huggingface.co/san-digital/Qwen4-35B-A3B-tokspur-DFlash2/blob/main/SHA256SUMS
- Pesos objetivo Qwen4-35B-A3B GGUF: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Checkpoint de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/162f0a55c9d0649a91eaf7d4514df15f6c5c95c8
- Checkpoint de Chris0105: https://huggingface.co/Chris0105/Qwen4-35B-A3B-Loop-DFlash2/tree/523cc924254c86bb46b2121e6866880edf221029
- Leaderboard Anubis: https://devpadapp.com/leaderboard.html#q=qwen4-35b-a3b
- Resultados de tokspur: https://tokspur.com/results/
- Resultados nativos de Qwen4: https://tokspur.com/results/#qwen4-native
- Resultados de contexto: https://tokspur.com/results/#qwen4-context
- Resultados de repetibilidad: https://tokspur.com/results/#repeatability
- Resultados de Anubis: https://tokspur.com/results/#anubis
- Metodologia de medicion: https://tokspur.com/results/methodology/#qwen4-clocks
- Instalacion de tokspur: https://tokspur.com/get-started/
- Integracion con agentes: https://tokspur.com/docs/integrations/agents/
- Guia de revision de contratos: https://tokspur.com/guides/review-a-contract/
- Commit de llama.cpp con soporte DFlash2: https://github.com/ggml-org/llama.cpp/commit/8e86d543c8aa4eec47596480d769102894ec3e05
