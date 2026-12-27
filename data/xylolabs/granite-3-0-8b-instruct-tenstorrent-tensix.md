# Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix

## Resumen

`Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix` es una cuantización de los pesos de `ibm-granite/granite-3.0-8b-instruct` preparada por Xylolabs para su ejecución en aceleradores Tensix de Tenstorrent (familias Wormhole y Blackhole) mediante el stack `tt-metal`, `ttnn` y `tt-forge`. No se trata de un modelo nuevo, sino de una conversión del Granite 3.0 8B Instruct de IBM a formatos de punto flotante en bloque (`bfloat8_b` y `bfloat4_b`) que el hardware Tensix maneja de forma nativa, empaquetados con el esquema `bfp4-packed` y `bfp8-packed`.

El problema que resuelve es doble: por un lado, permite ejecutar un modelo de lenguaje de 8.000 millones de parámetros sobre NPUs de Tenstorrent en lugar de GPU convencionales; por otro, reduce el peso en disco y el ancho de banda de memoria exigido, pasando de unos 16 GB en BF16 a 9,277 GB en `bfp8-packed` y a 5,292 GB en `bfp4-packed`. La variante `bfp8` conserva una divergencia mínima frente al modelo de referencia (KL medio de 0,00120 sobre 16.248 posiciones de texto en inglés y coreano), mientras que `bfp4` introduce una degradación medible (KL medio de 0,06716).

