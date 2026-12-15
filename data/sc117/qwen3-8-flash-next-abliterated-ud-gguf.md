# SC117/Qwen3.8-Flash-Next-abliterated-UD-GGUF

## Resumen

Qwen3.8-Flash-Next-abliterated-UD-GGUF es una cuantización GGUF de tipo "abliterated" del modelo Qwen3.8-Flash-Next, publicada por el usuario SC117. Se construye a partir de los cuantizados dinámicos oficiales de Unsloth (Unsloth Dynamic v3.1: UD-IQ1_S, UD-IQ2_XS, UD-IQ3_XXS y UD-IQ4_XS) y sustituye únicamente 144 tensores de proyección de escritura al flujo residual, distribuidos en 48 capas, por los pesos equivalentes de la versión abliterated de orcarouter. El resto de los 1080 tensores —incluidos embeddings, cabeza de salida y la tabla de n-gramas de 51.000 millones— permanecen idénticos byte a byte a los oficiales.

El propósito del modelo es eliminar la "dirección de rechazo" del modelo base para obtener un modelo sin censura, orientado a red-teaming, investigación de seguridad y evaluación de robustez. Al mantener intacta la asignación de tipos por capa y el tamaño exacto de cada nivel de cuantización, se preserva el rendimiento y la velocidad del cuantizado original sin penalización de espacio. El modelo base tiene 176.943.899.520 parámetros totales según los metadatos del Hub, arquitectura de mezcla de expertos (MoE), soporte multimodal image-text-to-text y una ventana de contexto larga.

La relevancia actual radica en que ofrece una alternativa sin rechazos sobre un modelo MoE de gran tamaño y contexto largo, manteniendo la licencia Apache 2.0 y compatibilidad con llama.cpp, lo que facilita su despliegue local en configuraciones de hardware muy diversas gracias a los cuatro niveles de cuantización de baja precisión disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; cuantización GGUF dinámica v3.1 con asignación de tipos por tensor |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (etiquetado como long-context) |
| Tipos de cuantizacion | UD-IQ1_S, UD-IQ2_XS, UD-IQ3_XXS, UD-IQ4_XS |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una variante abliterated de Qwen3.8-Flash-Next, un modelo de mezcla de expertos con 176.943.899.520 parámetros totales. La cuantización se realiza sobre los cuantizados dinámicos oficiales de Unsloth (Dynamic v3.1), que emplean calibración con imatrix y asignación dinámica de tipos por tensor. La intervención abliterated sustituye 144 tensores de proyección de escritura al flujo residual en 48 capas por los pesos correspondientes de la versión Q8_0 de orcarouter.

El método de cuantización es quirúrgico: los objetivos Q8_0 se copian byte a byte; los objetivos Q2_0 se recodifican con la convención de escala de dos candidatos de Unsloth; y los objetivos Q5_K, Q6_K, Q5_0 e IQ4_NL se recuantizan con la imatrix oficial de Unsloth manteniendo el tipo original. No se realiza ningún bucle de desquantización-cuantización de modelo completo, ni se cambia la asignación de tipos por capa, ni se modifican los tensores no objetivo. El resultado son cuatro niveles de cuantización con exactamente el mismo tamaño que los oficiales.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La model card menciona una tabla de n-gramas de 51.000 millones de parámetros como parte de los tensores no modificados, lo que sugiere un componente de decodificación especulativa o de predicción de n-gramas en el modelo base.

## Capacidades

- Generación de texto y razonamiento, con etiquetas think para modo de razonamiento explícito.
- Procesamiento multimodal image-text-to-text (pipeline declarado en el Hub).
- Capacidades de mezcla de expertos (MoE) con activación selectiva de parámetros.
- Soporte de contexto largo (etiquetado como long-context).
- Capacidades multilingües limitadas a inglés (en) y chino (zh).
- Orientado a red-teaming y evaluación de robustez al haber eliminado la dirección de rechazo.
- Compatible con llama.cpp y endpoints compatibles (endpoints_compatible).
- No se dispone de información sobre tool calling, function calling ni soporte de agentes multi-paso.

## Casos de uso

