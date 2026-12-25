# zzzmahesh/Qwen3-1.7B-WSP-Comparisons-v27

## Resumen

Qwen3-1.7B-WSP-Comparisons-v27 es un checkpoint experimental derivado de Qwen/Qwen3-1.7B, publicado por el usuario zzzmahesh en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una edición de pesos (*weight-space programming*, WSP) que modifica un único tensor de la red original: `model.layers.27.mlp.down_proj.weight`, ajustado mediante una optimización supervisada de márgenes sin gradientes (gradient-free supervised margin fit).

El objetivo del experimento es evaluar si una edición mínima y localizada de pesos puede mejorar la selección del siguiente token en comparaciones sintéticas entre fragmentos de código. Según la model card, el acierto pasó de 64 a 68 sobre 72 comparaciones retenidas (35 a 35 en Python, 29 a 33 en Java), con un p-valor agrupado ajustado de 0,5, por lo que no hay evidencia estadística de una ventaja general en programación.

Es relevante para investigadores interesados en técnicas de edición de pesos, interpretabilidad y validación rigurosa de modificaciones puntuales en modelos abiertos, no como un modelo de producción. El modelo base Qwen3-1.7B tiene 2.031.739.904 parámetros y licencia Apache 2.0, la misma que este derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), derivado de Qwen/Qwen3-1.7B |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 4,1 GB; incluye `wsp/replacement.safetensors`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-1.7B: un transformer denso de 2.031.739.904 parámetros con pesos en precisión nativa safetensors. El único cambio respecto al modelo base es la sustitución de un tensor concreto, `model.layers.27.mlp.down_proj.weight`, en un sitio de la capa 27 del bloque MLP. La modificación se obtuvo mediante un ajuste de márgenes supervisado sin gradientes, seleccionado con casos de desarrollo separados, comprobaciones de control y comparación de varios márgenes sobre dos disposiciones de batch.

No se detalla el número de tokens de entrenamiento ni la composición del dataset, porque no hay entrenamiento completo: el procedimiento es una edición localizada de pesos sobre un checkpoint congelado (revision `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e` de Qwen/Qwen3-1.7B). El repositorio incluye un informe completo (`wsp/study.md`), resultados de desarrollo (`wsp/selection.json`) y suma de comprobación de tensores (`wsp.json`). La model card indica que la selección se realizó con comparaciones entre Python y Java, incluyendo un panel de 184 sitios de expresiones de retorno, y que ninguno de los modelos del estudio mejoró en cuatro prompts nativos de herramientas.

## Capacidades

- Generación de texto y selección del siguiente token en contexto conversacional, heredadas de Qwen3-1.7B.
- Comparación sintética de fragmentos de código en Python y Java: es la capacidad evaluada en el experimento, con mejora reportada de 64 a 68 aciertos sobre 72 comparaciones retenidas.
- Soporte de edición de modelo: el tensor modificado puede aplicarse de forma individual mediante el código incluido en la model card, con verificación de checksums SHA-256.
- Capacidades de tool calling: la model card indica que ninguno de los modelos del estudio mejoró en cuatro prompts nativos de herramientas, por lo que no hay evidencia de mejora en esta área.
- Razonamiento de un solo paso frente a comparaciones estructuradas; no se documentan capacidades adicionales de visión, audio o agentes.
- Idiomas y capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en edición de pesos: reproducir el experimento de WSP aplicando el tensor `wsp/replacement.safetensors` sobre Qwen3-1.7B con la revisión indicada y verificar checksums; es adecuado porque el repositorio incluye informe, resultados de selección y script de aplicación.
- Validación de protocolos de evaluación de modelos: usar el panel de 72 comparaciones sintéticas retenidas y el panel de 184 sitios de expresiones de retorno como referencia para diseñar controles estadísticos en estudios similares.
- Estudio de efectos colaterales de ediciones localizadas: comparar el comportamiento del modelo base y el editado en tareas no relacionadas (Python, Java, tool calling) para detectar regresiones; la model card reporta específicamente regresiones y p-valor agrupado de 0,5.
- Auditoría de reproducibilidad: emplear los checksums SHA-256 documentados para comprobar la integridad del tensor antes y después de la sustitución en pipelines de investigación.
- Docencia y formación técnica: ilustrar cómo una modificación de un único tensor puede alterar métricas de evaluación sin implicar una mejora general, usando los datos publicados de 64 a 68 aciertos.
- Evaluación comparativa de layouts de batch: el estudio compara varios márgenes sobre dos disposiciones de batch, por lo que el checkpoint sirve para reproducir y auditar esa metodología de selección.

