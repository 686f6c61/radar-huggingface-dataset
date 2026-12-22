# veripazari/custom-embedder

## Resumen

`veripazari/custom-embedder` es un repositorio alojado en Hugging Face por el usuario `veripazari` que, pese a su nombre, no contiene un modelo de embeddings ni pesos de red neuronal: la model card describe un tokenizador para turco llamado `turkish-tokenizer`, originalmente desarrollado por Ali Bayram (`malibayram`) y archivado por la plataforma VeriPazarı con la documentación traducida al turco. El componente implementa tokenización BPE con tratamiento específico de raíces y sufijos del turco, sobre un núcleo escrito en Rust con envoltorio en Python y una interfaz de línea de comandos para procesamiento por lotes.

La relevancia de este repositorio es limitada y de carácter documental: se trata de un artefacto de tokenización, no de un modelo generativo, por lo que no tiene parámetros, ventana de contexto ni capacidad de inferencia de lenguaje. El tamaño del repositorio es de 0,0 GB y no registra descargas ni "likes" en el momento de la consulta. Su interés práctico se reduce a proyectos de PLN en turco que necesiten un tokenizador especializado en la morfología aglutinante de ese idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: tokenizador BPE con núcleo en Rust y envoltorio en Python (no es un modelo neuronal) |
| Parametros totales | No disponible (no es un modelo de parámetros) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Turco (`tr`) |
| Licencia | MIT |
| Formato de pesos | No aplica: artefacto de tokenización (paquete Python `turkish-tokenizer` con ficheros JSON de vocabulario) |

## Arquitectura y entrenamiento

El artefacto no es una red neuronal sino un tokenizador. Según la model card, combina coincidencia de raíces y sufijos del turco con tokenización BPE, e incluye un núcleo implementado en Rust expuesto a Python mediante un envoltorio, además de una CLI para tokenizar y decodificar ficheros de texto. La API pública se reduce a tres métodos: `tokenize(text) -> List[int]`, `decode(tokens) -> str` y `encode(text)` como alias de `tokenize`.

No se documenta el corpus utilizado para construir el vocabulario, el tamaño del vocabulario, el número de tokens de entrenamiento ni ningún proceso de ajuste supervisado o por refuerzo. El historial de versiones incluido en la model card (versiones 0.1.0 a 0.1.3, todas fechadas el 19 de diciembre de 2024) menciona correcciones de empaquetado de los ficheros JSON del vocabulario, la incorporación de la CLI y de una batería de pruebas, y la funcionalidad inicial de coincidencia de raíces y sufijos con soporte BPE. No hay información sobre innovaciones técnicas adicionales.

## Capacidades

- Tokenización de texto en turco con identificadores enteros y decodificación inversa a texto.
- Tratamiento específico de morfología turca: raíces, sufijos y tokenización BPE.
- Procesamiento por lotes mediante interfaz de línea de comandos (`turkish-tokenizer tokenize` y `turkish-tokenizer decode`).
- Integración en Python mediante la clase `TurkishTokenizer` del paquete `turkish-tokenizer`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No dispone de soporte de tool calling, function calling ni de agentes o razonamiento multi-paso.
- Capacidad multilingüe no disponible: el único idioma declarado es el turco.

## Casos de uso

- Preprocesado de corpus turcos para entrenamiento de modelos de lenguaje: el tokenizador segmenta texto en identificadores enteros listos para alimentar un vocabulario compartido, con la ventaja de que respeta la morfología aglutinante del turco y evita fragmentaciones excesivas de palabras derivadas.
- Indexación y búsqueda léxica en turco: al exponer `tokenize` y `decode`, puede usarse para construir índices invertidos o pipelines de recuperación sobre documentos turcos antes de aplicar modelos de embeddings.
- Análisis de frecuencias y estadísticas de corpus: la CLI permite procesar ficheros completos por lotes y volcar los identificadores resultantes, lo que facilita contar tokens, estimar longitudes de secuencia y planificar presupuestos de contexto.
- Integración en pipelines de PLN en producción escritos en Python: el envoltorio permite sustituir tokenizadores genéricos multilingües por uno especializado cuando el dominio de aplicación es exclusivamente turco.
- Herramientas de anonimización o etiquetado sobre texto turco: la tokenización determinista con `encode`/`decode` sirve de base para alinear anotaciones a nivel de token con el texto original.
- Evaluación comparativa de tokenizadores: al ser un paquete pequeño y con licencia MIT, puede incluirse en experimentos que midan la fertilidad (tokens por palabra) de distintos tokenizadores sobre corpus turcos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; es un tokenizador, no un modelo neuronal, y se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere aceleración por hardware.
- Cabe en cualquier equipo: el consumo de memoria está dominado por el vocabulario JSON y es del orden de megabytes, no de gigabytes.
- Opciones de despliegue: instalación como paquete Python (`pip install turkish-tokenizer`) o uso de la CLI incluida en el propio paquete. No procede despliegue con vLLM, llama.cpp, Ollama ni TGI, ya que no hay pesos de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card solo afirma "alto rendimiento" por el núcleo en Rust, sin cifras.

## Comparativa con modelos similares

| Tokenizador | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| veripazari/custom-embedder (`turkish-tokenizer`) | BPE específico para turco, núcleo Rust | Turco | MIT | Paquete Python y repo en Hugging Face |
| Tokenizadores SentencePiece de modelos multilingües (p. ej. mT5, XLM-R) | BPE/Unigram multilingüe | Decenas de idiomas | Variable según modelo | Ampliamente disponibles |
| Tokenizador de BERT turco (`dbmdz/bert-base-turkish-cased`) | WordPiece específico para turco | Turco | MIT | Hugging Face |

La comparativa se limita a la categoría de tokenizadores, ya que el repositorio no contiene un modelo de embeddings ni un modelo de lenguaje con el que comparar parámetros, contexto o rendimiento. No hay datos de benchmarks que permitan comparar la calidad de la segmentación frente a las alternativas citadas.

## Limitaciones y advertencias

- El nombre del repositorio (`custom-embedder`) no se corresponde con su contenido: no genera embeddings ni vectores semánticos, por lo que no debe usarse como modelo de recuperación o similitud.
- El repositorio tiene 0 descargas y 0 "likes", y el tamaño declarado es de 0,0 GB; no hay evidencia pública de uso ni de validación por terceros.
- No se documenta el tamaño ni la composición del vocabulario, ni el corpus de entrenamiento, lo que impide evaluar su cobertura real sobre turco contemporáneo.
- El único idioma soportado es el turco; su uso con otros idiomas no está respaldado por la documentación.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y conservación del aviso de copyright, sin garantías.
- Al ser un tokenizador, no presenta riesgo de alucinación, pero sí puede introducir sesgos de segmentación (por ejemplo, sobre préstamos léxicos o jerga) que afecten a tareas posteriores.
- La documentación está en turco y la model card indica que se trata de un archivo de un proyecto original de `malibayram`; conviene verificar el repositorio original antes de adoptarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/veripazari/custom-embedder
- Repositorio original citado en la model card: https://github.com/malibayram/custom-embedder
- Repositorio del tokenizador citado en la model card: https://github.com/malibayram/turkish-tokenizer
- Plataforma que archiva la ficha: https://veripazari.com.tr
