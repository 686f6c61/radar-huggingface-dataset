# suato/pharmacopilot

## Resumen

PharmaCopilot es una aplicación de generación aumentada por recuperación (RAG) publicada en Hugging Face bajo el identificador `suato/pharmacopilot`, desarrollada por Suatowijaya como proyecto final del AI Engineering Bootcamp Batch 14 de Ruangguru. No es un modelo de pesos entrenado por el autor, sino un asistente conversacional en indonesio especializado en CPOB (Cara Pembuatan Obat yang Baik, equivalente a las Buenas Prácticas de Fabricación de medicamentos) que responde preguntas de los departamentos de QA, QC, Producción, Almacén, Ingeniería, I+D y Asuntos Regulatorios.

El sistema combina un índice vectorial FAISS construido sobre documentos regulatorios públicos con un modelo de lenguaje externo de Google Gemini, orquestado mediante LangChain y expuesto a través de una interfaz Gradio. Cada respuesta cita el documento y la página de origen, y el asistente declara explícitamente cuando la documentación no cubre la pregunta. Incluye además dos funcionalidades diferenciales: una simulación de auditoría de la agencia BPOM y una pestaña para subir documentos propios (por ejemplo, USP o la Farmacopea de Indonesia) que se indexan de forma aislada durante la sesión.

Su relevancia radica en que demuestra un patrón de despliegue típico de asistentes regulatorios de dominio restringido: corpus cerrado, trazabilidad de citas y evaluación cuantitativa del recuperador, con una licencia MIT sobre el código y sin exponer datos internos de ninguna empresa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: aplicación RAG (LangChain + FAISS + LLM externo Gemini), no un modelo de pesos propio |
| Parametros totales | No disponible (el LLM subyacente es `gemini-3.5-flash-lite`, configurable mediante la variable de entorno `GEMINI_MODEL`) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica (inferencia vía API de Gemini) |
| Idiomas soportados | Indonesio (según la model card); el resto no disponible |
| Licencia | MIT |
| Formato de pesos | No aplica: el repositorio contiene índice `faiss_index/` y PDF en `docs/`, sin pesos de modelo |

Especificaciones adicionales del pipeline:

| Componente | Valor |
|---|---|
| Orquestación | LangChain |
| Embeddings | `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` |
| Vector store | FAISS |
| LLM | Google Gemini (`gemini-3.5-flash-lite`, sustituible por `GEMINI_MODEL`) |
| Interfaz | Gradio (demo ejecutable desde Google Colab o Hugging Face Spaces) |
| Chunking | 1.000 caracteres con solapamiento de 150, extracción por página con pypdf |
| Recuperación | 5 chunks más similares por consulta |
| Corpus público | 5 documentos, 576 páginas, 1.780 chunks |

## Arquitectura y entrenamiento

PharmaCopilot no entrena ningún modelo. La arquitectura es un pipeline RAG en tres fases: indexación, recuperación y generación. En la indexación, los PDF regulatorios se convierten a texto página a página con pypdf, se trocean en fragmentos de 1.000 caracteres con 150 de solapamiento y se vectorizan con el modelo de embeddings multilingüe `paraphrase-multilingual-MiniLM-L12-v2`, almacenándose en un índice FAISS. En la recuperación, la consulta del usuario —opcionalmente enriquecida con palabras clave del departamento— devuelve los 5 fragmentos más similares. En la generación, Gemini responde únicamente a partir de esos fragmentos, obligado a citar la fuente con la notación `[n]` y a reconocer cuando el corpus no contiene la respuesta.

El corpus público está formado por cinco documentos: Peraturan BPOM No. 7 Tahun 2024 sobre el estándar CPOB, Peraturan BPOM No. 7 Tahun 2025 con su modificación (Anexo 1, productos estériles), ICH Q7 (GMP para principios activos), ICH Q9(R1) (gestión de riesgos de calidad) e ICH Q10 (sistema de calidad farmacéutico). Las guías ICH se reutilizan conforme a las condiciones de ICH, que permiten el uso con atribución de derechos de autor. No se emplean datos internos de ninguna compañía. La función «Dokumen Saya» permite subir PDF propios que se indexan de forma separada y efímera durante la sesión, incorporándose a la búsqueda junto con los documentos públicos.

El repositorio incluye el índice `faiss_index/` y los PDF en `docs/`, por lo que no es necesario reconstruir el índice. La ejecución local requiere instalar `requirements.txt`, exportar `GOOGLE_API_KEY` y lanzar `app.py`; en Hugging Face Spaces la clave se configura como Secret en Settings > Variables and secrets.

## Capacidades

- Respuesta a preguntas sobre CPOB en indonesio para los departamentos de QA, QC, Producción, Almacén, Ingeniería, I+D y Asuntos Regulatorios.
- Generación con citas obligatorias: cada afirmación debe indicar el documento y la página de origen mediante la notación `[n]`.
- Reconocimiento explícito de desconocimiento cuando el corpus no cubre la consulta, evitando respuestas inventadas fuera de la documentación.
- Simulación de auditoría BPOM: genera preguntas al estilo de un inspector y evalúa las respuestas del usuario.
- «Dokumen Saya»: indexación aislada de PDF subidos por el usuario (por ejemplo, USP o Farmacopea de Indonesia) durante la sesión, consultables junto con el corpus público.
- Recuperación con enriquecimiento opcional de consulta mediante palabras clave de departamento.
- Búsqueda semántica multilingüe gracias al modelo de embeddings `paraphrase-multilingual-MiniLM-L12-v2`.
- No dispone de tool calling, modo de razonamiento extendido, visión, audio ni capacidades de agente multi-paso más allá del flujo RAG descrito.

