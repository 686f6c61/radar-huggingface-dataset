# rob-x-ai/kai-decider-30b-glimmer-MLX-8bit

## Resumen

kai-decider-30b-glimmer-MLX-8bit es una conversión a formato MLX con cuantización de 8 bits del modelo kroonen-ai/kai-decider-30b-glimmer, un modelo de decisión desarrollado por kroonen-ai y empaquetado por rob-x-ai para su ejecución en Apple silicon. No es un modelo generativo al uso: lee un estado (por ejemplo, un JSON con datos de negocio) junto con preguntas tipadas (`choice`, `noul`, `score`) y devuelve distribuciones de probabilidad sobre las etiquetas de cada opción, extrayendo los logits del siguiente token en la posición de cada marca del prompt.

El modelo resuelve el problema de la toma de decisiones estructurada y calibrada: en lugar de generar texto libre, produce probabilidades calibradas por tipo de pregunta mediante temperaturas específicas definidas en `decision.json` (`choice` 1.01, `noul` 0.856, `score` 1.16). Esto lo hace adecuado para sistemas de enrutamiento, clasificación y evaluación de riesgo donde se necesita una salida numérica interpretable y no una respuesta en lenguaje natural.

Con 27.854.780.928 parámetros reales (según safetensors) y un repositorio de 29,6 GB, esta versión MLX 8-bit está pensada para inferencia en hardware de Apple. La conversión se realizó con mlx-lm en el commit `3c5fda5` usando cuantización afina con group size 64. La licencia es muse-spark-open, propietaria, y el modelo solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo de decisión basado en logits de etiquetas; detalles de la arquitectura base no disponibles) |
| Parametros totales | 27.854.780.928 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afina, group size 64 (MLX); existen versiones bf16 safetensors y GGUF, y una conversión MLX 4-bit |
| Idiomas soportados | en (inglés) |
| Licencia | muse-spark-open (propietaria, license: other) |
| Formato de pesos | safetensors (MLX), 29,6 GB; también GGUF y bf16 en repos separados |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de que se trata de un transformer de aproximadamente 27,85 mil millones de parámetros. El modelo es un "decision model": su funcionamiento se basa en construir prompts a partir de un estado y preguntas tipadas mediante `decision.json` y `decision_template.jinja`, ejecutar el forward pass y leer los logits en el token previo a cada marca del prompt para obtener la distribución sobre las etiquetas de las opciones. Las probabilidades resultantes se calibran con temperaturas por tipo de pregunta.

Respecto al entrenamiento, la model card remite a la del modelo base kroonen-ai/kai-decider-30b-glimmer para los datos de entrenamiento y la exposición a benchmarks. Se indica que antes del entrenamiento cada fila de entrenamiento se comparó contra todos los ítems de los benchmarks públicos reportados (Typed Decisions, OpenDecisions, JevBench en sus niveles públicos, DecisionPivot, BEV y toda la suite pública Decision Index edición 0.3), mediante hash exacto, MinHash de near-duplicates (5-gramas de caracteres, umbral 0.7) y cualquier secuencia compartida de 13 palabras. Se descartaron 45.385 filas por coincidencias. Persiste solapamiento a nivel de fuente: la mezcla de entrenamiento contiene ejemplos de otros datasets públicos de los que se construyen esos benchmarks (por ejemplo ARC, Aegis 2.0). No se especifican en la información disponible el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Clasificación y decisión estructurada: responde preguntas de tipo `choice` (probabilidad por criterio), `noul` (probabilidad de verdadero) y `score` (probabilidad por nivel y valor esperado).
- Salida probabilística calibrada: devuelve distribuciones sobre etiquetas en lugar de texto generado, con temperaturas por tipo de pregunta.
- Procesamiento de estados estructurados: acepta estados en formato JSON con campos tipados (por ejemplo, facturas con importes, fechas y estados de pago).
- Evaluación multi-pregunta: puede resolver varias preguntas sobre un mismo estado en una sola pasada.
- Ejecución en Apple silicon mediante MLX, con forward pass en mlx-lm e integración con el código de decisión de transformers.
- Capacidades multilingües: limitadas al inglés según la model card.
- Tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Clasificación de facturas y cuentas por cobrar: el modelo recibe el estado de una factura (proveedor, importe, fecha de vencimiento, estado de pago) y devuelve la probabilidad de cada estado posible (pagada, vencida, borrador) junto con la urgencia esperada, lo que permite priorizar la cobranza de forma automática.
- Enrutamiento de tickets de soporte: con preguntas `choice` sobre categoría y `score` sobre urgencia, se puede dirigir cada ticket al equipo adecuado y ordenar la cola por valor esperado de urgencia.
- Evaluación de riesgo en onboarding de clientes: usando preguntas `noul` (por ejemplo, "¿debe alertarse a compliance?"), el modelo ofrece una probabilidad calibrada que puede umbralizarse según la política interna de la entidad.
- Moderación y triaje de contenido: clasificación de casos límite con probabilidades por criterio, útil para derivar a revisión humana solo los casos con probabilidad intermedia.
- Automatización de decisiones en back office: validación de solicitudes (créditos, reembolsos, devoluciones) comparando el estado estructurado de la solicitud contra criterios definidos, con salida numérica auditable.
- Investigación en calibración de modelos: al exponer probabilidades por opción y temperaturas por tipo, sirve como banco de pruebas para estudiar calibración y toma de decisiones con LLM en hardware de Apple.
- Prototipado local en Mac: gracias a la conversión MLX 8-bit, equipos con Apple silicon pueden ejecutar el modelo sin GPU dedicada para experimentar con pipelines de decisión antes de desplegar la versión bf16 o GGUF en servidor.

