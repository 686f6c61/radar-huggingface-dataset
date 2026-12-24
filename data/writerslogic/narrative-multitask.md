# Writerslogic/narrative-multitask

## Resumen

Writerslogic/narrative-multitask (v2) es un modelo de clasificación de tokens multi-tarea para prosa de ficción en inglés. Lo desarrolla Writerslogic como motor del componente Narrative Lens, el crate open source que alimenta la revisión editorial de StoryLogic, un entorno de escritorio para planificar, escribir y revisar novelas y guiones. El modelo parte de la arquitectura RoBERTa-base y añade cuatro cabezas de salida sobre un único codificador: detección de menciones a personas (spans de nombre propio y menciones nominales), resolución de correferencia y atribución de hablantes a citas.

Es relevante ahora porque resuelve un problema específico del análisis literario que los modelos NER convencionales no cubren bien: seguir quién es quién a lo largo de un manuscrito y determinar qué personaje pronuncia cada diálogo. El peso exportado está cuantizado dinámicamente a int8 en formato ONNX (126 MB) y se ejecuta con ONNX Runtime nativo, además de compilarse a WebAssembly mediante tract, lo que permite procesar manuscritos localmente sin enviar texto a servicios externos. Soporta ventanas de hasta 512 tokens (510 de contenido) y está licenciado bajo Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RoBERTa-base (encoder transformer) con cuatro cabezas multi-tarea: detección de entidades (BIO sobre 9 etiquetas CoNLL), menciones nominales (O/B-NOM/I-NOM), correferencia y atribución de hablante |
| Parámetros totales | Base RoBERTa-base (~125 M); el export int8 ocupa 126,0 MB |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens de entrada (ventana de proceso: 510 tokens de contenido; eje de batch fijo en 1) |
| Tipos de cuantización | Int8 dinámica (exportación ONNX) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx), tokenizador en tokenizer.json / tokenizer.adapted.json, manifest.json y SHA256SUMS |
| Librería | onnx |
| Pipeline | token-classification |
| Modelo base | FacebookAI/roberta-base |
| Tamaño del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo emplea un codificador RoBERTa-base compartido del que salen cuatro cabezas. `entity_logits` produce etiquetado BIO sobre el conjunto CoNLL con 9 etiquetas, donde solo PER recibe señal de entrenamiento. `nominal_logits` clasifica menciones nominales con 3 etiquetas (O, B-NOM, I-NOM) para referencias como "her mother" o "the old man". `coref_scores` devuelve una matriz `[m, m]` con la puntuación de antecedente de la mención *j* para la mención *i* (*j* < *i*), reservando la columna 0 como puntuación de "sin antecedente". `attribution_scores` devuelve una matriz `[q, m+1]` con la puntuación de hablante de cada cita frente a las menciones de la ventana, donde la columna 0 indica "hablante fuera de la ventana". La entrada combina `input_ids`, `attention_mask` y posiciones int64 de menciones y citas (`mention_starts`, `mention_ends`, `quote_starts`, `quote_ends`). Las dos cabezas de pares incorporan características aprendidas de distancia entre tokens.

El entrenamiento es de destilación con profesor: un DeBERTa-v3-large (2 épocas, lr 2e-5) se entrenó primero sobre los mismos documentos y el estudiante RoBERTa-base (3 épocas, lr 3e-5, ventanas de 510 tokens en dos rejillas desplazadas) aprendió de las etiquetas de oro más las distribuciones del profesor alineadas por offsets de caracteres. Los datos proceden del split de desarrollo de LitBank (menciones propias, nominales y pronominales, clústeres de correferencia y citas con hablante; CC BY 4.0), 24 novelas del Project Dialogism Novel Corpus (hablantes de cita y menciones de alias; CC BY 4.0) más listas de alias barajadas de sus tablas de personajes, y 100 novelas de dominio público de Project Gutenberg sin etiquetar (29 214 ventanas) estructuradas y etiquetadas de forma blanda por el profesor. Se excluyeron cuatro novelas de PDNC cuyo extracto LitBank está en el holdout de LitBank, y todas las novelas fuente de LitBank de la selección Gutenberg.

## Capacidades

