# Sevimonline/KUTADGU-Gemma4-E2B-SFT

## Resumen

KUTADGU-Gemma4-E2B-SFT es un modelo de lenguaje especializado en derecho turco, desarrollado por Sevimonline en el marco de una tesis de máster. Se construye sobre Gemma 4 E2B de Google mediante preentrenamiento continuo (CPT) con textos legales turcos y un ajuste fino completo (full fine-tuning) sobre aproximadamente 296.000 pares de pregunta y respuesta extraídos de legislación y jurisprudencia turca. El modelo tiene 5.031.222.563 parámetros totales según los metadatos del Hub y un contexto de entrenamiento de 8.192 tokens.

El modelo responde a preguntas legales en turco citando la norma o sentencia en la que se basa, aplicando la regla al caso concreto y señalando plazos, excepciones y condiciones. Está diseñado para funcionar tanto con conocimiento interno de la legislación como con fragmentos de normativa etiquetados que el usuario aporta en el mensaje, un patrón habitual en sistemas de recuperación aumentada (RAG) sobre corpus legales.

Su relevancia radica en que es un modelo pequeño (rango de 2B activos, aunque con 5B de pesos totales) orientado a un dominio muy específico y a un idioma con menos cobertura en modelos generalistas, lo que permite desplegarlo en hardware modesto para asistencia jurídica en turco. Es un modelo de investigación: no sustituye el asesoramiento legal y debe verificarse siempre contra la fuente oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 E2B (modelo de texto tipo transformer; detalles internos no disponibles) |
| Parametros totales | 5.031.222.563 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens (longitud de contexto usada en el ajuste fino) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | turco (tr) |
| Licencia | Gemma (Gemma Terms of Use y Prohibited Use Policy) |
| Formato de pesos | safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E2B, un modelo de texto de la familia Gemma 4 de Google. Sobre esa base se aplicó un preentrenamiento continuo (KUTADGU CPT) con textos legales turcos, seguido de un ajuste fino completo sobre aproximadamente 296.000 ejemplos de pregunta y respuesta de legislación y jurisprudencia turca. El ajuste se realizó durante 1 época con tasa de aprendizaje 1e-5 y longitud de contexto de 8.192 tokens, finalizando el 15 de diciembre de 2026 en el superordenador MareNostrum 5 (EuroHPC). Los pesos se publican en bf16, convertidos desde los pesos maestros en fp32 usados durante el entrenamiento.

No se especifica en la información disponible si hubo fases de RLHF o DPO, ni la composición detallada del corpus de preentrenamiento continuo. El modelo se entrenó con un prompt de sistema fijo (incluido en el repositorio) que instruye al modelo a citar la norma en la primera línea con el formato "Dayanak: …", responder en la primera frase, justificar con la regla y respetar condiciones, excepciones y plazos. También se entrenó con un formato de pregunta con fuentes etiquetadas (`[MEVZUAT][K1] … [SORU] …`), pensado para que el modelo base sus respuestas únicamente en los textos aportados y cierre cada frase con la etiqueta de la fuente.

## Capacidades