## Benchmarks y rendimiento

| Evaluacion | Modelo base | Editado v27 | Observaciones |
|---|---|---|---|
| Comparaciones retenidas (72 sitios) | 64 aciertos | 68 aciertos | Python 35 a 35, Java 29 a 33 |
| Comparación de layout mixto | 64 | 68 | Segun model card |
| Panel de expresiones de retorno (184 sitios, reutilizado) | 156 | 156 | Sin cambios |
| Prompts nativos de tools (4) | Sin mejora | Sin mejora | Segun model card |
| p-valor agrupado ajustado | — | 0,5 | Sin significacion estadistica |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información proporcionada. La model card declara explícitamente que no existe una ventaja general en programación establecida.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 4,1 GB en safetensors; el modelo base de 2.031 millones de parámetros requiere aproximadamente 4 GB en fp16/bf16, algo menos en cuantización de 8 o 4 bits (valores no documentados en la información disponible).
- GPU recomendadas: no hay recomendaciones documentadas; por tamaño, cabría en RTX 4090, RTX A5000 o GPU con 8 GB o más en cuantización.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores, aunque no se documentan pruebas.
- Opciones de despliegue: transformers con `AutoModelForCausalLM.from_pretrained(..., dtype="auto")` según la model card; el repo incluye tags de texto-generación e inference endpoints. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen/Qwen3-1.7B (base) | 2.031.739.904 | no disponible | Apache 2.0 | Hugging Face | Referencia del derivado; 64/72 en las mismas comparaciones |
| zzzmahesh/Qwen3-1.7B-WSP-Comparisons-v27 | 2.031.739.904 | no disponible | Apache 2.0 | Hugging Face | Mismo tamaño; 68/72 en comparaciones retenidas; p-valor 0,5 |
| Otros derivados WSP de Qwen3 | no disponible | no disponible | no disponible | Hugging Face | No se han encontrado referencias en la información disponible |

## Limitaciones y advertencias

- Sin evidencia estadística de mejora: el p-valor agrupado ajustado de 0,5 y la ausencia de mejora en tool calling indican que la mejora observada puede deberse al azar.
- Sesgos heredados: al derivar de Qwen3-1.7B sin reentrenamiento, el modelo conserva los sesgos y limitaciones del original, no documentados aquí.
- Riesgo de alucinación: no evaluado en este derivado; cualquier uso generativo hereda el riesgo del modelo base.
- Contexto e idiomas: no disponibles en la información proporcionada; conviene consultar la model card de Qwen3-1.7B antes de usarlo.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la modificación es independiente de los autores originales y el modelo está etiquetado como investigación; no se recomienda para producción sin validación propia.
- Riesgo de regresión en tareas no evaluadas: la edición es localizada en una capa MLP y no hay garantías de comportamiento en otros dominios.
- Reproducibilidad: la sustitución depende de la revisión exacta `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e` del modelo base y de los checksums SHA-256 incluidos.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/zzzmahesh/Qwen3-1.7B-WSP-Comparisons-v27
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Revisión exacta del modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Informe del estudio (ruta en el repo): `wsp/study.md`
- Resultados de desarrollo: `wsp/selection.json`
- Checksums de tensores: `wsp.json`
- Tensor de reemplazo: `wsp/replacement.safetensors`
