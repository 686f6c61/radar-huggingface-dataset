# rukodess/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una versión "abliterada" (sin rechazos) del modelo multimodal Qwen4-35B-A3B de Alibaba, publicada por el usuario rukodess y cuantizada por AtomicChat. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura "A3B". Esta variante elimina los mecanismos de rechazo mediante técnicas de abliteration y añade una LoRA de reparación (rank 8) para mejorar la calidad tras la modificación.

El modelo está distribuido en formato GGUF para su uso con llama.cpp y Atomic Chat, con ocho niveles de cuantización que van desde IQ2_XXS (aproximadamente 23 GB) hasta Q8_0 (aproximadamente 60 GB). Según la model card, la versión v6 con la Repair LoRA reduce un 19,1 % los tokens de salida y un 17,1 % el tiempo de finalización en 2.400 comparaciones pareadas, manteniendo una tasa de acierto del 86,13 % frente al 84,38 % de la versión anterior.

La relevancia de esta ficha radica en que documenta una variante sin censura de un modelo multimodal reciente, con implicaciones importantes para despliegues en producción: la eliminación de rechazos cambia el perfil de seguridad del modelo y requiere mitigaciones externas. El pipeline declarado es image-text-to-text, lo que indica capacidades de visión además de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mixture-of-Experts (MoE), según nomenclatura del modelo base |
| Parametros totales | 35.000 millones (según nombre del modelo); el campo safetensors del repo indica 26.817.024, dato inconsistente con el nombre |
| Parametros activos | Aproximadamente 3.000 millones (según sufijo "A3B") |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: IQ2_XXS, IQ2_XS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; además BF16, NVFP4 y FP8 en safetensors |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors (BF16, NVFP4, FP8) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que permite un equilibrio entre capacidad y coste computacional en inferencia. El pipeline declarado es image-text-to-text, lo que indica que el modelo base incorpora un codificador visual y es capaz de procesar imágenes junto con texto.

Esta variante concreta se ha obtenido mediante abliteration, una técnica que modifica los pesos para eliminar la dirección de activación asociada a los rechazos, y se complementa con una LoRA de reparación de rango 8 entrenada para recuperar calidad tras la modificación. La model card indica que la versión v6 incluye una actualización de "shared-expert" y que la LoRA de reparación debe usarse con los GGUF v6, no con el modelo BF16 original. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de imágenes y texto (pipeline image-text-to-text), lo que permite tareas de visión-lenguaje.
- Generación de código y matemáticas, presumiblemente por las capacidades del modelo base, aunque no se detallan en la información disponible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo "uncensored": el modelo no emite rechazos ante prompts dañinos, según la model card (rechazó 0 de 20 prompts dañinos en sus pruebas).
- Cuantizaciones GGUF optimizadas con imatrix y una LoRA de reparación opcional para mejorar la eficiencia de salida.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un modelo sin rechazos frente a prompts dañinos, comparando su tasa de cumplimiento con la del modelo base original (que rechazó 19 de 20 prompts en las pruebas del autor).
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido narrativo que requiera temáticas sensibles, donde los rechazos del modelo base resultan un obstáculo; el modelo puede generar texto continuo sin interrupciones por filtros.
- Despliegue local en hardware de consumo: las cuantizaciones IQ2_XXS e IQ2_XS (aproximadamente 23 GB) permiten ejecutar el modelo en GPUs con 24 GB de VRAM, como la RTX 4090, usando llama.cpp o Atomic Chat.
- Procesamiento de documentos con imágenes: gracias al pipeline image-text-to-text, puede emplearse para extraer información de capturas, diagramas o documentos escaneados, combinando visión y texto en una sola pasada.
- Evaluación comparativa de cuantizaciones: la model card proporciona métricas de tokens generados y tiempo de finalización por formato (por ejemplo, AD-IQ3_S reduce un 22,8 % los tokens y un 20,8 % el tiempo), lo que permite elegir la cuantización óptima según latencia y calidad.
- Prototipado de asistentes conversacionales sin filtros: para entornos controlados de investigación donde se necesita un modelo que no interrumpa el flujo conversacional con rechazos, con la advertencia de que requiere moderación externa.
- Integración en pipelines de CI/CD para pruebas de robustez: el modelo puede usarse como generador de prompts adversarios o como sujeto de pruebas de seguridad en un entorno aislado.

## Benchmarks y rendimiento

La model card incluye resultados de rendimiento comparando la versión anterior de los GGUF con la v6 más la Repair LoRA en 2.400 comparaciones pareadas (300 preguntas por formato). No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

