# orgenom/opinonion-decision-1

## Resumen

Opinonion-decision-1 es un modelo de clasificación de texto de propósito específico desarrollado por orgenom. Se trata del motor de inferencia que impulsa la extensión de Chrome Opinonion, y su tarea es determinar, para cada oración de un artículo periodístico, si se presenta como hecho o como opinión, además de señalar técnicas de persuasión y clasificar el artículo en su conjunto. No es un modelo generativo: es un clasificador multi-cabeza construido sobre microsoft/deberta-v3-base y exportado a ONNX con cuantización de 4 bits para ejecutarse íntegramente en el navegador mediante Transformers.js y ONNX Runtime Web.

El modelo aborda un problema concreto del ámbito del fact-checking y la alfabetización mediática: distinguir la presentación de una afirmación (aserción, atribución, opinión, especulación o contexto) de su veracidad, y detectar sesgos retóricos como lenguaje cargado, apelaciones, razonamiento defectuoso o cifras engañosas. Su relevancia radica en que ejecuta esta clasificación de forma local en el cliente, sin enviar el texto a un servidor, con un tamaño de repositorio de 0,4 GB y un artefacto q4 de 212 MB.

La arquitectura subyacente es DeBERTa-v3-base, un transformer encoder con atención disentangled y embeddings de tipo ELECTRA, adaptado aquí mediante destilación desde dos modelos docentes alojados. El contexto efectivo no es una ventana de tokens larga, sino pares de oraciones: cada oración se clasifica junto con la anterior y la siguiente, y las cabeceras de documento reciben el título emparejado con las tres primeras oraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v3-base (atención disentangled, embeddings ELECTRA-style) con cabeceras de clasificación múltiple |
| Parametros totales | no disponible (derivado de microsoft/deberta-v3-base, ~184M según el modelo base; no confirmado en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como cifra de tokens; el diseño usa pares de oraciones (oración + anterior/siguiente) y, para cabeceras de documento, título + tres primeras oraciones |
| Tipos de cuantizacion | ONNX con pesos de 4 bits (MatMulNBits, bloque 32) e embeddings int8; la cuantización int8 dinámica simple rompe el modelo por valores atípicos de activación de DeBERTa-v3 |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | ONNX (onnx/model_q4.onnx), para Transformers.js / ONNX Runtime Web |
| Pipeline | text-classification |
| Tamano del repositorio | 0,4 GB (artefacto q4 de 212 MB) |
| Modelo base | microsoft/deberta-v3-base |

## Arquitectura y entrenamiento

El modelo parte de microsoft/deberta-v3-base, un encoder transformer con atención disentangled (dos vectores de atención por cabeza que separan contenido y posición) y embeddings de tipo ELECTRA. Sobre este backbone se añaden varias cabeceras de clasificación independientes, cada una con su propia softmax y su temperatura de calibración almacenada en `opinonion_calibration.json`: `label` (asserted_claim, attributed_claim, opinion, speculation, context), `technique` (none, loaded_language, appeal, faulty_reasoning, vague_sourcing, misleading_numbers, slanted_framing, certainty_mismatch), `genre` a nivel de documento (news_report, analysis, opinion, other) y `headline` a nivel de documento (fair, overstates, clickbait).

El entrenamiento se realizó por destilación desde etiquetas blandas generadas por dos modelos docentes alojados (promediadas) sobre aproximadamente 4.600 artículos de noticias y comentario. La innovación técnica destacable no está en la arquitectura sino en el despliegue: la cuantización a 4 bits con MatMulNBits (bloque 32) e embeddings int8 permite ejecutar el modelo en el navegador manteniendo la misma puntuación que en precisión completa, algo que la cuantización int8 dinámica convencional no logra por los valores atípicos de activación característicos de DeBERTa-v3. La versión v2 aquí descrita usa deberta-v3-base con dos docentes y formato q4 (212 MB); la v1 usaba deberta-v3-small con un solo docente e int8 (172 MB).

## Capacidades

- Clasificación de oraciones en cinco categorías de presentación: aserción, atribución, opinión, especulación y contexto.
- Detección de ocho técnicas de persuasión, incluyendo lenguaje cargado, apelaciones, razonamiento defectuoso, fuentes vagas, cifras engañosas, encuadre sesgado y desajuste de certeza.
- Clasificación de género periodístico a nivel de documento: reportaje, análisis, opinión u otro.
- Evaluación de titulares a nivel de documento: justo, exagerado o clickbait.
- Procesamiento de pares de oraciones para incorporar contexto local (oración anterior y siguiente).
- Inferencia local en el navegador mediante Transformers.js y ONNX Runtime Web, sin backend.
- Calibración por cabecera mediante temperaturas específicas, con error de calibración de 0,04 en la tarea hecho vs opinión.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un clasificador.

## Casos de uso

- Extensión de navegador para alfabetización mediática: el modelo se ejecuta en el cliente sobre el texto de un artículo y resalta oraciones presentadas como opinión frente a hechos, sin enviar contenido a servidores externos, lo que preserva la privacidad del lector.
- Señalización de técnicas de persuasión en herramientas de lectura: un lector o un medio puede marcar lenguaje cargado, fuentes vagas o cifras engañosas en tiempo real mientras se navega, aprovechando la inferencia local y el tamaño reducido del artefacto q4.
- Moderación editorial y control de calidad: una redacción puede pasar borradores por el modelo para detectar si un texto etiquetado como reportaje contiene oraciones con encuadre de opinión o titulares que exageran respecto al cuerpo.
- Filtrado previo en pipelines de fact-checking: el clasificador puede priorizar qué oraciones de un corpus requieren verificación humana, separando aserciones atribuidas de especulaciones y opiniones antes de un análisis más costoso.
- Análisis de corpus periodísticos a gran escala: investigadores pueden clasificar género, titular y tipo de presentación de miles de artículos para estudiar sesgos de encuadre por medio o por sección, con la ventaja de poder ejecutarlo en el navegador o en Node sin infraestructura GPU.
- Educación y formación de periodistas: ejercicios interactivos que muestran al alumno, oración a oración, cómo se presenta una afirmación y qué técnica retórica emplea, usando las salidas calibradas del modelo como retroalimentación.
- Extensiones y aplicaciones web sin backend: cualquier desarrollador puede integrar el modelo vía Transformers.js en una aplicación estática, ya que el artefacto de 212 MB se descarga una vez y se ejecuta con ONNX Runtime Web.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Metrica | Resultado |
|---|---|---|
| CheckThat! 2025 English subjectivity (2.076 oraciones no vistas en entrenamiento) | Macro-F1 hecho vs opinión | 0,797 |
| CheckThat! 2025 English subjectivity | Error de calibración | 0,04 |
| 300 oraciones etiquetadas manualmente | Macro-F1 de cinco clases | 0,78 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones numéricas con modelos alternativos.

## Requisitos de hardware

- Inferencia en navegador: el artefacto `onnx/model_q4.onnx` ocupa 212 MB y se ejecuta con ONNX Runtime Web y Transformers.js; el repositorio completo es de 0,4 GB.
- VRAM: no aplica en el caso principal de navegador; en ejecución nativa con ONNX Runtime se estima un consumo de memoria en el orden de cientos de MB para el modelo q4, aunque no se dispone de cifras oficiales.
- GPU recomendadas: no se especifican; el diseño prioriza CPU y WebGPU/WebAssembly en el navegador. Para lotes grandes en servidor sería adecuada cualquier GPU consumer moderna, pero no hay datos publicados.
- Cabe en GPU consumer: sí, por tamaño (212 MB en q4), aunque no se han publicado requisitos oficiales.
- Opciones de despliegue: Transformers.js, ONNX Runtime Web, ONNX Runtime nativo; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato y tarea.
- Latencia y throughput: no disponibles. La model card solo indica que la versión q4 puntúa igual que precisión completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| orgenom/opinonion-decision-1 | no disponible (~184M del base) | pares de oraciones | Clasificación multi-cabeza hecho/opinión y persuasión | no disponible | ONNX q4 |
| microsoft/deberta-v3-base | ~184M | 512 tokens | Modelo base general de encoder | MIT (según el modelo base) | safetensors |
| orgenom/opinonion-decision-1 v1 | no disponible (deberta-v3-small) | pares de oraciones | Igual, versión ligera | no disponible | ONNX int8 |

No se dispone de datos de benchmarks comparativos con otros clasificadores de subjetividad o detección de persuasión en la información proporcionada, por lo que la comparación se limita a arquitectura, tamaño y formato.

## Limitaciones y advertencias

- El modelo solo admite inglés; no hay soporte multilingüe declarado.
- Las etiquetas describen cómo se presenta una oración, no si es verdadera; no debe usarse como verificador de hechos.
- El entrenamiento se basa en destilación desde dos modelos docentes sobre unas 4.600 piezas, un volumen modesto que puede limitar la generalización a dominios distintos del periodismo.
- La cuantización int8 dinámica simple rompe el modelo por valores atípicos de activación de DeBERTa-v3; solo debe usarse el artefacto q4 publicado o una cuantización equivalente.
- El contexto es local (oración anterior y siguiente); no modela dependencias de documento completo salvo en las cabeceras de género y titular.
- La licencia no está disponible, lo que impide confirmar si se permite uso comercial; debe verificarse antes de integrarlo en producción.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en oraciones ambiguas o de estilo mixto.
- No se han publicado sesgos conocidos ni evaluaciones de robustez fuera del conjunto CheckThat! 2025.
- El modelo está pensado para ejecutarse en navegador con un tag fijado por la extensión; las actualizaciones solo llegan mediante actualización de la extensión, lo que puede retrasar correcciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orgenom/opinonion-decision-1
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Transformers.js: https://github.com/huggingface/transformers.js
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- CheckThat! 2025 (conjunto de evaluación citado): no disponible enlace directo en la información proporcionada.
