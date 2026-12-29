# Xylolabs/loyal-6gb-Mobilint-ARIES

## Resumen

loyal-6gb-Mobilint-ARIES es un empaquetado cuantizado en formato `.mxqpack` del modelo LoyalAI/loyal-6gb, preparado especificamente para ejecutarse sobre la NPU Mobilint ARIES (MLA100). Lo ha publicado Xylolabs Inc. como proyecto comunitario independiente, sin afiliacion con Mobilint Inc. El pack almacena los pesos ternarios originales en 4 bits con activaciones de 16 bits, con un tamano de fichero de 16,25 GB y un consumo de DRAM en NPU de 12,61 GiB.

El modelo base loyal-6gb ocupa 6,16 GB en GGUF y emplea pesos ternarios; por los tags de la model card esta asociado a la familia Qwen3-8B y a construccion GDN (gated delta network). La relevancia de este artefacto radica en que permite ejecutar generacion de texto con un modelo de parametros moderados sobre hardware NPU de bajo consumo (22,1 W medidos durante la decodificacion), con tasas de 3,82 tok/s en decodificacion y 3.174 ms hasta el primer token.

El pack es la opcion practica para desarrolladores que dispongan de un dispositivo ARIES y quieran inferencia local con runtime `aries-rt` (mblt-open-runtime v0.7.0 o superior) y driver `aries-open-driver` v0.2.0 o superior en Linux x86-64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el modelo base se etiqueta como `qwen3_8` y `gdn` |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits en pesos y 16 bits en activaciones (formato `.mxqpack`); pesos originales ternarios |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (Mobilint ARIES / MLA100) |

## Arquitectura y entrenamiento

No se han publicado en la informacion disponible detalles sobre la arquitectura interna del modelo base LoyalAI/loyal-6gb, ni datos de entrenamiento (tokens, composicion del dataset, ajuste con RLHF o DPO). Los tags del repositorio apuntan a `qwen3_8` y `gdn`, lo que sugiere una arquitectura basada en Qwen3-8B con componentes de red delta con compuertas, pero no hay documentacion adicional que lo confirme.

La intervencion realizada por Xylolabs es una conversion de los pesos ternarios originales (GGUF de 6,16 GB) a un empaquetado de 4 bits optimizado para la NPU MLA100, junto con el runtime asociado. La model card reporta metricas de fidelidad frente al GGUF original: divergencia KL de 0,0061 en WikiText-2 y 0,0084 en el conjunto de chat, con acierto top-1 del 93,4% y 96,5% respectivamente, medidas sobre 256 tokens.

## Capacidades

- Generacion de texto en modo chat mediada por la herramienta `aries-rt pack-llm`.
- Modo de razonamiento activable mediante la opcion `--thought-stub false` (etiquetas think en la model card), desactivado por defecto.
- Inferencia cuantizada a 4 bits sobre NPU, con fidelidad medida frente al modelo original (top-1 del 93,4% en WikiText-2).
- Ejecucion local en dispositivos ARIES (MLA100) mediante el runtime `mblt-open-runtime`.
- Capacidades de tool calling, agentes o vision: no disponibles en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Inferencia local en dispositivos ARIES: el modelo se ejecuta de forma nativa via `aries-rt` con 12,61 GiB de DRAM en NPU, lo que permite desplegar generacion de texto en un equipo conectado por dock USB4 sin GPU dedicada.
- Asistentes de texto en el borde con bajo consumo: 22,1 W durante la decodificacion lo hace adecuado para escenarios de consumo limitado o alimentacion reducida donde no se puede sostener una GPU de escritorio.
- Prototipado participado con agentes de codigo: la quickstart de la model card incluye un prompt pensado para dar a un agente de codigo que ejecute el modelo a traves de `mblt-open-runtime`, util en pruebas de integracion repetibles.
- Evaluacion de cuantizacion frente al modelo original: el repositorio incluye KL y top-1 sobre WikiText-2 y chat, por lo que sirve como referencia para validar la perdida de calidad al pasar de pesos ternarios a 4 bits.
- Despliegue de un modelo de razonamiento moderado con modo think opcional: basta con activar `--thought-stub false` para habilitar el razonamiento extendido en tareas de preguntas y respuestas.
- Generacion de texto en entornos sin CUDA: el flujo de ejecucion no requiere GPU NVIDIA y funciona sobre Linux x86-64 con el driver `aries-open-driver` y el runtime `aries-rt`, lo que facilita instalar el modelo en maquinas con NPU dedicada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL WikiText-2 | 0,0061 |
| KL chat | 0,0084 |
| Top-1 WikiText-2 | 93,4% |
| Top-1 chat | 96,5% |
| Decodificacion | 3,82 tok/s |
| Primer token | 3.174 ms |
| Consumo (solo decodificacion) | 22,1 W |
| Tamano del fichero | 16,25 GB |
| DRAM en NPU | 12,61 GiB |

