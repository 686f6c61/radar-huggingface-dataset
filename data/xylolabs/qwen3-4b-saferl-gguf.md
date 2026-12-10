# Xylolabs/Qwen3-4B-SafeRL-GGUF

## Resumen

Qwen3-4B-SafeRL-GGUF es un conjunto de cuantizaciones en formato GGUF, calibradas con imatrix, del modelo Qwen/Qwen3-4B-SafeRL, publicado por Xylolabs para su uso con llama.cpp. No se trata de un modelo entrenado desde cero, sino de una distribucion lista para inferencia local del checkpoint base de Qwen, que a su vez es una variante de Qwen3-4B sometida a un proceso de alineamiento de seguridad (SafeRL) por parte del equipo de Qwen. El modelo conserva los 4.022.468.096 parametros del original y una ventana de contexto de 32K tokens segun la tabla de hardware de la model card.

La relevancia de esta publicacion es practica: ofrece una escalera completa de cuantizacion desde Q2_K hasta Q8_0, ademas de variantes IQ (IQ1_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL) orientadas a entornos con memoria limitada. Incluye una evaluacion de divergencia KL y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada, lo que permite elegir el nivel de cuantizacion con datos objetivos de perdida de calidad en lugar de estimaciones.

Con licencia Apache 2.0 y pesos en GGUF, el modelo esta pensado para despliegue en estaciones de trabajo y GPUs de consumo, desde tarjetas de 24 GB hasta equipos Apple Silicon con memoria unificada. Es una opcion sensata para prototipado rapido, aplicaciones de chat en local y pipelines que requieran un modelo de 4B alineado en seguridad sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es un modelo MoE segun los datos disponibles) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_NL, IQ3_M, IQ3_S, IQ2_M, IQ1_S, IQ3_XXS, IQ2_S, IQ2_XXS, IQ2_XS, IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen/Qwen3-4B-SafeRL (revision `1b95ccb8`), que pertenece a la familia Qwen3 de Alibaba. La arquitectura subyacente es la de Qwen3-4B, un transformer decoder-only denso de aproximadamente 4.000 millones de parametros. La model card de esta publicacion no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni el proceso exacto de RLHF o DPO aplicado en la variante SafeRL; esa informacion corresponderia a la model card del modelo base, que no se incluye en la informacion proporcionada.

La innovacion tecnica de esta publicacion concreta reside en el proceso de cuantizacion: se han generado los ficheros GGUF con calibracion imatrix, una tecnica que estima la importancia de cada peso a partir de activaciones de calibracion para reducir el error de cuantizacion en bits bajos. Ademas, se han anadido variantes IQ (importancia-based quantization) con tamanos tan reducidos como 1,055 GB (IQ1_S, 2,099 bpw) y 1,127 GB (IQ1_M, 2,241 bpw), pensadas para escenarios con memoria muy restringida. La model card incluye una evaluacion de divergencia KL media y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada, lo que documenta la perdida de fidelidad en cada nivel.

## Capacidades

- Generacion de texto conversacional en formato chat, con soporte para plantillas de Qwen3.
- Razonamiento multi-paso y cadenas de pensamiento, incluyendo el modo de razonamiento de Qwen3 (etiquetas think) segun la familia base.
- Generacion de codigo y asistencia en tareas de programacion, heredada de Qwen3-4B.
- Matematicas y resolucion de problemas cuantitativos, dentro de las capacidades del modelo base de 4B.
- Soporte de tool calling y function calling segun las capacidades del modelo base Qwen3 (no verificado de forma independiente en esta publicacion).
- Capacidades multilingues: no disponibles de forma explicita en la informacion proporcionada; se heredan las del modelo base Qwen3.
- Despliegue local en llama.cpp con multiples niveles de cuantizacion, incluyendo opciones por debajo de 4,5 bits por peso para entornos con memoria limitada.
- Compatibilidad con endpoints (tag `endpoints_compatible` en Hugging Face).

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno con hasta 32K tokens de contexto, adecuado para ejecutarse en una RTX 4090 con Q8_0 (4,28 GB) y dejar margen para el contexto y el resto del sistema.
- Despliegue en portatiles y equipos con poca VRAM: las variantes IQ2_M (1,513 GB) o IQ3_S (1,900 GB) permiten ejecutar un modelo de 4B alineado en seguridad en GPUs de 6-8 GB o en CPU, a costa de una mayor divergencia KL frente a BF16.
- Prototipado de agentes con tool calling: al heredar las capacidades de Qwen3, puede integrarse en bucles de agente que invoquen funciones externas, con la ventaja de un consumo de memoria reducido frente a modelos mayores.
- Generacion de codigo en local para entornos con requisitos de privacidad: al ejecutarse con llama.cpp sin conexion, el codigo y los prompts no salen del equipo, lo que encaja en equipos de desarrollo con politicas estrictas de datos.
- Evaluacion comparativa de cuantizaciones: la tabla de KL y top-1 de la model card permite a un equipo de investigacion medir el impacto de la cuantizacion en su propio dominio antes de fijar una variante en produccion.
- Educacion e investigacion en alineamiento: la variante SafeRL permite estudiar el comportamiento de un modelo de 4B con alineamiento de seguridad en escenarios controlados y con recursos limitados.
- Servicio de chat de bajo coste en edge: con Q4_K_M (2,50 GB) se puede desplegar en una unica GPU de consumo o en un servidor modesto, con una calidad top-1 del 91,75% en WikiText-2 respecto a BF16.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Incluye, en cambio, una evaluacion de fidelidad de la cuantizacion frente a la referencia BF16 en GGUF, medida como divergencia KL media y acuerdo top-1:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,67 GB | 0,435808 | 74,65% | 0,465768 | 72,79% |
| Q3_K_M | 2,08 GB | 0,149285 | 84,81% | 0,157652 | 84,25% |
| IQ4_XS | 2,27 GB | 0,058376 | 90,56% | 0,056032 | 90,75% |
| Q4_K_S | 2,38 GB | 0,052518 | 91,17% | 0,053659 | 90,61% |
| Q4_K_M | 2,50 GB | 0,046543 | 91,75% | 0,046023 | 90,77% |
| Q5_K_M | 2,89 GB | 0,015944 | 94,67% | 0,017414 | 94,78% |
| Q6_K | 3,31 GB | 0,005922 | 96,77% | 0,007880 | 96,28% |
| Q8_0 | 4,28 GB | 0,001609 | 98,18% | 0,001653 | 98,11% |

