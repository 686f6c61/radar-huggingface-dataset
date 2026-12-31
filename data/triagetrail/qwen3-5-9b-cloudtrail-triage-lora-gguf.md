# triagetrail/qwen3.5-9b-cloudtrail-triage-lora-GGUF

## Resumen

CloudTrail triage (GGUF) es una colección de cuantizaciones GGUF del adaptador LoRA `triagetrail/qwen3.5-9b-cloudtrail-triage-lora` fusionado sobre el modelo base Qwen/Qwen3.5-9B, publicada por el usuario `triagetrail`. Su función es muy acotada: recibe un único evento de AWS CloudTrail y devuelve un veredicto de triaje (benign, suspicious o malicious), la señal que ha determinado la clasificación y el siguiente paso recomendado. El modelo está orientado a flujos de detección y respuesta en entornos AWS, donde la revisión manual de eventos es costosa.

La relevancia de esta publicación es práctica más que arquitectónica: empaqueta un modelo especializado de 9B parámetros en formatos listos para ejecutarse localmente con Ollama o llama.cpp, algo útil para equipos de seguridad que no quieren enviar logs de infraestructura a APIs externas. El autor reporta 178 de 190 prompts correctos sobre 150 eventos retenidos, frente a 13 de 190 del modelo base sin ajustar, lo que ilustra el salto de rendimiento que aporta el adaptador.

Es un modelo muy joven (creado y actualizado el 31 de diciembre de 2026) y con cero descargas en el momento de la consulta, por lo que debe tratarse como un experimento reproducible más que como un componente listo para producción sin validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.5-9B con adaptador LoRA fusionado |
| Parametros totales | No disponible de forma verificada (el recuento sin verificar no permite inferir el tamaño real; los ficheros GGUF publicados pesan 5.7 GB en Q4_K_M y 9.5 GB en Q8_0) |
| Parametros activos | No aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp y Ollama); el adaptador original está en el repositorio `triagetrail/qwen3.5-9b-cloudtrail-triage-lora` |

## Arquitectura y entrenamiento

El modelo resultante es Qwen/Qwen3.5-9B con un adaptador LoRA fusionado en los pesos. No se publican detalles sobre el procedimiento de ajuste (volumen de datos, composición del dataset, uso de RLHF o DPO, hiperparámetros) ni sobre innovaciones técnicas del adaptador. La información disponible se limita al propósito: clasificación de eventos CloudTrail con una salida estructurada de tres campos (veredicto, señal decisiva y siguiente paso).

El autor indica que la evaluación se realizó sobre 150 eventos retenidos, con 190 prompts en total, donde el adaptador acertó 178 y el base sin ajustar solo 13. También advierte de que las cuantizaciones GGUF presentan una pequeña deriva en detalles finos respecto al adaptador de 4 bits usado para obtener esas cifras. Los repositorios incluyen un `Modelfile` para Ollama con el system prompt y la plantilla de chat empleada durante el ajuste, lo que sugiere que el rendimiento depende de respetar ese formato.

## Capacidades

- Triaje de eventos AWS CloudTrail individuales con salida estructurada: veredicto (`benign`, `suspicious`, `malicious`), señal determinante y siguiente paso.
- Clasificación binaria y de tres clases orientada a detección de amenazas, ajustada específicamente con eventos de ese servicio.
- Inferencia conversacional con plantilla de chat definida en el `Modelfile` incluido.
- Ejecución local en inglés mediante llama.cpp y Ollama (se requiere Ollama 0.40.26 o superior por la arquitectura Qwen3.5).
- Compatibilidad con endpoints del repositorio (`endpoints_compatible` según los tags).
- No se documentan capacidades de tool calling, uso de agentes, razonamiento multi-paso, matemáticas, generación de código ni multimodalidad; el alcance declarado es estrictamente el triaje de un evento.

## Casos de uso

- Triaje automático de eventos en un pipeline de SIEM: enviar cada evento de CloudTrail al modelo para obtener veredicto y siguiente paso, y enrutar solo los marcados como `suspicious` o `malicious` a revisión humana, reduciendo el volumen del análisis manual.
- Enriquecimiento de alertas en un SOC: el campo de "siguiente paso" permite generar automáticamente una acción sugerida en tickets o runbooks de respuesta, siempre que se respete el formato de prompt del `Modelfile`.
- Filtrado previo de logs en entornos con restricciones de privacidad: al ejecutarse en GGUF local con Ollama o llama.cpp, se evita enviar trazas de cuentas AWS a servicios de terceros, algo relevante para datos de producción con requisitos de residencia o confidencialidad.
- Educación y validación de reglas de detección: útil para contrastar reglas lógicas propias (por ejemplo, detectar `StopLogging`) frente a la explicación de la señal decisiva que devuelve el modelo, en un entorno de laboratorio con eventos anonimizados.
- Prototipado offline en una estación de análisis: gracias a los 5.7 GB del build Q4_K_M, un analista puede probar clasificaciones en local con llama-cli sobre eventos exportados desde CloudTrail.
- Evaluación comparativa de adaptadores LoRA: el repositorio sirve como base reproducible para medir el impacto de cuantizar un adaptador de seguridad y calibrar la pérdida de precisión en los ficheros Q4_K_M y Q8_0.
- Generación de conjuntos de prompts de prueba: el modelo puede usarse para etiquetar borradores de eventos y crear un corpus de croquis que luego se revise manualmente antes de incorporarse a un dataset de entrenamiento.