## Casos de uso

- Consulta regulatoria interna para QA: un responsable de calidad pregunta por requisitos de validación de procesos o de gestión de desviaciones y obtiene una respuesta con la referencia exacta a la cláusula de la Peraturan BPOM o de la guía ICH aplicable, lo que acelera la preparación de respuestas a inspecciones.
- Formación de personal de planta: los operarios de Producción o Almacén consultan dudas sobre buenas prácticas de fabricación en indonesio y reciben respuestas acotadas al texto regulatorio, reduciendo la dependencia de documentación en inglés.
- Preparación de auditorías BPOM: la función de simulación de auditoría plantea preguntas tipo inspector y puntúa las respuestas del usuario, permitiendo entrenar al equipo antes de una inspección real.
- Gestión documental con farmacopeas licenciadas: un equipo que dispone de licencia de USP o de la Farmacopea de Indonesia sube el PDF en la pestaña «Dokumen Saya» y consulta su contenido sin incorporarlo al índice público, respetando las restricciones de licencia.
- Soporte a Asuntos Regulatorios: redacción de borradores de procedimientos o de respuestas a requerimientos citando ICH Q9(R1) e ICH Q10 como base argumental.
- Apoyo a I+D en transferencia tecnológica: consulta de requisitos de GMP para principios activos según ICH Q7 durante la definición de especificaciones y controles.
- Prototipo de asistente de dominio para evaluación interna: el pipeline sirve como plantilla reproducible (LangChain + FAISS + Gradio) para construir asistentes RAG sobre normativa propia de una organización.

## Benchmarks y rendimiento

Evaluación sobre 30 preguntas de prueba transversales entre departamentos (`eval/eval_set.csv`), ejecutada el 19 de diciembre de 2026 con 5 documentos, 576 páginas, 1.780 chunks y `gemini-3.5-flash-lite`:

| Métrica | Resultado |
|---|---|
| hit@3 (recuperación) | 57 % |
| hit@5 (recuperación) | 67 % |
| MRR | 0,50 |
| Puntuación media de respuesta (juez Gemini, escala 1-5) | 4,73 |

| Variante | hit@5 | MRR |
|---|---|---|
| Consulta sin palabras clave de departamento | 67 % | 0,50 |
| Consulta con palabras clave de departamento | 67 % | 0,43 |

El enriquecimiento de la consulta con palabras clave de departamento no mejora el hit@5 y empeora el MRR (de 0,50 a 0,43). La evaluación se ejecuta con `python evaluate.py --judge`. No se han publicado resultados de benchmarks comparativos frente a otros sistemas en la información disponible.

## Requisitos de hardware

- No requiere GPU propia: la inferencia del LLM se delega en la API de Google Gemini y los embeddings se calculan con un modelo MiniLM de tamaño reducido.
- El índice FAISS y los PDF se sirven desde CPU; el repositorio ocupa 0,0 GB según Hugging Face, lo que indica un índice y corpus de tamaño modesto.
- Cualquier máquina capaz de ejecutar Python y Gradio es suficiente para la aplicación; la demo se ejecuta desde Google Colab o desde Hugging Face Spaces.
- No se especifican requisitos de VRAM, GPU recomendadas ni latencia y throughput estimados en la información disponible.
- El cuello de botella práctico es la cuota de la API gratuita de Gemini, limitada por minuto, y no el hardware local.
- Opciones de despliegue documentadas: ejecución local con `python app.py` y despliegue en Hugging Face Spaces con `GOOGLE_API_KEY` como Secret. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este diseño basado en API.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni resultados frente a alternativas. Como referencia estructural, el sistema es un pipeline RAG sobre un LLM propietario externo, por lo que su comparación natural serían otros asistentes RAG de dominio regulatorio, para los que no se aportan datos.

## Limitaciones y advertencias

- No sustituye a los documentos originales, a los procedimientos internos de la empresa ni al criterio de una persona autorizada; la propia model card lo advierte de forma explícita.
- El texto extraído de tablas o de PDF escaneados puede ser de baja calidad, lo que degrada la recuperación y, por tanto, las respuestas.
- La recuperación es limitada: hit@3 del 57 % y hit@5 del 67 % implican que en un tercio de las consultas el fragmento relevante no está entre los cinco primeros, con riesgo de respuestas incompletas o incorrectas pese a la instrucción de citar.
- El MRR de 0,50 indica que, cuando el fragmento relevante aparece, su posición media no es la primera.
- La cuota gratuita de la API de Gemini limita el número de peticiones por minuto en uso compartido o demostrativo.
- Los documentos con derechos de autor (USP, Farmacopea de Indonesia) no se incluyen en la demo pública; si el usuario los sube, los fragmentos de texto se envían a la API de Gemini, por lo que debe verificar que su licencia lo permite.
- El idioma principal es el indonesio; el comportamiento en castellano u otros idiomas no está documentado.
- Dependencia de un servicio externo propietario: sin `GOOGLE_API_KEY` o sin conectividad con la API de Gemini, la aplicación no puede generar respuestas.
- No se documentan sesgos específicos ni tasas de alucinación medidas más allá de la instrucción de citar y de declarar desconocimiento.
- La licencia MIT cubre el código del repositorio, pero no los documentos regulatorios de terceros ni el modelo Gemini subyacente, sujeto a sus propios términos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/suato/pharmacopilot
- Model card completa (README del repositorio): https://huggingface.co/suato/pharmacopilot/blob/main/README.md
- Modelo de embeddings: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Google AI Studio (obtención de `GOOGLE_API_KEY`): https://aistudio.google.com/
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos públicas distintos de los enlaces anteriores.
