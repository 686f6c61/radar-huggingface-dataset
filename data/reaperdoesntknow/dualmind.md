# reaperdoesntknow/DualMind

## Resumen

DualMind es un modelo de lenguaje de 1,7B parámetros efectivos (~2,03B totales en el repositorio) derivado de Qwen3 y publicado por reaperdoesntknow bajo el sello Convergent Intelligence LLC. Su propuesta es el "razonamiento de doble modalidad mental": un único conjunto de pesos que genera tres fases diferenciadas por etiquetas de rol —`<explore>` para derivación libre, `<examine>` para autocrítica adversarial y `<response>` para la síntesis final—, emulando el bucle de corrección de un sistema multiagente dentro de una sola arquitectura transformer.

El modelo se obtiene mediante SFT (TRL) sobre el base DiStil-Qwen3-1.7B-uncensored, con datos de inferencia lógica reestructurados al formato de bucle cognitivo. Su relevancia práctica es acotada pero interesante: demuestra que el patrón explore-examine-response puede inducirse con un ajuste supervisado relativamente corto (512 pasos en una H100 en BF16) y ofrece una ventana de contexto de 40.960 tokens, poco común en modelos de menos de 2B parámetros.

Es un modelo de investigación, con 2.093 descargas y cero "likes" en el momento de la consulta, orientado a experimentación en razonamiento estructurado y despliegue en entornos con recursos limitados (edge), no a producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only con GQA) |
| Parametros totales | ~2.031.739.904 (~2,03B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en BF16; compatible con cuantizacion estandar de transformers/GGUF no confirmada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Hidden size | 2048 |
| Capas | 28 |
| Cabezas de atencion | 16 (Q) / 8 (KV), GQA |
| Precision de entrenamiento | BF16 |
| Tamano del repositorio | 4,1 GB |
| Modelo base | reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar de la familia Qwen3 (`Qwen3ForCausalLM`) con 28 capas, dimensión oculta de 2048 y atención con query grouping (16 cabezas de consulta y 8 de clave/valor), lo que reduce el coste de memoria de la caché KV. La longitud de contexto declarada es de 40.960 tokens. No hay mezcla de expertos ni componentes SSM: es un modelo denso.

El entrenamiento parte de una cadena de destilación y ajuste: Qwen3-1.7B → DiStil-Qwen3-1.7B-uncensored (SFT sin censura) → Disctil-Qwen3-1.7B (refinamiento DISC) → DualMind. El ajuste final es SFT con TRL, 512 pasos, tasa de aprendizaje 5e-6, en una GPU H100 de Colab en BF16. Los datos provienen de `KK04/LogicInference_OA` (problemas de inferencia lógica), reestructurados al formato de tres bloques mediante detección de disparadores léxicos ("check", "verify", "however", "but wait") para separar la fase de derivación de la de verificación, con un reparto posicional de reserva 70/30. El autor indica que una siguiente iteración se está entrenando con `Crownelius/Opus-4.6-Reasoning-3300x`, 2.160 muestras con columnas `thinking`/`solution` pre-separadas.

La innovación declarada es el condicionamiento por rol: las etiquetas `<explore>`, `<examine>` y `<response>` actúan como tokens especiales que dirigen el comportamiento del mismo modelo hacia fases cognitivas distintas. La model card enmarca esto en una teoría propia denominada "Discrepancy Calculus" (DISC), sin validación externa conocida.

## Capacidades

- Generación de texto autoregresiva con modo de razonamiento estructurado en tres fases (etiquetas explore, examine y response).
- Razonamiento lógico y matemático elemental: el conjunto de entrenamiento son problemas de inferencia lógica; el ejemplo de la model card es una demostración de paridad.
- Autocorrección estructurada: la fase `<examine>` está entrenada para detectar errores en la propia derivación previa.
- Síntesis de respuesta final limpia a partir del diálogo interno.
- Conversación de un solo turno con formato `##USER:`; no se documenta soporte multi-turno explícito.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso fuera del bucle interno.
- Capacidades multilingües: no disponibles (los idiomas no están declarados).
- No se documenta visión, audio ni otras modalidades.

## Casos de uso

- Demostraciones de razonamiento verificable en investigación: el modelo genera una derivación, una crítica y una respuesta final en un único flujo, lo que permite estudiar empíricamente si la fase de autocrítica reduce errores frente a una cadena de pensamiento simple.
- Evaluación de técnicas de SFT en modelos pequeños: con 512 pasos y un dataset reestructurado, sirve como caso de estudio reproducible para medir cuánto comportamiento estructurado puede inducirse en un modelo de 1,7B.
- Despliegue en edge con contexto largo: 40.960 tokens de ventana en un modelo de ~2B parámetros permite procesar documentos largos (informes, expedientes, contratos) en hardware modesto, siempre que se cuantice.
- Generación de explicaciones didácticas paso a paso: la estructura explore-examine-response produce explicaciones con una sección de verificación explícita, útil en materiales educativos de matemáticas y lógica elemental.
- Filtrado y revisión de borradores: la fase `<examine>` puede emplearse como mecanismo de segunda pasada sobre un texto generado, solicitando explícitamente la crítica adversarial antes de la respuesta final.
- Prototipado de pipelines de razonamiento en entornos sin GPU de gama alta: al caber en una GPU de consumo cuantizado, permite iterar sobre prompts y formatos antes de escalar a modelos mayores.
- Base para fine-tuning posterior: al estar bajo Apache 2.0 y en safetensors, puede reajustarse con datasets propios que sigan el formato de tres bloques.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas comparativas; únicamente describe el procedimiento de entrenamiento y la estructura de salida esperada.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 4,1 GB solo para pesos, más la caché KV. Con 40.960 tokens de contexto la caché KV crece de forma significativa (28 capas, 8 cabezas KV, dimensión de cabeza de 128), por lo que contextos muy largos pueden añadir varios GB.
- VRAM estimada cuantizado a 8 bits: en torno a 2,2 GB de pesos; a 4 bits, en torno a 1,2 GB, más caché KV.
- GPU recomendadas para entrenamiento o inferencia en BF16: H100 (el autor entrenó en una H100 de Colab) o A100.
- GPU de consumo: cabe en tarjetas con 8 GB o más en BF16 para contextos moderados; en cuantización de 4 bits puede ejecutarse en GPUs de 6-8 GB. No se dispone de datos confirmados de ejecución en GPUs de 4 GB.
- Opciones de despliegue: `transformers` (documentado en la model card), y el repositorio está etiquetado como compatible con text-generation-inference y endpoints. No se confirma disponibilidad de GGUF, Ollama o vLLM en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de razonamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DualMind | ~2,03B (~1,7B efectivos) | 40.960 | Bucle explore-examine-response por etiquetas de rol | Apache 2.0 | Hugging Face, safetensors |
| Qwen3-1.7B | 1,7B | No disponible en esta ficha | Razonamiento nativo con etiquetas think | Apache 2.0 (familia Qwen3) | Hugging Face |
| DiStil-Qwen3-1.7B-uncensored | ~1,7B | No disponible en esta ficha | SFT sin censura sobre Qwen3 | No disponible en esta ficha | Hugging Face |
| Disctil-Qwen3-1.7B | ~1,7B | No disponible en esta ficha | Refinamiento DISC sobre el anterior | No disponible en esta ficha | Hugging Face |

La comparación más directa es con el propio linaje Qwen3-1.7B: DualMind añade un formato de razonamiento en tres fases a cambio de un ajuste supervisado corto sobre datos de lógica, pero no se han publicado métricas que cuantifiquen la mejora frente al base. No hay datos de benchmarks que permitan comparar con alternativas de otros autores.

## Limitaciones y advertencias

- No hay benchmarks publicados: no existe evidencia cuantitativa de que el bucle explore-examine-response mejore la precisión frente a una cadena de pensamiento estándar en el mismo modelo base.
- Riesgo de alucinación: es un modelo de ~2B parámetros entrenado con SFT sobre un dataset de lógica; es esperable una tasa alta de errores en conocimiento factual y en problemas complejos.
- El formato de tres bloques es frágil: depende de que el prompt incluya la etiqueta inicial `<explore>` y de que el modelo complete el bucle; no se documenta comportamiento ante prompts fuera de formato.
- El ajuste se realizó con 512 pasos sobre un único dataset de inferencia lógica; la generalización a otras tareas de razonamiento no está verificada.
- Idiomas: no declarados. Es probable que el comportamiento multilingüe sea el heredado de Qwen3, pero no hay confirmación.
- La model card incluye terminología y referencias a una teoría propia ("Discrepancy Calculus", "Convergent Intelligence LLC") sin revisión externa; conviene tratarla como marco descriptivo del autor, no como validación científica.
- El modelo base es una variante "uncensored", lo que implica que las salvaguardas de contenido pueden ser reducidas; debe evaluarse antes de cualquier uso con usuarios finales.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se distribuye sin garantías y sin soporte del autor.
- Cero "likes" y 2.093 descargas: es un artefacto de investigación con validación comunitaria mínima.
- No se documenta soporte de tool calling, agentes ni multimodalidad; no debe asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DualMind
- Modelo base: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Modelo intermedio citado: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Dataset de entrenamiento citado: https://huggingface.co/datasets/KK04/LogicInference_OA
- Dataset de la siguiente iteración citado: https://huggingface.co/datasets/Crownelius/Opus-4.6-Reasoning-3300x
- Perfil del autor con experimentos de colisión de arquitecturas: https://huggingface.co/reaperdoesntknow