| Formato | Tokens medios (antiguo → nuevo) | Ahorro | Segundos medios (antiguo → nuevo) | Ahorro | Aciertos / 300 |
|---|---:|---:|---:|---:|---:|
| AD-IQ2_XXS | 765,7 → 601,9 | 21,4 % | 7,80 → 6,28 | 19,4 % | 243 → 251 |
| AD-IQ2_XS | 747,6 → 595,9 | 20,3 % | 7,59 → 6,21 | 18,2 % | 242 → 244 |
| AD-IQ3_S | 675,0 → 521,2 | 22,8 % | 6,87 → 5,44 | 20,8 % | 258 → 267 |
| AD-IQ4_XS | 646,7 → 523,2 | 19,1 % | 6,45 → 5,35 | 17,1 % | 256 → 259 |
| AD-Q4_K_M | 637,4 → 565,5 | 11,3 % | 6,31 → 5,73 | 9,3 % | 260 → 260 |
| AD-Q5_K_M | 655,2 → 517,0 | 21,1 % | 6,68 → 5,41 | 19,0 % | 256 → 264 |
| AD-Q6_K | 646,7 → 510,9 | 21,0 % | 6,58 → 5,33 | 18,9 % | 256 → 263 |
| Q8_0 | 648,5 → 553,5 | 14,7 % | 6,38 → 5,58 | 12,5 % | 254 → 259 |

El total agregado pasó de 2.025/2.400 (84,38 %) a 2.067/2.400 (86,13 %), y las generaciones que alcanzaron el límite de 2.048 tokens cayeron de 272 a 146.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 23 GB para IQ2_XXS e IQ2_XS, hasta aproximadamente 60 GB para Q8_0, según el rango indicado en la model card ("from 23 GB to 60 GB").
- GPU recomendadas: para cuantizaciones bajas (IQ2_XXS, IQ2_XS) cabe en una RTX 4090 (24 GB) o RTX 3090; para cuantizaciones medias y altas (Q4_K_M, Q5_K_M, Q6_K, Q8_0) se recomiendan A100 (40/80 GB), H100 o múltiples GPUs de consumo.
- Cabe en GPU de consumo: sí, en las cuantizaciones IQ2_XXS e IQ2_XS en GPUs de 24 GB; las cuantizaciones superiores requieren más VRAM.
- Opciones de despliegue: llama.cpp (llama-server), Atomic Chat, y presumiblemente otros runners compatibles con GGUF; también hay safetensors BF16, NVFP4 y FP8 para despliegues con vLLM u otros servidores, aunque no se confirma en la información disponible.
- Latencia y throughput estimados: la model card reporta tiempos medios de finalización por formato, entre 5,33 y 6,28 segundos para la v6 con Repair LoRA, aunque no se especifica el hardware empleado en las pruebas.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | 35B / ~3B | No disponible | Apache 2.0 | GGUF, safetensors | Variante sin rechazos con LoRA de reparación |
| Qwen4-35B-A3B (base) | 35B / ~3B | No disponible | Apache 2.0 | Safetensors | Modelo original con rechazos; rechazó 19 de 20 prompts dañinos en las pruebas del autor |
| Otras variantes uncensored de Qwen | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE multimodal de ~35B) en la documentación facilitada.

## Limitaciones y advertencias

- Eliminación de rechazos: el modelo no rechaza prompts dañinos (0 de 20 en las pruebas del autor), lo que supone un riesgo significativo si se despliega sin moderación externa; no es apto para aplicaciones públicas sin filtros adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de veracidad o alucinación en la información disponible; como todo modelo generativo, puede producir contenido falso con apariencia de certeza.
- Sesgos conocidos: no se documentan en la información proporcionada; el proceso de abliteration puede alterar el comportamiento del modelo de formas no evaluadas.
- Limitaciones de contexto e idioma: no se especifican la longitud de contexto ni los idiomas soportados, lo que impide garantizar un rendimiento multilingüe o de contexto largo.
- Restricciones de licencia: la licencia es Apache 2.0, que permite uso comercial, pero la modificación de pesos y la eliminación de rechazos pueden tener implicaciones legales según la jurisdicción y el uso previsto.
- Caveat de producción: la model card indica que la Repair LoRA debe usarse con los GGUF v6 y no con el BF16 original; mezclar versiones puede degradar la calidad. Además, el dato de parámetros del campo safetensors (26.817.024) es inconsistente con el nombre del modelo (35B), lo que conviene verificar antes de confiar en las estimaciones de VRAM.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/rukodess/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de Atomic Chat: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Safetensors BF16 1.8: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/bf16
- Safetensors NVFP4 1.8: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/nvfp4
- Safetensors FP8 1.8: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/fp8
- Resultados de pruebas: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Métricas v6: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/blob/main/metrics/v6-repair/ladder.json
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- API en AIMLAPI: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Release anterior: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/220263cd4e7087d6f95292b1facd6445b2326a07
- Build GGUF 1.5: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/recompute-20261205
