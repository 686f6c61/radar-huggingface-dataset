# rexmhall09/kenchi

## Resumen

Kenchi 1 es un modelo de lenguaje de aproximadamente 496 millones de parámetros desarrollado por Rex Hall (rexmhall09) con asistencia de herramientas de generación de datos sintéticos. Su objetivo declarado es ser el modelo más pequeño capaz de utilizar herramientas y de indicar explícitamente cuándo no sabe responder, lo que lo sitúa en la categoría de modelos pequeños orientados a uso agéntico con búsqueda web.

El modelo emplea una arquitectura híbrida que combina capas Mamba2 con componentes tipo transformer, según indican las etiquetas de la model card, y se distribuye con pesos en formato safetensors bajo licencia MIT. Está entrenado exclusivamente en inglés y cuenta con una ventana de contexto de 2.048 tokens, una cifra muy reducida que condiciona su uso práctico.

Su relevancia radica en la propuesta de diseño: un modelo de medio billón de parámetros que integra llamadas a funciones con esquemas OpenAI y un flujo de búsqueda en Wikipedia, algo poco habitual en modelos de este tamaño. No obstante, el propio autor advierte de que no es un buen chatbot de propósito general y de que las preguntas de seguimiento fallan con frecuencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 + transformer (etiqueta "hybrid" en la model card) |
| Parametros totales | 496.486.362 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como "mamba2" e "hybrid", lo que indica una combinación de capas de espacio de estados (SSM) del tipo Mamba2 con capas de atención propias de un transformer. No se detallan en la información disponible ni el número exacto de capas, ni la dimensión oculta, ni la proporción entre capas SSM y de atención. El modelo requiere `trust_remote_code=True` y `transformers>=4.44.2`, lo que implica que incorpora código de modelado personalizado para implementar la arquitectura híbrida.

Respecto a los datos, el autor indica que parte del corpus de entrenamiento fue generado por modelos Qwen y que los resultados de búsqueda empleados en el entrenamiento provienen de texto de Wikipedia bajo licencia CC BY-SA 3.0. El repositorio incluye un archivo DATA.md con las fuentes y citas completas. No se especifica el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. El modelo fue desarrollado con ayuda de herramientas denominadas Fable 5.2, Astra 6.2 y Fern 0.1, mencionadas sin más detalle.

## Capacidades

- Generación de texto conversacional en inglés, con una interfaz `chat()` que devuelve mensajes con formato de asistente al estilo OpenAI.
- Llamada a herramientas (tool calling / function calling) mediante esquemas de funciones al estilo OpenAI, pasados al método `chat()` a través del parámetro `tools`.
- Flujo agéntico de varios pasos: cuando la respuesta contiene `tool_calls`, el desarrollador ejecuta la herramienta, añade el resultado como mensaje de tipo `tool` y vuelve a invocar `chat()`.
- Búsqueda web integrada en el código de ejemplo del repositorio de GitHub, que incluye una interfaz de chat de terminal que consulta Wikipedia.
- Expresión de incertidumbre: el modelo está diseñado para indicar cuándo no sabe algo, aunque el autor advierte de que las respuestas incorrectas también pueden venir acompañadas de una fuente.
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni razonamiento extendido.

## Casos de uso

- Asistente de consulta con búsqueda en Wikipedia: el modelo puede recibir una pregunta, emitir una llamada a una herramienta de búsqueda, procesar el resultado devuelto como mensaje `tool` y redactar una respuesta con la fuente. Es el escenario para el que se diseñó y el que implementa el repositorio de GitHub.
- Demostración educativa de tool calling en modelos pequeños: sirve para ilustrar en talleres o cursos cómo se estructura un bucle agéntico con esquemas de funciones OpenAI sin necesidad de hardware especializado.
- Prototipado de pipelines agénticos en local: al ocupar aproximadamente 2 GB en safetensors, permite iterar sobre lógicas de orquestación de herramientas en una máquina de desarrollo antes de migrar a un modelo mayor.
- Respuestas con trazabilidad de fuente: en contextos donde se exige citar el origen de la información, el flujo de búsqueda más respuesta permite adjuntar el enlace consultado, aunque el autor advierte de que la fuente puede no respaldar la afirmación.
- Filtro de abstención en asistentes de dominio acotado: su orientación a declarar desconocimiento puede aprovecharse como primera capa en un sistema donde las preguntas fuera de alcance se derivan a un modelo mayor.
- Experimentación con arquitecturas híbridas SSM-transformer: para investigadores interesados en evaluar el comportamiento de Mamba2 combinado con atención en un modelo de escala reducida y con código abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precisión completa (fp32) los 496 millones de parámetros ocupan aproximadamente 2 GB de pesos; en fp16 o bf16, alrededor de 1 GB; en cuantizaciones de 8 bits o 4 bits, por debajo de 1 GB. No se han publicado cuantizaciones oficiales en la información disponible.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM resulta suficiente en fp16, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores. Para despliegues en servidor, A100 o H100 no aportan ventaja significativa dado el tamaño del modelo.
- Cabe holgadamente en GPU de consumo: sí, en la práctica totalidad de tarjetas gráficas dedicadas actuales y en muchas integradas con memoria compartida suficiente.
- Opciones de despliegue: la vía documentada es `transformers>=4.44.2` con `trust_remote_code=True`, junto con `torch`, `sentencepiece` y `safetensors`. No se confirma soporte para vLLM, llama.cpp, Ollama o TGI, y la arquitectura híbrida con código personalizado hace probable que estos motores no lo admitan sin adaptaciones.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Tool calling | Licencia |
|---|---|---|---|---|---|
| Kenchi 1 | 496 M | 2.048 | inglés | sí (esquemas OpenAI) | MIT |
| Qwen2.5-0.5B | 494 M | 32.768 | multilingüe | limitado | Apache 2.0 |
| SmolLM2-360M | 362 M | 8.192 | inglés y otros | no nativo | Apache 2.0 |
| Llama 3.2 1B | 1.240 M | 131.072 | multilingüe | sí | Llama 3.2 Community |

La comparación se basa en datos públicos de cada modelo y no en evaluaciones conjuntas. Kenchi 1 destaca por integrar tool calling de forma nativa en un tamaño de medio billón de parámetros y por su licencia MIT permisiva, pero queda muy por detrás en longitud de contexto (2.048 frente a decenas de miles de tokens) y en cobertura de idiomas (solo inglés). No se dispone de benchmarks que permitan comparar su calidad de respuesta con las alternativas.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo puede equivocarse y de que las respuestas incorrectas también incluyen una fuente, por lo que el enlace debe abrirse y verificarse.
- Las preguntas de seguimiento del tipo "¿dónde nació?" fallan en la mayoría de los casos; hay que reformular la pregunta completa.
- No es un buen chatbot de propósito general, según la model card.
- Solo admite inglés.
- Ventana de contexto de 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Riesgo elevado de alucinación inherente a su escala de 496 millones de parámetros.
- El corpus de entrenamiento incluye datos sintéticos generados por modelos Qwen y texto de Wikipedia (CC BY-SA 3.0), lo que puede introducir sesgos y errores de esos orígenes; conviene revisar DATA.md antes de un uso en producción.
- La licencia MIT permite uso comercial, pero no se ofrece ninguna garantía sobre exactitud o idoneidad.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; debe auditarse antes de desplegarlo en entornos sensibles.
- No se han publicado cuantizaciones oficiales ni guías de despliegue en motores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rexmhall09/kenchi
- Código en GitHub: https://github.com/rexmhall09/kenchi
- Documentación de datos y fuentes: https://github.com/rexmhall09/kenchi/blob/main/DATA.md
