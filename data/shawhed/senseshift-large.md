# shawhed/SenseShift-large

## Resumen

SenseShift-large es un modelo encoder de 396 millones de parámetros desarrollado por el autor independiente shawhed, construido sobre `answerdotai/ModernBERT-large`. Su propósito es el control continuo de sentimiento en generación de texto: reescribe cualquier oración de un pasaje —o inserta una nueva— con un valor de sentimiento objetivo en una escala continua de −1,0 a +1,0, condicionado por el contexto que la rodea. A diferencia de los modelos generativos autoregresivos habituales, emplea un encoder bidireccional enmascarado, de modo que cada token generado atiende tanto al texto anterior como al posterior, lo que permite sustituir una frase en medio de un párrafo sin reescribir el resto.

El mecanismo central es un vocabulario de control: 21 tokens especiales que representan valores de sentimiento en una rejilla de 0,1, añadidos al tokenizador de ModernBERT. Durante el entrenamiento, cada oración del pasaje se puntúa con VADER y se prefija con su token de sentimiento; después se enmascara una oración y el modelo debe reconstruirla a partir del token asignado y del contexto bilateral. En inferencia se invierte el proceso: se fija el sentimiento deseado en la oración objetivo, se enmascaran sus palabras y se rellenan las máscaras mediante búsqueda por haces.

El modelo ha sido aceptado en EMNLP 2026 y se publica con licencia Apache 2.0. Es relevante como alternativa no autoregresiva y de bajo coste computacional para control de atributos en texto, así como por su utilidad práctica en aumento de datos, pruebas de robustez y edición de estilo, tareas donde los modelos decoder de gran tamaño resultan sobredimensionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (ModernBERT-large), masked language model |
| Parametros totales | 395.903.189 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de ModernBERT-large) |
| Tipos de cuantizacion | No disponible (pesos safetensors en fp32/bf16; no se documentan GGUF ni otras) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-large, un encoder transformer bidireccional con atención de secuencia completa y sin mecanismo causal. Sobre esa base se añaden 21 tokens especiales que codifican el nivel de sentimiento en una rejilla de 0,1 entre −1,0 y +1,0, formando un vocabulario de control continuo. La cabeza de modelado de lenguaje enmascarado (fill-mask) es la que produce la generación: no hay decodificación autoregresiva, sino relleno de posiciones enmascaradas mediante búsqueda por haces con `beam_size` configurable (por defecto 2).

El procedimiento de entrenamiento consiste en puntuar cada oración del pasaje con VADER, prefijarla con su token de sentimiento correspondiente y enmascarar una de ellas. El modelo aprende así a reconstruir la oración a partir del token objetivo y del texto en ambas direcciones, lo que le obliga a satisfacer simultáneamente la restricción de sentimiento y la coherencia con las oraciones vecinas. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del corpus ni si hubo etapas de RLHF o DPO; el ajuste se realiza sobre la tarea de reconstrucción supervisada descrita. La innovación principal es el uso de un encoder bidireccional como generador controlable, lo que habilita la edición de oraciones intermedias sin regenerar el pasaje completo.

## Capacidades

