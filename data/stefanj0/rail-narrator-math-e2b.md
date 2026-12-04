# stefanj0/rail-narrator-math-e2b

## Resumen

rail-narrator-math-e2b es un adaptador LoRA desarrollado por stefanj0 sobre el modelo base google/gemma-4-E2B-it, orientado a una tarea muy concreta: convertir pasajes con matematicas de documentos academicos en frases llanas que un narrador pueda leer en voz alta. El modelo resuelve el problema de que las capas de texto de los PDF suelen contener la notacion matematica corrupta o ilegible para un motor de sintesis de voz, y de que leer simbolos literalmente no resulta comprensible para un oyente. Es relevante porque forma parte de rail-narrator, un lector de documentos de codigo abierto que lee PDFs en voz alta incluyendo las formulas.

El adaptador se entrena solo sobre el decodificador de texto (r16, alpha 32, 24.158.208 parametros entrenables) y deja intacta la torre de vision, de modo que el proyector multimodal original sigue siendo valido. El modelo base es un transformer multimodal de la familia Gemma 4 con variante E2B (eficiente, aproximadamente 2.000 millones de parametros efectivos), aunque no se dispone de la ficha tecnica completa del base en la informacion proporcionada.

La propuesta es de nicho y muy especializada: no compite en benchmarks generales, sino que reduce la tasa de lectura erronea del 41% al 11-12% en 300 pasajes reservados, y hace que el validador de la aplicacion acepte el 100% de las respuestas frente al 91,3% del modelo sin ajustar. La licencia Apache-2.0 facilita su reutilizacion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r16, alpha 32) sobre el decodificador de texto de google/gemma-4-E2B-it; torre de vision congelada |
| Parametros totales | no disponible (adaptador con 24.158.208 parametros entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 y Q4_K_M publicados como GGUF fusionado (con importance matrix) |
| Idiomas soportados | no disponible (la model card no los declara; el prompt de entrenamiento esta en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (Q8_0, Q4_K_M en stefanj0/rail-narrator-math-e2b-GGUF) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado unicamente al decodificador de texto del modelo base multimodal Gemma-4-E2B-it. La revision base empleada es 4adf15748de9e1a0097b6274cee9c15836c41c37. Al no tocar la torre de vision, el proyector multimodal original se mantiene valido y el modelo conserva la capacidad de interpretar la imagen del pasaje ademas de su capa de texto. El modo de razonamiento (thinking) se mantiene desactivado durante el entrenamiento y la inferencia.

Los datos de entrenamiento consisten en aproximadamente 30.000 pasajes extraidos de 220 papers de arXiv con licencias CC0, CC BY o CC BY-SA, exportados con las herramientas de la propia aplicacion rail-narrator. Las respuestas objetivo fueron generadas por un modelo profesor (DeepSeek, deepseek-flash), no por anotacion humana. El dataset no se ha publicado. El adaptador se entrena para responder a una peticion muy concreta y versionada (math-interpret/7), con un mensaje de sistema fijo, las imagenes del recorte primero y despues los campos de contexto y capa de texto del pasaje, delimitados como datos no confiables. Tambien se entrena en turnos de reparacion cuando el validador de la aplicacion rechaza una respuesta.

## Capacidades

- Generacion de narracion hablada de matematicas: convierte ecuaciones y frases con notacion en oraciones llanas aptas para sintesis de voz, sin simbolos, letras griegas, guiones bajos, circunflejos ni LaTeX.
- Interpretacion multimodal del pasaje: recibe la imagen del recorte junto con la capa de texto y el contexto anterior y posterior.
- Lectura fiel de notacion cuando no se conoce el significado: produce lecturas habladas del tipo "x sub t equals beta times x sub t minus one, plus an error" en lugar de inventar una interpretacion.
- Manejo de contexto documental: usa el texto previo y posterior para desambiguar el pasaje.
- Soporte de turnos de reparacion: responde a una segunda peticion que cita el problema detectado por el validador de la aplicacion.
- Resistencia a inyeccion de instrucciones en el documento: el prompt trata el texto del documento como datos no confiables y el modelo se entrena con esa restriccion.
- No soporta tool calling, function calling ni razonamiento multi-paso general; es un modelo de tarea unica.

## Casos de uso

- Lectura accesible de PDFs academicos: integrado en rail-narrator, permite que un lector de pantalla o un reproductor de audio lea papers con formulas de forma comprensible para personas con discapacidad visual, sustituyendo la notacion corrupta por frases habladas.
- Audiolibros y podcasts de contenido cientifico: convierte secciones con ecuaciones de articulos o libros tecnicos en guiones narrables sin intervencion manual.
- Estudio en movilidad: un investigador puede escuchar un paper mientras conduce o camina, con las ecuaciones explicadas en palabras en lugar de leidas como simbolos.
- Preprocesado de corpus para TTS: genera la capa de texto hablado de documentos tecnicos antes de pasarlos a un motor de sintesis de voz, evitando que este pronuncie LaTeX o caracteres griegos.
- Traduccion o adaptacion de material docente: produce una version oral de apuntes y transparencias con matematicas para clases grabadas o materiales de refuerzo.
- Verificacion de pipelines de extraccion de formulas: al comparar la narracion generada con la transcripcion LaTeX de un modelo de reconocimiento de formulas, sirve como control de calidad de la capa de texto de un PDF.
- Asistencia a revisores de accesibilidad: automatiza la comprobacion de que un documento cumple criterios de lectura asistida para formulas, usando el validador de la aplicacion como filtro.

## Benchmarks y rendimiento

Los datos publicados en la model card son evaluaciones internas sobre 300 pasajes reservados de 30 papers de arXiv, juzgadas a ciegas por jueces de lenguaje (un juez por pasaje). No son benchmarks estandar y los numeros varian 3-6 puntos entre ejecuciones de jueces, por lo que solo deben compararse dentro de una misma ejecucion.

| Metrica | Sin ajustar | Este fine-tune |
|---|---|---|
| Lectura erronea (300 pasajes reservados) | 41% | 11-12% (13% con Q4_K_M) |
| Validador de la aplicacion acepta (form gate) | 91,3% | 100% |
| Perdida en pasajes reservados | no disponible | 0,196 |
| Profesor DeepSeek (referencia) | no aplica | 2-4% de lecturas erroneas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al derivar de un modelo E2B (aproximadamente 2.000 millones de parametros efectivos), la inferencia en Q4_K_M deberia caber en GPUs de consumo con 6-8 GB de VRAM, y en Q8_0 en torno a 8-12 GB, si bien estas cifras son estimaciones y no datos publicados.
- GPU recomendadas: no disponibles en la model card; por tamano del base, una RTX 3060/4060 o superior deberia ser suficiente para cuantizaciones GGUF, y A100/H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: probablemente si, en cuantizacion Q4_K_M o Q8_0, aunque el dato no esta confirmado.
- Opciones de despliegue: llama.cpp (los GGUF publicados estan pensados para ello), y por extension Ollama u otros runners compatibles con GGUF; el adaptador PEFT en safetensors requiere cargar el base google/gemma-4-E2B-it con la libreria peft. vLLM y TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponibles. Se advierte de que el batching de llama.cpp puede cambiar la redaccion entre ejecuciones (issue 25618 de llama.cpp), manteniendo el significado en los casos comprobados.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La comparacion mas directa disponible es con el propio modelo base sin ajustar y con el modelo profesor usado para generar los datos:

| Sistema | Tipo | Tarea | Lectura erronea | Licencia |
|---|---|---|---|---|
| rail-narrator-math-e2b | LoRA sobre Gemma-4-E2B-it | Narracion hablada de matematicas | 11-12% | Apache-2.0 |
| google/gemma-4-E2B-it (sin ajustar) | Modelo base multimodal | Generico | 41% | Apache-2.0 |
| DeepSeek (deepseek-flash, profesor) | Modelo de lenguaje | Generico | 2-4% | no disponible |

## Limitaciones y advertencias

- La evaluacion se hizo con jueces de lenguaje a ciegas sobre 300 pasajes de 30 papers de arXiv; los numeros varian 3-6 puntos entre ejecuciones y no son comparables entre distintos conjuntos de datos o maquetaciones.
- Los errores restantes son mayoritariamente de notacion: subindices leidos como productos, exponentes perdidos (1/2^L leido como "one over two L"), flechas de convergencia e invenciones ocasionales. La narracion es una ayuda a la lectura, no una transcripcion verificada.
- El modelo espera exactamente la peticion math-interpret/7 descrita en la model card; un prompt distinto degrada el rendimiento de forma notable.
- El batching de llama.cpp puede alterar la redaccion entre ejecuciones (issue 25618), aunque el significado se mantiene en los casos comprobados.
- El entrenamiento se hizo con respuestas generadas por un modelo profesor (DeepSeek), por lo que puede heredar sus sesgos y errores de interpretacion.
- Los datos de entrenamiento no se han publicado, lo que limita la reproducibilidad y la auditoria del comportamiento.
- La model card no declara idiomas soportados; el prompt y los datos estan en ingles, por lo que el uso en castellano no esta validado.
- No se han publicado datos de sesgo, toxicidad ni evaluaciones de seguridad.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-E2B-it, que la model card declara tambien Apache-2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stefanj0/rail-narrator-math-e2b
- GGUF fusionados (Q8_0 y Q4_K_M): https://huggingface.co/stefanj0/rail-narrator-math-e2b-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Aplicacion rail-narrator: https://sjvrensburg.github.io/rail-narrator/
- Issue de llama.cpp sobre batching: https://github.com/ggml-org/llama.cpp/issues/25618