Las metricas KL y top-1 se calculan frente al GGUF original sobre 256 tokens (menor KL, mejor). Las cifras de velocidad corresponden a 512 tokens generados tras un prompt de 128 tokens, con el dispositivo en un dock USB4 y el consumo limitado a la fase de decodificacion. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU compatible: Mobilint ARIES (MLA100).
- DRAM requerida en NPU: 12,61 GiB; el pack ocupa 16,25 GB en disco.
- Consumo medido en decodificacion: 22,1 W.
- Sistema: Linux x86-64.
- Software: `aries-open-driver` v0.2.0 o superior y `aries-rt` de `mblt-open-runtime` v0.7.0 o superior; instalacion con el script `install.sh --prebuilt --version v0.7.0`.
- Throughput observado: 3,82 tok/s; latencia al primer token: 3.174 ms.
- No aplica cuantizacion GGUF ni despliegue con vLLM, llama.cpp, Ollama o TGI, dado que el formato `.mxqpack` solo lo soporta el runtime de ARIES.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Hardware | Rendimiento / calidad | Licencia |
|---|---|---|---|---|---|
| LoyalAI/loyal-6gb (original) | GGUF ternario | 6,16 GB | No especificado en la informacion disponible | Referencia frente a la que se mide la KL | No disponible |
| Xylolabs/loyal-6gb-Mobilint-ARIES | `.mxqpack` 4 bits / activaciones 16 bits | 16,25 GB | NPU Mobilint ARIES (MLA100) | KL 0,0061 / 0,0084; top-1 93,4% / 96,5%; 3,82 tok/s | Apache 2.0 |

No hay comparativa disponible frente a modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Tasas de generacion muy bajas para uso interactivo: 3,82 tok/s y 3.174 ms al primer token.
- Requiere hardware NPU Mobilint ARIES; no funciona sobre GPU NIVIDIA, Apple Silicon ni CPU convencional.
- Dependencia de un runtime especifico (`mblt-open-runtime` v0.7.0 o superior) y de un driver (`aries-open-driver` v0.2.0), lo que limita el despliegue a Linux x86-64.
- El pack es mas grande que el GGUF original (16,25 GB frente a 6,16 GB) pese a derivarse de un modelo ternario, por lo que el consumo de disco es mayor.
- No hay informacion sobre sesgos, idiomas soportados, riesgo de alucinacion ni comportamiento en contextos fuera del medido (256 tokens de evaluacion).
- Licencia Apache 2.0, con NOTICE atribuido a Jiyong Youn (hletrd), Xylolabs Inc.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Mobilint, Inc.; Mobilint y ARIES son marcas de Mobilint.
- El uso del modo de razonamiento debe activarse de forma explicita con `--thought-stub false`; por defecto responde sin razonamiento extendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/loyal-6gb-Mobilint-ARIES
- Modelo base: https://huggingface.co/LoyalAI/loyal-6gb/tree/5a1e0aadca6e25468146e0ef18e1f191102de693
- Runtime mblt-open-runtime: https://github.com/XylolabsInc/mblt-open-runtime
- Driver aries-open-driver: https://github.com/XylolabsInc/aries-open-driver
- Script de instalacion: https://raw.githubusercontent.com/XylolabsInc/mblt-open-runtime/v0.7.0/scripts/install.sh
- Repositorio de assets: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks: BENCHMARKS.md
- Datos de accuracy: accuracy-by-size.csv
- Manifiesto: MANIFEST