La relevancia actual reside en que el ecosistema de hardware alternativo a NVIDIA necesita modelos de calidad contrastada ya portados y con métricas de rendimiento publicadas. En este caso, la model card incluye medidas reales de throughput y consumo energético sobre chips Blackhole `p300c` (180 W TDP), con hasta 33,51 tok/s en generación y 5.310 tok/s en prefill con dos chips en `bfp8`. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (arquitectura del modelo base `ibm-granite/granite-3.0-8b-instruct`); pesos cuantizados en punto flotante en bloque (block floating point) para Tensix |
| Parametros totales | 8.000 millones (heredados del modelo base; no se detalla en la información disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | `bfloat8_b` (carpeta `bfp8-packed/`) y `bfloat4_b` (carpeta `bfp4-packed/`) en atención y MLP; resto en BF16 |
| Idiomas soportados | No disponible (la evaluación de KL cubre texto en inglés y coreano, pero no es una declaración de idiomas soportados) |
| Licencia | Apache 2.0 (cambios documentados en `NOTICE`) |
| Formato de pesos | Safetensors empaquetados en directorios `bfp4-packed/` y `bfp8-packed/`; despaquetables a BF16 con `python -m tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo es una cuantización de `ibm-granite/granite-3.0-8b-instruct`, un transformer denso de aproximadamente 8.000 millones de parámetros. Xylolabs no reentrena el modelo: aplica una cuantización específica para las unidades Tensix de Tenstorrent, que operan con formatos de punto flotante en bloque (`bfloat8_b` y `bfloat4_b`). Las capas de atención y MLP se almacenan en esos formatos cuantizados, mientras que el resto de tensores permanece en BF16. Los artefactos se empaquetan en dos carpetas distribuidas por separado, lo que permite descargar solo la variante deseada con el parámetro `--include` de `hf download`.

No hay información en la model card sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. Tampoco se documenta ninguna innovación algorítmica propia del proceso de cuantización, salvo la fidelidad medida frente al original: la variante `bfp8-packed` alcanza un KL medio de 0,00120 y la `bfp4-packed` un KL medio de 0,06716, ambos evaluados sobre 16.248 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como dentro de la plantilla de chat. En el caso de la variante `bfp8` ejecutada con TP4 sobre Blackhole `p300c`, se reporta coincidencia con FP32 en 32 de 32 pasos greedy y un PCC mínimo de capa de 0,999976.

## Capacidades

- Generación de texto en formato conversacional, ya que el peso proviene de la variante `instruct` de Granite 3.0.
- Razonamiento y comprensión textual en inglés (idioma mayoritario de la evaluación publicada).
- Capacidad de seguir una plantilla de chat, dado que las métricas de KL se midieron también dentro de la plantilla de conversación.
- Ejecución en aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante `tensix-runner` y el stack `tt-metal`/`ttnn`/`tt-forge`.
- Despliegue multi-chip con paralelismo tensor: la model card documenta configuraciones TP2 y TP4 (con `FABRIC_1D_RING` en TP4).
- Desempaquetado y conversión a BF16 mediante la herramienta `tensix_bfp.packed`.
- No se documentan en la información disponible capacidades de visión, audio, tool calling, function calling ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Inferencia en servidores con NPUs Tenstorrent: el modelo está empaquetado exclusivamente para Tensix (Wormhole, Blackhole), por lo que sirve para dotar de generación de texto a hosts que no disponen de GPU NVIDIA. La variante `bfp8-packed` es la opción recomendada por su fidelidad (KL 0,00120).
- Prototipado y evaluación de hardware alternativo: permite a investigadores medir calidad y rendimiento de un modelo 8B sobre Tensix sin pasar por el proceso de portar el modelo ellos mismos.
- Aplicaciones con restricción energética: los datos medidos reportan 2,372 J/tok en un solo chip Blackhole `p300c` y 68,0 W de consumo en `bfp8`, lo que permite dimensionar despliegues en entornos con límite de potencia.
- Entornos con almacenamiento limitado: la carpeta `bfp4-packed/` ocupa 5,292 GB empaquetados frente a los 9,277 GB de `bfp8-packed/`, útil cuando encaja el ahorro de tamaño a cambio de asumir un KL medio de 0,06716.
- Despliegue multi-chip con paralelismo tensor: la model card reporta configuraciones TP2 (5.310 tok/s en prefill) y TP4 (coincidencia 32/32 con FP32 en greedy), de modo que un clúster de 2 o 4 chips puede servir un endpoint de texto con mayor throughput de prefill.
- Integración en pipelines CI de verificación de cuantización: las métricas de KL y coincidencia con eager/FP32 publicadas permiten contrastar si una nueva versión de `ttnn` o `tensix-runner` introduce regresiones numéricas.
- Agentes de codificación para ejecutar el modelo: la model card ofrece un prompt listo para que un agente de programación descargue y ejecute el modelo con `tensix-runner`, lo que permite automatizar la puesta en marcha del despliegue.

## Benchmarks y rendimiento

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Los únicos datos de rendimiento publicados son de calidad de cuantización y de ejecución sobre Blackhole `p300c` (180 W TDP, reloj de stock, batch 1, decodificación trazada simple, MTP desactivado, `ttnn 0.83.0`, `tensix-runner` del 2026-12-19):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 1 | 4.314,45 | 28,62 | 26,77 | 28,65 | 68,0 | 2,372 |
| `bfp8-packed/` | 2 | 5.310,00 | 30,80 | 28,70 | 30,53 | 100,6 | 3,296 |
| `bfp8-packed/` | 4 | 5.206,97 | 33,51 | 31,05 | 33,23 | 182,5 | 5,492 |

| Carpeta | Tamano empaquetado (GB) | Formatos | KL medio |
|---|---:|---|---:|
| `bfp4-packed/` | 5,292 | Atención y MLP en `bfloat4_b`; resto en BF16 | 0,06716 |
| `bfp8-packed/` | 9,277 | Atención y MLP en `bfloat8_b`; resto en BF16 | 0,00120 |

El cálculo de KL cubre 16.248 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat. No se reportan métricas para `bfp4-packed/` en las tablas de rendimiento sobre Blackhole ni para chips Wormhole.

## Requisitos de hardware

- Hardware objetivo: NPUs Tensix de Tenstorrent, familias Wormhole y Blackhole. No está destinado a GPU NVIDIA ni a CPU convencional.
- Memoria según variante: `bfp8-packed/` ocupa 9,277 GB empaquetados y `bfp4-packed/` 5,292 GB empaquetados. El despaquetado a BF16 requiere espacio adicional (el repositorio completo ocupa 13,8 GB).
- Configuraciones probadas: 1, 2 y 4 chips Blackhole `p300c` (180 W TDP); TP4 utiliza `FABRIC_1D_RING`. No hay datos publicados para Wormhole pese a figurar como soportado en la model card.
- Software requerido: `tensix-runner` v0.2.0 o posterior, `ttnn` 0.83.0 (versión en las medidas), y `tensix-bfp-gptq` para despaquetar.
- Rendimiento y consumo: ver tablas de la sección anterior; prefill entre 4.314 y 5.310 tok/s y primera token entre 28,62 y 33,51 tok/s según chips, con consumo entre 68,0 W y 182,5 W.
- No cabe en GPU de consumo por formato: los ficheros son safetensors empaquetados para Tensix y requieren despaquetado previo para usarse en otro stack. La model card no documenta rutas de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix` (`bfp8-packed/`) | ~8B | No disponible | Tensix (Wormhole, Blackhole) | Apache 2.0 | Hugging Face, 24 descargas, 0 likes |
| `Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix` (`bfp4-packed/`) | ~8B | No disponible | Tensix (Wormhole, Blackhole) | Apache 2.0 | Mismo repositorio |
| `ibm-granite/granite-3.0-8b-instruct` | ~8B | No disponible | GPU/CPU genéricos (BF16) | Apache 2.0 | Hugging Face, modelo base |

La comparativa con otros modelos de 8B (Llama 3.1 8B, Qwen2.5 7B, Mistral 7B, entre otros) no está disponible en la información proporcionada: la model card solo menciona rivales en un `BENCHMARKS.md` que no se ha facilitado. Tampoco se dispone de las especificaciones del modelo base salvo su identificador y su licencia.

## Limitaciones y advertencias

- La ejecución está restringida al stack de Tenstorrent (`tensix-runner` v0.2.0 o posterior, `ttnn`, `tt-metal`, `tt-forge`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- La carpeta `bfp4-packed/` introduce una degradación de calidad apreciable: KL medio de 0,06716 frente a 0,00120 en `bfp8-packed/`; no se publican tablas de rendimiento para `bfp4` sobre Blackhole.
- Los datos de rendimiento publicados son de una sola configuración (batch 1, decodificación trazada simple, MTP desactivado, `ttnn` 0.83.0), por lo que no son extrapolables a batching alto ni a otras versiones de software.
- No hay datos de rendimiento ni de calidad sobre Wormhole, pese a que la model card lo declare como destino soportado.
- El proyecto es un trabajo comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; sus marcas se mencionan como propiedad de Tenstorrent Inc.
- Licencia Apache 2.0 heredada del modelo base, con cambios listados en `NOTICE`; no se recogen en la información disponible restricciones adicionales de uso comercial.
- No se detallan sesgos conocidos, riesgos de alucinación, comportamiento multilingüe más allá de inglés y coreano evaluados, ni longitud de contexto real del modelo base.
- El repositorio presenta 24 descargas y 0 likes en el momento de la consulta, lo que indica un proyecto reciente (creado el 2026-11-11) con poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/granite-3.0-8b-instruct-tenstorrent-tensix/
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- `BENCHMARKS.md` (ruta referenciada en la model card): https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
