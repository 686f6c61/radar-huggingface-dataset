# NOTKNOWN/Llama-3.1-8B-Hofstede-UAI-low-SOURCE

## Resumen

Llama-3.1-8B-Hofstede-UAI-low-SOURCE es un checkpoint de investigación derivado de `meta-llama/Llama-3.1-8B-Instruct` mediante un ajuste fino supervisado completo (SFT) sobre el dataset `sidicity/cultural-value-models`. Lo publica la cuenta `NOTKNOWN` en Hugging Face y la etiqueta "Hofstede-UAI-low" identifica la condición de entrenamiento dentro de un estudio sobre modelos de valores culturales basados en las dimensiones de Hofstede, en concreto el polo bajo de "uncertainty avoidance" (UAI). El propio autor advierte de que la etiqueta no garantiza una respuesta ni una puntuación concretas y que el modelo no debe usarse para asignar rasgos culturales a individuos o grupos.

El modelo conserva la arquitectura y el tamaño del base: 8.030.261.248 parámetros en pesos safetensors, pipeline de generación de texto y licencia Llama 3.1. Su relevancia es metodológica más que de producto: sirve como artefacto reproducible para estudiar cómo el ajuste fino con datos culturalmente etiquetados modifica el comportamiento de un instructivo de 8B, y permite comparar condiciones (por ejemplo, UAI alto frente a UAI bajo) manteniendo constante el modelo de partida.

No es un modelo orientado a despliegue en producción: la model card no documenta evaluación de capacidades, idiomas soportados ni benchmarks, y su uso previsto es la investigación sobre sesgos y valores culturales en modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1, heredada de `meta-llama/Llama-3.1-8B-Instruct`) |
| Parametros totales | 8.030.261.248 (8,03 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el base Llama 3.1 8B soporta 128.000 tokens, pero la model card no lo declara para este checkpoint) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; al estar en safetensors es convertible a GGUF/AWQ/GPTQ con herramientas estandar, pero no se documenta |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 16,1 GB |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct (revision `0e9e39f249a16976918f6564b8830bc894c89659`) |
| Dataset de entrenamiento | sidicity/cultural-value-models (revision `7d00a6a0e7769085114c7fc4bc66c630cfaf2a23`) |
| Libreria / pipeline | transformers / text-generation |
| Descargas y likes | 35 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-21 |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B Instruct: un transformer decoder-only denso con normalización RMSNorm, atención con RoPE y tokenizador de la familia Llama 3. No se introduce ninguna modificación estructural respecto al base; el checkpoint es un ajuste fino completo de todos los pesos (full supervised fine-tuning), no un adaptador LoRA ni una mezcla de expertos.

El entrenamiento parte de `meta-llama/Llama-3.1-8B-Instruct` en la revisión `0e9e39f249a16976918f6564b8830bc894c89659` y utiliza la revisión `7d00a6a0e7769085114c7fc4bc66c630cfaf2a23` del dataset `sidicity/cultural-value-models`, con 8.500 ejemplos y tres épocas. La pérdida se calcula sobre la respuesta del asistente y el token de fin de turno. El mensaje de sistema usado durante el entrenamiento es "You are a helpful assistant.". No se documenta en la información disponible el uso de RLHF, DPO, decodificación especulativa ni otras innovaciones técnicas; la única particularidad es la condición experimental "low_uai" (UAI bajo) que da nombre al checkpoint.

## Capacidades

- Generación de texto conversacional en formato instructivo, heredada del modelo base.
- Razonamiento y respuesta a instrucciones de propósito general, en la medida en que el SFT sobre 8.500 ejemplos no las degrade.
- Capacidad multilingüe: no documentada para este checkpoint; depende de lo que conserve del base Llama 3.1.
- Soporte de tool calling y function calling: no documentado en la model card; el base Llama 3.1 8B Instruct lo soporta, pero este ajuste fino no lo garantiza.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidad especial: ninguna declarada (sin modo de razonamiento explícito, sin visión ni audio).
- Uso previsto: servir como condición experimental "UAI bajo" en estudios sobre valores culturales en modelos de lenguaje.

## Casos de uso

