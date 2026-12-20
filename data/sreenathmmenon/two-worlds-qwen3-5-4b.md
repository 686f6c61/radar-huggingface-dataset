# sreenathmmenon/Two-Worlds-Qwen3.5-4B

## Resumen

Two Worlds es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por sreenathmmenon y publicado bajo licencia Apache 2.0. Su propósito es especializar al modelo en razonamiento numérico y verificación de afirmaciones (fact-checking) sobre datos estadísticos publicados, en particular titulares de prensa que comparan tasas, totales y variaciones porcentuales. El adaptador se entrenó con la herramienta Adaption AutoScientist y está orientado a un caso de uso muy concreto: comprobar si una afirmación cuantitativa derivada de cifras oficiales (por ejemplo, tasas de afiliación sindical o resultados de carreras) es sostenible o requiere información adicional.

El modelo resuelve un problema clásico de razonamiento numérico: dos conjuntos de totales pueden ser compatibles con titulares opuestos si no se conoce el denominador o el solapamiento entre grupos. Two Worlds detecta esa ambigüedad y solicita la evidencia faltante en lugar de aprobar o rechazar la afirmación de forma precipitada. En las evaluaciones publicadas por el autor, el adaptador aprueba 63 de 63 afirmaciones respaldadas y 0 de 73 no respaldadas en un conjunto de 136 preguntas construidas a partir de publicaciones de Australia, Reino Unido y Eurostat, frente a 33 de 63 aprobaciones correctas y 11 de 73 falsos positivos del modelo base con tres ejemplos en el prompt.

El repositorio ocupa 0,3 GB, lo que corresponde a los pesos del adaptador LoRA más los ficheros de configuración, no al modelo completo. La información pública no detalla el rango del adaptador, el número de parámetros entrenables ni la longitud de contexto efectiva, que hereda del modelo base Qwen3.5-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-4B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3.5-4B tiene 4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Tamano del repositorio | 0,3 GB |
| Modelo base | Qwen/Qwen3.5-4B |
| Libreria | peft |
| Pipeline | text-generation |
| Etiquetas | numerical-reasoning, lora, fact-checking |

## Arquitectura y entrenamiento

Two Worlds no es un modelo entrenado desde cero, sino un adaptador LoRA acoplado al modelo base Qwen3.5-4B. La arquitectura subyacente es, por tanto, la del transformer Qwen3.5-4B, con la particularidad de que los pesos modificados son únicamente los del adaptador de bajo rango. El autor indica que el adaptador se entrenó con Adaption AutoScientist, una herramienta de entrenamiento automático de adaptadores, aunque la información disponible no especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación destacable no está en la arquitectura sino en el flujo de trabajo que el adaptador habilita: el modelo lee una afirmación numérica, extrae los campos relevantes (totales, tasas, variaciones, periodos) y, cuando la afirmación es ambigua, pide la evidencia faltante (por ejemplo, el solapamiento entre dos grupos o el tamaño de la fuerza laboral). El autor combina el adaptador con un verificador aritmético externo que construye dos ejemplos con resultados opuestos a partir de las mismas cifras publicadas, de modo que el editor pueda comprobar por qué necesita ambos totales. En las pruebas publicadas, el adaptador alcanza 72 de 72 lecturas exactas en 24 carreras de Fórmula 1 construidas a partir de 479 resultados públicos, y 20 de 20 fragmentos de variación publicados y 20 de 20 versiones editadas deliberadamente en una prueba de redondeo con datos de Nueva Zelanda, usando un 77 % menos de tokens de entrada que el prompting específico de tarea.

## Capacidades

- Razonamiento numérico sobre cifras estadísticas publicadas: extracción de totales, tasas, variaciones porcentuales y comparaciones entre periodos.
- Detección de ambigüedad numérica: identifica cuándo una afirmación requiere información adicional (denominador, solapamiento entre grupos, tamaño de la población de referencia) y la solicita explícitamente.
- Verificación de afirmaciones (fact-checking) cuantitativas: aprueba o rechaza titulares y afirmaciones a partir de registros oficiales.
- Generación de texto en inglés orientada a tareas de comprobación y explicación de discrepancias.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el flujo del autor encadena lectura, extracción de campos, verificación aritmética y solicitud de evidencia; el adaptador participa en la fase de lectura y juicio, no se documenta un modo agente autónomo.
- Capacidades multilingües: solo inglés según la model card.
- Capacidades especiales: modo de razonamiento numérico especializado; no se documenta visión, audio ni modo de pensamiento extendido.

## Casos de uso

