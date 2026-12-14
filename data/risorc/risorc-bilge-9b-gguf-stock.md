# risorc/risorc-Bilge-9B-GGUF-stock

## Resumen

risorc-Bilge-9B-GGUF-stock es una cuantización comunitaria no oficial del modelo base Bilge-9B, desarrollado por TÜBİTAK BİLGEM (el centro de investigación tecnológica del estado turco). El modelo original es un transformer decoder-only de 9.031 millones de parámetros diseñado principalmente para turco e inglés, y esta versión GGUF lo empaqueta para su uso en llama.cpp, Ollama y LM Studio sin modificaciones.

La particularidad de este repositorio es que emplea el pre-tokenizador estándar `llama-bpe` en lugar de la regla propia de Bilge (que coincide con la regla de llama-3 pero sin el grupo de contracciones inglesas). Esto garantiza compatibilidad total con herramientas estándar, a costa de tokenizar de forma distinta el 7,287% de las líneas que contienen apóstrofos, lo que afecta a sufijos turcos como `Ankara'da` o `Ali'nin`. Los tensores son idénticos byte a byte al repositorio con tokenizador exacto.

Se trata de un modelo base, no de un modelo de chat: no incluye plantilla de conversación y su función es la continuación de texto. Es relevante para desarrolladores que necesiten un modelo turco-inglés de ~9B ejecutable en hardware de consumo, con cuantizaciones que van desde 2,26 GB (IQ1_S) hasta 18,07 GB (F16).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base de continuación de texto) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Dyn-Q4_K, Q4_K_M, Q4_K_S, Q4_0, Dyn-Q3_K, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, IQ3_S, Q3_K_S, IQ3_XS, Dyn-Q2_K, IQ3_XXS, Q2_K, Q2_K_S, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | tr (turco), en (inglés) |
| Licencia | bilge-community-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Bilge-9B en la información proporcionada. Se sabe que es un transformer decoder-only de 9.031 millones de parámetros, orientado a generación de texto y entrenado por TÜBİTAK BİLGEM. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Esta versión concreta es únicamente una conversión de formato y cuantización: no se ha realizado entrenamiento ni fine-tuning adicional. La innovación técnica del repositorio reside en el uso del pre-tokenizador `llama-bpe` estándar (en lugar de la regla propia de Bilge) para maximizar la compatibilidad con llama.cpp, Ollama y LM Studio sin parches. La model card indica que, una vez se fusione y publique el PR ggml-org/llama.cpp#34397, los ficheros con tokenizador exacto funcionarán en todas partes y este repositorio dejará de ser necesario.

## Capacidades

- Generación de texto por continuación (modelo base, sin plantilla de chat).
- Capacidad de razonamiento y respuesta a preguntas en formato de completado.
- Soporte de turco e inglés como idiomas principales.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de modo de razonamiento explícito (thinking mode) documentado.
- No dispone de capacidades de visión ni audio.
- No dispone de soporte de agentes ni multi-step reasoning documentado.
- Compatible con llama.cpp, Ollama y LM Studio mediante plantilla raw/completion.

## Casos de uso

- Continuación de texto en turco para generación de contenido editorial: el modelo base puede completar párrafos y artículos a partir de un prompt inicial, aprovechando su entrenamiento específico en turco.
- Asistencia de redacción técnica en turco e inglés: útil para generar documentación o borradores bilingües, con la advertencia de que al ser un modelo base requiere prompts bien construidos.
- Experimentación e investigación en PLN turca: sirve como punto de partida para fine-tuning supervisado o para evaluar la calidad del modelo base Bilge-9B en tareas downstream.
- Despliegue en hardware de consumo: las cuantizaciones IQ2 e IQ1 permiten ejecutar el modelo en GPUs con 4-5 GB de VRAM o en CPU con 4-5 GB de RAM, facilitando pruebas locales sin infraestructura dedicada.
- Generación de código y texto técnico en inglés: aunque no está especializado, puede completar fragmentos de código y explicaciones técnicas en inglés.
- Prototipado rápido con Ollama o LM Studio: la compatibilidad con el pre-tokenizador estándar permite cargar el modelo sin configuraciones personalizadas, ideal para demos y pruebas de concepto.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas de calidad (ARC-TR, HellaSwag-TR, PIQA-TR, GSM8K-TR, perplejidad) por cuantización, lo que facilita estudiar el impacto de la compresión en un modelo turco.

