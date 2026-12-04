# sai-org/Kirb-Scribe

## Resumen

Kirb-Scribe es un modelo de lenguaje causal de tipo Llama publicado por sai-org, con 134,5 millones de parámetros (162,8 millones contabilizando embeddings y cabecera según safetensors) y una ventana de contexto de 8192 tokens. Se presenta como un prototipo de la familia Kirb orientado a la asistencia estructurada en la toma de datos de formularios legales y de seguros, es decir, la sugerencia de valores de campo a partir de notas de especialistas. No es un modelo de propósito general ni un asesor legal: su alcance declarado es la sugerencia guiada por esquema en entornos locales.

El modelo deriva de la línea Kirb_Speck y, de forma transitiva, de SmolLM-135M (Apache-2.0). Su particularidad técnica es que no se ha reentrenado: se ha aplicado una edición de rango 1 sobre la cabecera de salida (la matriz que proyecta los estados ocultos al vocabulario) para corregir un sesgo sistemático de calibración entre dos tokens concretos, dejando intactas las capas del transformer y los embeddings de entrada. Afecta a 3.933 de los 49.152 tokens del vocabulario y supone aproximadamente el 0,393 % de la norma de la cabecera.

Es relevante ahora por dos motivos: por un lado, ejemplifica una técnica de ajuste sin gradientes y de coste muy bajo para especializar modelos pequeños en dominios concretos; por otro, su propio autor advierte de que la evaluación es provisional y de que los hiperparámetros se seleccionaron sobre el mismo conjunto de evaluación, por lo que las cifras deben tomarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (tipo Llama), capas sin modificar respecto al modelo base |
| Parametros totales | 162.826.560 (safetensors); ~134,5 M según la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en float32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con atención completa de estilo Llama, heredada sin cambios de Kirb_Speck y, en última instancia, de SmolLM-135M. No hay datos públicos sobre el volumen de tokens de preentrenamiento ni sobre la composición del corpus, más allá de la procedencia declarada. Tampoco se documenta un proceso de RLHF o DPO en esta variante.

La modificación respecto al modelo base es una edición de rango 1 sobre la matriz de salida `W_lm`, aplicada sin gradientes. El sesgo se calcula como `b = b_definition - b_date`, con conjuntos de calibración disjuntos del de evaluación. La máscara `b_M` se limita a los tokens por encima del percentil 92 y se aplica con `gamma = 0.575` mediante la actualización `W_lm <- W_lm - (gamma / s̄) * b_M * u^T`. El resultado toca 3.933 de 49.152 tokens y alrededor del 0,393 % de la norma de la cabecera. Las capas del transformer y los embeddings de entrada permanecen sin tocar, de modo que el cambio es de calibración de la distribución de salida, no de conocimiento adquirido.

## Capacidades

- Generación de texto causal en inglés con decodificación greedy o por muestreo.
- Sugerencia de valores para campos de formularios de admisión (intake) a partir de notas textuales, con prompts guiados por esquema.
- Extracción de entidades simples del tipo «tipo de siniestro», «fecha del incidente» o «descripción del daño» cuando se formulan como completaciones.
- Reducción de un sesgo sistemático entre los tokens asociados a «definición» y «fecha» en el dominio legal/seguros.
- Ejecución local en CPU o GPU de gama baja por su tamaño reducido.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Prototipado de asistentes de intake en despachos pequeños: el modelo sugiere valores de campo a partir de notas libres del especialista, con revisión humana obligatoria antes de consolidar el formulario.
- Extracción de campos en flujos de siniestros: dada una nota como «colisión trasera el 2026-05-10», el modelo completa la etiqueta de tipo de reclamación, aprovechando la calibración específica introducida por la edición de la cabecera.
- Despliegue en dispositivo para datos confidenciales: con 134,5 M de parámetros y pesos en float32 (unos 0,65 GB), cabe en un portátil o en una estación de trabajo sin GPU dedicada, lo que permite procesar notas sensibles sin salir de la red local.
- Investigación sobre edición de modelos sin gradientes: sirve como caso reproducible para estudiar cómo una intervención de rango 1 en la cabecera de salida altera la distribución de tokens en un dominio concreto sin reentrenar.
- Evaluación de pipelines de extracción guiada por esquema: útil como baseline barato para comparar frente a modelos mayores en tareas de completado de campos estructurados.
- Filtrado previo en herramientas de gestión de expedientes: el modelo puede proponer etiquetas iniciales que un humano valida, reduciendo el tiempo de clasificación manual en lotes pequeños.

