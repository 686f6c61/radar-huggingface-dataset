# Xylolabs/Phi-4-mini-reasoning-GGUF

## Resumen

Phi-4-mini-reasoning-GGUF es un repositorio de cuantizaciones GGUF calibradas con imatrix del modelo microsoft/Phi-4-mini-reasoning, publicadas por Xylolabs para su uso con llama.cpp. El modelo base es un transformer denso de 3.836.021.856 parámetros (aproximadamente 3,8 mil millones) orientado a generación de texto con capacidad de razonamiento, y esta distribución lo empaqueta en 18 variantes de cuantización que van desde IQ1_S (1,14 GB) hasta Q8_0 (4,08 GB).

La relevancia de este paquete es práctico: permite ejecutar un modelo de razonamiento de menos de 4.000 millones de parámetros en GPUs de consumo y en CPU, con estimaciones de pérdida de precisión medidas frente al GGUF BF16 de referencia (divergencia KL y coincidencia top-1 sobre WikiText-2 y prosa reservada). El autor indica explícitamente que el modelo pierde más calidad que otros en tamaños pequeños y recomienda Q8_0 (4,08 GB), que cabe en una GPU de 12 GB con 32K de contexto.

El repositorio se publicó el 3 de diciembre de 2026 y se actualizó el 28 de diciembre de 2026; acumula 33.081 descargas y 0 likes, con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base microsoft/Phi-4-mini-reasoning; familia Phi-4 mini) |
| Parametros totales | 3.836.021.856 (según metadatos del Hub) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K según la nota de hardware del autor (ficha del GGUF); no se detalla en la model card |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, IQ3_M, Q2_K, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors |
| Tamano del repo | 36,9 GB |
| Revision del modelo base | 0e3b1e2d (microsoft/Phi-4-mini-reasoning) |
| Compatibilidad | endpoints_compatible, pipeline text-generation, conversacional |

## Arquitectura y entrenamiento

Se trata de la cuantización de un modelo base transformer denso y decoder-only de la familia Phi-4 mini de Microsoft, de 3,8 mil millones de parámetros, con especialización en razonamiento (el sufijo «reasoning» indica entrenamiento orientado a cadenas de razonamiento y modo de pensamiento). Xylolabs genera las cuantizaciones GGUF con calibración mediante matrices de importancia (imatrix) para mejorar la fidelidad de los tipos de baja precisión de llama.cpp (familia IQ).

Los detalles de entrenamiento del modelo base (número de tokens, composición del corpus, uso de RLHF/DPO o aprendizaje por refuerzo) no se recogen en la información disponible. Sí se publica un método de validación de las cuantizaciones: divergencia KL media y coincidencia top-1 frente al GGUF BF16 de referencia, evaluadas sobre WikiText-2 y sobre prosa reservada, con resultados para cada nivel de cuantización.

## Capacidades

- Generación de texto conversacional (tarea declarada: text-generation, con tag «conversational»).
- Razonamiento: el modelo base es específico para reasoning, con modo de pensamiento (la model card del GGUF no reproduce las etiquetas think, pero el modelo base depende de esa convención).
- Ejecución íntegra en local con llama.cpp, incluidas CPUs y GPUs modestas.
- Inferencia desde línea de comandos con `llama-cli -hf Xylolabs/Phi-4-mini-reasoning-GGUF:Q4_K_M` o descarga directa de un fichero GGUF.
- Compatibilidad con endpoints: el repositorio lleva el tag `endpoints_compatible`.
- Capacidades extensas del modelo base (código, matemáticas, tool calling, multilingüe) no se detallan en la model card del GGUF: no disponible en la información proporcionada.

## Casos de uso

- Pruebas de razonamiento en portátil sin GPU: con IQ3_M (2,02 GB) o Q3_K_M (2,12 GB) el modelo se ejecuta en CPU con llama.cpp para experimentos de prototipado y evaluación offline.
- Despliegue en GPU de consumo de 12 GB: Q8_0 (4,08 GB) cabe con 32K de contexto según el autor, lo que permite asistentes conversacionales con memoria amplia en GPUs de gama media.
- Integración en pipelines locales de agents de código: la model card propone lanzar llama.cpp mediante un agente con el prompt de arranque rápido, útil para tareas de razonamiento repetidas en entornos sin salida a internet.
- Evaluación de calidad frente a tamaño en cuantizaciones: la tabla de divergencia KL y top-1 permite elegir el compromiso tamaño/fidelidad (por ejemplo, Q4_K_M con 65,80% de coincidencia top-1 en WikiText-2 frente a 91,53% en Q8_0).
- Educación y experimentación sobre cuantización imatrix: el repositorio documenta 18 variantes del mismo modelo con métricas de fidelidad para estudiar el efecto de IQ vs Q_K vs Q8.
- Servidores de inferencia basados en llama.cpp (por ejemplo, `llama-server`) para dar servicio a una aplicación interna con un modelo de razonamiento pequeño y licencia MIT.
- Prototipos conversacionales en dispositivos sin acelerador dedicado: IQ1_M o IQ2_XS (1,19-1,39 GB) permiten probar el modelo en equipos de muy baja memoria con calidad reducida, de acuerdo con las métricas publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Lo único que publica el repositorio son métricas de fidelidad de la cuantización frente al GGUF BF16 de referencia:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 1,14 GB | 12,106340 | 1,57% | 10,978595 | 0,86% |
| IQ1_M | 1,19 GB | 9,463273 | 5,26% | 8,843120 | 2,23% |
| IQ2_XXS | 1,29 GB | 5,120782 | 21,28% | 6,358568 | 11,43% |
| IQ2_XS | 1,39 GB | 4,241190 | 29,25% | 4,247861 | 24,12% |
| IQ2_S | 1,49 GB | 3,886928 | 34,44% | 3,264385 | 32,77% |
| IQ2_M | 1,51 GB | 3,869246 | 34,98% | 3,508120 | 31,42% |
| IQ3_XXS | 1,67 GB | 2,131815 | 46,48% | 1,820576 | 45,29% |
| Q2_K | 1,73 GB | 2,738845 | 44,01% | 2,275584 | 43,05% |
| IQ3_S | 1,90 GB | 2,341910 | 49,10% | 1,605259 | 50,26% |
| IQ3_M | 2,02 GB | 1,998590 | 51,40% | 1,425132 | 52,70% |
| Q3_K_M | 2,12 GB | 1,678286 | 55,69% | 1,173046 | 56,46% |
| IQ4_XS | 2,22 GB | 1,144482 | 63,07% | 0,820378 | 62,93% |
| IQ4_NL | 2,32 GB | 1,120643 | 63,40% | 0,816830 | 62,50% |
| Q4_K_S | 2,35 GB | 1,034189 | 64,60% | 0,714718 | 65,05% |
| Q4_K_M | 2,49 GB | 0,913769 | 65,80% | 0,679654 | 65,40% |
| Q5_K_M | 2,81 GB | 0,448501 | 75,09% | 0,394259 | 73,35% |
| Q6_K | 3,16 GB | 0,272090 | 79,91% | 0,246015 | 78,28% |
| Q8_0 | 4,08 GB | 0,042652 | 91,53% | 0,049414 | 89,51% |

