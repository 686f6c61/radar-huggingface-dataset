# ray0rf1re/hyperNix.4.0.1-nano-core-hf

## Resumen

hyperNix.4.0.1-nano-core-hf es la copia en formato Transformers del modelo hyperNix.4.0.1-nano-core, un pequeno modelo de lenguaje de 3,48 millones de parametros desarrollado por ray0rf1re dentro de la familia HyperNix. Se trata de un modelo de investigacion entrenado desde cero con la arquitectura propietaria HyperNix0xV3 y el framework hypernix, y esta pensado como banco de pruebas para experimentos de entrenamiento de bajo coste en hardware domestico.

El modelo parte de ray0rf1re/hyperNix.4-nano-core y ha recibido un entrenamiento continuo adicional de aproximadamente 1.460 millones de tokens durante 64,5 horas sobre una NVIDIA GeForce GTX 1080 de 8 GB. Su contexto es de solo 1664 tokens, una ventana reducida que limita el uso a tareas muy acotadas. Esta disponible exclusivamente en ingles y bajo una licencia no estandar (MITNC-1.0) que se presenta como source-available pero no aprobada por la OSI.

Su relevancia es fundamentalmente experimental: documenta de forma transparente todo el proceso de entrenamiento (presupuesto de datos por fuente, hiperparametros, curvas de perdida) y permite reproducir experimentos de entrenamiento continuo a escala muy pequena. No esta destinado a aplicaciones en produccion ni compite con modelos de lenguaje de uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HyperNix0xV3 (transformer autoregresivo de implementacion propia, custom_code) |
| Parametros totales | 3.481.172 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1664 tokens |
| Tipos de cuantizacion | no disponible en la informacion (pesos en float32; soporte GGUF no confirmado) |
| Idiomas soportados | ingles (en) |
| Licencia | MITNC-1.0 (LicenseRef-MITNC-1.0; source-available, no aprobada por la OSI) |
| Formato de pesos | safetensors (libreria hypernix; copia Transformers con custom_code) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura propietaria HyperNix0xV3 implementada en el framework hypernix (version 0.73.3), con una ventana de contexto de 1664 tokens y un lote efectivo de 212.992 tokens por paso. Aunque la model card no detalla los componentes internos de la arquitectura (tipo de atencion, normalizacion o capas), la etiqueta hypernix_native y el uso de custom_code indican que requiere ejecutar codigo propio del autor y que los pesos no estan en un formato estandar de transformers. Los parametros se almacenan en float32.

El entrenamiento continuo se realizo con el optimizador PressureCookerV7 balanced con momentum en fp32 y un pico de learning rate de 0,0002, durante 6.855 pasos y 1.460.060.160 tokens, repartidos entre wikimedia/wikipedia (510 M), openbmb/UltraData-Math (450 M), nvidia/Nemotron-Math-v2 (300 M) y QuixiAI/open-instruct-uncensored (200 M), con un presupuesto de 10 M para Abirate/english_quotes del que no se consumio nada. La perdida en held-out bajo de 3,603 a 2,817. El modelo base habia sido entrenado ademas sobre fineweb-edu, AO3-2020, Stack v3 y Nemotron-Pretraining-SFT-v1. No se reporta RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Conversacion basica multi-turno (pipeline text-generation, tag conversational).
- Continuacion de texto y completado de prompts.
- Exposicion a datos matematicos procedentes de UltraData-Math y Nemotron-Math-v2, aunque los resultados de aritmetica son pobres.
- Datos de instrucciones sin censura (QuixiAI/open-instruct-uncensored), sin ajuste de seguridad posterior.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Multilingue: no, solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre entrenamiento desde cero: el modelo sirve como referencia reproducible para experimentar con arquitecturas propias (HyperNix0xV3) y comparar hiperparametros en GPUs de gama domestica, gracias a la documentacion completa del presupuesto de tokens e hiperparametros.
- Entrenamiento continuo a escala reducida: la disponibilidad del modelo base ray0rf1re/hyperNix.4-nano-core permite validar pipelines de continued pretraining con presupuestos de datos de cientos de millones de tokens.
- Pruebas de integracion de frameworks personalizados: util para desarrolladores que quieran verificar el funcionamiento de la libreria hypernix y la carga de modelos con custom_code y trust_remote_code=True en Transformers.
- Benchmarking de harnesses de evaluacion: los scripts de lm-evaluation-harness y AxiomicLabs' ArithMark documentados permiten usarlo como caja de arena para validar evaluaciones locales en modelos de juguete.
- Educacion y docencia: un modelo de 3,48 M de parametros ejecutable en CPU o en cualquier GPU permite ilustrar conceptos de tokenizacion, entrenamiento y evaluacion sin infraestructura de gran escala.
- Experimentos de investigacion sobre sesgos y contaminacion de datos: el modelo esta entrenado con fuentes conocidas (wikipedia, datasets matematicos, instrucciones sin censura) y sin ajuste de seguridad, lo que lo hace util para estudiar el efecto de cada fuente en el comportamiento.

