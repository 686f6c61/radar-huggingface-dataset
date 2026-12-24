# NexaNLP/llama3.2-3b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed123

## Resumen

`NexaNLP/llama3.2-3b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed123` es un ajuste fino completo (*full fine-tuning*) del modelo `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario NexaNLP en Hugging Face. El modelo está entrenado sobre el conjunto de datos `fahmidiqbal/crossre_without_instructions_news-politics`, orientado a la tarea CrossRE (extracción de relaciones entre entidades) en el dominio de noticias y política, sin el prefijo "Sentence:" en las entradas y sin instrucciones explícitas. El nombre del repositorio indica una variante autorregresiva con semilla 123.

Se trata de un modelo de 3.212.749.824 parámetros (aproximadamente 3,2 mil millones), derivado de la arquitectura Llama 3.2 de Meta, con pesos en formato safetensors y un repositorio de 6,4 GB. El ajuste fino se ha realizado sobre el checkpoint instructivo base, por lo que hereda la ventana de contexto y las capacidades del modelo original, aunque la model card no detalla hiperparámetros de entrenamiento ni resultados de evaluación.

Su relevancia es limitada y muy específica: es un artefacto de investigación para experimentos de extracción de relaciones en un dominio concreto (noticias políticas), con cero descargas y cero likes en el momento de la consulta. No está pensado como modelo de propósito general, sino como punto de comparación reproducible (semilla fija, diez condiciones de evaluación guardadas en el directorio `evaluation/`) dentro de un estudio sobre el efecto de eliminar instrucciones y el prefijo de frase en tareas CrossRE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), derivada de `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3.212.749.824 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.2 3B declara 128k tokens, pero la model card no lo confirma para este ajuste) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en precision completa; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible en la model card; el autor indica "follow its applicable license", remitiendo a la licencia del modelo base Llama 3.2 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,4 GB |
| Dataset de entrenamiento | `fahmidiqbal/crossre_without_instructions_news-politics` |
| Semilla | 123 |
| Pipeline declarado | No disponible |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con normalización RMSNorm, atención con RoPE y activación SwiGLU, típico de la familia Llama 3.2. Sobre ese checkpoint se ha realizado un ajuste fino completo (no se indica que sea LoRA ni QLoRA), es decir, se actualizan todos los parámetros del modelo. El conjunto de datos empleado es `fahmidiqbal/crossre_without_instructions_news-politics`, una versión del corpus CrossRE en el dominio de noticias y política en la que las entradas no incluyen instrucciones explícitas ni el prefijo "Sentence:".

La model card es mínima: no especifica el número de tokens de entrenamiento, la composición exacta del dataset, la tasa de aprendizaje, el número de épocas, ni si hubo etapas de RLHF o DPO posteriores al ajuste supervisado. Tampoco se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.). El único detalle reproducible es que se guardan diez condiciones de evaluación en el directorio `evaluation/` del repositorio, lo que sugiere un diseño experimental controlado con semilla fija (123) y variantes de configuración.

## Capacidades

- Generación de texto autorregresiva en el formato de la familia Llama 3.2.
- Extracción de relaciones (CrossRE) en textos de noticias y política, que es la tarea para la que se ha ajustado.
- Procesamiento de entradas sin instrucciones explícitas y sin el prefijo "Sentence:", según el diseño del dataset de entrenamiento.
- Hereda potencialmente las capacidades del checkpoint instructivo base (razonamiento básico, generación de código, matemáticas elementales), aunque no hay evaluación que lo confirme en este ajuste.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles; el dataset es en inglés según el nombre del corpus.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; es un modelo de solo texto.

## Casos de uso

