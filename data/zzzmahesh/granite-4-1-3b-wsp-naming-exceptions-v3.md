# zzzmahesh/granite-4.1-3b-WSP-Naming-Exceptions-v3

## Resumen

`granite-4.1-3b-WSP-Naming-Exceptions-v3` es un checkpoint experimental publicado por el usuario `zzzmahesh` que aplica edición de pesos (*weight-space programming*, WSP) sobre el modelo base `ibm-granite/granite-4.1-3b` de IBM. No es un modelo entrenado desde cero ni un fine-tuning convencional: parte de los pesos de Granite 4.1 3B y modifica un conjunto reducido de tensores (seis tensores de una edición previa de "naming" más una proyección de salida feed-forward adicional) para alterar el comportamiento del modelo en dos tareas muy acotadas: predicción de nombres de funciones Python y predicción de excepciones Python.

El modelo resuelve un problema de investigación: demostrar que es posible inyectar capacidades específicas en un LLM mediante ediciones quirúrgicas de pesos, sin reentrenar y sin degradar el comportamiento en tareas no relacionadas (panel de control "canary"). Según la model card, la composición de ambas ediciones eleva la precisión de predicción de excepciones Python de 75/120 (base) y 76/120 (WSP previo) a 107/120, manteniendo la precisión de nombres decodificados en 32/32 y sin cambiar ninguno de los 96 ganadores del panel canary.