## Benchmarks y rendimiento

La model card reporta resultados de la conversión MLX 8-bit comparados contra el modelo bf16 evaluado en transformers, con las mismas preguntas:

| Benchmark | Preguntas | Coincidencia en opción top | Brecha media de probabilidad |
|---|---|---|---|
| OpenDecisions | 40 | 100% | 0,012 |
| JevBench | 40 | 100% | 0,004 |
| Typed Decisions | 200 | 91,5% | 0,041 (máxima 0,24) |

En Typed Decisions, la precisión de la versión MLX 8-bit es 0,630 frente a 0,610 del bf16. La evaluación se realizó con mlx-lm sobre el backend CUDA de MLX (MLX 0.32.5, una RTX PRO 6000), no en Apple silicon.

Para el modelo base bf16, la model card indica una puntuación de decisión de 84,11 en el conjunto de test reservado, frente a 72,93 de su modelo base. Los resultados por familia y los benchmarks públicos completos se remiten a la model card de kroonen-ai/kai-decider-30b-glimmer.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio MLX 8-bit ocupa 29,6 GB; en memoria unificada de Apple silicon se necesita espacio para los pesos más el estado de activaciones, por lo que se recomienda al menos 32 GB de memoria unificada y preferiblemente 48-64 GB para margen.
- GPU recomendadas: el modelo está pensado para Apple silicon (M-series con memoria unificada amplia). La verificación del autor se hizo en una RTX PRO 6000 usando el backend CUDA de MLX.
- ¿Cabe en GPU de consumo? En tarjetas con 24 GB (RTX 4090) no cabe en 8 bits; la versión MLX 4-bit o la GGUF cuantizada serían las opciones viables en ese rango.
- Opciones de despliegue: mlx-lm (commit `3c5fda5`), con integración del código de decisión de transformers (>= 5.26); GGUF para Ollama y llama.cpp; bf16 safetensors para transformers.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / licencia | Notas |
|---|---|---|---|---|
| kai-decider-30b-glimmer-MLX-8bit (este) | 27,85 B | no disponible | MLX 8-bit, muse-spark-open | Decisión estructurada, solo inglés, para Apple silicon |
| kroonen-ai/kai-decider-30b-glimmer | 27,85 B | no disponible | bf16 safetensors, muse-spark-open | Modelo base; puntuación de decisión 84,11 |
| rob-x-ai/kai-decider-30b-glimmer-MLX-4bit | 27,85 B | no disponible | MLX 4-bit, muse-spark-open | Menor huella de memoria, mayor degradación |
| rob-x-ai/kai-decider-30b-glimmer-GGUF | 27,85 B | no disponible | GGUF, muse-spark-open | Para Ollama y llama.cpp |

No se dispone de información sobre modelos de decisión comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo especializado en decisión: no es un modelo generativo de propósito general; no debe usarse para generar texto libre, código o conversación.
- Solo inglés: no hay soporte declarado para otros idiomas.
- Licencia muse-spark-open propietaria: es necesario revisar el archivo LICENSE-MUSE-SPARK-OPEN.md antes de cualquier uso comercial; no es una licencia open source estándar.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: aunque la salida es probabilística, las probabilidades pueden estar mal calibradas fuera de la distribución de estados vista en entrenamiento; la calibración depende de las temperaturas fijas de `decision.json`.
- Solapamiento de fuentes en entrenamiento: aunque se eliminaron coincidencias exactas y near-duplicates con los benchmarks, la mezcla de entrenamiento comparte datasets fuente con algunos benchmarks, lo que puede inflar ligeramente las métricas.
- Verificación en hardware: la comprobación de la conversión MLX se hizo en CUDA, no en Apple silicon; el rendimiento real en Mac puede diferir.
- Longitud de contexto no documentada: hay que validar empíricamente el tamaño máximo de estado y número de preguntas por petición.
- Dependencia de versiones concretas: requiere mlx-lm en el commit `3c5fda5` y transformers >= 5.26, lo que limita la portabilidad y la estabilidad a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rob-x-ai/kai-decider-30b-glimmer-MLX-8bit
- Modelo base bf16: https://huggingface.co/kroonen-ai/kai-decider-30b-glimmer
- Resultados del modelo base: https://huggingface.co/kroonen-ai/kai-decider-30b-glimmer#results
- Conversión GGUF: https://huggingface.co/rob-x-ai/kai-decider-30b-glimmer-GGUF
- Conversión MLX 4-bit: https://huggingface.co/rob-x-ai/kai-decider-30b-glimmer-MLX-4bit
- Licencia: https://huggingface.co/rob-x-ai/kai-decider-30b-glimmer-MLX-8bit/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
