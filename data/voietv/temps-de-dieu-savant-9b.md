# Voietv/Temps-de-DIEU-Savant-9B

## Resumen

Temps de DIEU Savant 9B es un modelo de lenguaje de 8.953.803.264 parámetros (aproximadamente 9B) especializado en conocimiento islámico suní en francés, desarrollado por el Dr. TOH Jean Georges Glacia con VOIE TV. No es un modelo de propósito general: está diseñado específicamente para funcionar dentro de una arquitectura RAG (retrieval-augmented generation) donde la aplicación recupera pasajes de una base de 65.359 textos (Corán, hadices con su grado de autenticidad, tafsir, sîra e historia) y los inyecta en el prompt antes de la generación.

El principio de diseño central es la trazabilidad de fuentes: el modelo debe citar literalmente los textos proporcionados entre comillas angulares con su número de referencia, indicar el grado de autenticidad de cada hadiz y declarar explícitamente cuándo las fuentes no responden. La aplicación que lo acompaña verifica palabra por palabra cada cita generada, sustituye citas casi exactas por el texto exacto y elimina referencias inexistentes. El modelo se distribuye principalmente en formato GGUF para su uso con Ollama, y su licencia es Apache 2.0.

La relevancia actual del modelo reside en su enfoque de "modelo para ser verificado": en lugar de competir en benchmarks generalistas, se posiciona como un componente de un sistema con controles externos. Los resultados publicados por el autor (80,8 % de citas exactas antes de control, 0 referencias inexistentes en 60 preguntas sensibles) reflejan esta orientación hacia la fiabilidad de las citas más que hacia el rendimiento bruto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no especificada en la model card; se infiere transformer decoder-only por el pipeline de text-generation, sin confirmación del autor) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (se menciona Q4_K_M en los resultados de rendimiento; no se detallan otras variantes) |
| Idiomas soportados | francés (fr), árabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también se reportan pesos safetensors por el recuento de parámetros; el repo ocupa 5,7 GB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo (tipo de transformer, mecanismo de atención, configuración de capas). El recuento de parámetros de 8.953.803.264 sugiere un modelo denso de aproximadamente 9B, pero el autor no confirma la familia base ni si se trata de un ajuste fino de un modelo preexistente o de un entrenamiento desde cero.

El proceso de entrenamiento descrito consta de tres fases. Primero, un corpus compuesto por el Corán (texto árabe, traducción francesa y tafsir), siete colecciones de hadices con su grado de autenticidad, sîra e historia (Ibn Hishâm, Ibn Saʿd, aṭ-Ṭabarî, Ibn Kathîr, al-Wâqidî) y la Biblia Louis Segond para comparación. Segundo, destilación desde un modelo profesor de 35B que respondió a 2.581 preguntas; solo las respuestas sin errores graves tras verificación de cada cita se usaron para el entrenamiento, y las 336 respuestas sobre temas sensibles se descartaron a la espera de revisión humana. Tercero, optimización de preferencias con DPO sobre 113 pares que enfrentaban respuestas con citas exactas frente a respuestas que reformulaban citas o remitían a fuentes inexistentes. La evaluación se realizó sobre preguntas nunca vistas y sobre el sistema en producción.

## Capacidades

- Generación de texto conversacional especializado en conocimiento islámico suní en francés, con capacidad de responder también en árabe según los idiomas declarados.
- Citación literal de fuentes proporcionadas en el prompt, con formato numerado `[n]` y comillas angulares « ».
- Indicación del grado de autenticidad de los hadices citados (función reforzada por la aplicación, que escribe las referencias y el grado).
- Declaración explícita de ausencia de respuesta cuando las fuentes proporcionadas no cubren la pregunta.
- Funcionamiento en modo RAG: el modelo espera recibir las fuentes en el mensaje con el formato `[n] referencia` seguido del texto, y luego `QUESTION : …`.
- Integración con Ollama mediante Modelfile para despliegue local.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso autónomo, visión ni audio.
- No se documenta un modo de razonamiento extendido (thinking mode) ni etiquetas think.

## Casos de uso