- Detección de menciones a personas mediante spans de nombres propios (F1 exacta 0,822 en autores no vistos) y menciones nominales (F1 exacta 0,708).
- Resolución de correferencia dentro de la ventana: precisión de antecedente de 0,937 para menciones propias, 0,859 para nominales y 0,935 para pronombres.
- Atribución de hablante a citas: precisión de 0,854 en autores no vistos, con la opción de señalar "hablante fuera de la ventana" (columna 0).
- Procesamiento específico de ficción literaria en inglés: nombres de personaje, alias, parentescos y referencias indirectas habituales en novela y guion.
- Inferencia local y en navegador: ejecución nativa con ONNX Runtime y vía tract en WebAssembly, sin dependencia de API externas para el texto del manuscrito.
- Integración en el pipeline de narrative-lens como `ModelKind::NarrativeMultitask` (perfil `narrative_multitask_v1`), con heurísticas como respaldo si el modelo no se carga.
- Verificación de integridad: el crate comprueba hashes sha256 mediante `manifest.json` antes de usar los pesos.
- No dispone de tool calling, function calling, multimodalidad, modelos de razonamiento con cadena de pensamiento ni soporte multilingüe.

## Casos de uso

- Revisión de continuidad en una novela: el modelo identifica a los personajes y enlaza pronombres y nombres a lo largo de las ventanas de 510 tokens, de modo que una herramienta de edición puede señalar cambios de nombre, apelativos duplicados o referencias ambiguas en el manuscrito completo.
- Análisis de diálogo en guiones: la cabeza `attribution_scores` asigna cada cita a un personaje de la ventana y marca las no atribuibles, lo que permite auditorías automáticas de formato de guion y de quién habla en escenas con muchos personajes.
- Soporte para escritores en aplicaciones de escritorio: el formato ONNX int8 de 126 MB permite que StoryLogic ejecute el análisis en el equipo del usuario, con los textos literarios sin salir del ordenador, que es la restricción de privacidad declarada por el fabricante.
- Subtitulado y escenificación de audiolibros: la atribución de hablante y la correferencia dan la información necesaria para segmentar el texto por voces antes de la síntesis de voz.
- Investigación literaria y estilometría: el modelo genera anotaciones de menciones y diálogo que se pueden usar para estudios cuantitativos de personajes, redes de interacción o distribución de parlamentos por autor, con resultados comparables entre novelas.
- Explicación de lectura en navegador: al poder compilar a WebAssembly, se puede desplegar en una web donde el usuario pega un fragmento de ficción y obtiene las menciones y el hablante de cada cita sin subir el texto a un servidor.
- Creación de datasets anotados de ficción: las salidas de las cuatro cabezas sirven como preetiquetado para revisión humana en proyectos de anotación de Persona y dicurso narrativo, reduciendo el coste de anotación manual.

## Benchmarks y rendimiento

Resultados publicados por el autor en autores no vistos (pooled sobre un split de 5 pliegues disjuntos por autor entre LitBank, PDNC y los documentos de listas de alias de PDNC; el profesor de cada pliegue estructuró además unas 29 200 ventanas de las 100 novelas Gutenberg sin etiquetar):

| Métrica | Estudiante (pooled) | Profesor (rango entre pliegues) |
|---|---:|---:|
| Spans de persona propia, F1 exacta | 0,822 | 0,633-0,906 |
| Menciones nominales, F1 exacta | 0,708 | 0,604-0,686 |
| Precisión de antecedente, menciones propias (en ventana) | 0,937 | - |
| Precisión de antecedente, menciones nominales (en ventana) | 0,859 | - |
| Precisión de antecedente, pronombres (en ventana) | 0,935 | 0,925-0,954 |
| Precisión de hablante en citas | 0,854 | 0,849-0,898 |