- Verificación de titulares de prensa con datos oficiales: el adaptador lee una afirmación del tipo "la tasa de afiliación sindical cayó del 10,3 % al 10,1 %" y comprueba si es compatible con las cifras publicadas; si el descenso de la tasa puede ocultar un aumento del número absoluto de afiliados, solicita el tamaño de la fuerza laboral. Es adecuado porque el entrenamiento se centró en este tipo de afirmaciones y en las 136 preguntas de Australia, Reino Unido y Eurostat.
- Control de calidad en redacciones y gabinetes de comunicación: un editor introduce un borrador con cifras y el modelo devuelve los campos extraídos y las evidencias faltantes antes de publicar. El autor documenta 63 de 63 aprobaciones justificadas y 0 de 73 no justificadas en la primera pasada, lo que reduce el riesgo de publicar afirmaciones no sostenibles.
- Auditoría de informes estadísticos: el modelo extrae los siete campos de comparación de una publicación (totales, tasas, variaciones, periodos) y señala discrepancias; en 335 ejercicios de EE. UU. y Canadá recuperó 269 lecturas exactas en el primer intento frente a 136 del modelo base con tres ejemplos.
- Análisis de resultados deportivos y clasificaciones: con 479 resultados públicos de carreras, el adaptador resolvió 24 de 24 carreras con tres veredictos correctos cada una, frente a 6 de 24 del modelo base sin ejemplos. Sirve para comprobar afirmaciones sobre diferencias de puntos, vueltas rápidas o posiciones.
- Verificación de variaciones con redondeo: en la prueba de Nueva Zelanda, el adaptador leyó 20 de 20 fragmentos publicados y 20 de 20 versiones editadas, lo que lo hace útil para distinguir diferencias reales de artefactos de redondeo en informes oficiales.
- Integración en pipelines de revisión documental: al ser un adaptador PEFT de 0,3 GB sobre Qwen3.5-4B, puede cargarse junto al modelo base en un servidor de inferencia y aplicarse solo a las peticiones de verificación numérica, dejando el resto de tareas al modelo base sin adaptador.
- Evaluación de afirmaciones en ciencias sociales y economía: el autor documenta 12 de 16 pares de partidos de la Premier League en los que la precisión de tiro y el número de tiros a puerta evolucionan en direcciones opuestas, con 12 juicios correctos antes y después de ver los totales, frente a 0 de 16 de las líneas base.

## Benchmarks y rendimiento

Los datos publicados por el autor se refieren a tareas específicas de verificación numérica, no a benchmarks generales como MMLU o HumanEval.

| Prueba | Two Worlds | Qwen3.5-4B con 3 ejemplos | Qwen3.5-4B sin ejemplos |
|---|---|---|---|
| Afirmaciones respaldadas aprobadas (136 preguntas, AU/UK/Eurostat) | 63/63 | 63/63 | 33/63 |
| Afirmaciones no respaldadas aprobadas | 0/73 | 11/73 | 15/73 |
| Campos recuperados en 136 preguntas | 134/136 | 115/136 | 47/136 |
| Lecturas exactas en 335 ejercicios EE. UU./Canadá (primer intento) | 269 | 136 | No disponible |
| Lecturas exactas tras revisión idéntica | 328 | 189 | No disponible |
| Afirmaciones respaldadas aprobadas (EE. UU./Canadá) | 123/123 | No disponible | No disponible |
| Afirmaciones no respaldadas aprobadas (EE. UU./Canadá) | 0/212 | No disponible | No disponible |
| Carreras completadas (24 carreras, 3 veredictos cada una) | 24/24 | 23/24 (ejemplos mixtos originales) | 6/24 |
| Lecturas exactas en 24 carreras | 72/72 | No disponible | No disponible |
| Pares de partidos con direcciones opuestas juzgados correctamente (16 pares) | 12/16 | 0/16 | 0/16 |
| Jurisdicciones de censo con más campos correctos que la línea base (51) | 41 (10 empates, 0 por detrás) | No disponible | No disponible |
| Fragmentos de variación de Nueva Zelanda (20 publicados + 20 editados) | 20/20 y 20/20 | No disponible | No disponible |

