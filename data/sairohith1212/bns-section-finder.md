# sairohith1212/bns-section-finder

## Resumen

BNS Section Finder es un adaptador LoRA sobre el modelo base Qwen 3.5 4B, desarrollado por sairohith1212, que resuelve un problema muy concreto del ámbito legal indio: la sustitución del Código Penal de la India de 1860 (IPC) por el Bharatiya Nyaya Sanhita de 2023 (BNS), que entró en vigor el 1 de julio de 2024 y renumeró todos los artículos. Los modelos de propósito general siguen citando el código derogado, y este adaptador enseña al modelo base a convertir referencias entre ambos códigos, a reconocer secciones sin sucesor y a sugerir secciones del BNS a partir de una descripción de hechos en inglés o télugu.

El adaptador se distribuye como un repositorio PEFT de 0,2 GB, con licencia Apache 2.0, y está entrenado para responder únicamente con referencias de sección (por ejemplo, `BNS 303(2)` o `NONE`), sin explicaciones adicionales. Está pensado como primera ayuda de consulta, no como asesoramiento jurídico. El modelo base Qwen 3.5 4B aporta la capacidad de razonamiento y el soporte multilingüe, mientras que el adaptador inyecta el conocimiento del nuevo código.

La relevancia actual es doble: por un lado, cubre una necesidad real de abogados, estudiantes y ciudadanos en India que manejan documentación con referencias al IPC; por otro, es un ejemplo de adaptación de bajo coste con datos generados y verificados contra fuentes oficiales, entrenado con las herramientas de Adaption (Adaptive Data y AutoScientist) para el Adaptive Intelligence Challenge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adapter) sobre transformer Qwen 3.5 4B |
| Parametros totales | no disponible (adaptador LoRA sobre base de 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen 3.5 4B) |
| Tipos de cuantizacion | no disponible (el adaptador se puede fusionar y cuantizar como el base) |
| Idiomas soportados | télugu (te) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), fusionable con el base |
| Modelo base | Qwen/Qwen3.5-4B |
| Libreria | PEFT |
| Tamaño del repositorio | 0,2 GB |
| Pipeline | text-generation |
| Fecha de creación | 2026-12-11 |

## Arquitectura y entrenamiento

El adaptador sigue la arquitectura LoRA estándar sobre el modelo Qwen 3.5 4B, un transformer denso de 4.000 millones de parámetros. El adaptador se entrena con las herramientas de Adaption (Adaptive Data y AutoScientist) y se distribuye como pesos PEFT que pueden fusionarse con el modelo base mediante `merge_and_unload()`. No se especifica el rango de LoRA ni los módulos objetivo en la información disponible.

Los datos de entrenamiento consisten en 17.172 pares de pregunta y respuesta, generados a partir de una tabla canónica extraída de fuentes oficiales: el BNS publicado en la Gaceta y las tablas de comparación IPC-BNS del Gobierno. Ninguna respuesta se generó con un modelo. La tabla cubre las 358 secciones del BNS. El adaptador se entrenó con el modo de pensamiento desactivado y con una instrucción de sistema fija que exige respuestas con solo la referencia de sección, separadas por punto y coma, o `NONE` cuando no hay correspondencia.

## Capacidades

- Conversión de secciones del IPC al BNS y viceversa, incluyendo subsecciones entre paréntesis.
- Detección de secciones derogadas, eliminadas o inexistentes, respondiendo `NONE`.
- Identificación de la sección del BNS aplicable a partir de una descripción de hechos (fact pattern).
- Comprensión de preguntas en inglés, en télugu con escritura télugu, en télugu transliterado al alfabeto latino y en mezcla télugu-inglés.
- Respuestas concisas limitadas a referencias de sección, sin explicaciones ni texto adicional.
- Soporte de conversación de un solo turno con instrucción fija; no se documenta soporte de tool calling ni de agentes multi-paso.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en el adaptador.

## Casos de uso

- Conversión de expedientes antiguos: un juzgado o despacho que digitaliza un charge sheet con referencias al IPC puede pasar cada sección al BNS de forma automática, reduciendo errores de transcripción manual.
- Asistencia a estudiantes de derecho: consultas rápidas del tipo "¿qué sección del BNS sustituye al IPC 420?" con respuesta inmediata y verificable contra el texto de la ley.
- Atención ciudadana en télugu: un portal de información legal puede aceptar consultas en télugu escrito o transliterado y devolver la sección del BNS correspondiente, gracias al entrenamiento específico en las tres formas de escritura.
- Triaje de denuncias: a partir de un resumen de hechos, el modelo sugiere una o varias secciones del BNS como primera orientación para que un profesional las valide; es adecuado porque se ha entrenado para no inventar secciones y para devolver `NONE` cuando no hay correspondencia.
- Verificación de citas legales en documentos: un pipeline de revisión puede comprobar si las secciones del BNS citadas en un escrito existen realmente, ya que el modelo detecta secciones inexistentes con alta fiabilidad según los resultados publicados.
- Formación interna en despachos: ejercicios de correspondencia IPC-BNS con corrección automática, usando el modelo como generador de preguntas y respuestas de referencia.
- Búsqueda en jurisprudencia histórica: al consultar sentencias anteriores a julio de 2024, el modelo traduce las secciones citadas al código vigente para facilitar la comparación.