## Benchmarks y rendimiento

Métricas reportadas por el autor sobre 150 eventos retenidos, con 190 prompts:

| Modelo | Prompts correctos | Total prompts |
|---|---|---|
| Adapter 4 bits (referencia, sobre 150 eventos retenidos) | 178 | 190 |
| Qwen/Qwen3.5-9B sin ajustar | 13 | 190 |

Desglose parcial disponible: el autor indica que el modelo es más débil en la clase `suspicious`, con 4 de 16 aciertos en eventos retenidos de esa categoría. No se publican resultados de MMLU, HumanEval, GSM8K ni de benchmarks generalistas en la información disponible.

## Requisitos de hardware

- El tamaño del repo es de 15.2 GB y los ficheros GGUF pesan 5.7 GB (Q4_K_M) y 9.5 GB (Q8_0); la VRAM debe dimensionarse según el tamaño del fichero más el margen del runtime (KV cache y buffers), no a partir del recuento de parámetros sin verificar.
- El fichero Q4_K_M (5.7 GB) permite ejecución en GPU de consumidor con memoria suficiente; el Q8_0 (9.5 GB) exige tarjetas de gama alta o combinar GPU y CPU. No hay datos oficiales de VRAM recomendada.
- No se indican GPU concretas recomendadas (A100, H100, RTX 4090, etc.) ni cifras de latencia o throughput.
- Opciones de despliegue documentadas: Ollama (v0.40.26 o superior por la arquitectura Qwen3.5) y llama.cpp (`llama-cli`), usando el `Modelfile` y el system prompt incluidos.
- No se documenta compatibilidad con vLLM, TGI u otros servidores de inferencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (triaje de eventos CloudTrail mediante un LoRA sobre un 9B). La comparación más directa que puede establecerse con los datos proporcionados es con el propio modelo base:

| Modelo | Ajuste | Prompts correctos (150 eventos, 190 prompts) | Licencia |
|---|---|---|---|
| CloudTrail triage LoRA (Qwen3.5-9B) | LoRA específico de triaje | 178 de 190 | Apache 2.0 |
| Qwen/Qwen3.5-9B | Sin ajustar | 13 de 190 | No disponible en la información facilitada |

Otros modelos de seguridad comparables: no disponible.

## Limitaciones y advertencias

- Es un modelo de triaje de un único evento, no un asistente de seguridad general; usarlo como sustituto de un SIEM o de reglas de detección sería incorrecto.
- La clase `suspicious` es la más débil (4 de 16 aciertos en eventos retenidos), por lo que los falsos negativos en esa categoría son un riesgo real en producción.
- Las cuantizaciones GGUF introducen una pequeña deriva respecto al adaptador de 4 bits con el que se calcularon las cifras; conviene revalidar umbrales y salidas si se cambia de cuantización.
- El alcance es solo inglés: el propio tag del repositorio indica únicamente `en`.
- Riesgo de alucinación no documentado por el autor, aunque el modelo busca generar una señal decisiva y una siguiente acción, campos que un operador puede encontrar plausibles pero incorrectos; deben revisarse en cualquier flujo automatizado.
- Cualquier decisión crítica (aislamiento de cuentas, revocación de credenciales) debe mantener confirmación humana: el modelo aporta una sugerencia, no una autorización.
- No se documentan sesgos conocidos, pero al ser un modelo ajustado sobre un conjunto privado de 150 eventos de evaluación, la generalización a entornos y servicios AWS no cubiertos en el entrenamiento es incierta.
- Licencia Apache 2.0 declarada, con la reserva de verificar las condiciones del modelo base Qwen/Qwen3.5-9B, que no aparecen detalladas en la información disponible.
- Reputación del repositorio: cero descargas y cero likes en la fecha de creación, sin validación independiente ni réplica de los resultados en este momento.

## Enlaces

- [Repositorio GGUF en Hugging Face](https://huggingface.co/triagetrail/qwen3.5-9b-cloudtrail-triage-lora-GGUF)
- [Adaptador LoRA original](https://huggingface.co/triagetrail/qwen3.5-9b-cloudtrail-triage-lora)
- Modelo base: Qwen/Qwen3.5-9B (no se incluye enlace oficial en la información proporcionada)
- Otros enlaces (papers, blogs, demos): no disponibles en la información proporcionada