Las variantes IQ adicionales (IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, IQ3_M, IQ4_NL) figuran con estado "pending" en la model card y no tienen metricas de KL publicadas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,055 GB (IQ1_S) y 4,28 GB (Q8_0) solo para los pesos; hay que sumar la memoria del contexto KV, que crece con la ventana utilizada.
- GPU recomendadas segun la model card: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB) y Mac Studio M5 Max (128 GB), todas ellas con Q8_0 y contexto de 32K.
- Cabe en GPUs de consumo: si, en tarjetas de 8 GB o mas con Q4_K_M o superiores; las variantes IQ1 e IQ2 permiten incluso entornos de 4-6 GB o ejecucion en CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por compatibilidad de formato GGUF, tambien Ollama y otros runners basados en llama.cpp. vLLM y TGI no consumen GGUF de forma nativa en su configuracion habitual.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un modelo de 4B, el throughput en una RTX 4090 con Q4_K_M sera alto, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3-4B-SafeRL-GGUF | 4,02B | 32K | GGUF | Apache 2.0 | Variante SafeRL de Qwen3-4B, escalera completa de cuantizaciones con evaluacion KL |
| Qwen/Qwen3-4B-SafeRL | 4,02B | no disponible en esta ficha | safetensors (presumiblemente) | Apache 2.0 | Modelo base sin cuantizar; referencia BF16 para las metricas KL |
| Qwen/Qwen3-4B | 4,02B | 32K (familia Qwen3) | safetensors, GGUF | Apache 2.0 | Modelo original de la familia, sin el alineamiento SafeRL |
| Otros GGUF de Qwen3-4B de terceros | 4,02B | 32K | GGUF | Apache 2.0 | Alternativas de cuantizacion sin calibracion imatrix documentada ni metricas KL publicadas |

No se dispone de datos de benchmarks estandar para comparar el rendimiento cualitativo frente a estas alternativas; la comparacion se limita a parametros, contexto, formato y licencia.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni del proceso SafeRL; no se puede garantizar un comportamiento libre de sesgos en produccion.
- Riesgo de alucinacion inherente a los modelos de 4B: en tareas de conocimiento factual o razonamiento complejo, la fiabilidad es menor que en modelos de mayor tamano.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ1, IQ2, IQ3) degradan la fidelidad de forma notable: Q2_K baja al 74,65% de acuerdo top-1 en WikiText-2, y las variantes IQ de 1-2 bits no tienen metricas publicadas.
- El contexto maximo de 32K consume memoria KV adicional; en GPUs de 24 GB con Q8_0 puede ser necesario ajustar el contexto efectivo o usar cuantizacion KV.
- Los idiomas soportados no se detallan en la informacion proporcionada; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las obligaciones y avisos del modelo base Qwen3-4B-SafeRL; conviene revisar la model card del modelo base.
- Las variantes IQ marcadas como "pending" no tienen evaluacion de calidad publicada en el momento de redactar esta ficha.
- El tag `endpoints_compatible` sugiere compatibilidad con endpoints, pero no se documenta el contrato exacto de la API.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggml-org/llama.cpp
