# ZenoAbderrahim/laya-wahy-r7-r2_base

## Resumen

laya-wahy-r7-r2_base es un modelo de clasificación de texto en árabe desarrollado por ZenoAbderrahim (Abderrahim Zineddine Esi), afinado a partir de `convaiinnovations/laya-multilingual`. Su tarea es concreta: dado un fragmento de transcripción de una conferencia o fatua islámica junto al texto de una obra de referencia (Corán o colección de hadices), determinar si lo que dice el orador es una cita textual real del libro o son palabras propias del ponente. Forma parte del proyecto Tadqeeq, dentro de la aplicación Wahy-Transcriber.

El modelo tiene 321.908.998 parámetros (0,32 B) y un tamaño de repositorio de 0,7 GB en safetensors. Se entrenó durante 4 épocas sobre 5.931 ejemplos extraídos de conferencias y fatuas en árabe, con GPU T4 en Kaggle, partiendo del modelo base laya-multilingual. Su pipeline declarado en el Hub es `text-classification` y la librería es `laya`.

Es relevante ahora porque demuestra un enfoque muy específico de verificación de citas religiosas en producción: en lugar de un LLM generativo grande, usa un clasificador pequeño que se ejecuta tras cada detección del motor v7, mejorando la precisión de los hadices mostrados (del 72,8 % al 80,9 %) con un coste de memoria de aproximadamente 1,2 GB. Publicado el 26 de diciembre de 2026 bajo licencia Apache 2.0, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base laya-multilingual; detalles internos no disponibles) |
| Parametros totales | 321.908.998 (0,32 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor indica ~1,2 GB de memoria gráfica en inferencia) |
| Idiomas soportados | Árabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 0,7 GB) |

## Arquitectura y entrenamiento

El modelo se presenta como un ajuste fino (finetune) de `convaiinnovations/laya-multilingual`, una familia de modelos de la librería `laya` orientada al árabe. La model card no detalla la arquitectura interna del backbone (número de capas, atención, etc.), por lo que no hay información disponible sobre innovaciones técnicas como decodificación especulativa o atención lineal. El pipeline declarado es `text-classification`, lo que implica una cabeza de clasificación sobre la representación del backbone.

El entrenamiento se realizó durante 4 épocas con dos GPU T4 en Kaggle sobre 5.931 ejemplos obtenidos de conferencias y fatuas en árabe. Un dato importante: las etiquetas de respuesta fueron generadas por modelos de IA (Claude Sonnet y Gemini), no por eruditos humanos. El autor documenta además un segundo entrenamiento que partió del modelo anterior (r6) y que resultó ligeramente peor, así como que añadir más datos del mismo tipo no produjo una mejora clara. No se menciona el uso de RLHF, DPO ni técnicas de alineación adicionales.

## Capacidades

- Clasificación binaria de citas: decide si un fragmento de transcripción es una cita real del Corán o de un hadiz, o son palabras del orador.
- Verificación de citas coránicas y de hadices dentro de un flujo de transcripción con contexto de la obra de referencia (formato `wahy_envelope` 3 con pasajes).
- Integración como paso de refinamiento posterior a la detección del motor v7 de la aplicación Tadqeeq.
- Salida con niveles de confianza: el autor distingue entre citas "seguras" y citas marcadas con "por favor, compruébese" ("please check").
- Soporte lingüístico restringido al árabe.
- No dispone de capacidades generativas, de razonamiento abierto, de visión, de audio, de tool calling ni de agentes; es exclusivamente un clasificador.
- No se menciona modo "thinking", etiquetas think ni capacidades multilingües más allá del árabe.

## Casos de uso

- Verificación de citas en transcripciones de conferencias islámicas: tras detectar una posible cita coránica con el motor v7, el modelo clasifica si el fragmento es realmente el versículo o una paráfrasis del ponente, reduciendo falsos positivos antes de mostrar la cita al usuario.
- Curación de contenido religioso para publicación: el flujo puede marcar citas como "seguras" o "para revisar", de modo que un editor humano priorice únicamente las dudosas antes de publicar una transcripción.
- Búsqueda de hadices en archivos de fatuas: el modelo permite filtrar pasajes donde se menciona una colección (por ejemplo, Sahih al-Bujari) y comprobar si el texto mostrado corresponde literalmente a un hadiz de esa obra.
- Asistencia a editores y traductores de contenido islámico: al preparar resúmenes o subtítulos, el clasificador señala las citas que deben mantener la redacción original y evita que se alteren al reescribir.
- Integración en pipelines de la aplicación Wahy-Transcriber: con `WAHY_EXTRAS="laya" ./run.sh`, el modelo se descarga y se ejecuta tras cada detección junto al motor v7, añadiendo una capa de verificación sin requerir un LLM generativo.
- Despliegue en entornos con recursos limitados: con unos 1,2 GB de memoria gráfica estimada, el modelo cabe en GPU de consumo y puede ejecutarse en CPU (más lento), lo que permite ofrecer verificación de citas en dispositivos personales o servidores pequeños.
- Análisis de corpus de sermones para investigación: un investigador puede cuantificar qué proporción de citas "coránicas" en un conjunto de conferencias son en realidad paráfrasis, usando la salida del clasificador como señal.

