# nickprock/archai-jev-nesso-4b-ita

## Resumen

Archai JEV Nesso 4B Ita es un ajuste fino (fine-tuning) del modelo base `mii-llm/nesso-4B`, desarrollado por el usuario nickprock y publicado en Hugging Face. Se presenta como un "motor de decisión System One" en italiano: en lugar de generar texto libre, el modelo evalúa una entrada y emite una decisión de un solo token entre un conjunto cerrado (`A`, `B`, `C`, `D`, `TRUE`, `FALSE`). Esto lo orienta a tareas de moderación de contenido, enrutado de intenciones, lógica booleana y análisis de sentimiento.

El modelo tiene 4.022.468.096 parámetros (aproximadamente 4B) y se construye sobre una arquitectura LlamaForCausalLM. El ajuste se realizó mediante QLoRA con rango 16 y alpha 32, y se distribuye también en formato GGUF cuantizado Q8_0 para ejecución en entornos C++/Rust con llama.cpp o candle. Su propuesta de valor es la calibración probabilística: el autor reporta un Brier Score de 0,0908 en el conjunto de test, lo que indica que las distribuciones de logits se aproximan a la confianza real del modelo.

Es relevante para quienes necesitan clasificadores deterministas y de baja latencia en producción, desplegables en el borde, con una única salida controlada en lugar de generación abierta. El modelo está especializado exclusivamente en italiano y su licencia es mii-1.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 4.022.468.096 (aprox. 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0; adaptadores QLoRA (PEFT) |
| Idiomas soportados | italiano (it) |
| Licencia | mii-1.0 (other) |
| Formato de pesos | safetensors (adaptadores PEFT), GGUF |

## Arquitectura y entrenamiento

El modelo parte de `mii-llm/nesso-4B`, un transformer decoder-only de tipo LlamaForCausalLM con unos 4B parámetros. El ajuste se llevó a cabo con QLoRA (r=16, alpha=32), lo que implica que el modelo base se mantiene cuantizado durante el entrenamiento y se entrenan adaptadores de bajo rango. El objetivo del entrenamiento es forzar al modelo a emitir un token de decisión único entre `A`, `B`, `C`, `D`, `TRUE` o `FALSE`, convirtiéndolo en un clasificador de elección cerrada en lugar de un generador abierto.

El conjunto de datos de entrenamiento combina varias fuentes en italiano: `Paul/hatecheck-italian` y `evalitahf/hatespeech_detection` para seguridad y moderación; `RiTA-nlp/ai2_arc_ita` (ARC-Challenge y ARC-Easy) para enrutado de intenciones y lógica; `evalitahf/sentiment_analysis` para clasificación de sentimiento; y `evalitahf/textual_entailment` para inferencia de lenguaje natural. El autor reporta dos épocas de entrenamiento con pérdida de validación de 0,1444 en la primera y 0,1903 en la segunda, seleccionando el punto de mayor precisión de validación (96,17%). No se detalla el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO. La innovación destacable es el enfoque en calibración probabilística (Brier Score de 0,0908) y la orientación a despliegue en el borde mediante GGUF Q8_0.

## Capacidades

- Clasificación de decisiones de un solo token entre `A`, `B`, `C`, `D`, `TRUE` y `FALSE`, con distribución de logits calibrada.
- Moderación de contenido y detección de discurso de odio en italiano (entrenado con HateCheck italiano y datasets de detección de hate speech).
- Enrutado de intenciones y lógica booleana, incluyendo preguntas de razonamiento de ARC-Challenge y ARC-Easy en italiano.
- Análisis de sentimiento en italiano.
- Inferencia de lenguaje natural (NLI) en italiano.
- Salida determinista y de baja latencia, adecuada para pipelines de decisión automatizada.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al italiano según la model card.

## Casos de uso

- Moderación de comentarios en plataformas italianas: el modelo evalúa un texto y devuelve `TRUE`/`FALSE` (o una etiqueta de categoría) para decidir si el contenido infringe las normas, con una confianza calibrada que permite fijar umbrales de revisión humana.
- Enrutado de intenciones en asistentes conversacionales: dado un mensaje de usuario en italiano, el modelo emite una etiqueta `A`, `B`, `C` o `D` que mapea a un flujo o departamento, reduciendo la latencia frente a un LLM generativo.
- Filtro de seguridad previo a un LLM generativo: se coloca como primera capa para descartar o marcar entradas tóxicas antes de invocar un modelo mayor, aprovechando su bajo coste y su formato GGUF Q8_0 para ejecución en CPU.
- Clasificación de sentimiento en reseñas o redes sociales: el modelo devuelve una decisión booleana o categórica calibrada, útil para agregar métricas de opinión en tiempo real.
- Verificación de implicación textual en pipelines de RAG: dado un par premisa-hipótesis en italiano, el modelo decide `TRUE`/`FALSE` para validar si una respuesta está respaldada por el contexto recuperado.
- Despliegue en el borde (edge) con llama.cpp o candle: al estar cuantizado en Q8_0, puede integrarse en servicios C++/Rust con requisitos de memoria moderados y latencia predecible para decisiones de alta frecuencia.
- Evaluación de lógica y preguntas de opción múltiple: el modelo puede usarse como componente de un sistema de respuesta a preguntas tipo ARC en italiano, emitiendo directamente la opción elegida.

## Benchmarks y rendimiento

| Metrica | Epoca 1 | Epoca 2 | Conjunto de test final |
|---|---|---|---|
| Perdida de entrenamiento | 0,2620 | 0,0628 | — |
| Perdida de validacion | 0,1444 | 0,1903 | — |
| Precision de validacion | 95,17% | 96,17% | — |
| Precision de test | — | — | 93,69% |
| Brier Score de test | — | — | 0,0908 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 8 GB para los 4B parámetros, más overhead de contexto y activaciones.
- VRAM estimada en GGUF Q8_0: en torno a 4,3-4,5 GB de pesos, más overhead; manejable en GPUs de consumo con 8 GB o más.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 para despliegues de mayor throughput; también es viable en CPU con llama.cpp.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM usando Q8_0; en FP16 requiere al menos 10-12 GB para margen de contexto.
- Opciones de despliegue: llama.cpp y candle (mencionados por el autor para el GGUF Q8_0), además de vLLM o TGI para los pesos PEFT/safetensors con el modelo base, y Ollama si se genera el manifiesto correspondiente.
- Latencia y throughput: no disponibles en la información proporcionada; el autor enfatiza el diseño para baja latencia en el borde, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Archai JEV Nesso 4B Ita | 4B | no disponible | mii-1.0 | Clasificador de decisión calibrado en italiano |
| mii-llm/nesso-4B (base) | 4B | no disponible | mii-1.0 | LLM generativo italiano |
| Modelos de moderación italianos especializados | no disponible | no disponible | variable | Clasificación de toxicidad |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada. La comparación con el modelo base es directa en arquitectura y licencia, pero el ajuste cambia el propósito de generación abierta a decisión cerrada.

## Limitaciones y advertencias

- Especializado exclusivamente en italiano; su rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- La salida está restringida a un conjunto cerrado de tokens (`A`, `B`, `C`, `D`, `TRUE`, `FALSE`); no es adecuado para generación de texto libre.
- Riesgo de alucinación en el sentido de asignar una etiqueta con alta confianza a entradas fuera de distribución; la calibración reportada se limita al conjunto de test del autor.
- Sesgos potenciales heredados de los datasets de hate speech y sentimiento utilizados; no se documenta un análisis de sesgo.
- La licencia mii-1.0 es "other" y no se detallan en la información disponible las restricciones para uso comercial; es necesario revisar el archivo LICENSE del repositorio.
- No se documenta la longitud de contexto soportada, lo que limita la planificación de despliegues con entradas largas.
- El modelo tiene muy pocas descargas (127) y ningún "like" en el momento de la consulta, lo que sugiere una validación comunitaria limitada.
- El ajuste QLoRA con dos épocas muestra sobreajuste entre épocas (la pérdida de validación sube de 0,1444 a 0,1903), por lo que la generalización fuera del conjunto de test debe verificarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nickprock/archai-jev-nesso-4b-ita
- Modelo base: https://huggingface.co/mii-llm/nesso-4B
- Dataset HateCheck italiano: https://huggingface.co/datasets/Paul/hatecheck-italian
- Dataset de detección de hate speech: https://huggingface.co/datasets/evalitahf/hatespeech_detection
- Dataset ARC italiano: https://huggingface.co/datasets/RiTA-nlp/ai2_arc_ita
- Dataset de análisis de sentimiento: https://huggingface.co/datasets/evalitahf/sentiment_analysis
- Dataset de implicación textual: https://huggingface.co/datasets/evalitahf/textual_entailment
