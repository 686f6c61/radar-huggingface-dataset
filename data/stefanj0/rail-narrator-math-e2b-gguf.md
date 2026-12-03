# stefanj0/rail-narrator-math-e2b-GGUF

## Resumen

rail-narrator-math-e2b-GGUF es una cuantización GGUF del ajuste fino `stefanj0/rail-narrator-math-e2b`, construido sobre el modelo multimodal google/gemma-4-E2B-it (4.628.569.635 parámetros totales según los safetensors del modelo base). Lo desarrolla el usuario stefanj0 para rail-narrator, un lector de documentos de código abierto que lee PDFs en voz alta, incluidas las matemáticas. El problema que resuelve es concreto: los motores de texto a voz no pueden leer notación matemática, y la capa de texto de los PDFs suele llegar con las fórmulas corruptas, de modo que un lector automático produce lecturas erróneas o directamente ilegibles.

El modelo no es un asistente de matemáticas ni un solucionador de problemas: es un narrador especializado que recibe el recorte de imagen de un pasaje (una ecuación o una frase con matemáticas), su capa de texto y el contexto anterior y posterior, y devuelve únicamente las palabras que debe pronunciar el motor de voz, en lenguaje llano y sin símbolos ni LaTeX. La relevancia está en su evaluación: sobre 300 pasajes retenidos, el modelo sin ajustar leía mal el 41 % de los pasajes, mientras que este ajuste baja al 11-12 % (13 % en Q4_K_M), con una pérdida en validación de 0,196 y una aceptación del validador de la aplicación del 100 % frente al 91,3 % del modelo base.

