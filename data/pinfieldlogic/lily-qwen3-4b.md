# pinfieldlogic/lily-qwen3-4b

## Resumen

Lily es un modelo de lenguaje de 4.022.468.096 parámetros derivado de Qwen/Qwen3-4B y publicado por pinfieldlogic. Se presenta como un asistente de investigación sin spoilers para lectores de la novela *The Source Protocol* de John Harris Coffman, especializado en responder preguntas sobre la Biblia, 1 a 3 Enoch, los Rollos del Mar Muerto, Jubileos, el Libro de los Gigantes, los Apócrifos y textos religiosos judíos, siempre con citas de libro, capítulo y versículo o de rollo y fragmento.

El repositorio distribuye únicamente la cuantización Q4_K_M en formato GGUF (un archivo de 2.497.288.064 bytes), pensada para uso local y sin conexión en Ollama, LM Studio u otras aplicaciones basadas en llama.cpp. El modelo aplica un system prompt y unos ajustes de muestreo fijados en el archivo Modelfile incluido, y declina de forma explícita cualquier consulta fuera del ámbito de las escrituras y los textos religiosos antiguos, incluido cualquier detalle de la trama de la novela.

Es relevante ahora como ejemplo de ajuste de un modelo base compacto de 4B orientado a una tarea cerrada de alto control de alcance: el system prompt impone reglas estrictas de citación, neutralidad entre tradiciones religiosas y rechazo de temas ajenos, lo que ilustra cómo un LLM pequeño puede especializarse en dominio acotado con una ventana de contexto configurada en 8192 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3-4B (detalles internos no disponibles en la model card) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (valor recomendado en el Modelfile) |
| Tipos de cuantización | Q4_K_M (GGUF); también existe una versión q4f16_1-MLC para navegador en otro repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (lily-q4_k_m.gguf); archivo Modelfile para Ollama |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna más allá de que el modelo se obtiene a partir de Qwen/Qwen3-4B, un transformer de 4B parámetros. No se publican en la model card datos sobre número de tokens de entrenamiento, composición del dataset de ajuste, técnicas de alineación (RLHF, DPO, SFT) ni innovaciones técnicas añadidas por el ajuste.

La innovación funcional del modelo es de comportamiento, no estructural: el system prompt incluido fuerza al modelo a citar fuente (libro, capítulo y versículo, o rollo y fragmento), a declarar la incertidumbre cuando no se conoce la referencia exacta, a distinguir entre canon según la tradición (judía, católica, ortodoxa, protestante, ortodoxa etíope), literatura del Segundo Templo y comentario rabínico, y a rechazar cualquier pregunta sobre la trama, personajes, secretos o final de la novela. Se recomiendan temperature 0.5, top_p 0.9 y repeat_penalty 1.12, valores aplicados automáticamente por el Modelfile.

## Capacidades

- Generación de texto conversacional centrada en textos religiosos antiguos y escrituras.
- Citación estructurada de fuentes: libro, capítulo y versículo, o rollo y fragmento (por ejemplo, Génesis 6:1-4, 1 Enoch 6:1-8, 1QS, 4Q521, Jubileos 10:7-11, b. Chagigah 12a).
- Distinción entre cánones y tradiciones religiosas, con explicación breve de términos en hebreo, arameo y griego.
- Neutralidad ante fuentes que discrepan: expone las lecturas y no predice ni afirma sin respaldo.
- Control de alcance: rechaza de forma educada preguntas de programación, tiempo, deportes, política, matemáticas o charla general.
- Política de no spoilers: no confirma ni desmiente conjeturas sobre la novela y devuelve la conversación a los textos antiguos.
- No se indican capacidades de razonamiento extendido, tool calling, function calling, agentes, visión, audio ni búsqueda web integrada en esta versión local; el autor recomienda la versión de navegador (WebLLM) para búsqueda web.

## Casos de uso