Es relevante ahora porque ejemplifica una línea de trabajo emergente (edición de modelos, *model editing*) que promete personalización barata de LLMs en dominios concretos. Conviene tratarlo como un artefacto de investigación, no como un modelo listo para producción: el propio autor advierte que las métricas son mediciones locales bajo reglas de puntuación específicas y no establecen habilidad general de programación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de ibm-granite/granite-4.1-3b; detalles de capas y atención no disponibles en la información proporcionada) |
| Parametros totales | 3.402.836.480 (≈3,4 mil millones, según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor indica cargar en precisión nativa con Transformers; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base `ibm-granite/granite-4.1-3b` de IBM, un transformer decoder-only de aproximadamente 3,4 mil millones de parámetros. La información proporcionada no detalla el número de capas, cabezas de atención, dimensión oculta ni la composición del dataset de preentrenamiento original de Granite 4.1 3B.

El "entrenamiento" de este checkpoint no es un entrenamiento completo: es una edición de pesos en espacio de pesos (WSP). El procedimiento descrito en la model card parte de una edición previa de seis tensores orientada a predicción de nombres de funciones Python, y añade una nueva diferencia supervisada sobre una proyección de salida feed-forward final. Los pesos resultantes se almacenan en su precisión nativa. Se reutilizaron estados de la última capa del modelo WSP anterior con cada nueva proyección, y se verificaron los ganadores residuales y de vocabulario sin editar, así como los nuevos ganadores en un forward nativo de cuatro casos. El autor reconoce explícitamente que esto no equivale a una pasada de inferencia completa sobre el export compuesto descargado. Los cambios y checksums de tensores están documentados en `wsp.json`, y no se requieren hooks de inferencia ni código remoto.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Predicción de nombres de funciones Python tras un prefijo de código (precisión decodificada 32/32 en el conjunto de prueba del autor, tras prellenar el bloque de código y `def`).
- Predicción de excepciones Python (TypeError, ValueError, IndexError, KeyError, AttributeError, AssertionError) a partir de un fragmento de código (107/120 en precisión de siguiente token).
- Clasificación de intenciones bancarias sobre el subconjunto Bank8 derivado de Banking77 (238/320 en precisión de siguiente token).
- Capacidades heredadas del modelo base Granite 4.1 3B: no detalladas en la información proporcionada (no se documenta tool calling, agentes, visión ni modo de razonamiento en esta model card).
- Multilingüismo: no disponible.

## Casos de uso

- Asistente de revisión de código en IDE: el modelo puede sugerir el nombre de una función Python a partir de la firma y el contexto inmediato, aprovechando la edición WSP de naming; útil como autocompletado especializado en entornos de desarrollo internos.
- Predicción de excepciones en pipelines de análisis estático: dado un fragmento de código, el modelo estima qué excepción es más probable que se lance, lo que puede alimentar reglas de linting o generación de tests de borde.
- Generación de casos de prueba de excepciones: combinando la predicción de excepción con la generación de texto del modelo base, se pueden redactar tests unitarios que verifiquen el comportamiento esperado ante entradas inválidas.
- Clasificación de tickets o consultas bancarias: el subconjunto Bank8 sugiere uso como clasificador ligero de intenciones en atención al cliente, aunque el propio autor advierte que no se automatizan decisiones de clientes.
- Investigación en edición de modelos: el checkpoint sirve como caso de estudio reproducible para validar metodologías de WSP, comparando contra el base y el WSP previo con los paneles documentados en `comparison.json`.
- Prototipado educativo de LLMs: al ser un modelo de 3,4B con licencia Apache 2.0 y pesos safetensors, es adecuado para experimentos académicos sobre intervención de pesos en GPUs de gama media.
- Evaluación de regresiones en edición de modelos: el panel canary de 96 ganadores permite comprobar si nuevas ediciones degradan comportamientos no objetivo antes de desplegarlas.

## Benchmarks y rendimiento

Los únicos datos disponibles son los paneles locales del autor, medidos bajo reglas de puntuación específicas (precisión de siguiente token tras prefijo crudo, o coincidencia decodificada hasta el paréntesis de apertura bajo teacher forcing). No son benchmarks estándar como MMLU, HumanEval o GSM8K.

| Test | Base original | WSP previo | Composición (este checkpoint) | Ganado / perdido vs previo |
|---|---:|---:|---:|---:|
| Excepción Python, siguiente token | 75/120 | 76/120 | 107/120 | 36 / 5 |
| Bank8, siguiente token | 237/320 | 239/320 | 238/320 | 0 / 1 |
| Tokens exactos de nombre hasta paréntesis | 0/32 | 0/32 | 0/32 | 0 / 0 |
| Nombre decodificado hasta paréntesis | 23/32 | 32/32 | 32/32 | 0 / 0 |

Criterios de composición exploratoria: ganancia de al menos 10 puntos porcentuales sobre el WSP previo en la tarea de etiqueta, precisión de naming estable y cambios en ganadores no relacionados dentro del 10 %. El autor declara que los tres criterios se cumplen (label gain = True, naming = True, canary = True, con 0/96 ganadores canary modificados). No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa por tamaño (3,4B parámetros), en fp16 rondaría 7-8 GB de pesos más overhead de activaciones y KV cache; en cuantización de 8 bits, unos 4 GB; en 4 bits, unos 2-3 GB. Estas cifras son estimaciones genéricas, no datos del autor.
- GPU recomendadas: no especificadas. Por tamaño, cabría en GPUs consumer con 8-12 GB (RTX 3060 12GB, RTX 4070, RTX 4080) en fp16 o cuantizado, y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en consumer GPU: previsiblemente sí en modelos con ≥8 GB en fp16 y en ≥6 GB cuantizado, aunque no hay confirmación del autor.
- Opciones de despliegue: el autor indica cargar con Transformers en precisión nativa y modo evaluación, sin hooks ni código remoto. No se documentan soporte para vLLM, llama.cpp, Ollama ni TGI; al no haber cuantizaciones publicadas, llama.cpp/Ollama requerirían conversión propia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| granite-4.1-3b-WSP-Naming-Exceptions-v3 (este) | 3,4B | No disponible | 107/120 en excepción Python (panel local) | Apache 2.0 | Hugging Face, 26 descargas |
| ibm-granite/granite-4.1-3b (base) | 3,4B | No disponible | 75/120 en el mismo panel local | Apache 2.0 | Hugging Face, modelo oficial de IBM |
| granite-4.1-3b-weight-edited (WSP previo del mismo autor) | 3,4B | No disponible | 76/120 en excepción Python; 32/32 en naming decodificado | Apache 2.0 | Hugging Face |
| Otros modelos de ~3B (p. ej. Llama 3.2 3B, Qwen2.5 3B) | ~3B | No disponible en esta ficha | No comparable con los paneles locales del autor | Distintas | Hugging Face |

La comparación relevante es interna a la familia: el checkpoint compone dos ediciones WSP y mejora la tarea de excepciones sin degradar la de naming ni el panel canary. Frente a modelos generalistas de tamaño similar, no hay datos comparables publicados en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al heredar los pesos de Granite 4.1 3B, arrastra los sesgos del modelo base, no evaluados aquí.
- Riesgo de alucinación: el modelo base puede alucinar en generación libre; las métricas del autor solo cubren tareas de siguiente token muy restringidas.
- Limitaciones de contexto e idioma: no se documenta la longitud de contexto ni los idiomas soportados; la evaluación se limita a inglés y código Python.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor aclara que esta modificación independiente no implica respaldo de los autores originales de Granite.
- Caveats para producción: el autor advierte explícitamente que las mediciones son locales y bajo reglas de puntuación concretas, que no establecen habilidad general de programación ni fiabilidad financiera, y que hay que probar con inputs propios antes de desplegar. Recomienda conservar el checkpoint original para rollback.
- Los paneles de prueba ya se usaron en trabajos previos, por lo que existe riesgo de sobreajuste de la evaluación a esos conjuntos.
- El procedimiento de verificación no incluyó una pasada de inferencia completa sobre el export compuesto descargado, solo forwards parciales y comprobaciones de ganadores.
- El modelo tiene 26 descargas y 0 likes: es un artefacto de investigación sin validación comunitaria.
- Los ejemplos de Banking77 se adaptaron de PolyAI Banking77 (CC BY 4.0) con filtrado de clases, eliminación de duplicados y selección de subconjunto; no se automatizan decisiones de clientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zzzmahesh/granite-4.1-3b-WSP-Naming-Exceptions-v3
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b/tree/c0650403e44e78ec0262dab1c90914c65b196c4e
- WSP previo (naming): https://huggingface.co/zzzmahesh/granite-4.1-3b-weight-edited/tree/4bee4c97c925ae030733475e264f08536e0d192b
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Licencia CC BY 4.0 de Banking77: https://creativecommons.org/licenses/by/4.0/
- Archivos de comparación y checksums citados en la model card: `comparison.json` y `wsp.json` (en el repositorio del modelo)