- Generación de texto en turco con enfoque jurídico: responde preguntas sobre legislación y jurisprudencia turca.
- Razonamiento legal guiado: aplica una regla a un supuesto de hecho, señala condiciones, excepciones y plazos, y advierte si una norma ha sido derogada.
- Respuesta con fuentes aportadas: si el mensaje incluye fragmentos de normativa o sentencias etiquetados, el modelo restringe su respuesta a esos textos y cita la etiqueta correspondiente.
- Formato de salida estructurado: primera línea con la base legal ("Dayanak: …") y respuesta justificada a continuación.
- Estilo adaptativo: lenguaje sencillo para ciudadanos y técnico para juristas, según lo indicado en el prompt de sistema.
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Capacidades multilingües: limitadas al turco según la model card; no se declara soporte de otros idiomas.
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistencia legal básica para ciudadanos: el modelo responde en turco sencillo a preguntas como qué puede hacer un arrendador si el inquilino no paga la renta, indicando la norma aplicable y los plazos, gracias a su ajuste sobre legislación turca y a su contexto de 8.192 tokens.
- Sistemas RAG sobre corpus legales: alimentando al modelo con artículos de ley o sentencias etiquetados con `[MEVZUAT][K1]`, el modelo limita sus respuestas a esas fuentes y cita cada frase con la etiqueta, lo que facilita la trazabilidad en un asistente documental.
- Primer filtro en despachos y asesorías: clasificación y respuesta preliminar de consultas frecuentes (arrendamientos, contratos, procedimientos administrativos) antes de la revisión de un abogado, aprovechando su bajo coste de inferencia.
- Soporte a estudiantes de Derecho: generación de explicaciones con base normativa y formato "Dayanak: …" para estudiar la aplicación de una regla a un supuesto práctico.
- Prototipado de asistentes conversacionales en turco: su tamaño reducido permite desplegarlo en GPU de consumo para demos y pruebas de concepto con `transformers` y plantilla de chat.
- Extracción de requisitos legales en flujos documentales: dado un fragmento de normativa y una pregunta concreta, el modelo devuelve la condición, la excepción y el plazo aplicables, útil para generar fichas de cumplimiento.
- Investigación académica en PLN jurídico turco: modelo de referencia para experimentos de ajuste fino sobre Gemma 4 E2B y comparación de estrategias de CPT en dominios legales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 10 GB de pesos (5.031 millones de parámetros a 2 bytes por parámetro) más overhead de activaciones y KV cache; en la práctica, del orden de 11-13 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 5-6 GB de pesos; en 4 bits, alrededor de 3-4 GB (cuantizaciones no publicadas por el autor, habría que generarlas).
- GPU recomendadas: A100 40 GB, H100, L40S o A10G para servicio en producción; RTX 4090 (24 GB) para desarrollo e inferencia local en bf16.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 en bf16; en tarjetas de 8-12 GB sería necesario cuantizar a 8 o 4 bits.
- Opciones de despliegue: `transformers` (formato nativo del repositorio), vLLM o TGI para servicio con batching, y llama.cpp/Ollama si se generan conversiones a GGUF (no publicadas).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KUTADGU-Gemma4-E2B-SFT | 5.031 M (total) | 8.192 | Derecho turco (SFT sobre Gemma 4 E2B) | Gemma | Hugging Face (transformers) |
| Gemma 4 E2B (base) | ~5.000 M (total) | no disponible | Propósito general, multilingüe | Gemma | Hugging Face, Google |
| Modelos legales turcos de 7B | no disponible | no disponible | Dominio legal turco | variable | no disponible |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada. Frente a su modelo base Gemma 4 E2B, KUTADGU añade especialización legal en turco y un formato de respuesta con citas, a costa de un alcance idiomático restringido al turco.

## Limitaciones y advertencias

- Modelo de investigación de tesis de máster: no sustituye asesoramiento legal profesional; las salidas deben verificarse contra la fuente oficial.
- Tamaño pequeño (rango de 2B activos): puede equivocarse en números de artículo, fechas y detalles concretos.
- Conocimiento legal limitado a la fecha de los datos de entrenamiento; no refleja cambios normativos posteriores.
- Idioma restringido al turco según la model card; el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación en citas normativas y jurisprudenciales, especialmente cuando no se aportan fuentes etiquetadas en el mensaje.
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use y a la Prohibited Use Policy de Google.
- No se han publicado benchmarks ni evaluaciones independientes; el rendimiento real en producción es desconocido.
- Requiere el prompt de sistema incluido en el repositorio para obtener el comportamiento esperado; sin él, el formato de respuesta puede degradarse.
- No se declara soporte de tool calling, agentes ni multimodalidad.

## Enlaces

- Hugging Face: https://huggingface.co/Sevimonline/KUTADGU-Gemma4-E2B-SFT
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