El autor señala que, tras revisión, se alcanzó 136/136 en el conjunto AU/UK/Eurostat y que las siete lecturas no resueltas en el conjunto de EE. UU./Canadá se contabilizan como fallos. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Al ser un adaptador LoRA sobre un modelo base de 4B, los requisitos son los del modelo base más el adaptador (0,3 GB en disco). En cuantización de 4 bits, un modelo de 4B suele requerir del orden de 3 a 4 GB de VRAM, pero este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada. El autor menciona ejecuciones en una GPU T4 de Colab y publica los resultados de esa ejecución, lo que indica que el modelo cabe en una T4 (16 GB de VRAM) en el entorno de demostración.
- Cabe en GPU de consumo: no confirmado explícitamente, aunque el tamaño del modelo base (4B) y la existencia de una demo en Colab T4 sugieren que es viable en GPU de consumo con cuantización; no hay datos publicados al respecto.
- Opciones de despliegue: el repositorio usa la librería PEFT, por lo que el despliegue requiere cargar el modelo base Qwen3.5-4B y aplicar el adaptador con PEFT. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Two Worlds (sreenathmmenon) | Adaptador LoRA sobre Qwen3.5-4B (4B base) | No disponible | Razonamiento numérico y fact-checking | Apache 2.0 | Hugging Face, 93 descargas |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Modelo generalista | No disponible en la información | Hugging Face |
| Qwen3.5-4B con prompting de tres ejemplos | 4B | No disponible | Línea base del autor | No disponible en la información | No aplica (configuración de prompt) |

La comparativa se limita al modelo base y a la línea base de prompting del propio autor, porque la información disponible no identifica otros adaptadores o modelos especializados en verificación numérica comparables. No se dispone de datos de benchmarks generales para situar Two Worlds frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada. El entrenamiento se centró en datos de Australia, Reino Unido, Eurostat, EE. UU., Canadá y Nueva Zelanda, por lo que el comportamiento fuera de esos dominios estadísticos no está evaluado.
- Riesgo de alucinación: el autor reporta 0 de 73 y 0 de 212 aprobaciones de afirmaciones no respaldadas en sus conjuntos de prueba, pero estas cifras provienen de evaluaciones controladas por el propio autor y no garantizan el mismo comportamiento en dominios no vistos. El adaptador depende de un verificador aritmético externo para construir los contraejemplos, por lo que su fiabilidad en producción depende de ese componente.
- Limitaciones de contexto o idioma: solo inglés. La longitud de contexto no está documentada y se hereda del modelo base. El adaptador está especializado en afirmaciones numéricas; su rendimiento en tareas generales de generación de texto no está evaluado y podría degradarse respecto al modelo base.
- Restricciones de licencia: Apache 2.0, que permite uso comercial con atribución y sin garantías. El modelo base Qwen3.5-4B tiene su propia licencia, que debe verificarse por separado antes de uso comercial.
- Caveats para producción: el autor califica algunas evaluaciones como "comprobación retrospectiva del sistema" y señala que fallos previos del censo informaron las reglas de revisión, lo que introduce un sesgo de optimización sobre el conjunto de prueba. Las métricas de 136/136 y 328/189 incluyen revisión humana o de un revisor existente, no son resultados de inferencia pura. El repositorio tiene 93 descargas y 0 likes, lo que indica una validación comunitaria muy limitada. No hay información sobre cuantizaciones, latencia ni despliegue en servidores de inferencia estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sreenathmmenon/Two-Worlds-Qwen3.5-4B
- Demo en vivo: https://sreenathmenon.com/two-worlds/
- Vídeo de demostración de 60 segundos: https://sreenathmenon.com/two-worlds/film/Two-Worlds-60s.mp4
- Notebook de Colab: https://colab.research.google.com/github/sreenathmmenon/two-worlds/blob/main/Two-Worlds-Live.ipynb
- Salidas en T4: https://github.com/sreenathmmenon/two-worlds/blob/main/film/T4-run.txt
- Reto de 24 carreras: https://sreenathmenon.com/two-worlds/grid.html
- Evidencia externa: https://sreenathmenon.com/two-worlds/external.html
- Revisión de decisiones: https://sreenathmenon.com/two-worlds/decisions.html
- Repositorio de respuestas externas: https://github.com/sreenathmmenon/two-worlds/tree/main/external
- Repositorio de evidencias de Nueva Zelanda: https://github.com/sreenathmmenon/two-worlds/tree/main/evidence/nz
- Repositorio de resultados de carreras: https://github.com/sreenathmmenon/two-worlds/tree/main/grid
- Revisión de estudios: https://github.com/sreenathmmenon/two-worlds/blob/main/Review.md
- Walkthrough del juez: https://sreenathmenon.com/two-worlds/newsroom/specialist77/Judge%20walkthrough.html
- Comprobación de campo: https://sreenathmenon.com/two-worlds/field-check.html
- Laboratorio de tasas: https://sreenathmenon.com/two-worlds/#lab
- Commit del protocolo previo a la inferencia: https://github.com/sreenathmmenon/two-worlds/commit/2b0064b3dc95691ed0fbcf13a909640a28334677
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