## Benchmarks y rendimiento

El autor publica una evaluación sobre 8 conferencias (13.560 palabras) no vistas por el motor ni por Laya. Las citas fueron marcadas por lectores de IA; no todas las marcas fueron verificadas por una persona.

| Configuración | Versículos encontrados | Versículos mostrados que son reales | Hadices encontrados | Hadices mostrados que son reales |
|---|---|---|---|---|
| Solo motor v7 | 86,9 % | 78,7 % | 79,5 % | 72,8 % |
| Motor v7 + este modelo, seguros | 86,9 % | 78,3 % | 79,5 % | 80,9 % |
| Igual, con "por favor, compruébese" | 92,6 % | 66,0 % | 83,1 % | 68,0 % |

Conclusión del autor: el modelo ayuda en los hadices (precisión en hadices mostrados del 72,8 % al 80,9 % en el modo seguro), mientras que en los versículos coránicos apenas cambia el resultado. El modo con marca de revisión aumenta la cobertura (versículos encontrados del 86,9 % al 92,6 %, hadices del 79,5 % al 83,1 %) a costa de una caída notable en la precisión de lo mostrado.

No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2 GB de memoria gráfica para inferencia, según el autor; el repo pesa 0,7 GB en safetensors.
- También puede ejecutarse en procesador (CPU), aunque el autor indica que es lento.
- GPU recomendadas: no se especifican; por tamaño, cabe en cualquier GPU de consumo moderna (por ejemplo, RTX 3060, RTX 4090) e incluso en modelos de gama media y baja; no requiere A100 ni H100.
- Entrenado originalmente con dos GPU T4 en Kaggle, lo que apunta a que el ajuste fino también cabe en hardware modesto.
- Opciones de despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; la librería declarada es `laya` y la integración contemplada es la aplicación Wahy-Transcriber mediante `WAHY_EXTRAS="laya" ./run.sh`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de alternativas en la información proporcionada. A modo de referencia estructural:

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laya-wahy-r7-r2_base | 321.908.998 | No disponible | Clasificación de citas Quran/hadiz en árabe | Apache 2.0 | Hugging Face (0 descargas) |
| convaiinnovations/laya-multilingual | No disponible | No disponible | Modelo base multimodal/multilingüe árabe | Apache 2.0 | Hugging Face |
| Alternativas especializadas en verificación de citas islámicas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se conocen modelos comparables publicados con el mismo objetivo exacto (verificación de citas en transcripciones islámicas) en la información disponible.

## Limitaciones y advertencias

- No juzga la autenticidad de un hadiz, solo si las palabras son una cita textual; el autor advierte explícitamente que no debe usarse para evaluar la autenticidad de hadices.
- Comete errores: el autor recomienda comprobar cada versículo o hadiz en la obra de referencia antes de publicarlo.
- Las etiquetas de entrenamiento fueron generadas por modelos de IA (Claude Sonnet y Gemini), no por expertos humanos, lo que introduce el sesgo de esos modelos en la definición de "cita real".
- La evaluación se hizo sobre 8 conferencias y las marcas de verdad fueron producidas por lectores de IA sin revisión humana completa, por lo que las cifras de precisión deben tomarse con cautela.
- En versículos coránicos la mejora es prácticamente nula frente al motor v7; en el modo "por favor, compruébese" la precisión de lo mostrado cae hasta el 66,0 % en versículos y el 68,0 % en hadices.
- Soporte exclusivamente en árabe; no se ha validado en otros idiomas.
- El segundo entrenamiento (r6) y datos adicionales del mismo tipo no mostraron mejoras claras, lo que sugiere un plateau con la estrategia de datos actual.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- En producción, conviene usar el modo "seguro" salvo que se acepte una menor precisión a cambio de mayor cobertura, y combinar el modelo con revisión humana.

## Enlaces

- Hugging Face: https://huggingface.co/ZenoAbderrahim/laya-wahy-r7-r2_base
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Aplicación Wahy-Transcriber / Tadqeeq: https://github.com/AbderrahimZineddineEsi/Wahy-Transcriber
