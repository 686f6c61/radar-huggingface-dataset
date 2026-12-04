# veripazari/hecemen-tokenizer-bpe-96k

## Resumen

Hecemen Tokenizer BPE 96k es un tokenizador de SentencePiece entrenado especificamente para turco, no un modelo de lenguaje generativo. Lo desarrolla originalmente Murside Aki y lo archiva la plataforma VeriPazari bajo licencia MIT. Su proposito es resolver un problema concreto: los tokenizadores multilingues de uso comun fragmentan el turco de forma ineficiente porque su morfologia aglutinante genera palabras muy largas con muchos morfemas encadenados, lo que dispara el numero de tokens por frase.

El tokenizador aplica el algoritmo BPE sobre un vocabulario de 96.000 unidades, entrenado con aproximadamente 1 GB de texto turco procedente de noticias, libros, corpus web, ambito legal y medico. La model card reporta una reduccion del 52 por ciento en el numero de tokens frente al tokenizador de Gemma sobre una frase de ejemplo (10 tokens frente a 19), lo que se traduce directamente en menor coste de inferencia y mayor longitud efectiva de contexto para cualquier modelo que lo adopte.

Es relevante ahora porque la eficiencia de tokenizacion es un factor determinante en el coste por token y en la calidad de la representacion semantica en lenguas de recursos medios como el turco. No obstante, conviene subrayar que este repositorio contiene unicamente los artefactos del tokenizador: no incluye pesos de un modelo entrenado, y la model card menciona un RoBERTa base con este tokenizador como "proximamente".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE (SentencePiece), no es un modelo neuronal |
| Parametros totales | no disponible (no aplica: es un tokenizador) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica a un tokenizador) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | SentencePiece (`turk_spm.model`) |

Datos adicionales del tokenizador:

| Propiedad | Valor |
|---|---|
| Tamano de vocabulario | 96.000 |
| Normalizacion | nmt_nfkc_cf |
| Byte fallback | Activado (True) |
| Cobertura de caracteres | 1.0 (alfabeto turco completo) |
| Tamano del repositorio | 0.0 GB |
| Descargas | 0 |
| Likes | 0 |

## Arquitectura y entrenamiento

El componente es un tokenizador basado en SentencePiece con el algoritmo BPE (Byte Pair Encoding), configurado con un vocabulario de 96.000 tokens, normalizacion `nmt_nfkc_cf`, byte fallback activado y cobertura de caracteres de 1.0, lo que garantiza el soporte completo del alfabeto turco (incluidas letras como ç, ğ, ı, İ, ö, ş, ü). El byte fallback permite representar cualquier caracter fuera del vocabulario sin producir tokens desconocidos.

El entrenamiento se realizo sobre aproximadamente 1 GB de texto turco con fuentes que abarcan noticias, libros, corpus web y terminologia especializada de los ambitos legal y medico. El diseno persigue cuatro objetivos declarados: preservar unidades lexicas completas cuando sea posible, producir segmentaciones linguisticamente naturales cuando haya que dividir, minimizar el recuento de tokens para texto turco y generalizar bien entre dominios. No se documentan detalles sobre el numero exacto de tokens de entrenamiento, la composicion porcentual del corpus ni procesos de ajuste posteriores, ya que no aplican a un tokenizador.

## Capacidades

- Segmentacion de texto turco en subpalabras con el algoritmo BPE.
- Codificacion a piezas (`encode_as_pieces`) y a identificadores (`encode_as_ids`) mediante la API de SentencePiece.
- Cobertura completa del alfabeto turco con cobertura de caracteres 1.0.
- Byte fallback para caracteres fuera del vocabulario, evitando tokens desconocidos.
- Reduccion del recuento de tokens en turco frente a tokenizadores multilingues: 10 tokens frente a 19 de Gemma en la frase de ejemplo de la model card.
- Segmentaciones que tienden a alinearse con fronteras morfologicas del turco aglutinante.
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente: es exclusivamente un tokenizador.
- No soporta otros idiomas de forma nativa; su diseno esta centrado en turco.

## Casos de uso

