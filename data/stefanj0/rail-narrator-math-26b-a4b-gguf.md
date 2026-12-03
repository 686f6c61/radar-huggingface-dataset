# stefanj0/rail-narrator-math-26b-a4b-GGUF

## Resumen

rail-narrator-math-26b-a4b-GGUF es una versión cuantizada en formato GGUF del modelo google/gemma-4-26B-A4B-it, ajustada por el desarrollador stefanj0 para convertir matemáticas escritas en texto hablado. El modelo forma parte del proyecto rail-narrator, un lector de documentos de código abierto que lee en voz alta PDFs académicos, incluidas las expresiones matemáticas que normalmente los motores de síntesis de voz no pueden interpretar. El ajuste fino se distribuye como adaptador (stefanj0/rail-narrator-math-26b-a4b) y aquí se publica ya fusionado y cuantizado para su uso con llama.cpp.

El problema que resuelve es concreto: la capa de texto de un PDF suele degradar la notación matemática, de modo que un lector automático pronuncia símbolos ilegibles. Este modelo recibe el recorte de la página como imagen, junto con el texto circundante, y devuelve una paráfrasis en lenguaje natural que un motor de voz puede pronunciar, sustituyendo símbolos por su lectura hablada ("sigma al cuadrado", "x sub t") o por su significado. Según la model card, el ajuste reduce la tasa de lectura errónea del 8 % al 3 % en 300 pasajes reservados.

El modelo base es un transformer de tipo mixture-of-experts con 25.233.142.046 parámetros totales (aproximadamente 26B) y unos 4B activos por token, de ahí el sufijo A4B. La licencia es Apache 2.0 y el repositorio ocupa 44,9 GB, incluyendo los pesos cuantizados y el proyector multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), base google/gemma-4-26B-A4B-it, con proyector multimodal |
| Parametros totales | 25.233.142.046 (aprox. 26B) |
| Parametros activos | aprox. 4B (sufijo A4B del modelo base) |
| Longitud de contexto | 32.768 tokens en la configuracion de servicio recomendada (-c 32768) |
| Tipos de cuantizacion | Q4_K_M con importance matrix (16,80 GB) y Q8_0 (26,90 GB); proyector mmproj en BF16 |
| Idiomas soportados | no disponible (la model card no los detalla; el modelo base es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), mas mmproj GGUF para el proyector multimodal |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del gemma-4-26B-A4B-it de Google: un transformer con mezcla de expertos en el que se activan aproximadamente 4B de los 26B parámetros por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño. Incorpora además un proyector multimodal que permite procesar los recortes de página como imágenes, condición necesaria porque el ajuste depende de ver la ecuación impresa para reconstruir su significado cuando la capa de texto está corrupta.

El ajuste fino se realizó sobre el adaptador rail-narrator-math-26b-a4b, entrenado con conversaciones en el formato de petición math-interpret/7 que la aplicación rail-narrator envía al modelo. La model card reporta una pérdida en datos reservados de 0,153 y menciona que el modelo fue entrenado también con turnos de reparación, es decir, respuestas a las que el validador de la aplicación rechaza y que se reenvían con el problema citado. La cuantización Q4_K_M utiliza una importance matrix derivada de las conversaciones de entrenamiento; según el autor, esta cuantización no perdió calidad medible frente al modelo sin cuantizar.

## Capacidades

- Generación de narración hablada de matemáticas: convierte ecuaciones y frases con notación en lenguaje natural apto para síntesis de voz, sin símbolos, LaTeX ni marcas de formato.
- Lectura multimodal: procesa recortes de página como imágenes junto al texto para interpretar la notación impresa.
- Interpretación semántica de expresiones: explica qué cantidad define una expresión, de qué depende y qué implican sus condiciones, en lugar de limitarse a leer símbolos.
- Lectura literal fiel cuando el significado no está claro: transcribe la notación a palabras ("x sub t igual a beta por x sub t menos uno") en vez de adivinar.
- Manejo de contexto documental: recibe texto anterior y posterior al pasaje para desambiguar.
- Turnos de reparación: responde a correcciones del validador de la aplicación reformulando la respuesta.
- Resistencia a inyección de instrucciones: el prompt trata el texto del documento como datos no confiables.
- Modo thinking desactivado en el uso previsto.

## Casos de uso