## Benchmarks y rendimiento

Resultados zero-shot, float32, con lm-evaluation-harness (acc_norm) y los scripts ArithMark de AxiomicLabs, ejecutados localmente mediante hypernix.wrap:

| Modelo | Int Index | HellaSwag | ARC-E | ARC-C | PIQA | ArithMark-4 | AM-3 | AM-2 |
|---|---|---|---|---|---|---|---|---|
| hyperNix.4.0.1-nano-core | n/a | 26,83 | 31,36 | 21,42 | 53,70 | n/a | 27,80 | n/a |
| hyperNix.4.0.1-nano | n/a | 26,99 | 33,46 | 22,10 | 53,70 | n/a | 28,70 | n/a |
| hyperNix.4-nano-core | n/a | 26,75 | 32,49 | 20,73 | 55,66 | n/a | 28,40 | n/a |
| hyperNix.4-nano | n/a | 26,41 | 31,99 | 22,10 | 55,06 | n/a | 29,20 | n/a |

Los valores son coherentes con un modelo de 3,48 M de parametros: el rendimiento en HellaSwag, ARC y PIQA esta proximo al azar o solo ligeramente por encima, y las columnas Int Index, ArithMark-4 y AM-2 no reportan datos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en float32 para 3,48 M de parametros (mas overhead del entorno), facilmente ejecutable en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM, incluida la GTX 1080 usada para entrenar; el modelo tambien se ejecuta en CPU.
- GPU de consumo: cabe con holgura en cualquier GPU de consumo, tanto integradas como dedicadas (GTX 1080, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: libreria hypernix (pip install "hypernix[wrap]==0.73.3") y Transformers mediante trust_remote_code=True; vLLM, llama.cpp, Ollama y TGI no estan confirmados en la documentacion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HellaSwag | PIQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| hyperNix.4.0.1-nano-core-hf | 3,48 M | 1664 | 26,83 | 53,70 | MITNC-1.0 (source-available) | Hugging Face, carga con custom_code |
| hyperNix.4.0.1-nano | no disponible | no disponible | 26,99 | 53,70 | MITNC-1.0 | Hugging Face |
| hyperNix.4-nano-core | no disponible | no disponible | 26,75 | 55,66 | no disponible | Hugging Face |

No se dispone de datos en la informacion proporcionada para comparar con modelos de terceros de tamano equivalente (por ejemplo, variantes de GPT-2 pequeno o TinyStories), dado que los benchmarks publicados solo cubren la propia familia hyperNix. Los resultados dentro de la familia son practicamente indistinguibles entre versiones.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos, pero el entrenamiento con web, matematicas e instrucciones sin censura sin ajuste posterior implica probabilidad de generar contenido sesgado o inapropiado.
- Riesgo de alucinacion muy alto: los ejemplos no editados en la model card muestran salidas repetitivas, incoherentes y codigo incorrecto; la propia autora advierte de hechos erroneos, codigo roto y aritmetica deficiente.
- Contexto de 1664 tokens, muy reducido para tareas reales.
- Solo ingles; no hay soporte multilingue.
- Licencia MITNC-1.0: no es una licencia open source aprobada por la OSI; reserva derechos de text-and-data-mining contra partes excluidas (incluida Anthropic, PBC y afiliadas) y se presenta como source-available. Revisar el archivo LICENSE antes de cualquier uso.
- Los datasets y el modelo base conservan sus propias licencias; la licencia del modelo no relicencia material de terceros.
- Dependencia de codigo personalizado (custom_code / trust_remote_code=True) y de la libreria hypernix, lo que complica la portabilidad y el despliegue estandar.
- No apto para produccion ni para aplicaciones donde se requiera precision factual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ray0rf1re/hyperNix.4.0.1-nano-core-hf
- Modelo base: https://huggingface.co/ray0rf1re/hyperNix.4-nano-core
- Copia nativa (formato hypernix): https://huggingface.co/ray0rf1re/hyperNix.4.0.1-nano-core
- Licencia MITNC-1.0: https://github.com/the-shop/mitnc/blob/main/LICENSE
- Datasets: https://huggingface.co/datasets/wikimedia/wikipedia, https://huggingface.co/datasets/openbmb/UltraData-Math, https://huggingface.co/datasets/nvidia/Nemotron-Math-v2, https://huggingface.co/datasets/QuixiAI/open-instruct-uncensored, https://huggingface.co/datasets/Abirate/english_quotes
