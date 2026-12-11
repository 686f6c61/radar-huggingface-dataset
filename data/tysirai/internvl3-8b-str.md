# tysirai/InternVL3-8B-STR

## Resumen

InternVL3-8B-STR es un modelo de visión-lenguaje (VLM) especializado en reconocimiento de texto en escena (scene text recognition, STR), publicado por el usuario tysirai en Hugging Face. Se construye sobre la base de InternVL3-8B, un VLM de 8 mil millones de parámetros, y se ajusta específicamente para la tarea image-to-text de transcripción de texto presente en imágenes. El modelo se distribuye como un artefacto alojado (hosted) dentro del ecosistema tysirai, con versión v2 y licencia de pesos sujeta a la licencia de Qwen.

La relevancia de este modelo radica en su especialización: en lugar de ser un VLM generalista, está optimizado para leer texto en fotografías de escenas reales, lo que resulta útil en digitalización de documentos, lectura de matrículas, carteles, señales y texto en entornos no controlados. El autor declara resultados de precisión de palabra superiores al 90 % en varios benchmarks clásicos de STR (IIIT5K, SVT, IC03, IC13) y algo inferiores en conjuntos más difíciles como IC15, SVTP, CUTE80 o TextZoom.

La información pública disponible es limitada: no se detallan la composición del dataset de entrenamiento, los idiomas soportados ni la longitud de contexto, y el repositorio tiene un tamaño declarado de 0.0 GB, lo que sugiere que los pesos podrían no estar alojados directamente o que el artefacto es una referencia a un servicio hosted. Esta ficha refleja únicamente los datos verificables en la model card y el model-index.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basado en InternVL3-8B (transformer multimodal, detalles no disponibles) |
| Parametros totales | 8B (según denominación del modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other-qwen-license (pesos); código Apache-2.0; datos de entrenamiento no revelados |
| Formato de pesos | safetensors (según tags); repo de 0.0 GB |

## Arquitectura y entrenamiento

El modelo se presenta como un VLM orientado a image-to-text, construido sobre InternVL3-8B. InternVL3 es una familia de modelos multimodales de tipo transformer que combina un codificador visual con un modelo de lenguaje; en este caso el autor no detalla la configuración exacta del codificador visual ni del decoder. La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

El ajuste declarado es específico para STR (scene text recognition), con versiones v2 del artefacto y una tarea definida como str/recognition. La model card indica que los datos de entrenamiento son "undisclosed" (no revelados), por lo que no es posible verificar qué corpus se usaron ni si hubo aumentación de datos, currículum de entrenamiento o destilación. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal; la información disponible no permite confirmarlas ni descartarlas.

## Capacidades

- Reconocimiento de texto en escena (STR): transcripción de texto presente en imágenes, tarea principal del modelo.
- Generación image-to-text: pipeline declarado como image-to-text, orientado a producir la cadena de texto leída en la imagen.
- Evaluación en benchmarks clásicos de STR: el model-index reporta métricas en IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y subconjuntos de Union14M-L.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no declara idiomas.
- Capacidades especiales (thinking mode, visión, audio): visión sí (VLM); thinking mode y audio no disponibles.

## Casos de uso

- Digitalización de documentos y facturas: el modelo puede transcribir texto impreso en imágenes de documentos, adecuado por su especialización STR y su precisión superior al 90 % en benchmarks de texto regular como IIIT5K e IC13.
- Lectura de matrículas y señalización: útil en pipelines de visión para entornos de tráfico o logística, donde se requiere extraer cadenas cortas de texto de imágenes de escena; conviene validar el rendimiento en dominios específicos, ya que IC15 (texto irregular) baja a 77,56 % de precisión de palabra.
- Accesibilidad: conversión de texto en imágenes (carteles, etiquetas, menús) a texto plano para lectores de pantalla, aprovechando la tarea image-to-text del modelo.
- Procesamiento de tickets y recibos: extracción de importes, fechas y líneas de producto a partir de fotografías; el modelo puede integrarse como paso OCR en un pipeline más amplio de extracción estructurada.
- Archivado y búsqueda de imágenes: indexación de texto contenido en fotografías de archivo para permitir búsqueda por contenido; el modelo actúa como extractor de texto previo a un motor de búsqueda.
- Control de calidad en líneas de producción: lectura de etiquetas, códigos y seriales en imágenes industriales; requiere evaluación previa en el dominio concreto, dado que el rendimiento en texto artístico (69,11 %) y multi-orientado (61,5 %) es inferior.
- Análisis de redes sociales y contenido generado por usuarios: transcripción de texto incrustado en imágenes de publicaciones; útil para moderación o análisis de tendencias, con la cautela de que COCO-Text-V2 y SVHN muestran precisiones bajas (58,03 % y 29,92 %).

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`), sobre splits de test/valid de los datasets indicados:

| Dataset | Word accuracy (%) | 1 - NED (%) |
|---|---|---|
| IIIT5K | 92,07 | 94,52 |
| SVT | 91,34 | 95,92 |
| IC03 | 90,09 | 92,95 |
| IC13 | 91,05 | 94,21 |
| IC15 | 77,56 | 88,67 |
| SVTP | 84,03 | 91,27 |
| CUTE80 | 89,58 | 92,78 |
| SVHN | 29,92 | 30,99 |
| COCO-Text-V2 (valid) | 58,03 | 72,13 |
| TextZoom | 83,50 | 88,85 |
| Union14M-L curve | 83,26 | 94,18 |
| Union14M-L multi-oriented | 61,50 | 77,78 |
| Union14M-L artistic | 69,11 | no disponible en el extracto |

No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia orientativa, un modelo de 8B en precisión completa requiere del orden de 16 GB solo para pesos, y en cuantización de 4 bits alrededor de 4-6 GB, pero el autor no publica cifras ni formatos de cuantización.
- GPU recomendadas: no disponible; por el tamaño del modelo base (8B), cabría esperar ejecución en GPUs de 24 GB o superiores, pero no está confirmado por el autor.
- ¿Cabe en GPU consumer?: no confirmado; el repositorio declara 0.0 GB, lo que sugiere que los pesos podrían servirse de forma hosted y no descargarse localmente.
- Opciones de despliegue: no disponible; la librería declarada es `tysirai`, no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/InternVL3-8B-STR | 8B | no disponible | STR / image-to-text | other-qwen-license | Hugging Face (hosted) |
| InternVL3-8B (base) | 8B | no disponible | VLM generalista | según InternVL3 | Hugging Face |
| Alternativas STR especializadas | no disponible | no disponible | STR | no disponible | no disponible |

La información disponible no incluye comparaciones directas con otros modelos STR ni con el InternVL3-8B base en las mismas métricas, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Datos de entrenamiento no revelados: la model card indica "training_data: undisclosed", lo que impide auditar sesgos, licencias de datos y cobertura lingüística.
- Rendimiento muy bajo en SVHN (29,92 % de precisión de palabra) y moderado en COCO-Text-V2 (58,03 %), lo que sugiere dificultades con texto en escenas naturales no controladas y dígitos.
- Caída notable en texto irregular (IC15, 77,56 %), multi-orientado (61,5 %) y artístico (69,11 %), típicos de escenas reales.
- Riesgo de alucinación: al ser un VLM generativo, puede producir texto plausible no presente en la imagen; no se documentan mecanismos de mitigación.
- Idiomas soportados no declarados: no es posible garantizar cobertura multilingüe ni evaluar sesgos por idioma.
- Licencia de pesos "other-qwen-license": es necesario revisar los términos de la licencia de Qwen antes de uso comercial; el código se declara Apache-2.0, pero los pesos no.
- Repositorio de 0.0 GB y naturaleza "hosted": no está claro que los pesos estén disponibles para descarga local, lo que afecta a la reproducibilidad y al despliegue en producción.
- Métricas no verificadas (`verified: false`): los resultados proceden de un leaderboard propio del autor (TysirAI str board 2026.6), no de una evaluación independiente.
- Sin información sobre contexto máximo, cuantizaciones ni latencia: difícil planificar despliegues en producción sin datos adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/InternVL3-8B-STR
- Resultados del leaderboard del autor: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Paper de referencia citado en los tags (arXiv:2504.10479): https://arxiv.org/abs/2504.10479
- Dataset IIIT5K-STR: https://huggingface.co/datasets/tysirai/IIIT5K-STR
- Dataset SVT-STR: https://huggingface.co/datasets/tysirai/SVT-STR
- Dataset IC03-STR: https://huggingface.co/datasets/tysirai/IC03-STR
- Dataset IC13-STR: https://huggingface.co/datasets/tysirai/IC13-STR
- Dataset IC15-STR: https://huggingface.co/datasets/tysirai/IC15-STR
- Dataset SVTP-STR: https://huggingface.co/datasets/tysirai/SVTP-STR
- Dataset CUTE80-STR: https://huggingface.co/datasets/tysirai/CUTE80-STR
- Dataset SVHN-STR: https://huggingface.co/datasets/tysirai/SVHN-STR
- Dataset COCO-Text-V2-STR: https://huggingface.co/datasets/tysirai/COCO-Text-V2-STR
- Dataset TextZoom-STR: https://huggingface.co/datasets/tysirai/TextZoom-STR
- Dataset Union14M-L-STR: https://huggingface.co/datasets/tysirai/Union14M-L-STR
