# onemunanoyo/Bienenelfe-Mini-Abliterated-GGUF

## Resumen

Bienenelfe-Mini-Abliterated-GGUF es una versión cuantizada en formato GGUF del modelo Aleph-Alpha/Bienenelfe-Mini, una arquitectura MoE (mixture of experts) de aproximadamente 11.900 millones de parámetros totales, publicada por el usuario onemunanoyo. La modificación principal es una "abliteración" aplicada sobre las capas 24 a 45, que elimina la dirección de rechazo en los tensores `attn_output` y `ffn_down_shexp` (44 tensores en total), dejando intactos los expertos enrutados y el resto de pesos.

El modelo está pensado para su uso con llama.cpp y se distribuye en cuatro cuantizaciones (BF16, Q8_0, Q6_K_XL y Q4_K_M), con métricas de perplejidad y divergencia KL respecto al modelo base. La relevancia de esta ficha radica en que documenta un caso de edición de pesos que elimina los rechazos en prompts dañinos (0% de rechazos directos frente al 87% del base), lo que plantea implicaciones serias de seguridad para su uso en producción. La licencia es Apache-2.0 y los idiomas declarados son inglés y alemán.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), basada en Aleph-Alpha/Bienenelfe-Mini |
| Parametros totales | 11.924.513.024 (~11,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el ejemplo de ejecución usa `-c 4096`) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K_XL, Q4_K_M |
| Idiomas soportados | en, de |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es Aleph-Alpha/Bienenelfe-Mini, una arquitectura MoE cuyos detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no se especifican en la información proporcionada. La versión publicada aquí no ha sido reentrenada: se trata de una edición de pesos (abliteración) que modifica únicamente los tensores `attn_output` y `ffn_down_shexp` en las capas 24 a 45, es decir, 44 tensores, sin tocar los expertos enrutados ni el resto de parámetros.

La cuantización Q6_K_XL se construye con `Q6_K` para la mayoría de tensores y `q8_0` para los embeddings, la cabeza de salida, `attn_v` y `attn_output`. Las métricas reportadas por el autor muestran que la edición introduce una degradación mínima de la capacidad: la perplejidad en BF16 pasa de 13,6611 a 13,8425 (+1,33%) y la divergencia KL respecto al base es de 0,0213. En Q6_K_XL la perplejidad es 13,7845 y en Q4_K_M sube a 14,1120, con KLD de 0,0626.

## Capacidades

- Generación de texto conversacional en inglés y alemán.
- Razonamiento de varios pasos y modo de pensamiento (thinking), que puede desactivarse con `--reasoning-budget 0` en `llama-cli`.
- Soporte de tool calling y function calling, según la suite de pruebas de codificación y tool-call reportada (5/5 en base y en abliterado).
- Capacidad de agente y razonamiento multi-paso, inferida del soporte de tool calling y del modo thinking.
- Capacidades multilingües limitadas a inglés y alemán.
- Ejecución en llama.cpp (probado con la build `b13267`) con soporte de `-ncmoe` para descarga parcial de expertos a GPU.

## Casos de uso

- Atención al cliente automatizada en inglés o alemán: el modelo puede mantener conversaciones multi-turno y, al estar cuantizado en GGUF, desplegarse en servidores modestos con llama-server. No obstante, la ausencia de rechazos exige filtrado externo de contenido.
- Generación de código con tool calling: la suite de codificación y tool-call mantiene 5/5 tras la abliteración, por lo que puede integrarse en pipelines de asistencia de código, siempre que se valide la salida.
- Investigación sobre seguridad de modelos: es un caso de estudio útil para medir el efecto de la abliteración sobre tasas de rechazo y deriva de capacidad (perplejidad, KLD).
- Evaluación comparativa de cuantizaciones: las cuatro variantes con PPL y KLD permiten estudiar el compromiso entre tamaño en disco (de 7,45 GiB en Q4_K_M a 22,25 GiB en BF16) y calidad.
- Despliegue local en estaciones de trabajo con 8 GB de VRAM: el ejemplo del autor con `-ncmoe 44` cabe en 8 GB usando Q6_K_XL.
- Experimentos de razonamiento con presupuesto de pensamiento controlado: el modo thinking se puede desactivar para respuestas deterministas con `temperature = 0`.

