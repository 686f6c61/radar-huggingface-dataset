# sowvard/nathan-le-fol-portfolio-1.5b

## Resumen

Nathan Le Fol Portfolio 1.5B es un ajuste fino mediante LoRA del modelo Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario sowvard en Hugging Face. El modelo está especializado en responder preguntas sobre la ficha de conocimientos del portfolio personal de Nathan Le Fol, en francés e inglés, y se ha entrenado sobre 1187 pares pregunta-respuesta extraídos de dicha ficha. Su propósito declarado es servir como segundo agente del portfolio, comparado frente a un agente RAG sobre el mismo conjunto de preguntas de test, que fueron retiradas explícitamente de los datos de entrenamiento.

El modelo parte de la arquitectura Qwen2 (transformer decoder-only) con 1.543.714.304 parámetros totales, una ventana de contexto heredada del modelo base y licencia Apache 2.0. El ajuste LoRA tiene rango 32 y se aplicó durante 4 épocas. El repositorio ocupa 12,4 GB, lo que sugiere que incluye tanto los pesos del adaptador como posiblemente los pesos fusionados o el modelo base en algún formato; el dato exacto de qué artefactos contiene no está disponible en la información proporcionada.

La relevancia de este modelo es acotada y experimental: se trata de un caso de estudio sobre ajuste fino frente a RAG para dominios muy pequeños y cerrados, no de un modelo de propósito general. No hay pipeline declarado, cero likes y 37 descargas en el momento de la consulta, lo que indica un uso muy limitado fuera del contexto del portfolio del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste LoRA sobre Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-1.5B-Instruct; el valor concreto no se indica en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Frances (fr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |
| Rango LoRA | 32 |
| Epocas de entrenamiento | 4 |
| Tamano del dataset | 1187 pares pregunta-respuesta |
| Tamano del repo | 12,4 GB |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA de rango 32 sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de la familia Qwen2 con 1.543.714.304 parámetros. El entrenamiento se realizó durante 4 épocas sobre un dataset de 1187 pares pregunta-respuesta extraídos de la ficha de conocimientos del portfolio de Nathan Le Fol, en francés e inglés. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO adicionales más allá del ajuste supervisado implícito en el formato pregunta-respuesta.

La innovación técnica destacable no está en la arquitectura, que es la estándar de Qwen2, sino en la metodología experimental: el autor retiró del conjunto de entrenamiento las preguntas del conjunto de test para poder comparar de forma limpia el ajuste fino contra un agente RAG sobre las mismas preguntas. No se documentan en la información proporcionada detalles sobre hiperparámetros adicionales, tasa de aprendizaje, precisión de entrenamiento ni estrategia de enmascarado de pérdida.

## Capacidades

- Generación de texto en francés e inglés sobre el dominio específico del portfolio de Nathan Le Fol.
- Respuesta a preguntas factuales extraídas de la ficha de conocimientos del portfolio (1187 pares en entrenamiento).
- Conversación multi-turno heredada del modelo base Qwen2.5-1.5B-Instruct.
- Capacidades generales de instrucción del modelo base (Qwen2.5-1.5B-Instruct), aunque el ajuste LoRA puede haber desplazado parte de ese comportamiento hacia el dominio del portfolio.
- No se documenta soporte de tool calling, function calling ni capacidades de agente multi-paso en la información proporcionada.
- No se documenta soporte de visión, audio ni modo de razonamiento explícito (etiquetas think) en la información proporcionada.
- Capacidades multilingües limitadas a los idiomas declarados (fr, en).

## Casos de uso

- Segundo agente del portfolio de Nathan Le Fol: el modelo responde preguntas sobre la ficha de conocimientos del portfolio, y se compara su salida con la de un agente RAG sobre el mismo conjunto de preguntas de test, tal como declara el autor.
- Evaluación de ajuste fino frente a RAG en dominios pequeños: sirve como caso de estudio reproducible para medir si un LoRA sobre 1187 pares supera o no a una recuperación documental en un corpus cerrado.
- Asistente de preguntas frecuentes sobre un perfil profesional: dado el tamaño reducido (1.5B) y el dominio acotado, puede desplegarse como chatbot de FAQ sobre la trayectoria de una persona concreta.
- Demostración educativa de LoRA: el repositorio documenta rango 32 y 4 épocas, lo que lo hace útil como ejemplo didáctico de ajuste fino de bajo coste sobre Qwen2.5-1.5B.
- Prototipado rápido en local: con 1.5B parámetros, el modelo puede ejecutarse en hardware de consumo para experimentar con adaptadores LoRA sobre Qwen2.5.
- Investigación sobre alucinación en modelos pequeños sin recuperación: el autor señala explícitamente que el modelo puede equivocarse o inventar, lo que lo convierte en un sujeto de estudio para medir alucinación en dominios factuales cerrados.
- Base para otros portfolios personales: la metodología (LoRA rango 32 sobre 1187 pares) es replicable para otros perfiles profesionales con un corpus de conocimientos similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona una comparación planificada contra un agente RAG sobre el mismo conjunto de preguntas de test, pero no se proporcionan métricas numéricas en la model card ni en los metadatos consultados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 1.5B parámetros en precisión completa (fp16) se requieren aproximadamente 3 GB de VRAM solo para los pesos, y menos de 2 GB en cuantización de 4 bits, aunque estos valores son estimaciones generales para la clase de tamaño y no datos publicados por el autor.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, el modelo es apto para GPU de consumo, pero no se documentan pruebas del autor.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de 1.5B parámetros, aunque no se confirma con datos del repositorio.
- Opciones de despliegue: no disponible. Al ser un adaptador LoRA sobre Qwen2.5-1.5B-Instruct, sería desplegable con las herramientas habituales para Qwen2 (vLLM, llama.cpp, Ollama, TGI), pero el autor no documenta ninguna.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nathan Le Fol Portfolio 1.5B (este) | 1.543.714.304 | No disponible | Apache 2.0 | Hugging Face, 37 descargas | LoRA rango 32 sobre Qwen2.5-1.5B-Instruct, dominio portfolio |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B (aprox.) | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base sin ajuste; capacidades generales de instrucción |
| Otros LoRA de portfolio sobre Qwen2.5-1.5B | No disponible | No disponible | No disponible | No disponible | No se han identificado alternativas comparables en la informacion proporcionada |

La comparación más directa es con el propio modelo base Qwen2.5-1.5B-Instruct, del que este modelo hereda arquitectura, tokenizador y licencia. Frente a él, la diferencia es el ajuste LoRA de rango 32 sobre 1187 pares del dominio del portfolio, a costa de un posible estrechamiento de las capacidades generales. No se dispone de datos de rendimiento comparado.

## Limitaciones y advertencias

- Modelo pequeño sin recuperación documental: el propio autor advierte que puede equivocarse o inventar respuestas, y que esa es precisamente la variable que la comparación con RAG pretende medir.
- Dominio extremadamente acotado: entrenado sobre 1187 pares de un único portfolio personal; su utilidad fuera de ese corpus es muy limitada.
- Riesgo de alucinación en preguntas factuales no cubiertas por el dataset de entrenamiento.
- Sesgos conocidos: no documentados en la información proporcionada; al derivar de Qwen2.5-1.5B-Instruct, hereda los sesgos del modelo base, que no se detallan.
- Idiomas limitados a francés e inglés; no se declara soporte de castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido factual del portfolio es propiedad de su autor y su reutilización fuera de ese contexto debe evaluarse por separado.
- El repositorio ocupa 12,4 GB, un tamaño desproporcionado para un adaptador LoRA de 1.5B; conviene verificar qué artefactos contiene antes de descargarlo.
- No hay pipeline declarado ni documentación de despliegue, lo que dificulta su uso en producción sin trabajo adicional.
- Fecha de creación en los metadatos (2026-12-08) posterior a la fecha actual de referencia habitual; conviene tratar los metadatos temporales con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sowvard/nathan-le-fol-portfolio-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
