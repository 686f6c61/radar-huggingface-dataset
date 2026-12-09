# Prateek-Tiwari10/hinglish-to-devanagari-61m

## Resumen

Hinglish-to-Devanagari-61M es un modelo de transliteración entrenado desde cero por Prateek-Tiwari10 que convierte texto hindi escrito en alfabeto latino (hinglish) a escritura devanagari. Su particularidad frente a una simple tabla de transliteración es que resuelve ambigüedades léxicas leyendo la frase completa: palabras como "dal", "kal", "chor" o "pita" tienen una misma representación en caracteres latinos pero corresponden a términos distintos en hindi, y el modelo elige el correcto según el contexto.

Se trata de un decoder estilo LLaMA de 61,17 millones de parámetros, preentrenado desde cero sobre 1.940 millones de tokens de hindi limpio y posteriormente ajustado en dos fases con pares sintéticos hinglish-devanagari. No es un modelo de propósito general ni un modelo conversacional: es una herramienta especializada de normalización y transliteración de texto.

El modelo es relevante para pipelines de procesamiento de lenguaje natural en hindi, donde la entrada de usuarios suele llegar en caracteres latinos y conviene normalizarla a devanagari antes de tareas posteriores como traducción, análisis o búsqueda. Su tamaño reducido permite ejecución en CPU y despliegues de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo LLaMA (transformer) |
| Parametros totales | 61.169.280 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hi (hindi); entrada en hinglish (hindi romanizado) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un decoder transformer de estilo LLaMA con 61 millones de parámetros, entrenado desde cero y no derivado de un modelo preexistente. El preentrenamiento se realizó sobre 1.940 millones de tokens de hindi limpio. El tokenizador conserva las piezas de hindi y trata la entrada latina como un token por carácter, mientras que la salida se enmascara para restringirla al rango de devanagari, lo que evita que el modelo genere caracteres fuera del alfabeto objetivo.

El ajuste fino se hizo en dos fases. La v1 se entrenó con 600.000 pares sintéticos hinglish-devanagari. La v2, la versión actual, añadió 189.087 pares centrados en palabras con una única grafía romana pero dos palabras hindi distintas, mezclados con 200.000 pares del conjunto original. La model card no detalla el uso de RLHF o DPO, ni el número exacto de capas, dimensiones de atención o cabezas. El modelo no es compatible con la librería `transformers` y debe cargarse mediante el script `finetune/translit.py` del repositorio de GitHub del autor.

## Capacidades

- Transliteración de hinglish a devanagari a nivel de frase completa.
- Desambiguación léxica contextual: elige entre homógrafos romanos que corresponden a palabras hindi distintas (por ejemplo, "dal" como lentejas frente a "dal" como partido político).
- Normalización de texto de entrada para pipelines de NLP en hindi.
- Manejo de puntuación y de la estructura de la frase en la salida.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene modo de pensamiento, visión ni audio.
- Capacidad multilingüe limitada al par hinglish-devanagari.

## Casos de uso

- Normalización de entradas de usuario: en aplicaciones de chat o formularios donde los usuarios escriben hindi en caracteres latinos, el modelo convierte el texto a devanagari antes de pasarlo a un traductor o a un analizador morfológico, mejorando la calidad de las etapas posteriores.
- Preprocesamiento para motores de búsqueda: indexar contenido hindi en devanagari a partir de consultas escritas en hinglish, de modo que una búsqueda en caracteres latinos recupere documentos en escritura nativa.
- Preparación de corpus para entrenamiento: convertir grandes volúmenes de texto hinglish de redes sociales o foros a devanagari para alimentar modelos de lenguaje o clasificadores entrenados en hindi estándar.
- Subtitulado y transcripción: postprocesar transcripciones automáticas de audio hindi que salen en caracteres latinos y convertirlas a devanagari para su publicación.
- Moderación de contenido: normalizar mensajes en hinglish a devanagari para aplicar filtros y clasificadores entrenados sobre texto hindi nativo, reduciendo falsos negativos por variación ortográfica.
- Herramientas de accesibilidad y teclado: ofrecer conversión automática a devanagari en editores o teclados que reciben entrada romanizada, con resolución contextual de homógrafos que una tabla estática no puede resolver.
- Localización de documentación: convertir notas o comentarios internos escritos en hinglish a devanagari para su revisión por hablantes nativos.

## Benchmarks y rendimiento

La model card no publica métricas agregadas como MMLU, HumanEval o GSM8K, que no aplican a esta tarea. El autor incluye una tabla cualitativa de pares mínimos extraídos de un conjunto de test escrito a mano y nunca visto en entrenamiento: de 24 pares, esta versión acierta ambas frases en 20 (los pares 21-24 se añadieron después del lanzamiento, con las salidas de CPU de esta versión). La model card indica que la precisión por palabra completa se detalla en el repositorio, pero ese dato no está incluido en la información disponible.

| Evaluación | Resultado |
|---|---|
| Pares mínimos correctos (ambas frases) | 20 de 24 |
| Precisión por palabra | no disponible en la información proporcionada |
| Benchmarks estándar (MMLU, etc.) | no aplicables / no disponibles |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (61 millones de parámetros, aproximadamente 245 MB en fp32); el repositorio ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo está pensado para ejecutarse incluso en CPU.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, etc.) y en equipos sin GPU dedicada.
- Opciones de despliegue: carga mediante el script `finetune/translit.py` del repositorio de GitHub; no es compatible con `transformers`, por lo que no se integra directamente con vLLM, TGI u Ollama sin adaptación.
- Latencia y throughput: no disponibles en la información proporcionada; la model card menciona salidas de CPU, lo que sugiere viabilidad en ese entorno.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, cabría comparar con herramientas de transliteración basadas en reglas o con modelos multilingües de propósito general, pero no se han aportado datos de rendimiento, parámetros ni licencia de esos sistemas en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hinglish-to-Devanagari-61M | 61,17 M | no disponible | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no está especificada, por lo que no puede confirmarse el uso comercial sin consultar al autor.
- El modelo solo cubre el par hinglish-devanagari; no traduce ni genera texto en otros idiomas.
- La desambiguación contextual es probabilística: puede fallar en homógrafos poco representados o en frases ambiguas, como muestra el 20 de 24 en pares mínimos.
- Riesgo de alucinación limitado al dominio de la transliteración, pero puede producir palabras devanagari plausibles pero incorrectas en contextos atípicos.
- No es compatible con `transformers`, lo que complica su integración en ecosistemas estándar y requiere usar el script del repositorio.
- No se han publicado datos sobre sesgos, composición del corpus de preentrenamiento ni evaluación por subgrupos.
- La longitud de contexto no está documentada, lo que limita la planificación de entradas largas.
- El ajuste fino se basa en pares sintéticos, lo que puede introducir un sesgo hacia las distribuciones de ese corpus sintético.

## Enlaces

- Hugging Face: https://huggingface.co/Prateek-Tiwari10/hinglish-to-devanagari-61m
- Repositorio GitHub (código, pipeline de datos, logs y evaluación): https://github.com/Prateek-Tiwari10/HINDI_SLM
