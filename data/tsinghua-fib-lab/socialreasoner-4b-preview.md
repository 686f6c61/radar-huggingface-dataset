# tsinghua-fib-lab/SocialReasoner-4B-Preview

## Resumen

SocialReasoner-4B-Preview es un modelo de lenguaje de 4.411 millones de parámetros (4,4 B) especializado en razonamiento social y simulación de respuestas a encuestas. Lo desarrolla el laboratorio FIB (tsinghua-fib-lab) de la Universidad de Tsinghua y se distribuye como un ajuste fino del modelo base Qwen3-4B-Instruct-2507. Su tarea central es concreta: dado el perfil de un encuestado, una pregunta de encuesta y un conjunto de opciones numeradas, el modelo genera un breve análisis y predice una de las opciones.

El modelo resulta relevante para investigadores sociales y equipos de investigación de mercados que necesitan simular respuestas de poblaciones sintéticas sin recurrir a modelos propietarios de gran tamaño. Al partir de un modelo de 4 B de parámetros con licencia Apache 2.0, ofrece un coste de despliegue bajo y permite ejecución en hardware de consumo, algo poco habitual en herramientas de simulación de encuestas basadas en LLM.

Se publica como versión Preview, con pesos en FP32 Safetensors y sin datos de benchmarks ni de idiomas soportados en la información disponible. La model card únicamente documenta el formato de prompt y un ejemplo de uso con `transformers>=5.10.2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.411.424.256 (4,4 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en FP32; no se documentan otras cuantizaciones oficiales |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only obtenido por ajuste fino del modelo Qwen3-4B-Instruct-2507, que aporta la arquitectura base y los activos del tokenizador. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; tampoco describe innovaciones arquitectónicas propias más allá del ajuste sobre el modelo base.

El entrenamiento está orientado a una tarea de formato fijo: el prompt se estructura en secciones (`### Instruction`, `### Personal Information`, `### Attitudinal and Psychological Measurement Profile`, `### Question`, `### Options`, `### Requirements`) y se espera que el modelo produzca un análisis breve seguido de un único número de opción como respuesta final. La generación recomendada en la model card usa muestreo con `temperature=1.0`, `top_p=1.0`, `top_k=0` y `max_new_tokens=2048`.

## Capacidades

- Generación de texto orientada a razonamiento social sobre perfiles de encuestados.
- Simulación de respuestas a encuestas: dado un perfil, una pregunta y opciones numeradas, predice una opción.
- Generación de un análisis breve previo a la respuesta final (cadena de razonamiento implícita en el texto).
- Soporte de plantilla de chat mediante `apply_chat_template` con el tokenizador de Qwen.
- Seguimiento de instrucciones de formato estricto (devolver exactamente un entero de opción).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling, agentes multi-paso, visión o audio: no documentados en la model card.

## Casos de uso

- Investigación de mercados sintética: generar respuestas plausibles de segmentos de población definidos por perfil demográfico y actitudinal para pre-testear cuestionarios antes del trabajo de campo real.
- Sondeo de opinión pública: simular la distribución de respuestas a preguntas de política pública (por ejemplo, ampliación de transporte urbano) sobre cohortes sintéticas y comparar con datos reales.
- Pre-test de encuestas académicas: detectar preguntas ambiguas u opciones mal calibradas observando si el modelo produce análisis coherentes con el perfil proporcionado.
- Aumento de datos para ciencias sociales: generar pares pregunta-respuesta etiquetados por perfil para entrenar o validar clasificadores de actitudes.
- Análisis de sensibilidad de cuestionarios: variar el perfil del encuestado y medir cómo cambia la opción predicha, útil para estudiar efectos de encuadre.
- Despliegue en investigación con recursos limitados: al ser un modelo de 4 B con licencia Apache 2.0, puede ejecutarse en una única GPU de consumo para experimentos reproducibles y de bajo coste.
- Integración en pipelines de encuestas automatizadas: el formato de salida (un entero de opción) facilita el post-procesado y la agregación estadística de respuestas simuladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Pesos en FP32: aproximadamente 17,7 GB, por lo que la inferencia en FP32 requiere al menos ~18 GB de VRAM (por ejemplo, A100 40 GB, L40S 48 GB o RTX 4090 24 GB con margen ajustado).
- En bfloat16 (recomendado en la model card cuando la GPU lo soporta): aproximadamente 8,8 GB de pesos, viable en RTX 4090, RTX 4080, RTX 3090 o GPUs con 12-16 GB de VRAM.
- En float16: mismo orden que bfloat16 (~8,8 GB), viable en GPUs consumer de gama alta.
- Cuantizaciones GGUF/4-bit: no publicadas oficialmente; podrían generarse a partir de los safetensors, pero no están documentadas.
- Opciones de despliegue: `transformers` (documentado), `text-generation-inference` (etiqueta `endpoints_compatible` en el Hub) y, potencialmente, vLLM o llama.cpp si se convierten los pesos, aunque no se documentan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SocialReasoner-4B-Preview | 4,4 B | no disponible | Apache 2.0 | Ajuste fino de Qwen3-4B-Instruct-2507 para simulación de encuestas |
| Qwen3-4B-Instruct-2507 | 4,4 B | no disponible en esta ficha | Apache 2.0 | Modelo base generalista; no especializado en razonamiento social |
| Modelos de simulación de encuestas basados en LLM propietarios | variable | variable | propietaria | Mayor coste y menor reproducibilidad; no comparables directamente sin datos públicos |

No se dispone de benchmarks públicos que permitan comparar el rendimiento de SocialReasoner-4B-Preview con alternativas de la misma categoría.

## Limitaciones y advertencias

- Versión Preview: los pesos y el comportamiento pueden cambiar en futuras publicaciones.
- No se documentan sesgos conocidos ni evaluación de sesgo; al simular perfiles sociales, puede reproducir estereotipos presentes en los datos del modelo base.
- Riesgo de alucinación en el análisis previo a la respuesta; la opción final puede no estar justificada por el perfil proporcionado.
- Idiomas soportados no documentados; el ejemplo de la model card está en inglés y no se garantiza un rendimiento equivalente en castellano.
- Longitud de contexto no especificada; perfiles muy largos podrían truncarse sin aviso.
- Licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3-4B-Instruct-2507 y conserva activos del tokenizador del equipo Qwen; conviene revisar el archivo LICENSE del repositorio.
- No debe usarse como sustituto de encuestas reales para decisiones de alto impacto sin validación empírica.
- Solo 1 like y 0 descargas en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/tsinghua-fib-lab/SocialReasoner-4B-Preview
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