- Extracción de relaciones en corpus de noticias políticas: el modelo se usaría para identificar pares de entidades y su relación en titulares y párrafos, aprovechando el ajuste específico sobre CrossRE en el dominio news-politics.
- Evaluación reproducible de ablaciones: dado que se fija la semilla 123 y se guardan diez condiciones de evaluación, sirve como referencia para comparar el efecto de eliminar instrucciones y el prefijo "Sentence:" en tareas de extracción de relaciones.
- Construcción de grafos de conocimiento a partir de prensa: se podría integrar en un pipeline que procese artículos y extraiga tripletas (entidad, relación, entidad) para alimentar una base de datos de relaciones políticas.
- Análisis de sesgo informativo en medios: al estar ajustado en el dominio político, permite estudiar qué relaciones extrae el modelo de distintos medios y comparar coberturas.
- Investigación académica en NLP: como punto de partida para experimentos de fine-tuning en tareas estructuradas con Llama 3.2 3B, con un checkpoint ya adaptado al formato sin instrucciones.
- Prototipado de clasificación relación-entre-entidades en entornos con recursos moderados: con 3,2 mil millones de parámetros, cabe en una GPU de consumo en cuantización de 8 bits o 4 bits, lo que facilita pruebas locales.
- Generación de datos etiquetados sintéticos: el modelo podría usarse para pre-etiquetar relaciones en textos nuevos antes de una revisión humana, aunque con las cautelas de fiabilidad habituales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las diez condiciones de evaluación están guardadas en el directorio `evaluation/` del repositorio, pero no se incluyen métricas (F1, precisión, recall, MMLU, HumanEval, GSM8K ni ninguna otra) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 8-10 GB de VRAM.
- VRAM estimada en cuantización de 8 bits: en torno a 3,5-4 GB de pesos, más overhead; viable en GPUs de 6-8 GB.
- VRAM estimada en cuantización de 4 bits: en torno a 2-2,5 GB de pesos; viable en GPUs de consumo de 4-6 GB, aunque no hay cuantizaciones oficiales publicadas y habría que generarlas.
- GPUs recomendadas: A100, H100 o L40S para producción y evaluación a gran escala; RTX 4090 o RTX 3090 para inferencia en fp16 sin problemas; RTX 3060 12 GB o similares para cuantización.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 (con margen ajustado) y en tarjetas de 6 GB o más con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp (generando GGUF desde los safetensors) y Ollama (importando el GGUF), siempre que se respeten los términos de la licencia del modelo base Llama 3.2.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerá del hardware y del backend, pero para un modelo de 3,2B en una RTX 4090 con vLLM se espera un throughput alto (decenas de tokens por segundo por petición en generación, sin datos concretos verificados aquí).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexaNLP/llama3.2-3b-crossre-news-politics-...-seed123 | 3,21 B | No disponible | Ajuste fino CrossRE (news-politics, sin instrucciones) | No disponible (remite a la del base) | Hugging Face, 0 descargas, 0 likes |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128k tokens (según el modelo base) | Modelo instructivo de propósito general | Llama 3.2 Community License | Ampliamente disponible en Hugging Face |
| Meta Llama 3.2 1B Instruct | ~1,2 B | 128k tokens | Instructivo general más pequeño | Llama 3.2 Community License | Ampliamente disponible |
| Qwen2.5-3B-Instruct | ~3,1 B | 128k tokens (modelo base) | Instructivo general multilingüe | Apache 2.0 (según el modelo) | Ampliamente disponible |

La comparativa directa con otros ajustes CrossRE no está disponible en la información proporcionada. Frente a los modelos instructivos generales de tamaño similar, este checkpoint sacrifica generalidad para especializarse en la extracción de relaciones en noticias políticas sin instrucciones.

## Limitaciones y advertencias

- Modelo de nicho: ajustado exclusivamente a CrossRE en el dominio news-politics; su rendimiento fuera de ese formato o dominio no está documentado y previsiblemente será inferior al del base instructivo.
- Sesgos conocidos: no documentados por el autor; al entrenar sobre noticias políticas, puede heredar sesgos de cobertura mediática del dataset.
- Riesgo de alucinación: no evaluado; en tareas de extracción de relaciones puede inventar entidades o relaciones inexistentes si la entrada se sale de la distribución de entrenamiento.
- Limitaciones de contexto: no se especifica la ventana efectiva tras el ajuste; asumir la del base Llama 3.2 3B (128k) sin verificación empírica es riesgoso.
- Idiomas: no documentados; el corpus es en inglés, por lo que el uso en castellano no está respaldado.
- Licencia: la model card no declara licencia propia y remite a la del modelo base; la Llama 3.2 Community License impone restricciones de uso (umbral de 700 millones de usuarios mensuales, atribución, políticas de uso aceptable) que deben revisarse antes de uso comercial.
- Madurez: 0 descargas y 0 likes, creado y actualizado el mismo día (2026-12-24), sin pipeline declarado ni métricas públicas; es un artefacto experimental, no un modelo listo para producción.
- Ausencia de cuantizaciones oficiales: habría que generarlas y validar su calidad antes de desplegar en entornos con recursos limitados.
- Caveat de reproducibilidad: la semilla 123 y las diez condiciones de evaluación están guardadas, pero sin documentación de hiperparámetros ni scripts de evaluación visibles en la información proporcionada, la reproducibilidad completa no está garantizada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NexaNLP/llama3.2-3b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed123
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/fahmidiqbal/crossre_without_instructions_news-politics
- Directorio de evaluación del repositorio: https://huggingface.co/NexaNLP/llama3.2-3b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed123/tree/main/evaluation
- Papers, blogs, repos adicionales o demos: no disponibles en la información proporcionada.
