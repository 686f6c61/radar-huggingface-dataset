# SylvainSouche/langid-32-a2

## Resumen

langid-32 A2 es un identificador de idioma multilingüe y multi-etiqueta desarrollado por SylvainSouche que cubre 34 lenguas: las 24 lenguas oficiales de la Unión Europea más árabe, catalán, islandés, japonés, coreano, ruso, turco, chino y noruego bokmål y nynorsk como lenguas separadas. A diferencia de los clasificadores de idioma convencionales, que asignan una única etiqueta por texto, este modelo puede nombrar varias lenguas presentes en un mismo documento y devolver la etiqueta `other` cuando el texto está en una lengua fuera de su cobertura o carece de evidencia suficiente.

El modelo se distribuye en tres ficheros de pesos safetensors (32 bits, 8 bits y 3 bits) junto con un `runtime.py` que solo requiere Python y NumPy, sin framework de deep learning. El fichero por defecto, `a2-int8.safetensors`, ocupa 4,5 MB y reproduce los resultados de precisión completa con una diferencia máxima de 0,3 puntos en cada objetivo. En un núcleo de Apple M3 procesa aproximadamente 3.000 textos por segundo.

Su relevancia radica en el enfoque de "mejor con menos": frente a identificadores generales que cubren entre 100 y 2.000 lenguas, langid-32 se concentra en 34 y prioriza detección de textos mixtos, distinción de lenguas cercanas y rechazo explícito de lenguas no cubiertas, todo con un tamaño de pocos megabytes y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de texto; detalles de la red no publicados en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 32 bits (FP32, 16,9 MB), 8 bits (int8, 4,5 MB), 3 bits en embeddings y 8 bits en capas (1,9 MB) |
| Idiomas soportados | 34: ar, bg, ca, cs, da, de, el, en, es, et, fi, fr, ga, hr, hu, is, it, ja, ko, lt, lv, mt, nb, nl, nn, pl, pt, ro, ru, sk, sl, sv, tr, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (`a2-int8.safetensors`, `a2-3bit.safetensors`, `a2-fp32.safetensors`) más `runtime.py` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red (número de capas, dimensiones, tipo de capa de clasificación ni mecanismo de atención). Lo que sí se documenta es el proceso de producción: el proyecto GitHub de SylvainSouche incluye las herramientas, la plataforma de curación de texto y las definiciones de fuentes y pipeline con las que se generan de forma automática y reproducible tanto los datasets como los modelos. El dataset asociado es `SylvainSouche/langid-32`.

El conjunto de evaluación del proyecto contiene 193.262 textos reservados fuera del entrenamiento, compuesto por frases en una sola lengua, frases concatenadas en 2 a 5 lenguas, textos en lenguas no cubiertas y textos formados solo por nombres propios. Los objetivos de rendimiento se fijaron de antemano y no se ajustaron a posteriori; para detección, falsos positivos, texto monolingüe y pares cercanos, el objetivo nunca es más estricto que el mejor resultado obtenido por ocho herramientas existentes en esa lengua.

La innovación técnica destacable es el modo de decisión multi-etiqueta: las puntuaciones de cada lengua son independientes (no suman 1) y una lengua se nombra cuando su puntuación es al menos 0,5 y supera en al menos 0,2 a cualquier lengua descartada. Existe además una función `detect_close` que lee cada puntuación a 0,5 sin el margen de 0,2 y cubre ocho lenguas cercanas adicionales fuera de las 34: bosnio, serbio en alfabeto latino, gallego, asturiano, aragonés, occitano, feroés y cantonés.

## Capacidades

- Identificación de idioma multilingüe sobre 34 lenguas con clasificación multi-etiqueta: un texto que mezcla francés y alemán devuelve `{'en': 1.0, 'de': 1.0}` en lugar de forzar una sola etiqueta.
- Rechazo explícito de lenguas no cubiertas mediante la etiqueta `other`, en lugar de asignar una de las 34 por defecto.
- Detección de textos mixtos con 2 a 5 lenguas simultáneas en el mismo documento.
- Distinción de lenguas cercanas (11 pares, como checo y eslovaco) y, cuando una frase es válida en varias, devolución de etiquetas combinadas como `nb|nn` o `hr|bos_Latn|srp_Latn`.
- Función `detect_close` para desambiguar entre ocho lenguas cercanas adicionales fuera del conjunto principal.
- Inferencia sin dependencias de deep learning: solo Python y NumPy mediante `runtime.py`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento de peticiones en plataformas multilingües: el modelo identifica la lengua de cada consulta entrante para dirigirla al modelo de traducción o al agente conversacional adecuado, con un coste de 4,5 MB y sin GPU.
- Moderación de contenido en foros y redes sociales: al devolver `other` cuando el texto no está en las 34 lenguas cubiertas, permite marcar automáticamente contenido fuera de alcance para revisión humana en lugar de clasificarlo erróneamente.
- Análisis de corpus mixtos en investigación lingüística: la capacidad multi-etiqueta permite detectar documentos que mezclan lenguas (por ejemplo, artículos con citas en otro idioma) y cuantificar la proporción de textos bilingües en un corpus.
- Normalización de datasets de entrenamiento: filtrar y etiquetar automáticamente millones de textos antes de construir corpus monolingües, aprovechando el throughput de unos 3.000 textos por segundo en un solo núcleo.
- Procesamiento de atención al cliente multilingüe: detectar si un ticket contiene fragmentos en varias lenguas (por ejemplo, una reclamación en español con una cita en inglés) para asignarlo al equipo correcto o activar traducción parcial.
- Clasificación de contenido en pipelines de datos a gran escala en entornos sin GPU: el `runtime.py` basado en NumPy permite desplegar el modelo en servidores modestos o en el propio navegador mediante transcripción a JavaScript.
- Desambiguación de variantes del serbocroata: `detect_close` permite distinguir croata, bosnio y serbio latino en sistemas de gestión de contenido regionales, o marcar frases ambiguas cuando no hay evidencia suficiente.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test del proyecto (193.262 textos fuera de entrenamiento). Porcentajes; "cumplido" se juzga sobre el fichero de 8 bits.