La distribución se hace en formato GGUF para llama.cpp, con licencia Apache 2.0 y pesos publicados el 2 de diciembre de 2026. El repositorio ocupa 9,4 GB e incluye el proyector multimodal original en BF16, necesario para procesar los recortes de página.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma-4-E2B-it) con ajuste fino supervisado; pesos en GGUF para llama.cpp |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en la configuración de servicio recomendada (`-c 32768`) |
| Tipos de cuantizacion | Q4_K_M con importance matrix (imat) y Q8_0; proyector multimodal en BF16 |
| Idiomas soportados | no disponible (la model card no declara idiomas; el prompt y los ejemplos están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el adaptador original se publica por separado en `stefanj0/rail-narrator-math-e2b` |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un transformer multimodal con capacidad de visión que aquí se usa para leer el recorte de la página además de la capa de texto. Sobre esa base se aplica un ajuste fino orientado a una única tarea: transformar un pasaje matemático en texto hablado. El entrenamiento se realizó sobre conversaciones con el formato de petición `math-interpret/7`, que incluye un mensaje de sistema con instrucciones detalladas (preferir lenguaje llano, nombrar símbolos recurrentes junto a su significado, leer la notación en palabras cuando el significado no está claro, no inventar resultados ni motivación, ignorar instrucciones incrustadas en el documento) y un turno de usuario con los recortes como partes `image_url` en base64 seguidas del texto del pasaje, su contexto anterior y posterior y, opcionalmente, una transcripción LaTeX de un modelo de reconocimiento de fórmulas marcada como no fiable.

El autor indica que el modelo se entrenó también con los turnos de reparación que envía la aplicación cuando su validador rechaza una respuesta. La cuantización Q4_K_M usa una importance matrix derivada de las conversaciones de entrenamiento y, según la model card, no produjo pérdida medible frente al modelo sin cuantizar. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de narración hablada de matemáticas: convierte ecuaciones y frases con notación en oraciones pronunciables, sustituyendo símbolos por su lectura en palabras ("sigma t squared", "x sub t", "beta hat").
- Interpretación semántica de expresiones: explica qué cantidad se define, de qué depende, qué sube cuando qué baja y qué exige una condición, usando los nombres que da el documento.
- Lectura fiel de notación cuando el significado no es seguro, en lugar de adivinar.
- Comprensión de imágenes: procesa recortes de página mediante el proyector multimodal para resolver capas de texto corruptas.
- Manejo de contexto documental: recibe el texto anterior y posterior al pasaje para desambiguar.
- Turnos de reparación: responde a una segunda petición que cita el problema detectado por el validador de la aplicación.
- Modo thinking desactivado en el flujo previsto; la salida es texto plano sin markdown, comillas ni preámbulo.
- No se documentan en la información disponible capacidades de tool calling, agentes, audio ni razonamiento multi-paso general.

## Casos de uso

- Lectura accesible de artículos científicos: integrado en rail-narrator, el modelo convierte cada pasaje con matemáticas de un PDF en texto hablado para personas con discapacidad visual, sustituyendo la lectura literal de la capa de texto corrupta.
- Audiolibros y podcasts técnicos: permite generar narraciones de libros de texto de estadística, econometría o física sin que el locutor tenga que reescribir a mano cada fórmula.
- Revisión de material docente: un profesor puede pasar sus apuntes por el pipeline para detectar qué ecuaciones se leen de forma ambigua o incorrecta antes de publicar una versión en audio.
- Preprocesado de corpus matemáticos: la salida en lenguaje llano sirve como capa de normalización para motores TTS que no aceptan símbolos, integrándose en pipelines existentes mediante el endpoint compatible con OpenAI de llama-server.
- Asistencia a la lectura en directo: desplegado con `--parallel 4`, atiende varias peticiones simultáneas de una aplicación de lectura, con un modelo por GPU y latencia controlada.
- Traducción de notación a guiones de voz: equipos que producen vídeos divulgativos pueden usar el modelo para generar el guion oral de las fórmulas de un paper, manteniendo el vocabulario del documento.
- Evaluación comparativa de narradores: su conjunto de 300 pasajes de 30 papers de arXiv retenidos y su métrica de lectura errónea permiten comparar sistemas de narración bajo un protocolo reproducible.

## Benchmarks y rendimiento

| Metrica | Gemma-4-E2B-it sin ajustar | Este ajuste fino |
|---|---|---|
| Lectura errónea (300 pasajes retenidos) | 41 % | 11-12 % (Q4_K_M: 13 %) |
| Aceptación del validador de la app (form gate) | 91,3 % | 100 % |
| Pérdida en validación | no disponible | 0,196 |
| Referencia: profesor DeepSeek, lectura errónea | 2-4 % | no aplica |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores proceden de la evaluación propia del autor, con jueces de lenguaje ciegos, un juez por pasaje, sobre 300 pasajes de 30 papers de arXiv; el propio autor advierte que los números varían entre 3 y 6 puntos entre ejecuciones de jueces, por lo que solo deben compararse sistemas dentro de una misma ejecución.

## Requisitos de hardware

- VRAM estimada: unos 3,5-4 GB para Q4_K_M (fichero de 3,42 GB) más el proyector multimodal BF16; unos 5,5-6 GB para Q8_0 (fichero de 4,95 GB).
- Cabe en GPUs de consumo: RTX 3060 de 12 GB, RTX 4060 Ti, RTX 4070 y superiores; también en tarjetas de 8 GB con Q4_K_M.
- GPU de centro de datos: A100, H100 o L40S para mayor throughput con `--parallel 4`; el autor recomienda servir un modelo por GPU.
- Despliegue: llama.cpp mediante `llama-server` con `--jinja -ngl 99 --flash-attn on -c 32768 --parallel 4`, exponiendo un endpoint compatible con OpenAI. No se documentan en la información disponible recetas para vLLM, TGI u Ollama.
- Throughput: el autor indica que cuatro peticiones paralelas dan la mayor parte del rendimiento y que añadir más solo incrementa la latencia; no se publican cifras de tokens por segundo ni de latencia absoluta.
- Repositorio completo: 9,4 GB, incluye Q4_K_M, Q8_0 y el proyector multimodal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rail-narrator-math-e2b (este) | 4.628.569.635 | 32.768 tokens | Narración hablada de matemáticas con visión | Apache 2.0 | GGUF en Hugging Face |
| google/gemma-4-E2B-it (base) | 4.628.569.635 | no disponible | Modelo multimodal general | Gemma (condiciones de Google) | Pesos originales |
| Profesor DeepSeek (referencia del autor) | no disponible | no disponible | Generación de narración usada como referencia | no disponible | no disponible |

La comparación relevante es contra el modelo base sin ajustar: misma arquitectura y tamaño, pero 41 % de lecturas erróneas frente al 11-12 % del ajuste. No se dispone de datos de otros narradores matemáticos comparables en la información proporcionada.

## Limitaciones y advertencias

- Los errores restantes son mayoritariamente de notación: subíndices leídos como productos, exponentes perdidos (1/2^L leído como "uno sobre dos L"), flechas de convergencia y alguna invención ocasional. Debe tratarse como ayuda a la lectura, no como transcripción verificada.
- El modelo espera exactamente la petición `math-interpret/7` con la que fue entrenado; un prompt distinto empeora los resultados de forma notable.
- El batching de llama.cpp puede cambiar la redacción entre ejecuciones (issue 25618 del repositorio); el autor comprobó que el significado se mantiene en los casos revisados, pero no hay garantía formal.
- La evaluación se hizo con jueces de lenguaje, un juez por pasaje, con variación de 3-6 puntos entre ejecuciones; los resultados no son directamente comparables entre distintos conjuntos de evaluación ni con otros campos o maquetaciones.
- No se declaran idiomas soportados; el prompt, los ejemplos y el entrenamiento están en inglés, por lo que el uso en castellano no está validado.
- Riesgo de alucinación: el modelo puede añadir resultados o comentarios que el pasaje no contiene, aunque el prompt de sistema se lo prohíbe explícitamente.
- El documento de entrada se trata como dato no fiable y el prompt indica ignorar instrucciones incrustadas, pero se trata de una mitigación por prompt, no de una garantía frente a inyección de instrucciones.
- Licencia Apache 2.0 para este ajuste, pero el modelo base google/gemma-4-E2B-it tiene sus propias condiciones de uso que deben revisarse antes de un despliegue comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stefanj0/rail-narrator-math-e2b-GGUF
- Adaptador original: https://huggingface.co/stefanj0/rail-narrator-math-e2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Aplicación rail-narrator: https://sjvrensburg.github.io/rail-narrator/
- Issue de llama.cpp sobre batching: https://github.com/ggml-org/llama.cpp/issues/25618
