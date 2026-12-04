# VoDa-Techno/VoDa-AI4-Lite-27b

## Resumen

VoDa-AI4-Lite-27b es un modelo de generacion de texto publicado por VoDa-Techno bajo licencia Apache 2.0, orientado a conversacion instructiva en ruso e ingles. La model card lo presenta como parte de la familia VoDa-AI4-Lite, que abarca variantes de 0,3b, 0,8b, 2b, 4b, 9b y 27b; esta ficha corresponde a la variante etiquetada como 27b. El modelo se distribuye principalmente en formato GGUF y esta pensado para ejecucion local mediante Ollama.

El modelo se posiciona explicitamente en torno a tres ejes: seguimiento estricto de instrucciones (formato, longitud, tono y estructura), calidad del ruso coloquial y concision en las respuestas, evitando preambulos y razonamiento visible. La model card describe un ajuste fino con plantilla de chat propia y parametros de generacion preconfigurados (temperature 0,7, top_p 0,95, repeat_penalty 1,08).

Un dato relevante para la evaluacion tecnica: el campo de parametros totales reportado en safetensors indica 460.730.096 parametros, muy lejos de los 27 mil millones que sugiere el nombre comercial. Esta discrepancia debe tenerse en cuenta al planificar despliegues y al comparar el modelo con alternativas de su categoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de tipo transformer para text-generation; no se detalla en la model card) |
| Parametros totales | 460.730.096 (segun metadatos de safetensors); la nomenclatura comercial indica "27b" |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repositorio se etiqueta como gguf; no se detallan los niveles concretos disponibles) |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tamano del repositorio: 17,7 GB) |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna (tipo de transformer, atencion, numero de capas ni dimensiones ocultas). Se describe como un modelo ajustado para perfil de chat, con sistema de prompt propio, plantilla de chat dedicada y parametros de generacion calibrados. El autor indica que el ajuste busca reforzar el seguimiento literal de instrucciones, la naturalidad del ruso y la brevedad de las respuestas.

No se publican datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card menciona un parametro `think:false` en sus mediciones, lo que sugiere la existencia de un modo de razonamiento opcional controlado por etiquetas think, pero no se documenta su funcionamiento.

## Capacidades

