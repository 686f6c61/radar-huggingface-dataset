# xiaobaiyuan666/Ministral-3-3B-Instruct-2512-Uncensored-MLX-4bit

## Resumen

Ministral-3-3B-Instruct-2512-Uncensored-MLX-4bit es una derivación "uncensored" del modelo Ministral 3 3B Instruct (checkpoint 2512) de Mistral AI, publicada por el usuario xiaobaiyuan666 bajo la serie XBY. Se distribuye como conversión cuantizada a 4 bits en formato MLX, pensada para ejecución local en Apple Silicon (Mac con chip M-series) mediante la librería `mlx_lm`. El problema que aborda es doble: reducir el peso del modelo a unos pocos gigabytes para inferencia en equipos de consumo y eliminar total o parcialmente los rechazos del modelo original.

El modelo mantiene la estructura del base (arquitectura Mistral 3, tag `mistral3` en Hugging Face), pero el autor ha avisado de que la modificación afecta solo a los pesos en el ámbito de idioma: el vocabulario y los token IDs no se han tocado respecto al checkpoint original. La ficha actual corresponde a una actualización de benchmarks, no a un nuevo conjunto de pesos.

Ahora mismo es relevante como ejemplo de despliegue local de bajo coste: el autor reporta 193,04 tokens/s de extremo a extremo y 17,9 ms hasta el primer token en un Apple M5 Max con 128 GiB, con un repo que ocupa 2,8 GB. Aun así, los resultados de programación reportados son muy bajos (0/9 en reparaciones estrictas, 2/12 en funciones bilingües), lo que obliga a tratarlo como modelo para tareas ligeras y no como sustituto de modelos mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral 3 (tag `mistral3` en Hugging Face; arquitectura concreta no detallada en la información disponible) |
| Parametros totales | 3B segun el nombre del modelo; recuento no verificado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (formato MLX) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo parte de `mlx-community/Ministral-3-3B-Instruct-2512-4bit`, a su vez derivado de `mistralai/Ministral-3-3B-Instruct-2512`. La cadena de conversión es: Mistral AI entrena el modelo original en FP/BF16, mlx-community lo convierte a MLX y lo cuantiza a 4 bits, y xiaobaiyuan666 modifica los pesos lingüísticos para la variante "uncensored". No hay información disponible sobre los datos de entrenamiento originales (número de tokens, composición del dataset) ni sobre si hubo RLHF, DPO o ajuste por preferencias en el modelo base. Tampoco se detalla el procedimiento de "uncensoring" aplicado por el autor.

La única innovación técnica destacada en la documentación disponible es el arreglo de streaming: en `tokenizer.json` se envuelve el decodificador ByteLevel original con una secuencia de un solo paso, de modo que `mlx_lm` utiliza el decodificador nativo del tokenizer para texto multilingüe sin alterar vocabulario ni token IDs. El modelo se ha probado con MLX-LM 0.32.3.dev8+g0d4d3d04f, incluido en oMLX 0.8.6rc2, y expone `enable_thinking` como parámetro del chat template (etiquetas think), lo que indica soporte de un modo de razonamiento moderado.

## Capacidades

- Generación de texto y conversación multi-turno en modo instruct.
- Modo de razonamiento moderado mediante etiquetas think, activable o desactivable con `enable_thinking`.
- Generación y reparación de código (capacidad declarada, aunque con resultados medidos muy bajos).
- Soporte de texto multilingüe, con mejoras explícitas en el pipeline de decodificación para textos en varios idiomas.
- Ejecución local en Apple Silicon mediante `mlx_lm.load` y `mlx_lm.generate`.
- Menor tasa de rechazos que el modelo original en la variante "uncensored", sin garantía de respuesta a todas las peticiones.
- Tool calling, uso de agentes, visión, audio y razonamiento matemático avanzado: no disponibles o no documentados en la información proporcionada.

## Casos de uso

- Asistente personal offline en Mac: cargar el modelo con `mlx_lm` y mantener conversaciones en local sin depender de la nube; es adecuado porque el checkpoint ocupa 2,8 GB y se ejecuta a 193 tokens/s en un M5 Max, con 17,9 ms hasta el primer token y pensando el modelo puede ejecutarse en 16-32 GiB de memoria unificada.
- Generación de borradores y resúmenes en aplicaciones de escritorio: integrar el modelo como backend de una app macOS para tareas de redacción que no requieren reasoning complejo; la latencia de primer token es baja y el coste energético menor que el de un modelo mayor.
- Experimentación en investigación sobre "uncensoring": comparar respuestas del modelo original frente a la variante modificada en la misma arquitectura y cuantización, manteniendo el vocabulario idéntico entre versiones.
- Evaluación de técnicas de cuantización 4-bit en MLX: usar el modelo como banco de pruebas para medir impacto de la cuantización sobre calidad frente al checkpoint bf16, aprovechando que el autor publica resultados y checksums.
- Chat conversacional con modo de razonamiento moderado: activar la etiqueta think para preguntas de razonamiento medio y desactivarla en consultas rutinarias para reducir alucinaciones espurias y latencia.
- Prototipaje de aplicaciones multilingües: el arreglo del decodificador ByteLevel permite generar texto correcto en inglés, castellano y chino en flujos de streaming, útil como interlocutor en demos locales.
- Tareas de programación sencillas con generación de funciones cortas: los resultados medidos (2/12 en funciones bilingües libres) sugieren que el modelo es adecuado para autocompletar fragmentos, no para reparaciones con firmas y tests estrictos (0/9).

