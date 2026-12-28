# Xylolabs/gemma-4-31B-it-Mobilint-ARIES

## Resumen

`Xylolabs/gemma-4-31B-it-Mobilint-ARIES` es una compilación cuantizada del modelo `google/gemma-4-31B-it` de Google, publicada por Xylolabs Inc. para ejecutarse sobre la NPU Mobilint ARIES (MLA100). El paquete emplea el formato propietario `.mxqpack` con pesos de 4 y 6 bits y activaciones de 16 bits, y conserva únicamente la parte de texto del modelo original: no procesa imágenes.

La relevancia de esta ficha es acotada: no es un modelo nuevo, sino un artefacto de despliegue orientado a hardware específico (NPU MLA100), con 18,28 GB de pesos y un consumo declarado de 25 W en decodificación. El autor reporta una divergencia KL de 0,033–0,040 frente al modelo original en FP32 y un Top-1 del 93,9–96,5 %, lo que permite evaluar la pérdida de calidad de la cuantización frente al GGUF Q4_K_M del modelo base.

Conviene señalar que el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y que no es un proyecto oficial de Mobilint. Toda la información disponible procede de la model card y del repositorio de Hugging Face; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la arquitectura de `google/gemma-4-31B-it`; no se detalla en la informacion disponible) |
| Parametros totales | 31B (segun el nombre del modelo base; el reparto exacto por capa no esta disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2.048 tokens por defecto; ampliable a 4.096 con `--max-seq-len 4096` (requiere 6,9 GiB de memoria host para la KV cache) |
| Tipos de cuantizacion | Pesos 4-bit y 6-bit con activaciones 16-bit (configuracion `w4w6a16o16_global8`) en formato `.mxqpack`; no se publican otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (formato propietario para NPU Mobilint); tamanio de 18,28 GB |

## Arquitectura y entrenamiento

El modelo deriva de `google/gemma-4-31B-it` (revision `842da3794eaa0b77d5f08bae87a17459d91ff475`), del que solo se conserva la parte de texto. La cuantizacion se ha realizado con el pipeline `tensix-bfp-gptq` de Xylolabs, que produce pesos de 4 y 6 bits con activaciones de 16 bits en el contenedor `.mxqpack` para la NPU ARIES (MLA100). El sufijo `global8` identifica la variante de escalado global empleada en el empaquetado.

La model card no documenta la arquitectura interna del modelo base (tipo de atención, uso de capas densas o dispersas), el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Esta información figura en la ficha de `google/gemma-4-31B-it`, no en la de este repositorio. Tampoco se describe ninguna técnica de decodificación especulativa en el runtime `aries-rt`.

## Capacidades

- Generación de texto en modo conversacional mediante la opción `--chat`, que responde directamente sin modo de razonamiento previo (etiquetas think desactivadas).
- Inferencia sobre NPU Mobilint ARIES (MLA100) mediante el runtime `aries-rt` (v0.4.1 o posterior) y el driver `aries-open-driver`.
- Procesamiento de prompts de hasta 2.048 tokens por defecto y hasta 4.096 mediante configuración.
- Capacidad multilingüe: no documentada en la información disponible.
- Visión: explícitamente ausente; el paquete contiene solo la parte de texto y "takes no pictures".
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no documentado en la información disponible.
- Sin modo de razonamiento explícito: con `--chat` el modelo responde de forma directa.

## Casos de uso

- Despliegue en borde con NPU ARIES: el paquete está pensado para ejecutarse en la NPU MLA100 con 25 W de consumo en decodificación, lo que permite integrar un modelo de 31B en equipos con presupuesto térmico y energético reducido.
- Asistentes conversacionales de contexto corto: con 2.048 tokens por defecto, encaja en interacciones de preguntas y respuestas, clasificación de consultas o generación de respuestas breves; la variante de 4.096 tokens cubre conversaciones algo más largas a cambio de 6,9 GiB de memoria host para la KV cache.
- Evaluación de pérdida por cuantización: los valores de divergencia KL (0,033 / 0,040 / 0,040 frente al FP32) y Top-1 (93,9 % / 94,0 % / 96,5 %) permiten comparar el impacto de la cuantización w4w6a16 frente al GGUF Q4_K_M del mismo modelo base en tareas de texto y chat.
- Procesamiento por lotes en local: al ejecutarse sin dependencia de servicios en la nube, es adecuado para tareas de resumen o extracción de información sobre documentos fragmentados en ventanas de 2.048 tokens, con 3,47 tok/s de velocidad de decodificación.
- Entornos de investigación con hardware Mobilint: útil para estudios de rendimiento y consumo en NPU frente a GPU, dado que el autor publica CSV de precisión por tamanio y un fichero `MANIFEST`.
- Integración mediante agentes de código: el repositorio incluye un prompt de arranque rápido para agentes (`aries-open-runtime` + instrucciones "Slowstart for humans"), pensado para automatizar la descarga y el empaquetado en máquinas con el driver instalado.

## Benchmarks y rendimiento

Datos publicados por el autor para el fichero `gemma4_31b_it_w4w6a16o16_global8.mxqpack` (comparados con el original FP32 y con el GGUF Q4_K_M del modelo base):

| Metrica | Valor |
|---|---|
| Tamanio del fichero | 18,28 GB |
| DRAM de la NPU | 15,63 GiB |
| KL (WikiText-2 / chat / respuestas propias) | 0,033 / 0,040 / 0,040 (menor es mejor) |
| KL del Q4_K_M GGUF del mismo modelo base | 0,034 / 0,018 / 0,027 |
| Top-1 (WikiText-2 / chat / respuestas propias) | 93,9 % / 94,0 % / 96,5 % |
| Velocidad de decodificacion | 3,47 tok/s |
| Tiempo hasta el primer token | 3.026 ms |
| Consumo | 25,0 W (solo decodificacion) |
| Preguntas cortas acertadas | 40 de 40 (el original: 40 de 40) |

Notas de medida: la KL se calcula frente al original en FP32 sobre 510 tokens de WikiText-2, 497 de chat y 2.577 tokens de respuestas propias del modelo. La velocidad corresponde a 128 tokens generados tras un prompt de 128 tokens. No se publican resultados de MMLU, HumanEval, GSM8K u otros benchmarks estándar en la información disponible. El autor indica que existe un fichero `BENCHMARKS.md` y un CSV de precisión por tamanio con más detalle.

## Requisitos de hardware

- NPU objetivo: Mobilint ARIES (MLA100), con 15,63 GiB de DRAM de NPU ocupados por los pesos.
- Memoria host para KV cache: 6,9 GiB si se configura `--max-seq-len 4096`; con 2.048 tokens por defecto el requisito es menor (valor exacto no disponible).
- No está pensado para GPU consumer: el formato `.mxqpack` requiere el runtime `aries-rt` y el driver `aries-open-driver`, por lo que no se puede cargar en RTX 4090 ni en GPU de datacenter con vLLM, llama.cpp o TGI.
- Consumo declarado: 25,0 W durante la decodificación.
- Rendimiento: 3,47 tok/s en decodificación y 3.026 ms hasta el primer token, para 128 tokens de prompt y 128 de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware | Licencia | Calidad publicada |
|---|---|---|---|---|---|---|
| `Xylolabs/gemma-4-31B-it-Mobilint-ARIES` | 31B (solo texto) | 2.048 por defecto; 4.096 opcional | `.mxqpack` (w4w6a16) | NPU Mobilint ARIES (MLA100) | Apache 2.0 | KL 0,033 / 0,040 / 0,040; Top-1 93,9–96,5 % |
| `google/gemma-4-31B-it` (original) | 31B | no disponible | Safetensors FP32/otros | GPU o CPU | no disponible | Referencia; 40/40 en preguntas cortas |
| Q4_K_M GGUF del mismo modelo base | 31B | no disponible | GGUF | CPU, GPU consumer, llama.cpp | la del modelo base | KL 0,034 / 0,018 / 0,027 |

La comparación más directa es contra el GGUF Q4_K_M del mismo modelo base: el paquete de Xylolabs empata en WikiText-2 (0,033 frente a 0,034) pero empeora en chat (0,040 frente a 0,018) y en respuestas propias (0,040 frente a 0,027). No se dispone de datos para comparar con otros modelos cuantizados en NPU de otros fabricantes.

## Limitaciones y advertencias

- Artifacto específico de hardware: sin NPU Mobilint ARIES (MLA100) y el runtime `aries-rt` (v0.4.1+) no hay forma de ejecutar el modelo; no es portable a GPU ni a CPU con herramientas estándar.
- Solo texto: no procesa imágenes, aunque el modelo base pueda hacerlo.
- Contexto efectivo limitado a 2.048 tokens por defecto; ampliarlo a 4.096 exige 6,9 GiB adicionales de memoria host.
- Rendimiento reducido: 3,47 tok/s y 3.026 ms hasta el primer token implican latencias altas para aplicaciones interactivas en tiempo real.
- Riesgo de alucinación: no se documenta evaluación específica de alucinación; los únicos datos son KL y Top-1 sobre WikiText-2, chat y respuestas propias, además de 40 preguntas cortas. Como en cualquier cuantización, existe degradación frente al original, más acusada en chat y respuestas propias según la KL reportada.
- Idiomas soportados no documentados en este repositorio; conviene consultar la ficha de `google/gemma-4-31B-it`.
- Licencia: el paquete se distribuye bajo Apache 2.0, pero el modelo base pertenece a Google; deben revisarse los términos del modelo base antes de uso comercial.
- Proyecto comunitario: el propio autor aclara que no está afiliado, respaldado ni patrocinado por Mobilint, Inc. Los nombres Mobilint y ARIES son marcas registradas de Mobilint.
- Madurez: 0 descargas y 0 likes en la fecha de consulta; el proyecto es reciente y no se dispone de historial de producción.
- No se documentan sesgos; al heredar el modelo base, son los propios de este.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-Mobilint-ARIES
- Modelo base: https://huggingface.co/google/gemma-4-31B-it/tree/842da3794eaa0b77d5f08bae87a17459d91ff475
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-31b-it-mobilint-aries/
- Repositorio `aries-open-suite`: https://github.com/XylolabsInc/aries-open-suite
- Repositorio `aries-open-driver`: https://github.com/XylolabsInc/aries-open-driver
- Repositorio `aries-open-runtime`: https://github.com/XylolabsInc/aries-open-runtime
- Repositorio de empaquetado `tensix-bfp-gptq`: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Ficheros internos citados en la model card: `BENCHMARKS.md`, `accuracy-by-size.csv`, `MANIFEST`, `LICENSE`, `NOTICE` (dentro del repositorio de Hugging Face)
