# Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF es una cuantización en formato GGUF, publicada por Xylolabs, del modelo multimodal Muse Glimmer 1.5 30B de Meta Superintelligence Labs. Se trata de un transformer causal denso de aproximadamente 29,6 mil millones de parámetros (27.854.794.240 según los metadatos del Hub) con un codificador de percepción dedicado para entradas de imagen y vídeo, orientado a flujos de trabajo agénticos y generación de código con despliegue local eficiente.

La particularidad de esta versión es que se ha aplicado una proyección sin entrenamiento para eliminar los rechazos del modelo de lenguaje, de modo que el modelo deja de negarse a responder peticiones; el codificador de visión no se modifica y se distribuye por separado como `mmproj-Muse-Glimmer-1.5-30B-Uncensored-Q8_0.gguf` (2,052 GB). El repositorio ofrece un abanico amplio de builds cuantizados, desde IQ2_XS (8,714 GB) hasta Q8_0 (29,613 GB), con métricas de degradación (KL medio y Top-1) medidas frente al modelo BF16 sin censura.

Es relevante ahora porque permite ejecutar un modelo multimodal de ~30B con contexto declarado de más de 1 millón de tokens en hardware de consumo mediante llama.cpp, e incluye un borrador de decodificación especulativa (DFlash-2) cuantizado para acelerar la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción (vision encoder) |
| Parametros totales | 27.854.794.240 (~29,6B incluyendo el codificador de visión, según la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1M+ tokens (soporte declarado en la model card del modelo base) |
| Tipos de cuantizacion | IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyector de visión en Q8_0; borrador especulativo en Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de aproximadamente 29,6B parámetros con un codificador de percepción dedicado que habilita la entrada nativa de imagen y vídeo. Deriva de la arquitectura Muse Glimmer 1.0 y, según la model card, incorpora entrenamiento con contexto extendido para sostener ventanas de más de 1M de tokens, además de destilación con conciencia de cuantización (quantization-aware distillation) para acelerar la inferencia en hardware de consumo.

Esta variante concreta no es un reentrenamiento: Xylolabs aplica una proyección sin entrenamiento (training-free projection) sobre el modelo de lenguaje para suprimir los rechazos, manteniendo intacto el codificador de visión. El repositorio incluye una matriz de importancia (imatrix) para las cuantizaciones de tipo IQ, y un borrador de decodificación especulativa DFlash-2 de Meta (`dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf`, 1,697 GB) con tablas de selección de tokens en Q8_0. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento, con trazas de razonamiento más concisas que en la versión 1.0 según la model card.
- Generación y edición de código, con foco declarado en tareas de programación complejas.
- Razonamiento agéntico multi-paso y uso de herramientas (tool calling), con secuencias de llamadas más breves.
- Comprensión multimodal nativa de imagen y vídeo mediante el codificador de percepción (pipeline `image-text-to-text`).
- Manejo de contexto largo: más de 1M de tokens declarados, orientado a flujos de trabajo de código y agentes de larga duración.
- Decodificación especulativa compatible con llama.cpp mediante el borrador DFlash-2 incluido.
- Comportamiento sin rechazos (uncensored) en el modelo de lenguaje gracias a la proyección aplicada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación local: con 1M+ tokens de contexto y soporte de tool calling, el modelo puede mantener el estado de un repositorio completo y ejecutar tareas de edición multi-archivo sin salir de la máquina del desarrollador, usando el build Q4_K_M (16,935 GB) en una GPU de consumo.
- Agentes autónomos de varios pasos: la reducción de trazas de razonamiento y de secuencias de llamadas a herramientas disminuye el coste computacional por tarea, lo que lo hace adecuado para bucles de planificación-ejecución en pipelines internos.
- Análisis de documentos e imágenes: el pipeline `image-text-to-text` permite extraer información de capturas, diagramas o documentos escaneados combinando el modelo de lenguaje con el proyector de visión Q8_0.
- Revisión de vídeo o imagen técnica: la entrada nativa de vídeo e imagen sirve para inspección de grabaciones, detección de anomalías visuales o descripción estructurada de material audiovisual.
- Generación de código en producción con integración en CI/CD: al soportar tool calling y ejecutarse con `llama-server`, puede conectarse a herramientas de build, tests o control de versiones mediante API compatible con endpoints.
- Despliegue en entornos con memoria limitada: los builds IQ2_S (9,131 GB) e IQ3_S (12,524 GB) permiten ejecutar un modelo de ~30B en equipos con 12-16 GB de VRAM, a cambio de una degradación medible (KL medio 0,311 y 0,081 respectivamente).
- Aceleración de inferencia interactiva: el borrador DFlash-2 Q4_K_M acepta 1,77 tokens por borrador de 7 en el build Q3_K_M (frente a 1,81 del modelo original), lo que reduce la latencia en chat de 2,14 a 1,82 según la model card.
- Investigación sobre alineación y censura: al eliminar los rechazos mediante proyección sin entrenamiento, sirve como objeto de estudio para medir cómo afecta la supresión de rechazos a la calidad y a los sesgos del modelo.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye métricas de fidelidad de las cuantizaciones frente al modelo BF16 sin censura, medidas en WikiText-2, chat y texto reservado:

| Build | Tamano (GB) | KL medio | Top-1 | Respuestas correctas |
|---|---:|---:|---:|---:|
| IQ2_XS | 8,714 | 0,389896 | 76,28% | 6/7 |
| IQ2_S | 9,131 | 0,311260 | 78,78% | 7/7 |
| IQ2_M | 9,845 | 0,228575 | 81,98% | 7/7 |
| IQ3_XXS | 11,142 | 0,135105 | 86,22% | 7/7 |
| IQ3_S | 12,524 | 0,081107 | 89,30% | 7/7 |
| Q3_K_M | 13,681 | 0,080435 | 89,06% | 7/7 |
| IQ4_XS | 15,218 | 0,030929 | 93,35% | 7/7 |
| Q4_K_S | 16,134 | 0,025548 | 94,07% | 7/7 |
| Q4_K_M | 16,935 | 0,022803 | 94,48% | 7/7 |
| Q5_K_M | 19,811 | 0,007340 | 96,88% | 7/7 |
| Q6_K | 22,867 | 0,003297 | 97,99% | 7/7 |
| Q8_0 | 29,613 | 0,001174 | 98,78% | 7/7 |

Los builds marcados con asterisco en la model card (por debajo de 4,5 bpw) están destinados a entornos con memoria limitada. En decodificación especulativa, el build Q3_K_M aceptó 1,77 tokens por borrador de 7 frente a 1,81 del modelo original, y el chat pasó de 2,14 a 1,82 (métrica no detallada en la información disponible).

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~9 GB (IQ2_S, 9,131 GB de pesos) y ~30 GB (Q8_0, 29,613 GB), más el proyector de visión (2,052 GB) y la caché KV, cuyo tamaño depende del contexto configurado.
- Builds recomendados para GPU de consumo: Q4_K_M (16,935 GB) en tarjetas de 20-24 GB; IQ3_S (12,524 GB) o Q3_K_M (13,681 GB) en tarjetas de 16 GB; IQ2_S (9,131 GB) en tarjetas de 12 GB.
- GPU de gama alta: A100, H100 y similares pueden ejecutar Q8_0 o el modelo base en BF16 con contexto largo.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con Q4_K_M o Q5_K_M (19,811 GB) con contexto moderado; en tarjetas de 16 GB con builds Q3 o IQ3.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de `-ngl`, `-fa on` y `--jinja`; descarga directa con `-hf`. No se indica soporte en vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo; solo la mejora relativa de la decodificación especulativa (chat de 2,14 a 1,82 con DFlash-2 en el build Q3_K_M).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (base, Meta) | ~29,6B | 1M+ | Apache-2.0 | Hugging Face, BF16 | Versión original con rechazos; soporte nativo aún pendiente en motores upstream |
| Muse-Glimmer-1.5-30B-Uncensored-GGUF (este) | ~29,6B | 1M+ | Apache-2.0 | Hugging Face, GGUF (12 builds) | Sin rechazos mediante proyección; incluye proyector de visión y borrador DFlash-2 |
| Muse Glimmer 1.0 | No disponible | No disponible | No disponible | Colección Muse Glimmer | Arquitectura anterior; la 1.5 mejora agentes, código y contexto |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La supresión de rechazos mediante proyección sin entrenamiento puede degradar la calidad en dominios sensibles y elimina las salvaguardas de contenido del modelo original; la responsabilidad de filtrado pasa al despliegue.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados de fidelidad factual en la información disponible.
- Los builds por debajo de 4,5 bpw (IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, Q3_K_M, IQ4_XS) presentan degradación medible: KL medio de hasta 0,389896 y Top-1 de 76,28% en IQ2_XS.
- La decodificación especulativa puede alterar la salida greedy respecto a la decodificación simple, porque los logits del modelo objetivo cambian con el tamaño de lote.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingüe.
- El soporte nativo de Muse Glimmer 1.5 en motores upstream aún no está disponible según la model card; existe una guía temporal de inicio.
- Existen documentos `USAGE_POLICY.md` y `NOTICE` en el repositorio que deben revisarse antes de uso comercial, aunque la licencia declarada es Apache-2.0.
- El tamaño del repositorio (189,4 GB) implica descargas grandes si se quieren varios builds; conviene descargar solo el archivo deseado.
- El modelo base no tiene soporte nativo en vLLM, Ollama o TGI según la información disponible; el despliegue se limita a llama.cpp.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Borrador especulativo DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Papers referenciados en los tags: arxiv:2504.13181 y arxiv:2609.19969