La recomendación del autor es Q8_0 (4,08 GB), con el aviso de que «este modelo pierde mucho más en tamaños pequeños que otros».

## Requisitos de hardware

- VRAM estimada en inferencia: entre 1,14 GB (IQ1_S) y 4,08 GB (Q8_0) solo para los pesos; hay que sumar la caché KV, que con 32K de contexto puede añadir varios GB según el tipo de KV cache configurado (no se publican cifras exactas).
- GPU recomendada por el autor: una GPU de 12 GB alberga Q8_0 con 32K de contexto.
- En GPU de consumo: todas las variantes hasta Q8_0 caben en GPUs de 6-8 GB para cuantizaciones intermedias (Q4_K_M, 2,49 GB, deja margen amplio); las variantes IQ1/IQ2 caben incluso en GPUs de 2-4 GB.
- CPU: al tratarse de GGUF de 2-4 GB, es viable en CPU con llama.cpp, aunque las velocidades no están documentadas.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama y cualquier frontend compatible con GGUF; también admite descarga con `-hf` desde Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-reasoning-GGUF | 3,84B | 32K (según nota de hardware) | GGUF (18 cuantizaciones) | MIT | Cuantizaciones imatrix con métricas de fidelidad publicadas |
| microsoft/Phi-4-mini-reasoning | 3,84B | no disponible | safetensors (y GGUF oficial) | MIT | Modelo base oficial; sin tabla de KL por cuantización en la información disponible |
| Otros GGUF de Phi-4-mini-reasoning de terceros | 3,84B | no disponible | GGUF | MIT | No se dispone de datos concretos para comparar; no disponible |

La única alternativa documentada en la información disponible es el modelo base oficial de Microsoft, del que este repositorio es una derivación cuantizada. No se aportan datos de otros modelos de la misma categoría.

## Limitaciones y advertencias

- Degradación fuerte en cuantizaciones pequeñas: la coincidencia top-1 frente al BF16 cae al 1,57% en IQ1_S y al 21,28% en IQ2_XXS, y solo alcanza el 65,80% en Q4_K_M; el autor recomienda Q8_0 (91,53% top-1), por lo que las variantes por debajo de Q4_K_M deben considerarse experimentales para uso en producción.
- Licencia MIT: permite uso comercial, pero conviene revisar los ficheros LICENSE y NOTICE incluidos por el autor para condiciones adicionales.
- Idiomas soportados no especificados en el repositorio; el modelo base pertenece a la familia Phi-4 mini, pero no se concreta la cobertura lingüística.
- La model card no documenta detalles del entrenamiento ni capacidades declaradas del modelo base (código, matemáticas, tool calling), por lo que esas aptitudes no están verificadas en esta ficha.
- Riesgo de alucinación no evaluado en la información disponible; al ser un modelo de razonamiento pequeño cuantizado a baja precisión, el riesgo aumenta en los formatos más comprimidos.
- La coincidencia top-1 de 65,80% en Q4_K_M implica que más de un tercio de los tokens predichos difieren del modelo de referencia, lo que puede afectar a tareas sensibles a la precisión como matemáticas o razonamiento multi-paso.
- Contexto de 32K indicado en la nota de hardware del GGUF; no se ha verificado su comportamiento real a longitudes largas.
- Repositorio con 0 likes y actualizado recientemente (28 de diciembre de 2026): no hay historial de comunidad que avale su mantenimiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Guía de ejecución del model zoo: https://modelzoo.xylolabs.com/m/phi-4-mini-reasoning-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Organización Xylolabs en GitHub: https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros de licencia y aviso: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-GGUF/blob/main/LICENSE y https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-GGUF/blob/main/NOTICE