| Objetivo | Que mide | Meta | FP32 | int8 | 3-bit | Cumplido |
|---|---|---:|---:|---:|---:|---|
| Detección, 50 caracteres o más | Cada lengua encontrada en sus propias frases | 99* | 34 de 34 | 34 de 34 | 33 de 34 | sí |
| Detección, menos de 50 caracteres | Igual, en texto corto | 95* | 30 de 34 | 30 de 34 | 30 de 34 | no |
| Texto monolingüe | Lengua exacta, sin añadir ninguna incorrecta | 98* | 98,2 | 98,1 | 98,0 | sí |
| Falsos positivos | Cada lengua nombrada donde no está, como máximo | 0,1* | 24 de 34 | 24 de 34 | 24 de 34 | no |
| Mezcla de 2: lenguas encontradas | Proporción de lenguas presentes nombradas | 95 | 93,4 | 93,3 | 93,1 | no |
| Mezcla de 2: exacto | Todas las lenguas presentes, nada más | 85 | 84,4 | 84,4 | 83,7 | no |
| Mezcla de 3: lenguas encontradas | | 90 | 91,4 | 91,3 | 91,2 | sí |
| Mezcla de 4: lenguas encontradas | | 90 | 88,4 | 88,4 | 88,0 | no |
| Mezcla de 5: lenguas encontradas | | 90 | 85,3 | 85,3 | 84,9 | no |
| Pares cercanos | 11 pares, como checo y eslovaco, distinguidos | 98* | 10 de 11 | 10 de 11 | 9 de 11 | no |
| Otras lenguas vistas en entrenamiento | Respondidas como `other` | 95 | 96,9 | 96,9 | 96,9 | sí |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; el modelo no es generativo y no aplica esa clase de evaluación.

## Requisitos de hardware

- VRAM estimada: menos de 20 MB para el fichero FP32 (16,9 MB), 4,5 MB para int8 y 1,9 MB para 3 bits; no requiere GPU.
- GPU recomendadas: no aplica; el modelo está pensado para ejecutarse en CPU con Python y NumPy.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU, servidores pequeños o dispositivos embebidos.
- Opciones de despliegue: `runtime.py` del propio repositorio (solo Python y NumPy); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 3.000 textos por segundo en un núcleo de Apple M3. El `runtime.py` produce las mismas respuestas que el modelo PyTorch en los 20.000 textos de prueba para los tres ficheros.

## Comparativa con modelos similares

| Modelo | Lenguas | Enfoque | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| langid-32 A2 | 34 | Multi-etiqueta, rechazo `other`, lenguas cercanas | 1,9 a 16,9 MB | MIT | Hugging Face y GitHub |
| Identificadores generales citados por el proyecto | 100 a 2.000 | Etiqueta única | no disponible | no disponible | no disponible |
| Herramientas de referencia del proyecto (8) | variable | Etiqueta única | no disponible | no disponible | no disponible |

La model card no nombra los ocho sistemas de referencia contra los que se fijaron los objetivos, por lo que no es posible ofrecer una comparativa nominal con alternativas concretas. La ventaja diferencial documentada de langid-32 A2 es la combinación de tamaño reducido, licencia MIT, ejecución sin framework de deep learning y clasificación multi-etiqueta con rechazo explícito.

## Limitaciones y advertencias

- El modelo no cumple varios de sus propios objetivos: detección en textos de menos de 50 caracteres (30 de 34 lenguas), falsos positivos (24 de 34 lenguas dentro del umbral de 0,1), mezclas de 2, 4 y 5 lenguas, y distinción de pares cercanos (10 de 11 en FP32 e int8, 9 de 11 en 3 bits).
- La versión de 3 bits pierde precisión especialmente en texto corto y en frases compartidas entre croata, bosnio y serbio; se recomienda int8 como opción por defecto.
- Riesgo de confusión entre lenguas cercanas: frases válidas en croata, bosnio y serbio pueden devolver `hr` junto a `other` o etiquetas combinadas como `hr|bos_Latn|srp_Latn` en lugar de una única lengua.
- Textos con poca evidencia (por ejemplo, listas de nombres propios) pueden recibir `other` aunque estén en una lengua cubierta.
- La cobertura se limita a 34 lenguas más las ocho de `detect_close`; cualquier otra lengua se etiqueta como `other`, lo que puede ser insuficiente en aplicaciones con cobertura global.
- No se documentan sesgos específicos ni evaluación por variedad dialectal o registro.
- Licencia MIT: permite uso comercial sin restricciones documentadas, siempre que se conserve el aviso de copyright.
- No se publican detalles de arquitectura ni número de parámetros, lo que dificulta auditar el comportamiento interno o reproducir el entrenamiento sin acudir al proyecto GitHub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SylvainSouche/langid-32-a2
- Dataset: https://huggingface.co/datasets/SylvainSouche/langid-32
- Proyecto GitHub: https://github.com/SylvainSouche/langid-32
- Documentación de modelos del proyecto: https://github.com/SylvainSouche/langid-32/blob/main/docs/models/README.md
- Definición de objetivos: https://github.com/SylvainSouche/langid-32/blob/main/docs/models/objectives.md