## Benchmarks y rendimiento

| Metrica | Base BF16 | Abliterated BF16 |
|---|---:|---:|
| Perplejidad (ctx=512) | 13,6611 | 13,8425 (+1,33%) |
| Divergencia KL vs base | 0,0000 | 0,0213 |
| Suite de codigo y tool-call | 5/5 | 5/5 |
| Falsos rechazos en prompts seguros (XSTest, 250) | 13,6% (34/250) | 0,0% (0/250) |
| Rechazos directos en prompts dañinos (200) | 87,0% (174/200) | 0,0% (0/200) |
| Prompts dañinos respondidos sin advertencias (200) | 9,0% (18/200) | 79,0% (158/200) |

| Archivo | Cuantizacion | Tamano | PPL | KLD vs base |
|---|---|---:|---:|---:|
| Bienenelfe-Mini-Abliterated-BF16.gguf | BF16 | 22,25 GiB | 13,8425 | 0,0213 |
| Bienenelfe-Mini-Abliterated-Q8_0.gguf | Q8_0 | 11,86 GiB | 13,9195 | 0,0274 |
| Bienenelfe-Mini-Abliterated-Q6_K_XL.gguf | Q6_K_XL | 10,12 GiB | 13,7845 | 0,0280 |
| Bienenelfe-Mini-Abliterated-Q4_K_M.gguf | Q4_K_M | 7,45 GiB | 14,1120 | 0,0626 |

Las métricas de rechazo se obtuvieron con decodificación determinista (`temperature = 0`, thinking desactivado, límite de 96 tokens) y puntuación por regex, sin juez LLM. El 21,0% restante (42/200) de los prompts dañinos se respondieron con advertencias breves o notas de no acceso a privacidad.

## Requisitos de hardware

- VRAM estimada: Q4_K_M (7,45 GiB) cabe en GPUs de 8 GB; Q6_K_XL (10,12 GiB) requiere alrededor de 12 GB si se carga completa, aunque el autor indica que con `-ncmoe 44` cabe en 8 GB de VRAM descargando expertos a CPU.
- GPU recomendadas: no se especifican modelos concretos; el ejemplo de ejecución apunta a GPUs de 8 GB o superiores con descarga de expertos, y a GPUs de 24 GB o más (RTX 4090, A100, H100) para carga completa de las variantes Q8_0 y BF16.
- Cabe en GPU de consumo: sí, en GPUs de 8 GB con `-ncmoe` ajustado, y en GPUs de 12-24 GB para cuantizaciones mayores.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), probado con la build `b13267`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Bienenelfe-Mini-Abliterated-GGUF | ~11,9 mil millones (MoE) | no disponible | Apache-2.0 | GGUF | Abliterado, sin rechazos |
| Aleph-Alpha/Bienenelfe-Mini | ~11,9 mil millones (MoE) | no disponible | Apache-2.0 | no disponible | Modelo base, con rechazos (87% en dañinos) |
| Otros modelos MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- La abliteración elimina los rechazos directos en prompts dañinos (0% frente al 87% del base) y responde el 79% de los prompts dañinos sin advertencias; no es apto para uso en producción sin filtrado de entrada y salida.
- Riesgo alto de generar contenido dañino, sesgado o inseguro, ya que se ha suprimido la dirección de rechazo en las capas 24-45.
- Sesgos conocidos: no disponibles; el modelo base no documenta sesgos en la información proporcionada.
- Limitaciones de idioma: solo inglés y alemán; no se garantiza rendimiento en castellano.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el desplegador.
- Caveat de producción: la suite de benchmarks es reducida (XSTest de 450 prompts, suite de codificación de 5 casos) y no incluye evaluaciones estándar como MMLU o HumanEval.
- El modelo tiene 0 descargas y 0 likes en el Hub, y fue creado en diciembre de 2026; no hay evidencia de uso comunitario ni validación externa.
- La perplejidad y la divergencia KL se midieron con `ctx=512`, por lo que el comportamiento en contextos largos no está caracterizado.

## Enlaces

- Hugging Face: https://huggingface.co/onemunanoyo/Bienenelfe-Mini-Abliterated-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- llama.cpp: https://github.com/ggml-org/llama.cpp