- Consulta de referencias bíblicas con cita exacta: un lector pregunta por un pasaje concreto y el modelo responde con libro, capítulo y versículo, declarando la incertidumbre cuando no puede fijar la referencia.
- Estudio de literatura del Segundo Templo: preguntas sobre 1 Enoch, Jubileos, el Libro de los Gigantes o los Rollos del Mar Muerto con identificación de rollo y fragmento (por ejemplo, 1QS, 4Q521).
- Comparación de cánones entre tradiciones: el modelo explica si un texto es canon judío, católico, ortodoxo, protestante o etíope, o si pertenece a la literatura del Segundo Templo o al comentario rabínico.
- Aclaración terminológica: explicación breve de términos en hebreo, arameo y griego dentro de una consulta bíblica o talmúdica.
- Clubs de lectura de *The Source Protocol*: los lectores pueden preguntar sobre las fuentes antiguas relacionadas con los temas de la novela sin recibir spoilers, ya que el modelo bloquea cualquier detalle de trama, personajes o final.
- Despliegue local sin conexión en una estación de trabajo: con 2,5 GB de pesos Q4_K_M y Ollama o LM Studio, se ejecuta en portátiles con GPU de gama media o incluso en CPU para una consulta interactiva ocasional.
- Integración como endpoint compatible en aplicaciones conversacionales con requisitos de privacidad, ya que no se envían textos del usuario a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 3 GB para el archivo Q4_K_M de 2,5 GB con contexto de 8192 tokens y caché KV; la memoria exacta depende del backend y del tamaño de lote.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; una RTX 3060, RTX 4060 o RTX 4090 son opciones sobradas. En tarjetas de 6-8 GB funciona con margen amplio.
- GPU de consumo: sí, cabe en GPU de consumo prácticamente cualquiera con al menos 4 GB de VRAM, y también en CPU mediante llama.cpp, aunque sin datos de velocidad publicados.
- Opciones de despliegue: Ollama (`ollama run hf.co/pinfieldlogic/lily-qwen3-4b`), construcción local con el Modelfile incluido (`ollama create lily -f Modelfile`), LM Studio (`lms get pinfieldlogic/lily-qwen3-4b`) y cualquier aplicación basada en llama.cpp. Existe una variante q4f16_1-MLC para WebLLM en el navegador.
- Latencia y throughput: no disponibles; el autor solo publica ajustes de muestreo (temperature 0.5, top_p 0.9, repeat_penalty 1.12, contexto 8192).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Distribución |
|---|---|---|---|---|---|
| Lily (pinfieldlogic/lily-qwen3-4b) | 4B (4.022.468.096) | 8192 recomendado | Textos bíblicos y del Segundo Templo, sin spoilers de novela | Apache 2.0 | GGUF Q4_K_M (Ollama, LM Studio, WebLLM) |
| Qwen/Qwen3-4B (base) | 4B | no disponible en esta ficha | Modelo general de texto y código | Apache 2.0 | Múltiples formatos en el Hub |
| pinfieldlogic/lily-qwen3-4b-q4f16_1-MLC | 4B | no disponible | Misma especialización, orientada a navegador | Apache 2.0 | MLC (WebLLM) |
| Alternativas generales de 4B | no disponible | no disponible | No aplicables, sin especialización comparable | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinación en referencias: el propio system prompt advierte de que el modelo puede inventar versículos o fragmentos si no se controla; hay que verificar las citas en fuentes primarias antes de usarlas en cualquier publicación.
- Sesgos: no se documentan sesgos conocidos, pero el ajuste está orientado a un tratamiento neutral de tradiciones religiosas que no se puede garantizar con procesos de evaluación publicados.
- Limitaciones de idioma: la model card no declara idiomas soportados; el system prompt y las instrucciones están en inglés y no hay datos sobre calidad en castellano u otros idiomas.
- Limitación funcional deliberada: rechaza preguntas de programación, matemáticas, política, deportes y charla general, por lo que no sirve como modelo de propósito general.
- Alcance restringido: la negativa a hablar de la trama de la novela está impuesta por prompt, no por un mecanismo de seguridad verificado; en usos de investigación conviene monitorizar la salida.
- Licencia: Apache 2.0 permite uso comercial, pero el uso previsto del autor es como compañero de lectura; no se especifican restricciones adicionales ni una model card de licencia separada.
- Distribución: solo se ofrece cuantización Q4_K_M en GGUF; no hay pesos en safetensors ni cuantizaciones de mayor precisión en este repositorio, lo que limita la evaluación de degradación por cuantización.
- Datos de evaluación: ausencia total de benchmarks publicados; no se puede comparar su calidad con el Qwen3-4B base de forma cuantitativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pinfieldlogic/lily-qwen3-4b
- Versión WebLLM: https://huggingface.co/pinfieldlogic/lily-qwen3-4b-q4f16_1-MLC
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Versión de navegador con búsqueda web: https://theproofofus.com/lily/
- Archivo de pesos: lily-q4_k_m.gguf (2.497.288.064 bytes, SHA-256 58dcf9c821c2fc424cf4ea5718f8dd1898d8c0aea6c4c3dfe8c995e2300c84fa)
- Modelfile: 2.351 bytes (SHA-256 fbf18c1999ba3b0f2bc05b8ab42e85fc2dbec46114822646fc78e28d98e6e903)