- Reescritura de oraciones con sentimiento objetivo en escala continua de −1,0 a +1,0, con resolución de 0,1.
- Inserción de oraciones nuevas en una posición concreta de un pasaje, con sentimiento controlado.
- Generación condicionada por contexto bilateral: el modelo aprovecha entidades y términos de las oraciones anteriores y posteriores (por ejemplo, arrastra nombres propios como "Lotus 2" o "tunnel" al texto generado).
- Control de longitud aproximada mediante el parámetro `num_masks`, que determina el número de posiciones enmascaradas.
- Modo de sentimiento aleatorio (`sentiment="random"`) para generación de variantes.
- Selección determinista mediante `seed` para reproducibilidad de índices y valores muestreados.
- Generación no autoregresiva con búsqueda por haces configurable.
- Capacidad de aumento de datos: producción de paráfrasis con valores de sentimiento conocidos.
- No dispone de tool calling, function calling, razonamiento multi-paso, visión ni audio.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Asistente de escritura de ficción: el modelo permite ajustar el arco emocional de un borrador oración a oración, oscureciendo un punto de giro o suavizando un desenlace, sin tocar la prosa circundante. La naturaleza bidireccional del encoder garantiza que la frase reescrita encaje con lo que viene después.
- Edición de reseñas y textos comerciales: se puede retunear el tono de un testimonio o una descripción de producto manteniendo los detalles concretos, fijando el sentimiento objetivo (por ejemplo, +0,8) y dejando que el modelo reformule solo la oración seleccionada.
- Aumento de datos para clasificadores de sentimiento: generar paráfrasis de un corpus con valores objetivo conocidos permite equilibrar conjuntos sesgados o construir pares mínimos que difieren en sentimiento pero comparten contexto, algo útil para entrenar modelos más robustos.
- Pruebas de contrafactuales y robustez: modificar el sentimiento de exactamente una oración manteniendo el resto fijo permite sondear clasificadores downstream y medir su sensibilidad a cambios localizados.
- Investigación en generación controlable: sirve como línea base no autoregresiva para el control continuo de atributos y como banco de pruebas para estudiar hasta dónde se puede forzar la señal de control en inferencia.
- Generación de variantes de copy para marketing: producir versiones de un mismo mensaje con distinta carga emocional (positiva, neutra, negativa) para pruebas A/B, con la ventaja de que el modelo es pequeño (396 M) y puede ejecutarse en CPU o GPU modesta.
- Anonimización de tono en documentación técnica: neutralizar oraciones excesivamente valorativas en notas de versión o informes, fijando el sentimiento a 0,0 y conservando los datos concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 1,6 GB en safetensors; en fp32 la inferencia requiere aproximadamente 1,6 GB de memoria para los pesos, más overhead de activaciones. En bf16 o fp16 se reduce a unos 0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior ofrece margen holgado. Para lotes grandes, A100 o H100 no son necesarias pero aceleran el throughput.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU consumer modernas (GTX 1660, RTX 20xx/30xx/40xx) e incluso en CPU para uso interactivo con latencias aceptables dado el tamaño del modelo.
- Opciones de despliegue: el código de inferencia se distribuye en el propio repo (`senseshift`), con dependencias de `torch`, `transformers`, `huggingface-hub` y `nltk`. No se documentan integraciones con vLLM, TGI, llama.cpp u Ollama, y la model card marca `inference: false` en los metadatos de pipeline, lo que sugiere que no está pensado para los pipelines estándar de transformers sin el código auxiliar.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La búsqueda por haces con `beam_size=2` y la naturaleza no autoregresiva (relleno de máscaras en una sola pasada por haz) sugieren una latencia baja en comparación con decoders del mismo tamaño.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseShift-large | 396 M | No disponible | Encoder bidireccional con control continuo de sentimiento | Apache 2.0 | Hugging Face |
| SenseShift-base | 150 M | No disponible | Igual, sobre ModernBERT-base | Apache 2.0 | Hugging Face |
| ModernBERT-large (base) | 396 M | No disponible | Encoder bidireccional sin control de atributos | Apache 2.0 | Hugging Face |
| Decoders generativos de ~400 M (p. ej. GPT-2 medium, Pythia-410M) | ~350-410 M | 1k-2k tokens tipicamente | Generación autoregresiva sin control de sentimiento nativo | Variable | Hugging Face |

La comparación directa con decoders generativos resulta desigual: SenseShift-large no compite en generación libre ni en razonamiento, sino en edición controlada de oraciones con coherencia contextual. Frente a su modelo base, la diferencia es la incorporación del vocabulario de control y el procedimiento de enmascaramiento que habilita la reescritura dirigida. No se dispone de datos de rendimiento comparativo publicados en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- El sentimiento se puntúa con VADER, un lexicón basado en reglas; esto puede introducir sesgos en la definición de sentimiento (por ejemplo, ironía, sarcasmo o dominios especializados) y afectar a la fidelidad del control.
- Riesgo de alucinación y de deriva semántica: al reescribir una oración para forzar un sentimiento, el modelo puede introducir detalles no presentes en el original o alterar el significado factual.
- La generación no es autoregresiva y depende de búsqueda por haces; la calidad puede degradarse con oraciones muy largas o con `num_masks` mal ajustado.
- No dispone de tool calling, agentes, visión ni capacidades multimodales.
- El metadato `inference: false` y la necesidad de código auxiliar del repo implican que no se integra directamente en pipelines estándar de transformers sin trabajo adicional.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y con pocas descargas (144) y un solo like, lo que indica escasa validación externa.
- No se han publicado resultados de benchmarks en la información disponible, por lo que no es posible evaluar su calidad frente a alternativas con datos objetivos.
- El tamaño del repo (1,6 GB) y la inclusión de código de inferencia implican revisar el código antes de desplegarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shawhed/SenseShift-large
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- SenseShift-base: https://huggingface.co/shawhed/SenseShift-base