- Generacion de texto conversacional en ruso e ingles, con enfasis declarado en ruso coloquial y tolerancia a erratas.
- Seguimiento estricto de instrucciones de formato: longitud exacta, estructura, tono y salida JSON valida sin texto adicional.
- Generacion de codigo en Python y SQL, segun las tareas de evaluacion descritas por el autor.
- Resolucion de tareas de matematicas y conocimiento general, con resultados parciales en el conjunto de pruebas propio del autor.
- Respuestas concisas sin preambulos ni explicaciones de proceso.
- Modo de razonamiento controlable mediante etiquetas think (mencionado en las mediciones como `think:false`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Asistente conversacional en ruso para atencion al usuario: el modelo esta ajustado para interpretar formulaciones coloquiales y erratas, lo que reduce la friccion en entradas reales de usuarios no tecnicos.
- Generacion de JSON estructurado en pipelines: la model card afirma que produce JSON valido sin explicaciones adicionales, adecuado para extraccion de datos o respuestas de API.
- Generacion de codigo en Python y SQL en entornos de desarrollo: obtiene 2/2 en las pruebas de codigo del autor y 3/5 en el conjunto "VoDa ИИ Тест", con tiempos de respuesta de 2 a 5 segundos.
- Resumen y sintesis de textos con control de longitud: el ajuste a instrucciones literales permite pedir un numero exacto de palabras o un formato concreto.
- Despliegue local en Ollama: se distribuye como GGUF y se ejecuta con `ollama run beebosofficial/VoDa-AI4-Lite:27b`, lo que facilita pruebas en estaciones de trabajo sin infraestructura dedicada.
- Chat de baja latencia en produccion: el autor reporta una mejora del 30 % en tiempo de respuesta frente a las bases 4b y 9b en sus mediciones, relevante para interfaces interactivas.
- Traduccion y redaccion bilingue ru-en en contextos donde se requiere registro natural en ruso.

## Benchmarks y rendimiento

La model card incluye dos conjuntos de mediciones propias del autor. No se aportan resultados de benchmarks estandar (MMLU, HumanEval, GSM8K).

Mediciones de velocidad y calidad en 6 tareas (mismo hardware, `think:false`):

| Modelo | Tiempo medio | Codigo en bloque | Respuesta en ruso | JSON valido |
|---|---|---|---|---|
| base 4b | 2152 ms | 2/2 | 4/5 | 1/1 |
| VoDa-AI4-Lite:4b | 1523 ms | 2/2 | 5/5 | 1/1 |
| base 9b | 7076 ms | 2/2 | 4/5 | 1/1 |
| VoDa-AI4-Lite:9b | 5067 ms | 2/2 | 4/5 | 1/1 |

Conjunto "VoDa ИИ Тест" (17 tareas con autoverificacion, `think:false`, temperature 0,1):

| Modelo | Programacion | Matematicas / ruso / cultura | Total |
|---|---|---|---|
| qwen3.8:27b | 4/5 | 7/12 | 11/17 |
| VoDa-AI4-Coder:9b | 4/5 | 7/12 | 11/17 |
| VoDa-AI4-Lite:9b | 3/5 | 5/12 | 8/17 |

No se publican mediciones especificas de la variante 27b en estos conjuntos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 17,7 GB en formato GGUF, lo que sugiere que la variante cuantizada distribuida requiere del orden de esa cifra de memoria, aunque no se detalla el nivel de cuantizacion.
- GPU recomendadas: no disponibles. Con un peso de repositorio de 17,7 GB, el despliegue en GPU de consumo exigiria tarjetas con 24 GB o mas de VRAM, o bien cuantizaciones mas agresivas no documentadas.
- GPU de consumo: no se confirma compatibilidad con tarjetas de 8-16 GB; depende de la cuantizacion concreta, que no se especifica.
- Opciones de despliegue: Ollama (comando indicado en la model card). No se documenta soporte explicito de vLLM, llama.cpp, TGI ni otros motores, aunque el formato GGUF es compatible con llama.cpp.
- Latencia y throughput: el autor reporta tiempos de 2 a 5 segundos por tarea en sus pruebas, frente a 5-90 segundos de modelos comparables, sin especificar el hardware utilizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (test del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoDa-AI4-Lite-27b | 460,7 M (metadatos) | no disponible | no publicado para esta variante | Apache 2.0 | Hugging Face, Ollama |
| VoDa-AI4-Lite:9b | no disponible | no disponible | 8/17 en "VoDa ИИ Тест" | Apache 2.0 | Hugging Face, Ollama |
| VoDa-AI4-Coder:9b | no disponible | no disponible | 11/17 en "VoDa ИИ Тест" | no disponible | Ollama |
| qwen3.8:27b | 27b (nominal) | no disponible | 11/17 en "VoDa ИИ Тест" | no disponible | Ollama |

La comparacion se limita a los modelos incluidos en las mediciones del propio autor; no hay datos independientes que permitan contrastar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Discrepancia entre el nombre comercial ("27b") y los parametros reales reportados en safetensors (460,7 M): verificar el tamano efectivo antes de dimensionar infraestructura.
- Ausencia de benchmarks estandar: los unicos datos de rendimiento provienen de pruebas internas del autor, con conjuntos pequenos (6 y 17 tareas) y sin publicacion de metodologia detallada.
- Cobertura linguistica limitada a ruso e ingles; no se documenta calidad en castellano ni en otros idiomas.
- Longitud de contexto no especificada, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Riesgo de alucinacion: la model card afirma que el modelo no inventa hechos ni referencias, pero no se aportan evaluaciones independientes que lo respalden.
- Sin documentacion sobre sesgos, datos de entrenamiento ni procesos de alineacion.
- No se documenta soporte de tool calling ni de flujos de agente, lo que limita su uso en pipelines automatizados complejos.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de informacion sobre la procedencia de los datos de entrenamiento impide evaluar riesgos legales derivados.
- El repositorio tiene 670 descargas y 0 likes en el momento de la consulta, con un ecosistema de validacion externa muy reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VoDa-Techno/VoDa-AI4-Lite-27b
- Ejecucion via Ollama: `ollama run beebosofficial/VoDa-AI4-Lite:27b` (referencia indicada en la model card)
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios adicionales ni demos.