## Benchmarks y rendimiento

Los resultados publicados en la model card provienen de un benchmark propio de 641 preguntas con respuesta exacta y de 64 casos reales (128 prompts en inglés y télugu) extraídos de autos de libertad provisional de tribunales superiores.

| Métrica | Qwen 3.5 4B sin ajustar | Este modelo |
|---|---|---|
| Puntuación global (media de cuatro filas) | 5,3% | 89,1% |
| Patrones de hechos (ejemplos no vistos) | 0,0% | 67,7% |
| Trampas (secciones derogadas o inexistentes, respuesta `NONE`) | 13,9% | 94,0% |
| Preguntas en télugu (tres formas de escritura) | 7,3% | 98,3% |
| Mapeo IPC/BNS y títulos de sección en inglés | 0,0% | 96,4% |
| Cita el código derogado cuando se pide el BNS | 42,9% | 0,0% |
| Inventa una sección inexistente | 20,9% | 0,0% |

Por tarea, con coincidencia exacta: IPC a BNS 98,9%, BNS a IPC 93,1%, título de sección a BNS 100,0%, trampas 94,0%, patrones de hechos 59,6% exacto y 67,7% a nivel de sección.

En los 64 casos reales:

| Métrica | Qwen 3.5 4B sin ajustar | Este modelo |
|---|---|---|
| Al menos una sección correcta | 3,9% | 33,6% |
| Precisión / recall / F1 a nivel de sección | 0,8% / 2,1% / 1,1% | 28,9% / 19,2% / 23,1% |
| Cita el código derogado | 27,3% | 0,0% |
| Inventa una sección | 39,8% | 0,8% |
| Inglés / télugu: al menos una sección correcta | 4,7% / 3,1% | 28,1% / 39,1% |

## Requisitos de hardware

- VRAM estimada: el adaptador en sí ocupa 0,2 GB; el modelo base Qwen 3.5 4B en bfloat16 requiere aproximadamente 8 GB de VRAM, y en cuantización de 4 bits puede bajar a unos 3-4 GB (estimación orientativa, no publicada por el autor).
- GPU recomendadas: el autor documenta el uso de dos GPU T4 en Kaggle para la evaluación; una RTX 3090, RTX 4090, A100 o H100 son suficientes para inferencia en bfloat16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bfloat16, y en tarjetas de 6 GB con cuantización de 4 bits.
- Opciones de despliegue: transformers con PEFT (ruta documentada y usada para todos los resultados), fusionando el adaptador con `merge_and_unload()`; también es posible exportar a GGUF para llama.cpp u Ollama tras la fusión, aunque no está documentado por el autor. vLLM y TGI son viables una vez fusionado el adaptador, pero tampoco se documentan.
- Latencia y throughput: no disponibles. La generación está limitada a 40 tokens nuevos con decodificación greedy (`do_sample=False`), lo que mantiene la latencia baja en cualquier GPU moderna.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BNS Section Finder (este) | Adaptador sobre 4B | no disponible | Conversión IPC-BNS y télugu | Apache 2.0 | Hugging Face |
| Qwen 3.5 4B sin ajustar | 4B | no disponible | Propósito general | Apache 2.0 | Hugging Face |
| Modelos legales indios de propósito general | no disponible | no disponible | Legal general | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos especializados en la conversión IPC-BNS en la información proporcionada, por lo que la comparativa cuantitativa se limita al modelo base sin ajustar, que obtiene 5,3% frente al 89,1% de este adaptador en el benchmark propio.

## Limitaciones y advertencias

- No es asesoramiento jurídico: el propio autor lo describe como una ayuda de consulta y recomienda verificar siempre la sección sugerida contra el texto de la ley.
- En casos reales solo encuentra al menos una sección correcta en el 33,6% de los casos, con un F1 de 23,1% a nivel de sección; no es fiable como respuesta única para un caso concreto.
- Las respuestas en télugu del conjunto de evaluación de casos reales fueron redactadas automáticamente y no han sido revisadas línea por línea por un hablante nativo, por lo que la mitad en télugu de esos resultados es provisional.
- El adaptador está entrenado con una instrucción de sistema fija y con el modo de pensamiento desactivado; usarlo con otra instrucción o con thinking activado puede degradar los resultados.
- No se documentan sesgos específicos, pero al estar entrenado exclusivamente con el BNS indio, no cubre otros ordenamientos ni legislación estatal.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la exactitud de las referencias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de los resultados publicados.
- El modelo base Qwen 3.5 4B tiene su propia licencia y limitaciones, que se aplican al adaptador fusionado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sairohith1212/bns-section-finder
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento y benchmark: https://huggingface.co/datasets/sairohith1212/bns-section-finder-data
- Código, constructores de datos, benchmark y scorers: https://github.com/sairohiththammana/bns-section-finder