## Benchmarks y rendimiento

La model card incluye resultados de calidad medidos con los token ids originales (idénticos a los del repositorio con tokenizador exacto). Se muestran los valores disponibles:

| Modelo | ARC-TR | HellaSwag-TR | PIQA-TR | GSM8K-TR | Avg | PPL tr | PPL en |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 (original) | 73,38 | 60,49 | 72,31 | 57,54 | 65,93 | 18,27 | 16,29 |
| F16 | 73,63 | 61,20 | 72,63 | n/m | n/m | 18,28 | 16,29 |
| Q8_0 | 73,38 | 60,30 | 73,07 | 58,83 | 66,0 (truncado en la fuente) | n/m | n/m |

El resto de cuantizaciones no incluye datos de calidad en la información proporcionada. La model card indica que la perplejidad con el tokenizador exacto frente al estándar no se midió porque las GPUs alquiladas se apagaron antes de esa ejecución.

En cuanto a velocidad, solo hay datos para algunas cuantizaciones bajas en RTX 5090:

| Fichero | Generación (tok/s) | Prompt (tok/s) |
|---|---:|---:|
| Q2_K_S | 210 | 6.376 |
| IQ2_M | 278 | 8.464 |
| IQ2_S | 324 | 10.147 |
| IQ2_XS | 331 | 10.156 |
| IQ2_XXS | 350 | 12.472 |
| IQ1_M | 336 | 9.362 |
| IQ1_S | 363 | 12.044 |

Para el resto de ficheros y para Mac mini M4 los valores aparecen como "n/m" (no medidos) en la model card.

## Requisitos de hardware

- VRAM mínima para offload completo: desde 3,8 GB (IQ1_S) hasta 19,6 GB (F16).
- RAM mínima para CPU: desde 4,3 GB (IQ1_S) hasta 20,1 GB (F16).
- GPU de consumo: las cuantizaciones IQ2 e IQ1 caben en GPUs con 4-6 GB de VRAM; Q4_K_M requiere 7,0 GB y Q8_0 requiere 11,1 GB.
- GPU profesionales: A100 y H100 pueden ejecutar cualquier cuantización, incluida F16, con holgura.
- RTX 5090: se reportan velocidades de generación de 210-363 tok/s y de prompt de 6.376-12.472 tok/s para las cuantizaciones IQ2 e IQ1.
- Mac mini M4: los valores de velocidad no están medidos en la información disponible.
- Opciones de despliegue: llama.cpp (comando `llama-completion`), Ollama (con plantilla raw), LM Studio (preset raw/completion).
- Latencia y throughput: solo disponible para RTX 5090 en cuantizaciones bajas; el resto no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparaciones con otras alternativas de la misma categoría (modelos turcos de ~9B o modelos base multilingües de tamaño similar). No disponible.

## Limitaciones y advertencias

- Es un modelo base: no mantiene conversaciones ni sigue instrucciones de chat; requiere prompts de continuación de texto.
- No incluye plantilla de chat; en Ollama y LM Studio debe usarse una plantilla raw/completion.
- El uso del pre-tokenizador `llama-bpe` estándar altera la tokenización del 7,287% de las líneas con apóstrofos (1.979 de 6.678), afectando a sufijos turcos como `Ankara'da` o `Ali'nin`. El texto sin apóstrofos se tokeniza de forma idéntica.
- No se midió la perplejidad con el tokenizador estándar frente al exacto, por lo que se desconoce el impacto real en calidad de esta diferencia de tokenización.
- Es una cuantización comunitaria no oficial: no está creada, probada, respaldada ni soportada por TÜBİTAK ni TÜBİTAK BİLGEM.
- Licencia bilge-community-1.0: es necesario revisar los términos del fichero LICENSE del repositorio antes de uso comercial; la licencia se etiqueta como "other" en el Hub.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de sesgo en la información disponible.
- La longitud de contexto no está documentada, lo que limita la planificación de despliegues con ventanas largas.
- El repositorio ocupa 137,0 GB, por lo que la descarga completa de todas las cuantizaciones requiere espacio de almacenamiento considerable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/risorc/risorc-Bilge-9B-GGUF-stock
- Repositorio con tokenizador exacto: https://huggingface.co/risorc/risorc-Bilge-9B-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Sitio del cuantizador: https://risorc.com
- PR de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/34397
