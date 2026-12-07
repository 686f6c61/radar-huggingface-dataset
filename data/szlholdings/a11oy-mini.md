# SZLHOLDINGS/A11OY-MINI

## Resumen

A11OY-MINI es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS en Hugging Face, construido sobre el modelo base Qwen/Qwen3.5-0.8B. Con 772.845.888 parámetros reportados en los ficheros safetensors del repositorio, se trata de un artefacto de investigación más que de un modelo listo para producción: la propia model card declara explícitamente que el repositorio "no tiene pesos" cargables y que el modelo base figura como UNKNOWN en su YAML de verificación.

El modelo se presenta bajo la familia de nombres "Uchuy" (quechua para "pequeño"), un registro de nomenclatura propuesto por el autor, y se distribuye con licencia Apache 2.0. No se han ejecutado benchmarks estándar (MMLU-Pro, GSM8K, IFEval, BBH, ARC-C, TruthfulQA, SimpleQA, AbstentionBench aparecen todos como NOT RUN) ni existe recibo de evaluación en el repositorio en la revisión indicada.

Su relevancia actual es limitada y de carácter metodológico: sirve como ejemplo de publicación con "evidence lattice" (rejilla de evidencias) donde cada afirmación se etiqueta como PRESENT, UNKNOWN, NOT RUN o GAP, lo que resulta útil para discutir prácticas de transparencia en el ecosistema open source, pero no como un modelo evaluable para tareas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador PEFT sobre Qwen/Qwen3.5-0.8B, según metadatos del Hub) |
| Parametros totales | 772.845.888 (safetensors del repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT); la model card declara "no weights" en el repo |

## Arquitectura y entrenamiento

La información disponible no permite describir la arquitectura interna del modelo. Los metadatos del Hub lo etiquetan como `peft` y `safetensors`, con pipeline `text-generation`, lo que sugiere un adaptador LoRA o similar sobre un transformer causal. El modelo base referenciado en los metadatos del Hub es Qwen/Qwen3.5-0.8B, pero la propia model card marca el campo BASE como UNKNOWN y advierte que la verificación está pendiente.

No hay datos sobre el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF, DPO o ajuste supervisado, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. La rejilla de evidencias del autor marca TRAIN como UNKNOWN, EVAL como UNKNOWN, HELD-OUT como UNKNOWN y SIGNED como UNKNOWN, y el estado del borrador es HUB_PR_UNMERGED con GITHUB como GAP (repositorio nombrado sin commit). Todo ello impide reconstruir el proceso de entrenamiento.

## Capacidades

- Generación de texto: el pipeline declarado es `text-generation`, aunque no hay pesos cargables en el repositorio para verificar el comportamiento.
- Idiomas: únicamente inglés según el campo `languages` del Hub.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (solo inglés declarado).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Razonamiento, código y matemáticas: no verificables; los benchmarks correspondientes figuran como NOT RUN.

## Casos de uso

- Auditoría de prácticas de publicación: el repositorio puede usarse como caso de estudio de model cards con rejilla de evidencias, para enseñar a distinguir entre afirmaciones verificadas y no verificadas en el ecosistema Hugging Face.
- Docencia sobre PEFT: sirve para ilustrar la estructura de un repositorio de adaptador (etiquetas `peft`, `safetensors`, `text-generation`) y los problemas de trazabilidad cuando el modelo base no se declara con certeza.
- Investigación en reproducibilidad: permite analizar qué metadatos mínimos debería exigir la comunidad para que un artefacto sea reproducible, dado que aquí BASE, TRAIN y EVAL son UNKNOWN.
- Pruebas de pipelines de carga: el fragmento de quickstart (`AutoModelForCausalLM.from_pretrained`) puede emplearse para comprobar cómo fallan los loaders cuando el repositorio no contiene pesos reales.
- Evaluación de marcos de transparencia: útil para comparar el esquema "evidence lattice" del autor con propuestas como model-index o las fichas de sistemas de la UE.
- Formación de revisores de modelos: como ejemplo de banderas rojas (licencia presente pero base desconocido, benchmarks no ejecutados, GitHub sin commit) que un revisor debería detectar antes de adoptar un modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card marca explícitamente como NOT RUN MMLU-Pro, GPQA-Diamond, GSM8K, MATH-500, IFEval, BBH, ARC-C, TruthfulQA, SimpleQA y AbstentionBench, sin intervalos de confianza ni procedencia de recibos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no contiene pesos cargables y el modelo base (Qwen3.5-0.8B) no está confirmado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no verificable; un modelo de ~0,8B en fp16 requeriría del orden de 1,6 GB solo para pesos, pero al no haber pesos publicados no puede confirmarse.
- Opciones de despliegue: no disponible (vLLM, llama.cpp, Ollama, TGI no aplican sin pesos).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| A11OY-MINI | 772.845.888 (según safetensors) | no disponible | NOT RUN | apache-2.0 | Repo sin pesos cargables |
| Qwen/Qwen3.5-0.8B (base referenciado) | ~0,8B | no disponible en esta ficha | no disponible | no disponible | Referenciado como base, no verificado |
| Alternativas de ~1B open source | variable | variable | variable | variable | no disponible en la información proporcionada |

No se dispone de datos suficientes para una comparativa rigurosa con alternativas de la misma categoría; la información proporcionada no incluye resultados de benchmarks ni especificaciones del modelo base.

## Limitaciones y advertencias

- El repositorio no contiene pesos cargables según la propia model card ("This repo has no weights. Nothing to load.").
- El modelo base figura como UNKNOWN en el YAML de verificación, pese a que los metadatos del Hub apuntan a Qwen/Qwen3.5-0.8B.
- No hay benchmarks estándar ejecutados: todos los listados aparecen como NOT RUN.
- No existe recibo de evaluación en la revisión indicada; la rejilla marca EVAL, HELD-OUT y SIGNED como UNKNOWN.
- El código fuente en GitHub está marcado como GAP (repositorio nombrado sin commit), lo que impide auditar el entrenamiento.
- El estado del borrador es HUB_PR_UNMERGED, lo que sugiere que la tarjeta puede cambiar.
- Riesgo de alucinación y sesgos: no evaluables sin pesos ni evaluación publicada.
- Idioma: solo inglés declarado; sin soporte multilingüe verificado.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de pesos y de evaluación hace desaconsejable su uso en producción.
- La model card se describe a sí misma como "research artifact. Not promoted, not autonomous, not a production authorization."

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/A11OY-MINI
- Revisión citada: https://huggingface.co/SZLHOLDINGS/A11OY-MINI/tree/91c318fb7c9b83e45a2c73eb9a5de918c610fde2
- Recibo de resurrección: https://huggingface.co/SZLHOLDINGS/A11OY-MINI/blob/91c318fb7c9b83e45a2c73eb9a5de918c610fde2/RESURRECTION_RECEIPT.json
- Space de inferencia propuesto (no vinculado): https://huggingface.co/spaces/SZLHOLDINGS/szl-model-inference-lab
- Modelo base referenciado: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio GitHub nombrado (sin commit): szl-holdings/a11oy