- Asistente de consulta islámica en producción: integrado en la aplicación Temps de DIEU, el modelo recibe pasajes recuperados de la base de 65.359 textos y genera respuestas con citas verificables, adecuado porque el sistema externo valida cada cita antes de mostrarla al usuario.
- Despliegue local con Ollama en hardware de consumo: con cuantización Q4_K_M y una RTX 5080 de 16 GB, el autor reporta aproximadamente 126 tokens/s y respuestas de fondo en unos 30 segundos, lo que permite ofrecer el servicio sin depender de APIs en la nube.
- Estudio comparado de textos religiosos: el corpus incluye la Biblia Louis Segond para comparación, de modo que el modelo puede emplearse en escenarios de análisis comparativo siempre que se le proporcionen los pasajes pertinentes como fuentes.
- Educación y divulgación con trazabilidad: útil en contextos donde se exige mostrar la procedencia exacta de cada afirmación, ya que el modelo está entrenado para citar literalmente y para señalar cuándo no hay fuente.
- Investigación sobre atribución y fidelidad en RAG: el modelo y su pipeline de verificación constituyen un caso de estudio sobre cómo medir citas exactas antes y después de controles externos (80,8 % antes de control, 17/17 con control en el test del sitio).
- Prototipado de asistentes religiosos multilingües francés-árabe: los dos idiomas declarados permiten construir interfaces bilingües, aunque la calidad relativa entre ambos no está documentada.
- Generación de material de estudio con hadices graduados: al exponer el grado de autenticidad de cada hadiz, puede asistir en la preparación de materiales que requieran distinguir entre hadices sahih, hasan, da'if u otras categorías, siempre con revisión humana.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son métricas propias de fidelidad de citas y de rendimiento de inferencia, no benchmarks estándar (MMLU, HumanEval, GSM8K u otros).

| Medida | Resultado |
|---|---|
| Citas exactas palabra por palabra escritas por el modelo, antes de todo control (60 preguntas sensibles nunca vistas) | 80,8 % |
| Referencias a una fuente inexistente (mismas 60 preguntas) | 0 |
| Test del sitio en servicio, con control (17 preguntas variadas, cada cita verificada en su fuente) | 17/17 sin cita inexacta |
| Duración de una respuesta de fondo en el sitio (RTX 5080, 16 GB) | aproximadamente 30 s |
| Velocidad de generación (Q4_K_M, RTX 5080) | aproximadamente 126 tokens/s |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: con cuantización Q4_K_M, un modelo de aproximadamente 9B ocupa del orden de 5-6 GB de pesos, por lo que cabe holgadamente en GPUs de 8 GB o más; el autor reporta funcionamiento en una RTX 5080 de 16 GB.
- GPU recomendadas: el autor valida RTX 5080 (16 GB). Por tamaño, debería funcionar en RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4070 Ti Super (16 GB) y GPUs profesionales como A100 o H100, aunque no hay datos de rendimiento publicados para estas.
- Cabe en GPU de consumo: sí, según el dato del autor con Q4_K_M en 16 GB; con cuantizaciones menores probablemente en GPUs de 8 GB, aunque no se documenta.
- Opciones de despliegue: Ollama (documentado con Modelfile); al ser GGUF, es compatible con llama.cpp y otros runners GGUF, aunque el autor solo documenta Ollama.
- Latencia y throughput: aproximadamente 126 tokens/s y respuestas de fondo en unos 30 s en RTX 5080 con Q4_K_M, según el autor.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (asistentes especializados en conocimiento islámico con RAG verificado) en la documentación proporcionada. Tampoco se identifica la familia base del modelo, lo que impide compararlo con su modelo de origen.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Temps de DIEU Savant 9B | aproximadamente 9B | no disponible | Apache 2.0 | Hugging Face, Ollama |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Prosa no verificada: las citas se controlan, pero no las frases explicativas del modelo; una atribución o síntesis puede ser inexacta.
- Posiciones a veces omitidas en puntos disputados entre escuelas o interpretaciones.
- No emite fatwas: en cuestiones de lícito e ilícito expone los textos y remite a un sabio cualificado.
- Es una preventa (v1): está prevista una segunda corrección de preferencias tras la revisión humana de las respuestas sensibles.
- Uso sin el pipeline de verificación: el propio autor advierte que, usado sin control, el modelo puede citar de forma inexacta; el 80,8 % de citas exactas antes de control implica que aproximadamente una de cada cinco citas requiere corrección.
- Riesgo de alucinación en referencias y atribuciones fuera del contexto RAG; el modelo no está diseñado para responder de memoria.
- Idiomas limitados a francés y árabe; no se documenta rendimiento en castellano ni en otros idiomas.
- Longitud de contexto no documentada, lo que impide planificar prompts con muchas fuentes sin pruebas empíricas.
- Sesgos: al ser un asistente confesional suní, su encuadre doctrinal es deliberadamente específico; no se documentan evaluaciones de sesgo.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse los archivos LICENSE y NOTICE del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Voietv/Temps-de-DIEU-Savant-9B
- Sitio en producción: https://tempsdedieu.org
- Código de la aplicación y controles: https://github.com/Terranoweb2/temps-de-dieu-savant
