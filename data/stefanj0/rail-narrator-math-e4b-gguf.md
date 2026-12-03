# stefanj0/rail-narrator-math-e4b-GGUF

## Resumen

rail-narrator-math-e4b-GGUF es una versión cuantizada en formato GGUF de un ajuste fino del modelo google/gemma-4-E4B-it, desarrollado por el usuario stefanj0. Su propósito es muy específico: convertir expresiones matemáticas y pasajes con notación de documentos académicos en texto plano que pueda ser leído en voz alta por un motor de síntesis de voz. Nace del proyecto rail-narrator, un lector de documentos de código abierto que lee PDFs en voz alta, incluidas las fórmulas.

El problema que resuelve es concreto: los lectores de pantalla convencionales no saben interpretar LaTeX ni notación matemática, y los motores de texto a voz no pueden pronunciar símbolos como subíndices, exponentes o letras griegas. Este modelo reescribe cada pasaje matemático en lenguaje hablado ("sigma t al cuadrado", "x sub t igual a beta por x sub t menos uno") sin inventar significado cuando no está seguro.

Técnicamente es un ajuste fino sobre un modelo multimodal de la familia Gemma 4 con 7.463.013.674 parámetros totales, publicado bajo licencia Apache 2.0. Se distribuye exclusivamente en formato GGUF para su uso con llama.cpp, con cuantizaciones Q4_K_M (con importance matrix) y Q8_0, más el proyector multimodal original en BF16 necesario para procesar los recortes de página como imágenes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4), ajuste fino sobre google/gemma-4-E4B-it |
| Parámetros totales | 7.463.013.674 |
| Parámetros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configuración de servicio recomendada con `-c 32768`) |
| Tipos de cuantización | Q4_K_M con importance matrix (imat), Q8_0, proyector multimodal BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer multimodal de aproximadamente 7.460 millones de parámetros que acepta imágenes y texto. El ajuste fino se realizó mediante un adaptador (publicado como `stefanj0/rail-narrator-math-e4b`) entrenado específicamente para la tarea de narración matemática, con un formato de petición fijo denominado `math-interpret/7`. En cada ejemplo de entrenamiento el modelo recibe los recortes de página como imágenes, el texto circundante y la capa de texto del pasaje (con las matemáticas habitualmente corruptas), y produce la frase que debe pronunciarse.

Los datos de entrenamiento no se detallan en la model card, pero sí se menciona que la matriz de importancia (imatrix) de la cuantización Q4_K_M se calculó a partir de las conversaciones de entrenamiento, y que el modelo fue entrenado también con los turnos de reparación que la aplicación envía cuando su validador rechaza una respuesta. La pérdida en validación es de 0,172. El autor indica que el modelo profesor utilizado como referencia (DeepSeek) se equivoca en el 2-4 % de los pasajes, frente al 8-10 % de este ajuste fino.

## Capacidades

- Interpretación de expresiones matemáticas y notación científica para su lectura en voz alta, priorizando el significado en lenguaje llano sobre la transcripción literal.
- Lectura fiel de notación cuando el significado no está claro ("x sub t igual a beta por x sub t menos uno, más un error"), en lugar de adivinar.
- Procesamiento de imágenes: acepta recortes de página como entradas multimodales, lo que le permite ver la fórmula tal como está impresa aunque la capa de texto esté corrupta.
- Manejo de contexto documental: recibe el texto anterior y posterior al pasaje para desambiguar.
- Respuesta a turnos de reparación cuando el validador de la aplicación detecta un problema en la salida.
- Salida en texto plano sin Markdown, sin símbolos, sin LaTeX y sin comillas, lista para el motor de voz.
- Resistencia a inyección de instrucciones: el prompt del sistema trata el texto del documento como datos no confiables.
- Modo de razonamiento desactivado por diseño ("thinking off").

## Casos de uso