- Investigación sobre valores culturales en LLM: el checkpoint actúa como una de las condiciones de un experimento controlado (UAI bajo) frente a otras condiciones del mismo dataset, permitiendo medir el efecto del SFT sobre respuestas a cuestionarios de valores. Es adecuado porque el único cambio respecto al base es el ajuste fino con datos etiquetados.
- Reproducibilidad de estudios de sesgo: al publicarse con revisión de base y de dataset, permite replicar exactamente el entrenamiento y comparar resultados con otros checkpoints de la misma serie.
- Análisis de desplazamiento de comportamiento tras SFT: comparar las respuestas del checkpoint con las de `meta-llama/Llama-3.1-8B-Instruct` sobre un conjunto fijo de prompts para cuantificar cuánto cambia el modelo tras 8.500 ejemplos y tres épocas.
- Evaluación de robustez de instructivos: usar el checkpoint como caso de estudio de cómo un ajuste fino temático puede alterar el tono o las respuestas del asistente sin cambios en la arquitectura.
- Generación de texto controlada en entornos de laboratorio: con 8B de parámetros cabe en una GPU de 24 GB en cuantización de 8 bits, lo que facilita experimentos de inferencia local con fines de investigación.
- Docencia y formación: ejemplo práctico de pipeline completo de SFT (dataset etiquetado, revisión fijada, pérdida sobre respuesta y token de fin de turno) para cursos de ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16/FP16, aproximadamente 16 GB solo de pesos más overhead de activaciones y caché KV (en torno a 18-20 GB en la práctica); en cuantización de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para inferencia en BF16 con contexto amplio; RTX 4090 (24 GB) suficiente en BF16 para contextos moderados.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en BF16 con contexto moderado, y en GPUs de 12-16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y, al ser un checkpoint safetensors de arquitectura Llama estándar, es convertible a GGUF para llama.cpp/Ollama y compatible con vLLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Hofstede-UAI-low-SOURCE | 8,03B | No disponible | Sin benchmarks publicados | llama3.1 | Hugging Face (35 descargas) |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128.000 tokens | Benchmarks oficiales publicados por Meta | llama3.1 | Hugging Face (oficial) |
| Otros checkpoints de la serie Hofstede (p. ej. condición UAI alta) | 8,03B | No disponible | Sin benchmarks publicados | llama3.1 | No confirmado en la información disponible |

La comparación relevante es con el modelo base: misma arquitectura, mismo número de parámetros y misma licencia, pero el checkpoint Hofstede añade un SFT de 8.500 ejemplos orientado a una condición cultural concreta. Frente a modelos de 8B de otros fabricantes (Qwen, Mistral, Gemma) no hay datos de rendimiento que permitan comparar.

## Limitaciones y advertencias

- Sesgos conocidos: el checkpoint está ajustado con datos etiquetados por valores culturales; puede incorporar sesgos asociados a la condición "UAI bajo" y a la composición del dataset `sidicity/cultural-value-models`.
- Riesgo de alucinación: no evaluado; al ser un ajuste fino sobre 8.500 ejemplos, el riesgo es comparable al del base, pero no hay mediciones.
- Limitaciones de contexto o idioma: la model card no declara longitud de contexto ni idiomas soportados para este checkpoint.
- Restricciones de licencia: licencia llama3.1 (Llama 3.1 Community License); el uso comercial está sujeto a sus términos, incluida la política de uso aceptable y los requisitos de atribución. El autor remite a LICENSE, Notice y USE_POLICY.md.
- Advertencia explícita del autor: la etiqueta identifica la condición de entrenamiento y no garantiza una respuesta ni una puntuación concretas; no debe usarse para asignar rasgos culturales a individuos o grupos.
- Caveat para producción: es un checkpoint de investigación sin evaluación de capacidades; no se recomienda su despliegue en aplicaciones de usuario final sin una validación previa.
- Trazabilidad: el autor de la cuenta es `NOTKNOWN` y el modelo tiene 0 likes y 35 descargas, lo que limita la evidencia externa sobre su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/NOTKNOWN/Llama-3.1-8B-Hofstede-UAI-low-SOURCE
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset: https://huggingface.co/datasets/sidicity/cultural-value-models
- Repositorio de Llama 3.1 (Meta): no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
