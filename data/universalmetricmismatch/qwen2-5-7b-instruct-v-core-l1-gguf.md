# UniversalMetricMismatch/Qwen2.5-7B-Instruct-V-CORE-L1-GGUF

## Resumen

Qwen2.5-7B-Instruct-V-CORE-L1-GGUF es una cuantización en formato GGUF del modelo Qwen/Qwen2.5-7B-Instruct, publicada por el autor independiente UniversalMetricMismatch (E. S. Markov) bajo la etiqueta de herramienta V-CORE v5.0.0. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de pesos del modelo instructivo de Qwen con 7.615.616.512 parámetros, empaquetada en un único artefacto GGUF de 5.587,0 MB que declara una compresión de 2,60x respecto al original.

La propuesta diferencial del autor es metodológica: afirma que la cuantización se ha producido dentro de un pipeline respaldado por 24 módulos Lean 4 verificados por máquina (sin pasos `sorry`), lo que en teoría permitiría auditar formalmente las transformaciones aplicadas a los pesos. El repositorio incluye referencias a un DOI de Zenodo, un runtime propio en C++17 con AVX2 (`vcore-run`) y los propios ficheros de prueba Lean 4.

El modelo resulta relevante para quienes trabajan en verificación formal aplicada a infraestructura de IA, en particular en el ecosistema Lean 4, y quieran experimentar con un artefacto GGUF que declara trazabilidad formal de su proceso de cuantización. Para uso general como modelo de chat, sus capacidades son las heredadas de Qwen2.5-7B-Instruct, con la pérdida de precisión inherente a la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-7B-Instruct soporta hasta 131.072 tokens, pero la model card no lo confirma para este artefacto) |
| Tipos de cuantizacion | GGUF cuantizado por V-CORE v5.0.0 (nivel de bits no especificado; artefacto de 5.587,0 MB, compresion 2,60x) |
| Idiomas soportados | no disponibles |
| Licencia | AGPL-3.0 |
| Formato de pesos | GGUF (fichero `Qwen2.5-7B-Instruct-V-CORE-L1-v5.gguf`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del transformer decoder-only de Qwen2.5-7B-Instruct, con 7.615.616.512 parámetros. Este repositorio no aporta entrenamiento adicional: es una cuantización del modelo base, por lo que conserva la tokenización, la disposición de capas y el comportamiento del modelo instructivo original. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset, ya que esos datos corresponden al modelo de Qwen y no se reproducen aquí.

La innovación declarada es el pipeline V-CORE v5.0.0, que según el autor produce la cuantización L1-metric respaldada por 24 módulos Lean 4 verificados por máquina sin `sorry`. El entorno de verificación citado es una NVIDIA Tesla T4 con runtime nativo C++17 AVX2 (`vcore-run`) y compatibilidad con `llama.cpp` para el GGUF. No se especifican en la información disponible los detalles del algoritmo de proyección L1, el esquema de bits por tensor ni los hiperparámetros de calibración.

## Capacidades

- Generación de texto conversacional y de instrucciones, heredada de Qwen2.5-7B-Instruct.
- Razonamiento de múltiples pasos y resolución de problemas, en la medida en que lo soporte el modelo base.
- Generación de código y matemáticas, capacidades propias del modelo instructivo original.
- Soporte de tool calling y function calling, si el template del GGUF conserva el formato de chat de Qwen2.5.
- Capacidades multilingües heredadas del modelo base (la model card no las enumera para este artefacto).
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- Orientado a flujos de verificación formal en Lean 4 por el ecosistema que lo acompaña, aunque el modelo en sí no genera pruebas Lean de forma nativa.

## Casos de uso

- Auditoría de pipelines de cuantización: usar el artefacto junto con los módulos Lean 4 publicados para reproducir y comprobar las transformaciones aplicadas a los pesos en un entorno de verificación formal.
- Investigación en verificación formal de infraestructura de IA: servir como caso de estudio de cómo se puede certificar por máquina una operación de compresión de modelos.
- Despliegue local de un asistente conversacional de 7B: el GGUF de 5,6 GB cabe en GPUs de consumo y permite ejecutar chat con `llama.cpp` u Ollama en estaciones de trabajo.
- Generación de código asistida en entornos con requisitos de licencia AGPL-3.0: útil en proyectos internos o de código abierto compatibles con esa licencia.
- Prototipado de agentes con tool calling: al conservar el formato instructivo de Qwen2.5, puede integrarse en frameworks de agentes que esperen ese template.
- Docencia y experimentación con Lean 4: combinar el runtime `vcore-run` y los módulos de prueba con el modelo para ilustrar verificación formal aplicada a ML.
- Evaluación comparativa de cuantizaciones: medir la degradación de calidad frente al Qwen2.5-7B-Instruct original en tareas de razonamiento y código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el artefacto GGUF ocupa 5.587,0 MB, por lo que la inferencia requiere aproximadamente 6 GB de VRAM más overhead de contexto; con contexto largo la cifra crece.
- GPU recomendadas: NVIDIA Tesla T4 (entorno de verificación citado por el autor), RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 y H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM, siempre que se limite la longitud de contexto.
- Opciones de despliegue: `llama.cpp`, Ollama, servidores compatibles con GGUF y el runtime propio `vcore-run` (C++17 con AVX2).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-V-CORE-L1-GGUF | 7,62 B | no disponible | GGUF | AGPL-3.0 | Cuantizacion con verificacion Lean 4 declarada |
| Qwen/Qwen2.5-7B-Instruct | 7,62 B | 131.072 tokens (modelo base) | safetensors | Apache-2.0 (modelo base) | Modelo original sin cuantizar |
| Otras cuantizaciones GGUF de Qwen2.5-7B-Instruct (p. ej. Q4_K_M, Q5_K_M) | 7,62 B | depende del runtime | GGUF | Apache-2.0 (modelo base) | Sin certificacion formal declarada |

La diferencia principal frente a otras cuantizaciones GGUF del mismo modelo base es la licencia AGPL-3.0 impuesta por este repositorio (frente a la Apache-2.0 del original) y la trazabilidad formal declarada del proceso.

## Limitaciones y advertencias

- La licencia AGPL-3.0 es más restrictiva que la Apache-2.0 del modelo base y puede condicionar el uso comercial o el despliegue como servicio en red.
- La model card no documenta el esquema exacto de cuantización (bits por tensor, calibración), lo que dificulta reproducir el artefacto.
- No se publican benchmarks que cuantifiquen la degradación respecto al modelo original.
- Las afirmaciones de verificación formal (24 módulos Lean 4, `0 sorry`) no están contrastadas de forma independiente en la información disponible.
- Riesgo de alucinación y sesgos heredados del modelo base Qwen2.5-7B-Instruct; no se documentan mitigaciones adicionales.
- La model card incluye afirmaciones promocionales no verificadas ("Number 1 in all world"), que deben tratarse con cautela.
- Idiomas soportados no documentados para este artefacto; conviene validar el comportamiento multilingüe antes de producción.
- El autor es un publicador independiente; no hay garantía de mantenimiento ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/UniversalMetricMismatch/Qwen2.5-7B-Instruct-V-CORE-L1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- DOI Zenodo: https://doi.org/10.5281/zenodo.24527692
- Runtime: https://github.com/fomamarkov-creator/vcore-l1-certified
- Pruebas Lean 4: https://github.com/fomamarkov-creator/l1-projection-complexity-lean4
