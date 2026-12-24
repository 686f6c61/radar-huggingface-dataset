# orqan137/Kanana-Korean-News-3B

## Resumen
Kanana-Korean-News-3B es un clasificador de titulares de noticias en coreano para enrutar cada titular hacia una de siete secciones informativas (it_science, economy, society, life_culture, world, sports, politics), con opción de marcar titulares ambiguos para revisión humana. El desarrollo corre a cargo del usuario orqan137, sobre el encoder del modelo base kakaocorp/kanana-2-v-decide-3b-2611 de Kakao, y se distribuye bajo la licencia kanana-open-license.

Tecnicamente, el repositorio no contiene pesos completos del modelo de 3B, sino una cabeza de clasificación lineal de 17.927 parámetros obtenida promediando tres clasificadores lineales entrenados sobre 45.678 titulares KLUE YNAT con el encoder de Kanana congelado. La biblioteca indicada es PyTorch, el pipeline es text-classification y el idioma soportado es exclusivamente coreano.

Su relevancia actual radica en el patrón de uso: reutiliza un encoder de 3B preentrenado y solo añade una cabeza muy pequeña, reduciendo el coste de entrenamiento y de almacenamiento, aunque la inferencia sigue requiriendo descargar y ejecutar el modelo base completo. Según la model card, en los 7.707 titulares KLUE YNAT ya evaluados, el Macro-F1 subió del 86,61% al 86,99%, mientras que en desarrollo bajó del 89,78% al 89,49%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Kanana-2 (base de 3B) congelado más cabeza de clasificación lineal promediada |
| Parametros totales | No disponible para el modelo completo; cabeza de clasificación: 17.927 parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el tokenizador limita la entrada a 1.024 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Coreano (ko) |
| Licencia | kanana-open-license (licencia "other") |
| Formato de pesos | No disponible de forma explícita; biblioteca pytorch y tamaño del repositorio 0,0 GB (solo la cabeza) |

## Arquitectura y entrenamiento
El modelo combina el encoder de kakaocorp/kanana-2-v-decide-3b-2611, fijado a la revisión 12820d654ed9789a0f7f48daeee1703c3483c464, con una cabeza de clasificación lineal entrenada sobre 45.678 titulares del corpus KLUE YNAT, distribuidos en siete clases. El encoder permanece congelado y solo se entrenan tres clasificadores lineales sobre las representaciones obtenidas; las ponderaciones de los tres se promedian para obtener un único clasificador de 17.927 parámetros utilizado en inferencia.

La model card no detalla la arquitectura interna del modelo base ni el procedimiento completo de entrenamiento (épocas, optimización, aumentación de datos) más allá de la congelación del encoder y el promediado de pesos. Se menciona un conjunto de calibración independiente de 700 titulares, sobre el que se calculó el umbral de revisión: el corte es 1 menos el valor 631 (0,6607481241226196), lo que da un umbral de puntuación de 0,33925187587738037 para considerar una clase candidata.

## Capacidades
- Clasificación de titulares de noticias en coreano en una de siete etiquetas: it_science, economy, society, life_culture, world, sports y politics.
- Salida con label y scores normalizados para las siete clases.
- Modo de revisión (--review) que añade candidate_labels para clases con puntuación igual o superior a 0,33925187587738037 y marca review_required cuando hay cero o más de una candidata.
- Procesamiento por lotes de 1 a 256 objetos JSON por línea (--jsonl), con límite de 65.536 bytes por línea y 16.000 caracteres por campo formateado.
- Integración en agentes y aplicaciones web mediante el SDK or137 (cliente, registro de modelos y exposición como herramienta con schema e invoke/ainvoke).
- API de Python (kanana_specialist.load_classifier) para uso local con opción de indicar base_path al modelo base previamente revisado.
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, visión, tool calling nativo ni audio; las etiquetas think no aparecen mencionadas.