Evaluación sobre el split de desarrollo de LitBank a través del pipeline de narrative-lens (el modelo se entrenó con estas obras, por lo que mide la integración y no la generalización): resolución de pronombres con el reparto de personajes aportado, F1 0,848 (precisión 0,861); hablante de citas en modo explícito, F1 0,699 (precisión 0,787), frente a 0,786 y 0,657 de la versión v1.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Tamaño del modelo: 126 MB en int8; cabe con holgura en cualquier GPU consumer actual. En VRAM, el peso más los estados intermedios para batch 1 y ventanas de 512 tokens es del orden de 0,3-0,6 GB, aunque el autor no publica cifras exactas de VRAM.
- GPU recomendadas: el modelo está pensado para ejecución local y en CPU con ONNX Runtime; GPU como RTX 4090, A10 o A100 aceleran la inferencia pero no son requisitos. Cualquier GPU con soporte de CUDA y suficiente memoria para el peso int8 sirve.
- GPU consumer: cabe sin problema en tarjetas con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060 y superiores).
- Despliegue: ONNX Runtime nativo desde el crate narrative-lens (`cargo run --release --features onnx --example evaluate_literary`), tract para WebAssembly, y cualquier runtime compatible con ONNX. No se mencionan exportaciones GGUF para llama.cpp ni integraciones con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada. El tamaño (126 MB) y el batch fijo de 1 indican un diseño de procesamiento secuencial por ventanas de 510 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Writerslogic/narrative-multitask v2 | Base RoBERTa-base (~125 M), int8 126 MB | 512 tokens (510 de contenido) | NER de personas, menciones nominales, correferencia y atribución de hablante en ficción | Apache 2.0 | Hugging Face, export ONNX, crate narrative-lens |
| DeBERTa-v3-large (profesor del propio modelo) | ~435 M | No disponible en la información | Las mismas cabezas en el entrenamiento de destilación | MIT (licencia del modelo base de Microsoft) | Hugging Face |
| FacebookAI/roberta-base | ~125 M | 512 tokens | Clasificación de tokens genérica (sin cabezas de correferencia ni atribución) | MIT | Hugging Face |
| Modelos NER genéricos (p. ej. basados en bert-base) | ~110-125 M | 512 tokens | NER general (PER, ORG, LOC), sin correferencia ni hablante de cita | Variables (MIT, Apache 2.0) | Hugging Face |

La ventaja diferencial del modelo frente a un NER genérico es que resuelve correferencia y atribución de hablante en un único pase por ventana, con métricas publicadas para autores no vistos. Frente a su profesor DeBERTa-v3-large, el estudiante obtiene puntuaciones iguales o mejores en tres de las cuatro cabezas y queda unos puntos por debajo en precisión de hablante, con un coste de memoria tres veces menor.

## Limitaciones y advertencias

- Ámbito de aplicación restringido: el fabricante declara explícitamente fuera de alcance las decisiones sobre personas reales y la identificación de personas en textos de no ficción (el texto de la model card se corta en ese punto).
- Solo inglés: no está entrenado ni validado para castellano ni para otras lenguas, por lo que la detección de menciones y la atribución de hablante en textos españoles no son fiables.
- Ventana limitada de 512 tokens (510 de contenido) con batch fijo a 1: las correlaciones entre menciones o entre cita y hablante fuera de la ventana quedan fuera del alcance, como reconoce el propio esquema `[q, m+1]` con columna "hablante no está en la ventana".
- Riesgo de sobreajuste al dominio: el entrenamiento se apoya en LitBank y PDNC, además de novelas de dominio público; el rendimiento puede degradarse en géneros, épocas o estilos narrativos poco representados, y las cifras de integración en el split de desarrollo de LitBank no son una medida de generalización.
- Sesgos conocidos: no se han publicado evaluaciones de sesgo demográfico, de género ni de sesgo en la atribución de hablante; no hay datos disponibles.
- Riesgo de alucinación: el modelo es extractivo y asigna puntuaciones a menciones y citas presentes en el texto, por lo que no genera contenido, pero la correferencia y la atribución son predicciones con errores medibles (F1 de hablante 0,854 en autores no vistos; 0,699 en modo explícito dentro de LitBank) y no deben usarse como verdad sin revisión humana.
- Licencia: Apache 2.0, permite uso comercial. El modelo base roberta-base está bajo y la documentación del modelo no restringe el uso comercial; las condiciones de los corpus de entrenamiento (LitBank y PDNC CC BY 4.0, Gutenberg de dominio público) se declaran en la model card, aunque conviene revisar las atribuciones exigidas por las licencias CC BY.
- Dependencia del pipeline: el tokenizador se distribuye adaptado (sin padding ni truncation) para cumplir los requisitos del crate; usarlo fuera de narrative-lens exige replicar ese preprocesado y verificar los hashes del `manifest.json`.
- Producción: el autor no publica cifras de latencia ni throughput, y el eje de batch está fijado en 1, lo que limita el procesado por lotes de varios manuscritos en paralelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Writerslogic/narrative-multitask
- Repositorio de narrative-lens: https://github.com/writerslogic/narrative-lens
- Producto StoryLogic: https://writerslogic.com/storylogic/
- Sitio de Writerslogic: https://writerslogic.com
- Artículo del modelo base: https://huggingface.co/FacebookAI/roberta-base
- Corpus LitBank (documentado por el autor en la model card; no se incluye enlace directo en la información disponible)
- Corpus PDNC (documentado por el autor en la model card; no se incluye enlace directo en la información disponible)
- Project Gutenberg: https://www.gutenberg.org