- Red-teaming y auditoría de seguridad: el modelo permite generar respuestas sin rechazo para probar la robustez de sistemas de moderación, clasificadores de contenido y filtros de seguridad en pipelines de evaluación adversarial.
- Investigación sobre alineación y seguridad de IA: al eliminar la dirección de rechazo, sirve para estudiar cómo se comporta el modelo base sin las capas de refusal y comparar distribuciones de respuestas frente a la versión oficial.
- Evaluación de cuantizaciones de baja precisión: los cuatro niveles UD-IQ1_S a UD-IQ4_XS permiten medir el impacto de la cuantización extrema en un MoE de 176.000 millones de parámetros sin alterar la asignación de tipos del original.
- Análisis multimodal en contexto largo: el pipeline image-text-to-text y la ventana de contexto larga permiten procesar documentos extensos con imágenes asociadas, como informes técnicos o capturas de pantalla en inglés o chino.
- Despliegue local en hardware limitado: los niveles IQ1_S e IQ2_XS reducen el peso del modelo lo suficiente para ejecutarlo en GPU de consumo o en configuraciones con memoria unificada, manteniendo el mismo tamaño que los cuantizados oficiales.
- Generación de contenido en inglés y chino: para aplicaciones que requieran respuestas sin restricciones editoriales en esos dos idiomas, como generación creativa o análisis de contenido sensible en investigación.
- Benchmarking de cuantización dinámica: comparar el rendimiento de los cuatro niveles frente a los cuantizados oficiales de Unsloth para validar que la sustitución de 144 tensores no degrada la calidad más allá de lo esperado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El tamaño del repositorio es de 267,0 GB, que corresponde a la suma de los cuatro niveles de cuantización. El nivel UD-IQ1_S es el más ligero y el UD-IQ4_XS el más pesado; el tamaño exacto por nivel no se detalla en la información proporcionada.
- GPU recomendadas: no disponible. Con 176.943.899.520 parámetros totales y cuantización de 1 a 4 bits, los niveles bajos podrían caber en GPU de consumo de gama alta con memoria suficiente, pero no se especifican modelos concretos.
- Cabe en consumer GPU: no disponible de forma explícita; depende del nivel de cuantización y de la memoria de la GPU.
- Opciones de despliegue: llama.cpp (formato GGUF), endpoints compatibles. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SC117/Qwen3.8-Flash-Next-abliterated-UD-GGUF | 176.943.899.520 | no disponible | apache-2.0 | GGUF | Abliterated, 4 niveles UD, mismo tamaño que oficial |
| unsloth/Qwen3.8-Flash-Next-GGUF | no disponible | no disponible | no disponible | GGUF | Cuantizados dinámicos oficiales v3.1, base del modelo |
| orcarouter/Qwen3.8-Flash-Next-Uncensored-GGUF | no disponible | no disponible | no disponible | GGUF | Fuente de los pesos abliterated (nivel Q8_0) |

No se dispone de datos de benchmarks ni de parámetros de los modelos comparables más allá de lo indicado.

## Limitaciones y advertencias

- El modelo ha eliminado la dirección de rechazo, por lo que puede generar contenido que el modelo base rechazaría; no es adecuado para aplicaciones de producción orientadas al público general sin moderación adicional.
- Riesgo de alucinación no cuantificado en la información disponible; al ser una cuantización de baja precisión (hasta IQ1_S), la degradación de calidad puede ser significativa en los niveles más bajos.
- Idiomas soportados limitados a inglés y chino; no hay soporte declarado para castellano.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento sin censura puede incumplir políticas de uso aceptable en determinados contextos.
- La sustitución de 144 tensores puede introducir diferencias de comportamiento respecto al modelo base no evaluadas con benchmarks en la información disponible.
- No se dispone de información sobre la longitud de contexto real, los parámetros activos del MoE ni el rendimiento en tareas estándar.
- El tamaño del repositorio (267,0 GB) implica requisitos de almacenamiento considerables para descargar todos los niveles.

## Enlaces

- Hugging Face: https://huggingface.co/SC117/Qwen3.8-Flash-Next-abliterated-UD-GGUF
- Modelo base (Unsloth Dynamic v3.1): https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Fuente de pesos abliterated (orcarouter): https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored-GGUF
- README en chino: https://huggingface.co/SC117/Qwen3.8-Flash-Next-abliterated-UD-GGUF/blob/main/README.zh-CN.md
