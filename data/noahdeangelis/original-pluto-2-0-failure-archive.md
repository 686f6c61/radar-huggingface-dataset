# noahdeangelis/original-pluto-2.0-failure-archive

## Resumen

Pluto 2.0 - Failure Archive es un modelo de lenguaje de aproximadamente 300 millones de parámetros desarrollado por Opellect, publicado como archivo histórico de un experimento discontinuado. Se trata de los pesos del modelo base original de Pluto 2.0, es decir, el resultado del preentrenamiento previo a cualquier fase de ajuste por instrucciones o de alineación para chat. El autor lo publica explícitamente como un fracaso documentado: la arquitectura original no alcanzó los estándares de calidad previstos y fue descartada en favor de un rediseño.

El modelo es relevante no por su rendimiento, sino por su valor como material de estudio: es un ejemplo abierto de un preentrenamiento fallido con limitaciones documentadas por el propio desarrollador (razonamiento matemático inconsistente, generación multilingüe débil, mezcla de idiomas, repeticiones, seguimiento de instrucciones limitado). Para investigadores interesados en el análisis de fallos, la comparación de arquitecturas o el estudio del comportamiento de modelos pequeños sin post-entrenamiento, constituye un caso práctico poco habitual.

Con 1,2 GB de pesos en formato safetensors y licencia Apache 2.0, el repositorio no incluye pipeline declarado, idiomas soportados ni detalles de arquitectura más allá del tamaño. No debe confundirse con la versión rediseñada de Pluto 2.0, que según el autor está en desarrollo con una arquitectura nueva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer de lenguaje, segun el contexto de proyecto; detalles no publicados) |
| Parametros totales | ~300 millones (300M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizacion a GGUF no documentada) |
| Idiomas soportados | no disponibles (la model card menciona generacion multilingue debil y mezcla de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (número de capas, dimensiones, tipo de atención ni tokenizador). Lo que sí se documenta es el proceso: se trata de un modelo base preentrenado, sin ajuste supervisado (SFT) ni fase de chat, por lo que no funciona como asistente conversacional de forma nativa. El entrenamiento se realizó dentro del proyecto Pluto, sucesor del experimento inicial Pluto 1.0, con un volumen de tokens y una composición de dataset no especificados.

La evaluación posterior al preentrenamiento reveló deficiencias que motivaron la discontinuación de la arquitectura: razonamiento matemático inconsistente, calidad multilingüe baja, mezcla espuria de idiomas, generación repetitiva, seguimiento de instrucciones limitado y rendimiento irregular entre tareas. No se mencionan innovaciones técnicas como decodificación especulativa, atención lineal o arquitecturas híbridas; el interés del repositorio es precisamente documentar un enfoque que no funcionó.

## Capacidades

- Generación de texto a partir de preentrenamiento puro, sin ajuste por instrucciones.
- Razonamiento matemático presente pero inconsistente, según la evaluación del autor.
- Generación multilingüe débil, con tendencia a mezclar idiomas dentro de una misma respuesta.
- No soporta tool calling ni function calling de forma fiable (no hay post-entrenamiento orientado a ello).
- No está diseñado para razonamiento multi-paso ni flujos de agente.
- No dispone de modo de razonamiento explícito ni etiquetas think.
- Sin capacidades de visión, audio ni multimodalidad documentadas.
- Útil como objeto de estudio para análisis de fallos y comparación de arquitecturas.

## Casos de uso

- Investigación sobre fallos en preentrenamiento: analizar las salidas del modelo para caracterizar patrones de repetición, mezcla de idiomas y deriva en tareas matemáticas, comparándolos con modelos de tamaño similar que sí recibieron post-entrenamiento.
- Referencia histórica del proyecto Pluto: conservar y citar el estado original de la arquitectura antes del rediseño, útil para documentar la evolución del proyecto en publicaciones o informes técnicos.
- Comparación de arquitecturas: emplear los pesos como línea base de un modelo de ~300M sin SFT para medir el impacto del ajuste por instrucciones frente a modelos pequeños alineados.
- Evaluación de tokenizadores y datasets: estudiar la mezcla de idiomas y las repeticiones como señal de desequilibrios en los datos de preentrenamiento, si se dispone de acceso al pipeline de entrenamiento.
- Docencia y formación: usar el modelo como ejemplo práctico en cursos sobre ciclo de vida de modelos, mostrando por qué un preentrenamiento sin evaluación rigurosa ni post-entrenamiento no produce un asistente utilizable.
- Pruebas de herramientas de inferencia: validar cargas de safetensors y pipelines de evaluación en modelos pequeños de 1,2 GB, sin esperar calidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente describe limitaciones cualitativas (razonamiento matemático inconsistente, mezcla de idiomas, repeticiones, seguimiento de instrucciones limitado) sin cifras de MMLU, HumanEval, GSM8K ni métricas comparables.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 0,6-0,8 GB solo para pesos, más overhead de activaciones y caché KV; cómodo en cualquier GPU con 2 GB o más.
- En cuantización de 8 bits o 4 bits (si se generan pesos GGUF, no publicados): por debajo de 0,5 GB, apto para CPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso iGPU con suficiente memoria; no requiere A100 ni H100.
- Cabe holgadamente en GPU consumer y en sistemas embebidos con 2-4 GB de RAM.
- Opciones de despliegue: carga directa con transformers sobre safetensors; para GGUF habría que convertir los pesos, ya que el repositorio no los incluye. No se documenta compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles; al ser un modelo de 300M, la inferencia sería rápida en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Post-entrenamiento | Licencia | Estado |
|---|---|---|---|---|---|
| Pluto 2.0 Failure Archive | ~300M | no disponible | No (solo base) | Apache 2.0 | Archivado, experimental |
| Modelos pequeños alineados de ~300M-500M (categoria generica) | ~300-500M | variable | SFT/RLHF tipicamente | variable | Disponibles |
| Pluto 1.0 (proyecto) | no disponible | no disponible | no disponible | no disponible | Experimental previo |

No se dispone de datos de rendimiento del modelo ni de comparaciones publicadas con alternativas concretas de la misma categoria; la comparativa se limita a parámetros, licencia y estado de publicación.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no se comporta como asistente conversacional de forma nativa.
- Razonamiento matemático inconsistente, documentado por el propio autor.
- Generación multilingüe débil y mezcla de idiomas frecuente.
- Tendencia a la repetición en la generación de texto.
- Seguimiento de instrucciones limitado y rendimiento irregular entre tareas.
- Riesgo elevado de alucinación y de salidas incoherentes, agravado por la ausencia de alineación.
- No recomendado para aplicaciones en producción ni para tareas que exijan fiabilidad matemática, multilingüe o de instrucciones.
- Licencia Apache 2.0: permite uso comercial y modificación, pero la calidad del modelo hace desaconsejable cualquier despliegue productivo.
- Sin datos publicados sobre sesgos, composición del dataset ni idiomas cubiertos, lo que impide evaluar riesgos específicos.
- El repositorio no incluye pipeline, configuración de inferencia ni tokenizador documentado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/noahdeangelis/original-pluto-2.0-failure-archive
- Opellect: https://opellect.com
