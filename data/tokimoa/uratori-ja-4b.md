# tokimoa/uratori-ja-4b

## Resumen

uratori-ja-4b es un modelo de decisión especializado en japonés desarrollado por tokimoa. A diferencia de un modelo generativo convencional, no produce texto: recibe un estado textual (por ejemplo, un documento fuente y una afirmación) junto con una o varias preguntas tipadas y devuelve, en un único forward pass, una distribución de probabilidad sobre las respuestas permitidas. Soporta tres tipos de pregunta: noul (sí/no), choice (elección entre 2 y 8 opciones etiquetadas) y score (escala ordinal de 2 a 10 niveles).

El modelo se construye sobre el decodificador de texto de Qwen/Qwen3.5-4B, al que se le elimina la torre de visión, se le fusiona un adaptador LoRA de rango 32 en todas las capas lineales y se le añade una cabeza de scoring de 2 capas que se lee en un token `<opt>` insertado tras cada opción. Está entrenado para tres tareas concretas: verificar si una afirmación o respuesta está respaldada por la evidencia aportada (grounding), comparar dos documentos (contradicciones, ediciones que cambian el significado, afirmaciones añadidas) y juzgar resultados de recuperación y respuestas en un pipeline RAG (relevancia, suficiencia, fidelidad).

Su relevancia actual radica en que ofrece una alternativa determinista y de baja latencia (un solo forward pass, sin generación autorregresiva) para las etapas de verificación y enrutamiento en sistemas RAG, donde un LLM generativo resulta caro y lento. El formato de petición y respuesta sigue la API `/v1/systemone` de TypeSafe, de modo que las mismas definiciones de pregunta pueden enviarse a cualquiera de los dos. La versión es la v1.1 y la licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decodificador de texto de Qwen3.5-4B (sin torre de visión) con adaptador LoRA (rango 32, todas las capas lineales) fusionado, más cabeza de scoring de 2 capas sobre un token `<opt>` |
| Parámetros totales | 4.211.695.617 (4,21B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens máximos de entrada (estado, pregunta y opciones juntos); entradas más largas lanzan error en lugar de truncarse |
| Tipos de cuantización | bfloat16 (8,4 GB); versiones MLX cuantizadas para Apple silicon (según la model card) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; código del modelo incluido en el repositorio (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte del decodificador de texto de Qwen3.5-4B, al que se le retira la torre de visión. Sobre esa base se entrena un adaptador LoRA de rango 32 aplicado a todas las capas lineales, que posteriormente se fusiona en los pesos. La pieza diferencial es la cabeza de scoring de 2 capas, que se lee en un token `<opt>` añadido después de cada opción, lo que permite obtener directamente una distribución de probabilidad sobre las respuestas candidatas sin generar texto. El resultado es un clasificador de decisión con 4,21B de parámetros en bfloat16.

El entrenamiento se orienta a tres tareas: grounding (verificar si una afirmación se sostiene sobre la evidencia), comparación de documentos (contradicciones, cambios de significado, afirmaciones añadidas) y evaluación de pipelines RAG (relevancia, suficiencia y fidelidad). La calibración se realiza mediante temperature scaling por tipo de pregunta y número de opciones, ajustada sobre el split `calibration` del dataset tokimoa/uratori-ja-eval y aplicada por defecto. El modelo se entrenó mayoritariamente con criterios explícitos para las preguntas noul, por lo que se recomienda redactarlos. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Clasificación de decisión en un único forward pass, sin generación de texto autorregresiva.
- Preguntas noul (sí/no) con probabilidad de "sí" y criterios opcionales para `true`/`false`.
- Preguntas choice con entre 2 y 8 opciones etiquetadas; devuelve la opción elegida, las probabilidades y una medida de confianza.
- Preguntas score con escala ordinal de 2 a 10 niveles; devuelve el nivel esperado, las probabilidades, la leyenda y la confianza.
- Grounding: verificación de si una afirmación o respuesta está respaldada por la evidencia suministrada.
- Comparación de documentos: detección de contradicciones, ediciones que cambian el significado y afirmaciones añadidas.
- Evaluación de RAG: relevancia de pasajes recuperados, suficiencia para responder y fidelidad de la respuesta.
- Soporte de múltiples preguntas en una misma llamada, que comparten el estado y se juzgan de forma independiente.
- Calibración de probabilidades mediante temperature scaling por tipo de pregunta y número de opciones.
- Servidor HTTP compatible con `/v1/systemone` incluido en el repositorio de código.
- No soporta tool calling, agentes, visión, audio ni generación de texto.

## Casos de uso

- Verificación de respuestas en RAG: dado un conjunto de pasajes recuperados y la respuesta generada por un LLM, el modelo evalúa con preguntas choice o noul si la respuesta está respaldada por la evidencia, y permite enrutar los casos de baja confianza a un modelo mayor o a revisión humana.
- Detección de contradicciones entre versiones de documentos: comparando dos textos como estado, el modelo señala si existen partes incompatibles o ediciones que cambian el significado, útil en control de versiones documentales y cumplimiento normativo.
- Filtrado de resultados de recuperación: con preguntas de tipo score, se puntúa la relevancia de cada pasaje recuperado respecto a la consulta, permitiendo descartar pasajes irrelevantes antes de pasarlos al generador.
- Evaluación de suficiencia de contexto: antes de invocar un LLM generativo, el modelo comprueba si los pasajes recuperados bastan para responder la pregunta, evitando generaciones sin fundamento.
- Enrutamiento de confianza en pipelines de atención al cliente: el modelo clasifica si una respuesta candidata es correcta o contradictoria y, según la probabilidad calibrada, decide si responder automáticamente o escalar a un agente humano.
- Auditoría de fidelidad en producción: integrado como paso de control en un pipeline de generación aumentada, verifica de forma determinista y de baja latencia (un forward pass) que las respuestas emitidas no contradicen las fuentes internas.
- Clasificación ordinal de calidad de textos japoneses: con preguntas score de 2 a 10 niveles, se puede puntuar la calidad, toxicidad o adecuación de un texto según criterios explícitos, sin necesidad de un LLM generativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica un rendimiento de aproximadamente 100 ms por pregunta en una RTX 5090 con batch de 8.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12 GB de memoria de GPU según la model card; los pesos en bfloat16 ocupan 8,4 GB.
- GPU recomendadas: RTX 5090 (referencia de latencia de la model card); cualquier GPU con al menos 12 GB de VRAM.
- Cabe en GPU de consumo: sí, en modelos con 12 GB o más (por ejemplo, RTX 4090, RTX 5090, RTX 4080 de 16 GB).
- Opciones de despliegue: transformers (>=5.18) con `trust_remote_code=True`; servidor HTTP propio compatible con `/v1/systemone` mediante `python -m uratori.serve.app --model tokimoa/uratori-ja-4b --device cuda`; versiones cuantizadas MLX para Apple silicon con runner propio.
- Latencia y throughput: aproximadamente 100 ms por pregunta en RTX 5090 con batch de 8.
- Alternativas de menor tamaño de la misma familia: uratori-ja-310m (CPU) y uratori-ja-2b (GPU pequeña); uratori-ja-9b es más preciso y requiere una GPU mayor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uratori-ja-4b | 4,21B | 4.096 tokens | Modelo de decisión (clasificación) | Apache 2.0 | Hugging Face |
| uratori-ja-2b | No disponible | No disponible | Modelo de decisión (clasificación) | No disponible | Hugging Face |
| uratori-ja-9b | No disponible | No disponible | Modelo de decisión (clasificación) | No disponible | Hugging Face |
| uratori-ja-310m | No disponible | No disponible | Modelo de decisión (clasificación, CPU) | No disponible | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento entre estas variantes. La model card solo indica que la variante de 9B es más precisa y la de 310M funciona en CPU.

## Limitaciones y advertencias

- Solo soporta japonés; no está entrenado para otros idiomas, imágenes ni entradas de más de 4.096 tokens.
- No genera ni reescribe texto: es exclusivamente un modelo de decisión.
- No verifica afirmaciones contra conocimiento del mundo; solo compara la afirmación con el texto suministrado.
- No debe usarse para decisiones totalmente automatizadas con consecuencias legales, financieras o de seguridad; la probabilidad debe emplearse como señal con supervisión humana.
- La medida `confidence` refleja cuán puntiaguda es la distribución, no la probabilidad de acertar.
- Las probabilidades se calibran por defecto con temperature scaling; con `calibrate=False` se obtiene el softmax sin calibrar.
- Se recomienda redactar criterios explícitos en las preguntas noul, ya que el modelo se entrenó mayoritariamente con ellos.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de calibración deficiente fuera de la distribución de entrenamiento.
- Es una implementación independiente inspirada en Jev de TypeSafe y no está afiliada a TypeSafe.

## Enlaces

- Hugging Face: https://huggingface.co/tokimoa/uratori-ja-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 310M: https://huggingface.co/tokimoa/uratori-ja-310m
- Variante 2B: https://huggingface.co/tokimoa/uratori-ja-2b
- Variante 9B: https://huggingface.co/tokimoa/uratori-ja-9b
- Dataset de evaluación: tokimoa/uratori-ja-eval (referenciado en la model card)
- Repositorio de código (entrenamiento, evaluación y servidor `/v1/systemone`): https://github.com/tokimoa/uratori