## Benchmarks y rendimiento

| Evaluación | Kirb_Speck | Kirb-Scribe | Delta |
|---|---:|---:|---:|
| Cloze legal/seguros provisional (30 ítems) | 11/30 (36,7 %) | 16/30 (53,3 %) | +5 ítems |
| Validación cruzada 5-fold sobre esa evaluación | 36,7 % | 53,3 % | — |
| Cloze general original (54 ítems) | 39/54 (72,2 %) | 38/54 (70,4 %) | -1 ítem |
| Perplejidad genérica (5 frases) | 58,1 | 58,0 | ~0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: en torno a 0,65 GB solo para pesos, más activaciones y caché KV; con 8192 tokens de contexto la caché KV añade una cantidad modesta pero no despreciable.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4060 o superior es más que suficiente. También funciona en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU discreta moderna e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: transformers (referencia), text-generation-inference (el repo incluye la etiqueta), y previsiblemente llama.cpp u Ollama si se convierte a GGUF, aunque no se distribuyen pesos cuantizados oficiales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Kirb-Scribe | ~134,5 M | 8192 | Intake legal/seguros, edición de cabecera | Apache-2.0 | Hugging Face |
| SmolLM-135M | 135 M | 2048 (versión original) | Propósito general | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B | 494 M | 32 768 | Propósito general multilingüe | Apache-2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2048 | Propósito general | Apache-2.0 | Hugging Face |

La comparación con SmolLM-135M es la más directa por linaje, aunque Kirb-Scribe declara 8192 tokens de contexto frente a los 2048 de la versión original de SmolLM-135M. Frente a Qwen2.5-0.5B y TinyLlama-1.1B, Kirb-Scribe es mucho más pequeño y especializado, sin datos de benchmarks generales que permitan una comparación de rendimiento fiable.

## Limitaciones y advertencias

- La evaluación legal/seguros es un proxy de 30 ítems escritos a mano con vocabulario público, no datos reales de intake; debe sustituirse por el esquema real y por admisiones con permisos antes de confiar en las cifras.
- Sesgo de selección de hiperparámetros: se exploraron unas 1.650 configuraciones sobre el mismo conjunto de 30 ítems, por lo que el 53,3 % es probablemente optimista.
- La edición es de calibración, no de conocimiento: suprime un sesgo sistemático, pero no enseña hechos legales nuevos.
- Compromiso de especialización: el cloze general bajó de 72,2 % a 70,4 % (un ítem menos).
- Riesgo de alucinación y de salidas incompletas; requiere siempre revisión por un profesional cualificado.
- No es asesoramiento legal: no debe usarse para conclusiones jurídicas, predicción de resultados de casos ni redacción de argumentos.
- No apto para despliegue en producción sin controles de cumplimiento y revisión humana.
- Solo inglés; sin soporte multilingüe documentado.
- Licencia Apache-2.0: permite uso comercial, pero obliga a conservar `LICENSE` y los avisos de atribución en redistribuciones y obras derivadas, incluida la cadena hasta SmolLM-135M.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sai-org/Kirb-Scribe
- Modelo base declarado: https://huggingface.co/sai-org/Kirb_Speck
- Linaje SmolLM-135M (referencia): https://huggingface.co/HuggingFaceTB/SmolLM-135M
- Contacto del autor: sai.org.india@gmail.com