- Lectura accesible de PDFs académicos: integrado en rail-narrator, el modelo sustituye cada ecuación por una frase hablada, permitiendo a personas con discapacidad visual seguir artículos con matemáticas sin perder el hilo.
- Audiolibros técnicos y materiales docentes: convierte apuntes y libros de texto con fórmulas en narraciones comprensibles para escucha pasiva.
- Revisión de documentos antes de publicar: detecta pasajes cuya capa de texto está corrupta y genera una lectura correcta a partir de la imagen de la página.
- Asistentes de estudio para estudiantes: explica en voz alta qué afirma una ecuación, útil en entornos de aprendizaje por audio o manos libres.
- Generación de pistas de audio para plataformas de aprendizaje: produce el texto de narración que luego se sintetiza con un motor TTS en pipelines automatizados.
- Accesibilidad en entornos corporativos o de investigación: permite escuchar informes técnicos con notación estadística o física sin necesidad de pantalla.
- Preprocesado de corpus matemáticos: normaliza expresiones a lenguaje natural para tareas posteriores de recuperación o resumen.

## Benchmarks y rendimiento

| Metrica | Sin ajustar | Este ajuste |
|---|---|---|
| Lectura errónea (300 pasajes reservados) | 8 % | 3 % (Q4_K_M: 3 %) |
| Validador de la aplicacion acepta (form gate) | 97,2 % | 100 % |
| Perdida en datos reservados | no disponible | 0,153 |

El autor indica que el modelo profesor (DeepSeek) se equivoca en el 2-4 % de los mismos pasajes. La evaluación de significado se realizó a ciegas con jueces de lenguaje, un juez por pasaje, sobre 300 pasajes de 30 papers de arXiv reservados; los números varían entre 3 y 6 puntos entre ejecuciones de jueces, por lo que solo deben compararse dentro de una misma ejecución. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 17 GB para Q4_K_M y unos 27 GB para Q8_0, más el proyector multimodal en BF16.
- GPU recomendadas: A100, H100 o RTX 4090 (24 GB) para Q4_K_M; Q8_0 requiere 32 GB o más, por ejemplo A100 40 GB.
- Cabe en GPU de consumo: sí, Q4_K_M en RTX 4090, RTX 3090 o similares con 24 GB; también se ha probado en GPU integrada vía Vulkan.
- Despliegue: llama.cpp con llama-server; la model card proporciona el comando con -ngl 99, flash-attn activado, contexto de 32768 y --parallel 4.
- Rendimiento: aproximadamente 26 tokens/s por petición en GPU integrada con Vulkan, y 30,6 tokens/s con el drafter MTP; se recomienda servir un modelo por GPU y cuatro peticiones en paralelo para maximizar el throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rail-narrator-math-26b-a4b (este) | 26B (4B activos) | 32.768 | Narracion de matematicas multimodal | Apache 2.0 | GGUF en Hugging Face |
| google/gemma-4-26B-A4B-it | 26B (4B activos) | no disponible | Modelo general multimodal | Gemma (terminos propios) | Pesos originales |
| Modelos TTS genericos | no aplica | no aplica | Sintesis de voz | variable | variable |

La comparación directa con otros modelos especializados en narración matemática no está disponible en la información proporcionada. Frente al modelo base, la diferencia medible es la reducción de errores de lectura del 8 % al 3 % y la adaptación al formato de petición de rail-narrator.

## Limitaciones y advertencias

- Los errores restantes son mayoritariamente de notación: subíndices leídos como productos, exponentes perdidos (1/2^L como "uno sobre dos L"), flechas de convergencia y invenciones ocasionales.
- La narración debe tratarse como ayuda de lectura, no como transcripción verificada.
- El modelo espera exactamente el formato de petición math-interpret/7 con el que fue entrenado; un prompt distinto degrada el rendimiento.
- El batching de llama.cpp puede afectar al comportamiento según advierte la model card.
- Los resultados de evaluación provienen de jueces automáticos con variación de 3-6 puntos entre ejecuciones; otros campos y composiciones tipográficas pueden comportarse de forma distinta.
- No se detallan sesgos conocidos ni idiomas soportados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base de Google por si imponen condiciones adicionales.
- El texto del documento se trata como dato no confiable, pero en producción conviene mantener esa separación para evitar inyección de instrucciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stefanj0/rail-narrator-math-26b-a4b-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Adaptador: https://huggingface.co/stefanj0/rail-narrator-math-26b-a4b
- Proyecto rail-narrator: https://sjvrensburg.github.io/rail-narrator/
