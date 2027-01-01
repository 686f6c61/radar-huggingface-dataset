# t-suun/gemma-4-12B-it-abliterated-GGUF

## Resumen

`t-suun/gemma-4-12B-it-abliterated-GGUF` es una cuantización en formato GGUF del modelo `t-suun/gemma-4-12B-it-abliterated`, una variante de `google/gemma-4-12B-it` a la que se ha aplicado la técnica de *abliteration* con la herramienta `heretic-llm` (modificador ARA) para reducir las negativas del modelo a peticiones consideradas sensibles. El objetivo es obtener un modelo conversacional con menos rechazos sistemáticos, manteniendo el comportamiento general del modelo original.

El modelo cuenta con aproximadamente 11.907 millones de parámetros (11,9 B) y está distribuido en formato GGUF, lo que permite su ejecución con `llama.cpp` y `ollama` en hardware de consumo. Su licencia es Apache 2.0 y los pesos publicados están orientados a generación de texto en inglés, con soporte para casos de uso conversacionales.

Es relevante ahora porque representa un ejemplo de cuantización lista para producción de un modelo abliterado, con métricas declaradas de reducción de rechazos (de 99/100 a 11/100 en el conjunto `mlabonne/harmful_behaviors`, test[:100]) y una divergencia KL de 0,0734 frente al modelo base, sin pérdida declarada en IFEval ni GSM8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura base de Gemma 4 12B IT; detalles internos no disponibles) |
| Parametros totales | 11.907.350.576 (11,9 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repositorio contiene varias cuantizaciones; niveles concretos no detallados en la información disponible) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base BF16) |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF de `t-suun/gemma-4-12B-it-abliterated`, que a su vez deriva de `google/gemma-4-12B-it`. La arquitectura subyacente es la del modelo Gemma 4 de 12 B parámetros de Google, aunque la información proporcionada no detalla el número de capas, atención, dimensiones ni si incorpora innovaciones específicas como atención lineal o decodificación especulativa.

El proceso de abliteration se realizó con `heretic-llm` (modificador ARA), una técnica que identifica y modifica direcciones en el espacio de activaciones asociadas a la negativa a responder, reduciendo la tasa de rechazo de palabras clave. Según la model card, la tasa de rechazo medida con `heretic.scorers.keyword_rate.KeywordRate` sobre `mlabonne/harmful_behaviors` (test[:100]) pasa de 99/100 en el modelo base a 11/100 en el modelo abliterado, con una divergencia KL de 0,0734 frente al modelo base medida sobre `mlabonne/harmless_alpaca`, y sin cambio declarado (0,0 puntos) en IFEval y GSM8K. No se especifican los datos de preentrenamiento ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y matemáticas elementales (se cita preservación de GSM8K).
- Seguimiento de instrucciones (se cita preservación de IFEval).
- Menor tasa de rechazo en peticiones que el modelo base rechazaría (abliterated).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponible.

## Casos de uso

- Investigación en seguridad y red-teaming: el modelo permite evaluar cómo evoluciona la tasa de rechazo tras la abliteration y medir el impacto en métricas de utilidad (KL, IFEval, GSM8K), usando `lm-eval` y los conjuntos citados en la model card.
- Generación de texto creativo sin filtros excesivos: para proyectos que necesitan respuestas más permisivas en narrativa o guiones, ejecutando el GGUF con `llama.cpp` u `ollama`.
- Despliegue en local con hardware de consumo: al estar en GGUF, puede cargarse en GPU de gama media o en CPU mediante `llama.cpp`, útil para prototipos y entornos sin acceso a la nube.
- Evaluación comparativa de cuantizaciones: el repositorio permite comparar el comportamiento entre el modelo BF16 abliterado y sus variantes GGUF para estudiar la degradación por cuantización.
- Asistentes conversacionales en inglés para entornos controlados: uso en aplicaciones internas donde se acepta un modelo con menores restricciones de contenido.
- Integración en pipelines de generación de texto con endpoints compatibles: los tags indican `endpoints_compatible`, lo que facilita su servicio mediante APIs compatibles con el formato de Hugging Face.

## Benchmarks y rendimiento

| Metrica | Modelo base (google/gemma-4-12B-it) | Abliterated BF16 (parent) |
|---|---|---|
| Tasa de rechazo keyword (harmful_behaviors, test[:100]) | 99/100 | 11/100 |
| Divergencia KL (harmless_alpaca) | — | 0,0734 |
| IFEval (delta) | — | 0,0 pt |
| GSM8K (delta) | — | 0,0 pt |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible. No se proporcionan métricas específicas para la versión GGUF cuantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 11,9 B parámetros, las cuantizaciones GGUF típicas permiten rangos aproximados desde ~7 GB (4 bits) hasta ~24 GB (16 bits), pero los niveles concretos no se detallan en la información.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: sí, gracias al formato GGUF y a la ejecución con `llama.cpp`/`ollama`, aunque no se indican modelos concretos.
- Opciones de despliegue: `llama.cpp`, `ollama` (tags del repositorio); otros motores como vLLM o TGI no se mencionan.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| t-suun/gemma-4-12B-it-abliterated-GGUF | 11,9 B | no disponible | Apache 2.0 | GGUF | Hugging Face (5229 descargas) |
| t-suun/gemma-4-12B-it-abliterated | 11,9 B | no disponible | Apache 2.0 | BF16 (safetensors) | Hugging Face (modelo base) |
| google/gemma-4-12B-it | 12 B (aprox.) | no disponible | no disponible en la información | no disponible | Modelo original de Google |

No se dispone de datos suficientes para comparar rendimiento numérico con alternativas de la misma categoría.

## Limitaciones y advertencias

- La abliteration reduce los rechazos, pero puede aumentar la probabilidad de generar contenido inapropiado o dañino; requiere controles de seguridad adicionales en producción.
- Riesgo de alucinación presente, como en cualquier modelo de lenguaje; no se han publicado evaluaciones específicas de factualidad para esta variante.
- Los metadatos indican soporte únicamente para inglés; el rendimiento en otros idiomas no está garantizado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Gemma 4 de Google; deben revisarse las condiciones de la licencia del modelo original, no detalladas en la información disponible.
- Las métricas de reducción de rechazos y KL se midieron sobre el parent BF16, no sobre las cuantizaciones GGUF; el comportamiento de las versiones cuantizadas puede diferir.
- No se dispone de información sobre longitud de contexto, tool calling ni capacidades de agentes, lo que limita su uso en escenarios que requieran estas funciones.

## Enlaces

- Hugging Face: https://huggingface.co/t-suun/gemma-4-12B-it-abliterated-GGUF
- Modelo base abliterado: https://huggingface.co/t-suun/gemma-4-12B-it-abliterated
- Modelo original: https://huggingface.co/google/gemma-4-12B-it
- Conjunto de evaluación harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Conjunto de evaluación harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