- Entrenamiento de modelos de lenguaje desde cero para turco: usar este tokenizador como capa de tokenizacion reduce el numero de tokens por frase y, por tanto, el coste de entrenamiento y el uso de la ventana de contexto, algo critico en lenguas aglutinantes.
- Adaptacion de modelos multilingues existentes al turco: sustituir el tokenizador original por Hecemen exige reentrenar los embeddings de entrada y salida, pero puede mejorar la eficiencia por token en dominios turcos especializados.
- Modelos de clasificacion y NER en turco: la segmentacion mas natural facilita que las representaciones capturen unidades lexicas completas, util para tareas de etiquetado morfologico y extraccion de entidades.
- Procesamiento de documentos legales y medicos en turco: el corpus de entrenamiento incluye terminologia de estos dominios, lo que reduce la fragmentacion de terminos tecnicos frecuentes en esos textos.
- Busqueda y recuperacion de informacion (RAG) sobre corpus turcos: menos tokens por documento permite indexar mas contenido dentro de los limites de contexto de un modelo de embeddings o generativo.
- Preprocesamiento en pipelines de NLP turco: integracion directa via la libreria SentencePiece en etapas de normalizacion y tokenizacion de datos antes de alimentar modelos downstream.
- Analisis de coste en produccion: al reducir el recuento de tokens, disminuye el coste por peticion en APIs de modelos que facturen por token cuando se procesa texto turco.

## Benchmarks y rendimiento

La model card unicamente reporta una comparacion de eficiencia de tokenizacion sobre una frase de ejemplo, no resultados de benchmarks de modelos (MMLU, HumanEval, GSM8K, etc.), que no aplican a un tokenizador.

| Tokenizador | Tokens en la frase de ejemplo |
|---|---|
| Gemma (multilingue) | 19 |
| Hecemen BPE 96k | 10 |
| Hecemen Unigram 128k | 9 |

Frase de referencia: "Kitapçılıktan kazandığı parayla yeni bir dükkan açtı." La model card indica una reduccion del 52 por ciento frente a Gemma. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica. Un tokenizador SentencePiece de 96.000 tokens ocupa del orden de unos pocos megabytes y se ejecuta en CPU sin GPU.
- GPU recomendadas: no aplica para el tokenizador en si; la GPU dependera del modelo que lo utilice.
- Cabe en cualquier consumer GPU o incluso en CPU: el repositorio tiene un tamano de 0.0 GB.
- Opciones de despliegue: libreria SentencePiece (`sentencepiece`) en Python, descargando `turk_spm.model` con `huggingface_hub`. Tambien puede integrarse en pipelines de Hugging Face Tokenizers o en frameworks que acepten modelos SentencePiece.
- Latencia y throughput: no disponibles; al ser un tokenizador, la latencia es negligible frente a la inferencia del modelo.

## Comparativa con modelos similares

| Tokenizador | Algoritmo | Vocabulario | Idioma principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hecemen BPE 96k | BPE (SentencePiece) | 96.000 | Turco | MIT | Hugging Face |
| Hecemen Unigram 128k | Unigram (SentencePiece) | 128.000 | Turco | no disponible en la informacion | Hugging Face (variante recomendada por el autor) |
| Tokenizador de Gemma | SentencePiece | no disponible | Multilingue | licencia de Gemma | Hugging Face |

La model card no ofrece comparativas con otros tokenizadores especificos para turco mas alla de Gemma y la variante Unigram del propio autor. No se dispone de datos de rendimiento comparativo adicionales.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni puede usarse para tareas de inferencia por si mismo; requiere un modelo entrenado con este vocabulario.
- El repositorio archivado pertenece a VeriPazari, no al autor original; conviene verificar la integridad de los ficheros y consultar el repositorio original de Murside Aki.
- El modelo RoBERTa base entrenado con este tokenizador figura como "proximamente" y no esta disponible en la informacion proporcionada.
- El corpus de entrenamiento (~1 GB) es limitado en comparacion con tokenizadores multilingues masivos; puede haber menor cobertura de jerga muy especifica o neologismos.
- Aunque el byte fallback evita tokens desconocidos, caracteres raros o emojis se fragmentaran en bytes, aumentando el recuento de tokens en esos casos.
- Uso comercial permitido por licencia MIT, pero el autor original y la plataforma de archivo deben citarse segun la model card.
- La fecha de creacion del repositorio (2026-12-01) y la ausencia de descargas o likes sugieren que es un artefacto reciente y sin validacion externa publica.
- No se documentan sesgos; al ser un tokenizador, los sesgos dependerian del corpus de entrenamiento y del modelo que lo use, no del tokenizador en si.

## Enlaces

- Repositorio Hugging Face (archivo VeriPazari): https://huggingface.co/veripazari/hecemen-tokenizer-bpe-96k
- Repositorio original del autor: https://huggingface.co/mursideaki/hecemen-tokenizer-bpe-96k
- Variante Unigram 128k: https://huggingface.co/mursideaki/hecemen-tokenizer-unigram-128k
- Plataforma VeriPazari: https://veripazari.com.tr