## Casos de uso
- Enrutado de portada en un agregador de noticias: cada titular se clasifica en una de las siete secciones y las predicciones con confianza baja se envían a revisión editorial gracias al modo --review.
- Moderación y etiquetado masivo de históricos: procesar lotes de hasta 256 titulares por ejecución con --jsonl sobre archivos existentes para reconstruir taxonomías o auditar secciones.
- Clasificación en tiempo real dentro de un backend de noticias: la cabeza lineal es pequeña, pero el coste real está en ejecutar el encoder de 3B, por lo que es adecuado para lotes programados o servicios con GPU compartida.
- Asistente conversacional que enruta consultas: exponer el clasificador como herramienta (tool.invoke) para que un agente decida qué sección consultar antes de recuperar contenido.
- Evaluación comparativa de encoders coreanos: sirve como referencia reproducible en la tarea KLUE YNAT para comparar el modelo base Kanana-2 frente a otros encoders.
- Revisión humana asistida: usar review_required para separar titulares ambiguos (por ejemplo, deportes frente a cultura) y concentrar la revisión editorial solo en los casos dudosos.
- Investigación sobre clasificación con encoder congelado: la combinación de encoder congelado y promedio de clasificadores lineales es un ejemplo de bajo coste de entrenamiento que se puede replicar con otros dominios.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Macro-F1 con promedio de clasificadores | 86,99% | 7.707 titulares KLUE YNAT previamente evaluados |
| Macro-F1 previo (referencia) | 86,61% | 7.707 titulares KLUE YNAT previamente evaluados |
| Macro-F1 de desarrollo con promedio | 89,49% | Conjunto de desarrollo |
| Macro-F1 de desarrollo previo | 89,78% | Conjunto de desarrollo |
| Accuracy con revisión activada (7.164 no marcados) | 90,41% (687 errores) | 7.707 titulares; 543 marcados para revisión |
| Accuracy del conjunto completo | 87,91% | 7.707 titulares |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- La cabeza de clasificación ocupa 0,0 GB en el repositorio; la inferencia exige descargar y cargar el modelo base kakaocorp/kanana-2-v-decide-3b-2611 de 3B parámetros.
- No se publica el consumo de VRAM del modelo base; como referencia general de rango, un modelo de 3B en precisión completa requiere del orden de 6 GB (no confirmado en la documentación proporcionada).
- GPU recomendadas: no disponibles en la información suministrada.
- La model card documenta un arranque rápido con entorno de inferencia en CPU (--device cpu), por lo que el uso en CPU está previsto, aunque sin datos de latencia.
- Opciones de despliegue: entorno Python 3.12 con requirements-cpu-lock.txt, proceso único con predict.py, API de Python (kanana_specialist) y SDK or137 para integración como herramienta; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas. La referencia interna es el modelo base kakaocorp/kanana-2-v-decide-3b-2611 (encoder de 3B) y los otros especialistas del mismo autor listados en la model card (Kanana-Korean-GroundedQA-3B, Kanana-Korean-RequestJSON-3B y Kanana-Korean-NLI-3B), todos con el mismo modelo base y enfoque de cabeza especializada.

| Modelo | Parametros | Contexto | Licencia | Tarea | Disponibilidad |
|---|---|---|---|---|---|
| Kanana-Korean-News-3B | Cabeza de 17.927 parámetros sobre base de 3B | Tokenizador hasta 1.024 tokens | kanana-open-license | Clasificación de 7 temas | Hugging Face |
| kakaocorp/kanana-2-v-decide-3b-2611 | 3B | No disponible | No disponible | Base encoder | Hugging Face |
| Kanana-Korean-RequestJSON-3B | Base de 3B con cabeza | No disponible | kanana-open-license | Salida JSON de peticiones | Hugging Face |
| Kanana-Korean-NLI-3B | Base de 3B con cabeza | No disponible | kanana-open-license | Inferencia textual / NLI | Hugging Face |

## Limitaciones y advertencias
- Solo admite coreano; no hay evidencia de comportamiento en otros idiomas.
- La entrada se limita a 16.000 caracteres y a 1.024 tokens tras el tokenizador, adecuado para titulares pero no para artículos completos.
- La model card advierte de que los resultados en artículos nuevos pueden diferir y de que la cobertura y la precisión del umbral de revisión pueden cambiar según el medio y la fecha.
- El procesamiento en lotes puede alterar las puntuaciones y las etiquetas en casos borderline por redondeo.
- El modelo base incluye código Python personalizado; la model card recomienda revisarlo antes de cargarlo.
- Las dependencias originales de requirements.txt para reproducir los benchmarks incluyen versiones con avisos de seguridad; el arranque rápido usa un entorno bloqueado en CPU.
- El repositorio contiene solo la cabeza entrenada, no los pesos del encoder; es necesario descargar el modelo base de forma separada y fijarte de una revisión concreta.
- Licencia kanana-open-license (licencia "other"); deben revisarse sus términos antes de un uso comercial.
- No hay información sobre sesgos del modelo.
- No se documenta comportamiento de alucinación en sentido generativo porque el modelo no genera texto libre, aunque sí puede fallar en titulares ambiguos o fuera de la taxonomía de siete clases.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/orqan137/Kanana-Korean-News-3B
- README en coreano: https://huggingface.co/orqan137/Kanana-Korean-News-3B/blob/main/README_KO.md
- Pagina del autor: https://huggingface.co/orqan137
- Modelo base: kakaocorp/kanana-2-v-decide-3b-2611 (identificador de Hugging Face, revisión 12820d654ed9789a0f7f48daeee1703c3483c464)
- Kanana-Korean-GroundedQA-3B: https://huggingface.co/orqan137/Kanana-Korean-GroundedQA-3B
- Kanana-Korean-RequestJSON-3B: https://huggingface.co/orqan137/Kanana-Korean-RequestJSON-3B
- Kanana-Korean-NLI-3B: https://huggingface.co/orqan137/Kanana-Korean-NLI-3B
- Kanana-OR137-Agent-Decisions: https://huggingface.co/orqan137/Kanana-OR137-Agent-Decisions
- Documento DESK.md: https://huggingface.co/orqan137/Kanana-OR137-Agent-Decisions/blob/main/DESK.md
- Guía de integración SDK: https://huggingface.co/orqan137/Kanana-Korean-News-3B/blob/main/sdk/README.md
- Salidas de ejemplo: examples/outputs.json (ruta relativa en el repositorio)
- Visor de ejemplos: examples/viewer.html (ruta relativa en el repositorio)
- Licencia: LICENSE (archivo en el repositorio)