- Lectura accesible de artículos académicos: integrado en el lector rail-narrator, convierte cada fórmula de un PDF de arXiv en una frase hablada, permitiendo a personas con discapacidad visual seguir publicaciones de matemáticas, estadística o física sin depender de descripciones manuales.
- Audiolibros técnicos y materiales docentes: un editor puede procesar los PDFs de un curso y generar narraciones de las ecuaciones para estudiantes que estudian en desplazamientos o con fatiga visual.
- Revisión de apuntes y tesis: el modelo permite escuchar un borrador completo, incluidas las fórmulas, para detectar errores de notación o frases que no se entienden al oírlas.
- Preprocesado de corpus científicos para TTS: en un pipeline de generación de audio, este modelo actúa como capa intermedia que normaliza la notación antes de pasarla a un sintetizador de voz convencional.
- Asistencia en el aula para docentes: generar una versión hablada de las transparencias con ecuaciones para alumnos con necesidades de accesibilidad, manteniendo el vocabulario técnico del documento.
- Verificación de legibilidad de fórmulas: el validador de la aplicación (con una tasa de aceptación del 99,9 % en el ajuste fino) puede usarse como filtro de calidad en la producción de material narrado.
- Procesamiento por lotes en CPU: con 18,5 tokens/s en CPU (Q4_K_M, una petición) y 23,3 tokens/s con el drafter MTP, es viable procesar documentos completos en servidores sin GPU dedicada.

## Benchmarks y rendimiento

| Métrica | Sin ajustar | Este ajuste fino |
|---|---|---|
| Lectura incorrecta (300 pasajes reservados) | 22-27 % | 8-10 % (Q4_K_M: 10 %) |
| Aceptación del validador de la aplicación | 97,7 % | 99,9 % |
| Pérdida en validación | no disponible | 0,172 |
| Throughput en CPU (Q4_K_M, 1 petición) | no disponible | ~18,5 tokens/s (23,3 con drafter MTP) |

El profesor de referencia (DeepSeek) se equivoca en el 2-4 % de los mismos pasajes. Los números varían entre 3 y 6 puntos según la ejecución del juez, por lo que solo deben compararse sistemas dentro de una misma ejecución.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa 5,30 GB y el Q8_0 7,97 GB; a ellos se suma el proyector multimodal BF16. Con `-ngl 99` se descargan todas las capas en GPU, por lo que se recomienda al menos 8 GB de VRAM para Q4_K_M y 10-12 GB para Q8_0, dejando margen para el contexto de 32.768 tokens.
- GPU recomendadas: RTX 4090, RTX 3090, A100, H100. Cabe en GPUs de consumo con 8 GB o más para Q4_K_M.
- Despliegue: llama.cpp mediante `llama-server` con endpoint compatible con OpenAI, usando `--jinja`, `--flash-attn on`, `-c 32768` y `--parallel 4`. El autor recomienda servir un modelo por GPU; cuatro peticiones paralelas dan la mayor parte del throughput y añadir más solo incrementa la latencia.
- CPU: funciona enteramente en CPU a unos 18,5 tokens/s (Q4_K_M, una petición), 23,3 con el drafter MTP.
- Latencia: no se publican cifras de latencia por petición; el throughput en CPU es la única referencia disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| rail-narrator-math-e4b (este) | 7,46 B | 32.768 | Narración matemática multimodal | Apache 2.0 | GGUF |
| google/gemma-4-E4B-it (base) | 7,46 B | no disponible | Modelo general multimodal | Apache 2.0 (según modelo base) | safetensors, GGUF |
| DeepSeek (profesor de referencia) | no disponible | no disponible | Modelo general de razonamiento | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos especializados en narración matemática en la información proporcionada.

## Limitaciones y advertencias

- Los errores restantes son mayoritariamente de notación: subíndices leídos como productos, exponentes perdidos (1/2^L como "uno sobre dos L"), flechas de convergencia y alguna invención ocasional. Debe tratarse como ayuda a la lectura, no como transcripción verificada.
- El modelo espera exactamente el formato de petición `math-interpret/7` con el que fue entrenado; un prompt distinto empeora el rendimiento.
- El batching de llama.cpp puede cambiar la redacción entre ejecuciones.
- La evaluación se hizo con jueces de lenguaje automáticos, uno por pasaje, sobre 300 pasajes de 30 papers de arXiv reservados; los resultados pueden no generalizar a otros campos o composiciones tipográficas.
- No hay información sobre idiomas soportados: el prompt del sistema está en inglés y no se documenta comportamiento multilingüe.
- Riesgo de alucinación controlado pero presente: el modelo puede añadir resultados o motivaciones que el pasaje no contiene, aunque se le instruye explícitamente a no hacerlo.
- El texto del documento se trata como dato no confiable para evitar inyección de instrucciones, pero esta defensa no es infalible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-E4B-it.
- El repositorio tiene 738 descargas y 0 likes en el momento de la consulta, lo que sugiere una adopción todavía limitada y poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stefanj0/rail-narrator-math-e4b-GGUF
- Adaptador: https://huggingface.co/stefanj0/rail-narrator-math-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Proyecto rail-narrator: https://sjvrensburg.github.io/rail-narrator/
