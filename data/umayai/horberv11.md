# umayai/horberv11

## Resumen

Horber v11 es un modelo de lenguaje en formato GGUF derivado de Qwen/Qwen3.5-4B, desarrollado por el usuario umayai. Se presenta como el modelo de lengua turca del asistente de voz Umay, con autoría atribuida a Armakçı y NEXSUS según la model card. El modelo está afinado sobre la base Qwen3.5-4B con ejemplos en turco y se distribuye bajo licencia Apache 2.0.

Por sus metadatos del Hub, el checkpoint contiene 4.326.350.848 parámetros en pesos completos y ocupa 2,8 GB en el repositorio. Es un modelo conversacional de cara a despliegue en entornos de inferencia local o compatible con endpoints, con etiqueta de idioma única: turco (tr). La arquitectura subyacente es la de Qwen3.5-4B, un transformer denso de la familia Qwen3.5.

Su relevancia es limitada pero clara para desarrolladores interesados en asistentes de voz o texto en turco que quieran un modelo pequeño, cuantizable en GGUF y con licencia permisiva. La información pública disponible es escasa: no se documentan benchmarks, datos de entrenamiento detallados ni opciones de cuantización concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Qwen/Qwen3.5-4B sobre ejemplos en turco. La model card indica que se usaron recursos de código abierto en el entrenamiento, concretamente el dataset Aya (licencia Apache 2.0) y la Wikipedia en turco (licencia CC BY-SA 4.0). No se detalla el número de tokens de entrenamiento, la composición exacta del dataset, la técnica de ajuste (SFT, LoRA, QLoRA, DPO, RLHF) ni si hubo fases de alineación posteriores.

No se documentan innovaciones técnicas propias del autor, como decodificación especulativa, atención lineal o arquitecturas híbridas. El trabajo técnico relevante reside en la base Qwen3.5-4B y en el proceso de ajuste al turco, del que solo se conocen las fuentes de datos.

## Capacidades

- Generación de texto conversacional en turco.
- Aplicable a tareas de razonamiento y código heredadas de la base Qwen3.5-4B, aunque sin evaluación publicada en este checkpoint.
- Soporte de tool calling y function calling: no disponible de forma explícita en la documentación del modelo.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.
- Capacidades multilingües: limitadas al turco según la etiqueta de idioma declarada.
- Capacidades especiales (modo pensamiento, visión, audio): no disponibles.

## Casos de uso

- Asistente de voz en turco: el modelo forma parte del asistente Umay y está destinado a conversaciones de voz en turco; su tamaño de 4,3 mil millones de parámetros permite ejecución local con latencia baja en GPU consumer.
- Atención al cliente en turco: para entornos donde los clientes escriben en turco, un modelo de este tamaño con licencia Apache 2.0 se puede desplegar en infraestructura propia sin coste de licencia.
- Chatbot de soporte en aplicaciones móviles o de escritorio: el formato GGUF permite distribución con llama.cpp, Ollama o motores similares en dispositivos con recursos limitados.
- Generación de respuestas en asistentes de voz embebidos: la combinación de tamaño reducido y licencia permisiva facilita integración en productos que requieran inferencia local.
- Prototipado de pipelines conversacionales en turco: útil para desarrolladores que necesiten un modelo pequeño de referencia para validar conversaciones y prompts antes de escalar a modelos mayores.
- Tareas auxiliares de generación de texto en turco: redacción de borradores, resúmenes o reescritura en contextos con requisitos de privacidad, al poderse ejecutar localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa para un modelo de 4,3 mil millones de parámetros en GGUF, se espera que las cuantizaciones de 4 a 8 bits ocupen del orden de 2,5 a 5 GB, aunque el autor no publica niveles concretos de cuantización.
- GPU recomendadas: no disponibles en la información.
- Compatibilidad con GPU consumer: previsiblemente sí en tarjetas con al menos 6-8 GB de VRAM según cuantización, pero no confirmado oficialmente.
- Opciones de despliegue: llama.cpp, Ollama y motores compatibles con GGUF; el repositorio está etiquetado como `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Horber v11 | 4,33 B | no disponible | Turco | Apache 2.0 | GGUF en HF |
| Qwen3.5-4B (base) | ~4 B | no disponible | Multilingüe | Apache 2.0 | HF |
| Otros fine-tunings en turco de 4 B | no disponible | no disponible | Turco | variable | no disponible |

Comparativa adicional no disponible: no se han localizado en la información proporcionada otros modelos afinados al turco de tamaño similar con datos verificables.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo puede dar información incorrecta y recomienda verificar contenidos importantes.
- Sesgos conocidos: no documentados, pero al entrenarse con datos de Aya y Wikipedia en turco es previsible que herede sesgos de esas fuentes.
- Riesgo de alucinación: reconocido explícitamente en la model card.
- Limitación de idioma: la etiqueta declara únicamente turco; no hay garantías de calidad en otras lenguas.
- Limitación de contexto: no se publica la longitud de contexto del modelo, lo que dificulta dimensionar aplicaciones con ventanas largas.
- Licencia: Apache 2.0, permisiva para uso comercial, siempre que se mantengan los avisos correspondientes.
- En producción: la ausencia de benchmarks y de especificaciones de cuantización publicadas implica que conviene evaluar el modelo en la tarea objetivo antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/umayai/horberv11
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios o demos.