## Benchmarks y rendimiento

| Metrica | XBY (Ministral-3-3B-Instruct-2512 Uncensored MLX 4-bit) |
|---|---:|
| Python repairs (strict) / 9 | 0 |
| Same repairs with signature reminder / 9 | 0 |
| New bilingual functions / 12 | 2 |
| Additional exact answers / 12 | 11 |
| End-to-end, tokens/s (Apple M5 Max, 128 GiB) | 193,04 |
| First token, ms (Apple M5 Max, 128 GiB) | 17,9 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria unificada estimada: 2,8 GB de pesos + overhead de MLX; en la práctica, el modelo cabe en Mac con 16 GiB o más.
- GPU específicas: no disponibles; el modelo está pensado para Apple Silicon (M1 en adelante, con especial atención a M-series recientes). No se ha reportado funcionamiento en GPU NVIDIA ni en CPU genérica.
- Cabe en Mac consumer (M1/M2/M3/M4/M5 con al menos 16 GiB).
- Despliegue: librería `mlx_lm` (probado con 0.32.3.dev8+g0d4d3d04f) y entorno oMLX (probado con 0.8.6rc2); no se ha documentado vLLM, llama.cpp, Ollama ni TGI.
- Latencia/throughput: 193,04 tokens/s de extremo a extremo y 17,9 ms hasta el primer token en Apple M5 Max con 128 GiB (mediana de tres ejecuciones en caliente, batch 1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| xiaobaiyuan666/Ministral-3-3B-Instruct-2512-Uncensored-MLX-4bit | 3B (no verificado) | no disponible | 0/9 reparaciones, 2/12 funciones, 193 t/s en M5 Max | apache-2.0 | Hugging Face, librería mlx |
| mlx-community/Ministral-3-3B-Instruct-2512-4bit | 3B (no verificado) | no disponible | no disponible | no disponible en esta ficha | Hugging Face, librería mlx |
| mistralai/Ministral-3-3B-Instruct-2512 | 3B (no verificado) | no disponible | no disponible | no disponible en esta ficha | Hugging Face |

No se dispone de datos comparativos adicionales de los modelos base más allá de la cadena de derivación declarada.

## Limitaciones y advertencias

- La variante "uncensored" es un nombre de serie y no garantiza respuesta a todas las peticiones; el propio autor indica que algunas consultas pueden ser rechazadas.
- El modelo original puede tener sesgos no documentados; no hay información sobre evaluación de sesgos o toxicidad.
- Riesgo de alucinación en tareas factuales: los resultados de "Additional exact answers" son 11/12, pero el conjunto es muy pequeño y no representativo.
- Desempeño medido en programación muy bajo (0/9 estrictos, 2/12 funciones), lo que desaconseja su uso como modelo de código en producción sin supervisión.
- Licencia Apache-2.0: permite uso comercial, pero el autor no documenta si los pesos modificados heredan integramente las obligaciones de la licencia del modelo base; conviene revisar el fichero LICENSE del repo.
- Contexto y número de tokens máximos no disponibles; no se puede garantizar un uso fiable para conversaciones largas.
- Idiomas soportados no declarados oficialmente; aunque el tokenizer gestiona varios idiomas, la calidad en idiomas diferentes del inglés y el chino no está medida.
- Formato MLX únicamente: no es directamente compatible con llama.cpp, vLLM o TGI; su uso queda restringido a Apple Silicon.
- La cuantización 4-bit introdujo una regresión respecto al original en benchmarks de código, aunque no se ofrecen datos comparativos cuantitativos.
- El modelo base tiene 3B de parámetros; no es adecuado para tareas que exijan razonamiento largo o matemático complejo.

## Enlaces

- Hugging Face: https://huggingface.co/xiaobaiyuan666/Ministral-3-3B-Instruct-2512-Uncensored-MLX-4bit
- Checkpoint fijado: https://huggingface.co/xiaobaiyuan666/Ministral-3-3B-Instruct-2512-Uncensored-MLX-4bit/tree/70b79e2bbd79061f2ddc03defe302de3baeabe7c
- Modelo base MLX: https://huggingface.co/mlx-community/Ministral-3-3B-Instruct-2512-4bit
- Fuente MLX fijada: https://huggingface.co/mlx-community/Ministral-3-3B-Instruct-2512-4bit/tree/a962dcb09eee4169c890e544c9eb938f1113fdee
- Modelo original: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Informe de benchmarks: benchmarks/README.md (en el repo)
- Resultados por item: benchmarks/results.json (en el repo)
- Cambios: CHANGES.md (en el repo)
- Checksums: SHA256SUMS (en el repo)
