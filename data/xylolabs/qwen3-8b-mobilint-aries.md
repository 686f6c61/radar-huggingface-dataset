# Xylolabs/Qwen3-8B-Mobilint-ARIES

## Resumen

Qwen3-8B-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` de Qwen3-8B (commit base `b968826d9c`) preparado por Xylolabs Inc. para la unidad de procesamiento neuronal ARIES (MLA100) de Mobilint. No es un entrenamiento nuevo ni un ajuste fino: se trata de una derivación cuantizada (`base_model_relation: quantized`) del modelo original de Qwen, compilada con `aries-open-compiler` y pensada para ejecutarse sobre `aries-open-runtime` y `aries-open-driver` en el dispositivo `/dev/aries0`.

El modelo resuelve un problema de despliegue: permite ejecutar un transformer denso de 8 000 millones de parámetros sobre una NPU dedicada en lugar de una GPU convencional, con un consumo medido de 25,00 W y una tasa de 7,69 tokens por segundo en decodificación (`tg128`) con el fichero principal `Global8`. El repositorio incluye tres variantes: una W8A16 Global8 que usa los 8 núcleos de la MLA100 y dos ficheros de 4 núcleos (uno W8A16 y otro W8A8), con un tamaño de 8,86-8,89 GB por fichero y 7 265-7 269 MiB de DRAM de NPU.

Es relevante porque muestra el estado del arte en cuantización post-entrenamiento orientada a aceleradores específicos: la variante Global8 conserva un 98,39 % de acuerdo top-1 frente a BF16 con una divergencia KL de 0,0019 y obtiene 71,2 % en MMLU, lo que la sitúa como una opción viable para inferencia de texto multilingüe (inglés, coreano y otros) en hardware de borde. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hereda la de Qwen/Qwen3-8B; no se detalla en la model card) |
| Parametros totales | 8 000 millones (Qwen3-8B; no se detalla la cifra exacta del paquete) |
| Parametros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | W8A16 (Global8 y 4-core) y W8A8 (4-core); empaquetado `.mxqpack` |
| Idiomas soportados | Ingles, coreano y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (bundle de Mobilint ARIES/MLA100), 8,86-8,89 GB por fichero |
| Tamano del repositorio | 26,6 GB |
| Libreria / runtime | `mobilint`; `aries-open-runtime` v0.1.5 o superior y `aries-open-driver` |
| Compilador | `aries-open-compiler` (Global8: fuente del 2026-12-20, publicada en v0.1.1; resto: v0.1.0) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base; únicamente indica que deriva de Qwen/Qwen3-8B (`b968826d9c`), un transformer denso de 8 000 millones de parámetros. Tampoco se describe el proceso de entrenamiento del modelo original (volumen de tokens, composición del dataset, uso de RLHF o DPO) ni se documenta en esta ficha información adicional al respecto.

Lo que sí se detalla es el proceso de cuantización y empaquetado. Los tres ficheros se compilaron con `aries-open-compiler` para ejecutarse en la NPU MLA100 mediante `aries-rt`. La variante Global8 emplea cuantización W8A16 con prefill por lotes de 64 filas en los 8 núcleos, mientras que las variantes de 4 núcleos hacen prefill token a token en un gang local de 4 núcleos. Se ofrece además una variante W8A8 (activaciones y pesos en 8 bits) que degrada más la precisión pero reduce el coste computacional. Las métricas de fidelidad se midieron frente a BF16 sobre 2 048 tokens de WikiText-2.

## Capacidades

- Generacion de texto autoregresiva con `pipeline: text-generation`.
- Razonamiento y respuesta a preguntas basicas: la model card reporta 8/8 en una prueba de QA para los ficheros de 4 núcleos.
- Capacidades multilingues: soporte declarado para ingles, coreano y otros idiomas, con una advertencia sobre tokenizacion incorrecta de tailandes, hindi y escrituras similares en versiones de runtime anteriores a v0.1.5.
- Modo chat: el quickstart usa la bandera `--chat` de `aries-rt`.
- Ejecucion de la inferencia completa (prefill y decodificacion) sobre la NPU MLA100, con informes de uso de NPU, potencia y energia por token.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, uso de agentes ni modos de razonamiento extendido (aunque el modelo base Qwen3 los pueda tener, el empaquetado no los declara).

## Casos de uso

- Inferencia de texto en borde con bajo consumo: usar la variante `global8` en un equipo con NPU MLA100 permite generar a 7,69 tok/s con 25,00 W y 3,250 J/tok, lo que encaja en escenarios con presupuesto termico o energetico estricto.
- Asistentes conversacionales locales: la bandera `--chat` y el soporte multilingue permiten desplegar dialogos en ingles y coreano en estaciones de trabajo sin GPU dedicada.
- Procesamiento por lotes de baja latencia relativa: el prefill por lotes de 64 filas de la variante Global8 (pp128 en 801 ms) se adapta a tareas de resumen o clasificacion con entradas de tamaño moderado.
- Evaluacion y desarrollo de pipelines NPU: los ficheros permiten validar integraciones con `aries-open-runtime` y `aries-open-driver` antes de pasar a produccion.
- Clasificacion y extraccion de informacion en documentos en coreano e ingles: el mantenimiento del 98,39 % de acuerdo top-1 frente a BF16 reduce el riesgo de degradar tareas de extraccion al cuantizar.
- Prototipado de agentes de codigo: la model card incluye un prompt listo para agentes de programacion, pensado para lanzar el modelo directamente en `aries-rt`.
- Despliegue en sistemas embebidos o appliances con PCIe 4.0 x8: el requisito de DRAM de NPU (7 269 MiB) y un fichero de menos de 9 GB lo hacen manejable para placas compactas.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan cada variante cuantizada con BF16 sobre 2 048 tokens de WikiText-2 y mediciones en una MLA100 (PCIe 4.0 x8, firmware `1.2.8`, Ryzen 5 9600X 6C/12T, B850, 64 GB DDR5-5200, Ubuntu 26.04.1 LTS, greedy `tg128`).

| Fichero | Precision | Tamano | DRAM NPU | Calidad | Renderizado MLA100 (prefill / tg128) |
|---|---|---:|---:|---|---|
| `qwen3_8b_w8a16o16_global8_m64_h4.mxqpack` | W8A16, Global8 | 8,89 GB | 7 269 MiB | KL 0,0019 (0,0021 en vivo), top-1 98,39 %, MMLU 71,2 % | pp128 801 ms / 7,69 tok/s, 95,3 % NPU, 25,00 W, 3,250 J/tok |
| `qwen3_8b_w8a16_4core.mxqpack` | W8A16, 4-core | 8,86 GB | 7 265 MiB | KL 0,0013 (0,0017 en vivo), top-1 98,73 %, 8/8 QA | pp51 6 647 ms / 6,88 tok/s, 93,8 % NPU |
| `w8a8/qwen3_8b_w8a8_4core.mxqpack` | W8A8, 4-core | 8,86 GB | 7 265 MiB | KL 0,0275, top-1 89,89 %, 8/8 QA | pp51 6 509 ms / 7,02 tok/s, 93,6 % NPU |

No se han publicado en la informacion disponible comparaciones directas con otros modelos (por ejemplo, Qwen3-8B en GPU o LMDeploy).

## Requisitos de hardware

- Acelerador obligatorio: NPU Mobilint ARIES (MLA100), accesible como `/dev/aries0`; no se documenta ejecucion sobre GPU ni CPU.
- DRAM de NPU: 7 269 MiB para la variante Global8 y 7 265 MiB para las de 4 nucleos.
- Software: `aries-open-driver` y `aries-open-runtime` v0.1.5 o superior; los ficheros de 4 nucleos requieren al menos v0.1.4 (versiones anteriores fallan al cargar con un error sobre 56 MiB de DDR por banco).
- Plataforma de medicion: x86 con Ryzen 5 9600X (6C/12T), chipset B850, 64 GB DDR5-5200, enlace PCIe 4.0 x8.
- Consumo: 25,00 W y 3,250 J/tok medidos en la variante Global8 a 7,69 tok/s.
- No hay datos de VRAM para GPU ni de despliegue con vLLM, llama.cpp, Ollama o TGI: el formato `.mxqpack` parece exclusivo del runtime de ARIES.
- El repositorio ocupa 26,6 GB, por lo que se necesita espacio en disco para descargar los tres ficheros con `hf download`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-Mobilint-ARIES (Global8 W8A16) | 8 000 M | No disponible | MMLU 71,2 %; top-1 98,39 % vs BF16 | Apache 2.0 | Hugging Face, requiere ARIES MLA100 y runtime v0.1.5+ |
| Qwen/Qwen3-8B (BF16, modelo base) | 8 000 M | No disponible en esta ficha | Referencia de fidelidad | Apache 2.0 | Hugging Face, ejecutable en GPU/CPU con runtimes estandar |
| Qwen3-8B-Mobilint-ARIES (W8A8 4-core) | 8 000 M | No disponible | KL 0,0275; top-1 89,89 % | Apache 2.0 | Hugging Face, requiere ARIES MLA100 |

No se dispone de datos de modelos comparables cuantizados para NPU de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del ecosistema Mobilint ARIES: sin una MLA100 y el driver/runtime correspondientes, el modelo no es ejecutable con las herramientas habituales.
- Riesgo de alucinacion: el modelo base es de 8 000 millones de parametros y la cuantizacion W8A8 reduce el acuerdo top-1 al 89,89 %, con lo que aumenta la probabilidad de respuestas erroneas frente a BF16.
- La variante Global8 emplea prefill por lotes de 64 filas, pero las de 4 nucleos hacen prefill token a token, con un coste de pp51 de 6 647 ms que limita su uso con entradas largas.
- Advertencia de tokenizacion: `aries-rt` anterior a v0.1.5 tokeniza mal tailandes, hindi y escrituras similares; hay que fijar la version en produccion.
- La model card no documenta la longitud de contexto maxima, sesgos conocidos ni comportamiento en idiomas distintos del ingles y el coreano.
- La prueba de QA reportada (8/8) es demasiado pequena para extraer conclusiones de robustez.
- Licencia Apache 2.0, pero el proyecto es independiente y no esta afiliado ni respaldado por Mobilint, Inc.; Mobilint y ARIES son marcas de Mobilint.
- El fichero Global8 se midio sobre una fuente del runtime del 2026-12-20 y se publico en la v0.1.1; las metricas pueden variar con versiones posteriores.

## Enlaces

- [Xylolabs/Qwen3-8B-Mobilint-ARIES en Hugging Face](https://huggingface.co/Xylolabs/Qwen3-8B-Mobilint-ARIES)
- [Qwen/Qwen3-8B (modelo base)](https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218)
- [Repositorio aries-open-runtime](https://github.com/XylolabsInc/aries-open-runtime)
- [Repositorio npu-benchmarks](https://github.com/XylolabsInc/npu-benchmarks)
- [Repositorio tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [BENCHMARKS.md](https://huggingface.co/Xylolabs/Qwen3-8B-Mobilint-ARIES/blob/main/BENCHMARKS.md)
- [accuracy-by-size.csv](https://huggingface.co/Xylolabs/Qwen3-8B-Mobilint-ARIES/blob/main/accuracy-by-size.csv)
- [Licencia NOTICE](https://huggingface.co/Xylolabs/Qwen3-8B-Mobilint-ARIES/blob/main/NOTICE)
