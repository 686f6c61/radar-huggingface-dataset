# tsinghua-fib-lab/SocialJev

## Resumen

SocialJEV-2B es un modelo de lenguaje de tipo texto, afinado a partir de Qwen3.5-2B-Base por el grupo tsinghua-fib-lab (Universidad de Tsinghua), especializado en la predicción de comportamiento humano y razonamiento social. No es un modelo generativo de propósito general: está diseñado para recibir un contexto situacional o de encuestado junto con un conjunto de opciones de respuesta y puntuar cada opción, de modo que la opción con mayor probabilidad se interpreta como la respuesta más plausible.

El modelo resuelve un problema concreto: automatizar la predicción de respuestas humanas ante situaciones sociales o encuestas de opción múltiple, una tarea relevante en investigación de ciencias sociales, estudios de opinión y simulación de agentes. Se distribuye como pesos BF16 en formato Safetensors, con 1.881.825.088 parámetros totales (aproximadamente 1,88 mil millones), lo que lo sitúa en la gama de modelos pequeños desplegables en hardware de consumo.

Su relevancia actual radica en que ofrece una alternativa ligera y de licencia permisiva (Apache 2.0) frente a modelos mucho mayores para tareas de puntuación de opciones, y en que se apoya en la arquitectura Qwen3.5, aunque la información disponible no detalla la longitud de contexto ni la composición del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (aprox. 1,88 B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en BF16; cuantizaciones posteriores no documentadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16) |

## Arquitectura y entrenamiento

SocialJEV-2B emplea una arquitectura transformer decoder-only heredada de Qwen3.5-2B-Base, tal como indica el tag `qwen3_5_text`. El modelo se ha afinado (fine-tuning) sobre esos pesos base para una tarea específica de puntuación de opciones: dado un prompt con un contexto, una pregunta y un conjunto de opciones etiquetadas de `(A)` a `(L)`, el modelo puntúa el siguiente token sobre las etiquetas presentes en la pregunta y se selecciona la de mayor probabilidad tras aplicar softmax.

La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. El único dato de entrenamiento explícito es el modelo base y el objetivo de la tarea (predicción de comportamiento humano y razonamiento social).

## Capacidades

- Puntuación de opciones de respuesta múltiple: el modelo asigna probabilidades a etiquetas `(A)` a `(L)` en función del contexto y la pregunta.
- Predicción de comportamiento humano: dado un contexto situacional, estima cómo reaccionaría o se sentiría una persona.
- Razonamiento social: interpreta situaciones sociales y relaciones entre personas para inferir respuestas plausibles.
- Modelado de encuestados: puede recibir contexto de un respondiente y predecir su respuesta ante una pregunta de encuesta.
- Generación de texto: al ser un modelo de lenguaje causal, puede generar texto, aunque su afinado está orientado a la puntuación de opciones.
- Uso como clasificador de opción múltiple: integrable en pipelines de evaluación tipo multiple-choice.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Simulación de encuestas: dado el perfil de un encuestado y una pregunta con opciones, el modelo puntúa cada opción para estimar la distribución de respuestas, útil para pre-test de cuestionarios antes del trabajo de campo.
- Investigación en ciencias sociales: permite modelar respuestas humanas ante escenarios sociales controlados y comparar las predicciones con datos reales de estudios.
- Evaluación de estudios de opinión: sirve para generar respuestas sintéticas de opción múltiple que ayuden a detectar preguntas ambiguas o sesgadas en un cuestionario.
- Simulación de agentes sociales: en entornos de simulación multiagente, el modelo puede puntuar cómo reaccionaría un agente ante una situación descrita, aportando comportamiento plausible a bajo coste computacional.
- Análisis de narrativas y textos: dado un fragmento con una situación y una pregunta sobre emociones o intenciones, el modelo estima la opción más probable, aplicable a análisis de contenido.
- Prototipado rápido en investigación: al ser un modelo de 1,88 B en BF16 (repo de 3,8 GB), puede desplegarse en una GPU de consumo para iterar sobre prompts y opciones sin infraestructura dedicada.
- Clasificación de opción múltiple en producción ligera: integrable con `transformers>=5.12.1` para tareas de scoring donde no se requiera generación libre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 5-6 GB en BF16.
- En cuantización de 8 bits: aproximadamente 2 GB de pesos; en 4 bits: aproximadamente 1 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 (RTX 3060 Ti, RTX 4060, RTX 4070); A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de GPU consumer modernas con 8 GB o más en BF16.
- Opciones de despliegue: `transformers` (versión >= 5.12.1, según la model card); el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face. No se documenta soporte explícito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SocialJEV-2B | 1,88 B | no disponible | Prediccion de comportamiento humano / opcion multiple | Apache 2.0 | Hugging Face |
| Qwen3.5-2B-Base | aprox. 2 B | no disponible | Generacion de texto general | no disponible en la informacion | Hugging Face |
| Alternativas de razonamiento social de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible no permite establecer una comparativa cuantitativa con modelos de la misma categoria; solo se conoce el modelo base del que deriva.

## Limitaciones y advertencias

- Es un modelo especializado en puntuacion de opciones; no esta pensado como asistente generativo de proposito general y su uso fuera de esa tarea puede dar resultados pobres.
- Riesgo de alucinacion: al ser un modelo de lenguaje, puede asignar alta probabilidad a opciones incorrectas cuando el contexto es ambiguo o ajeno a su distribucion de entrenamiento.
- Sesgos conocidos: no se documentan, pero al derivar de un modelo base entrenado con datos web, puede heredar sesgos sociales y culturales; la prediccion de comportamiento humano es especialmente sensible a sesgos de representacion.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados; no se garantiza un rendimiento multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y reconocer los pesos y el tokenizador de Qwen Team; conviene revisar el archivo LICENSE del repositorio.
- Para produccion: el modelo tiene muy pocas descargas (8) y un solo like, por lo que su validacion externa es practicamente nula; se recomienda evaluarlo en el dominio concreto antes de desplegarlo.
- El formato de prompt es estricto (opciones de `(A)` a `(L)`, terminar con `Answer: (`); desviarse de ese formato puede degradar la puntuacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsinghua-fib-lab/SocialJev
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Repositorio del autor: https://huggingface.co/tsinghua-fib-lab
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales.
