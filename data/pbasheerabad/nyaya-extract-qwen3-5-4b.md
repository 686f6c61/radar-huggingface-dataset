# pbasheerabad/nyaya-extract-qwen3.5-4b

## Resumen

Nyaya-Extract-4B es un modelo de extracción de información jurídica especializado en sentencias de tribunales indios. Lo desarrolla el usuario pbasheerabad y consiste en un ajuste fino mediante LoRA sobre Qwen/Qwen3.5-4B, entrenado con Adaption AutoScientist y fusionado posteriormente en pesos completos. Su función es convertir texto de sentencias (preámbulos o pasajes de hasta unos 600 caracteres) en JSON estricto con entidades legales tipadas: partes, jueces, abogados, tribunales, estatutos, provisiones, precedentes, números de caso, fechas, lugares, organizaciones y testigos.

El modelo resuelve un problema concreto de la administración de justicia india: millones de sentencias se publican como PDF sin estructura, y tareas posteriores como búsqueda, grafos de citas, analítica de jurisprudencia o triaje de asistencia jurídica requieren primero identificar quién litigó, quién decidió, qué leyes se aplicaron y qué precedentes se citaron. Al devolver JSON y no texto libre, se integra directamente en pipelines posteriores.

Con 4.539.265.536 parámetros, licencia Apache 2.0 y un tamaño de repositorio de 9,6 GB, es relevante porque ofrece un rendimiento de extracción muy superior a modelos mucho mayores: declara un micro-F1 estricto de 0,887 en el test de InLegalNER, frente a 0,298 del Qwen3.5-4B sin ajustar y 0,412 del Qwen3.5-397B en zero-shot. Todo ello en un tamaño que cabe en una GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-4B), ajuste fino LoRA fusionado |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entradas recomendadas de hasta ~600 caracteres para texto de sentencia y preámbulos completos) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se menciona ejecución con bfloat16 y con mlx-lm) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); adaptador LoRA en `adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de 4B parámetros, y se especializa mediante un ajuste fino con LoRA entrenado con Adaption AutoScientist. El adaptador LoRA se distribuye por separado en la carpeta `adapter/` y los pesos publicados son la fusión del adaptador con el modelo base, por lo que se cargan como un modelo completo con transformers.

El entrenamiento se orienta a una tarea de extracción de entidades con salida JSON estricta, siguiendo las 14 categorías de las guías de anotación de InLegalNER (Kalamkar et al., 2022) sobre el dataset opennyaiorg/InLegalNER. El conjunto de evaluación es un split temporal: las sentencias del test son posteriores a las de entrenamiento y a los pasajes del Tribunal Supremo (2005-2016) añadidos al entrenamiento, e incluye 4.501 filas y 2.028 sentencias con 441 preámbulos y 4.060 frases de sentencia. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron RLHF o DPO. La innovación destacable es la restricción de salida: el prompt de sistema exige que cada span se copie literalmente del texto de entrada, lo que reduce la invención de entidades (0,05% de spans no presentes en la entrada en el test).

## Capacidades

- Extracción de entidades legales en JSON estricto con 14 tipos: COURT, PETITIONER, RESPONDENT, JUDGE, LAWYER, DATE, ORG, GPE, STATUTE, PROVISION, PRECEDENT, CASE_NUMBER, WITNESS y OTHER_PERSON.
- Copia literal de spans: cada entidad devuelta debe aparecer tal cual en el texto de entrada.
- Procesamiento de preámbulos completos y de pasajes de sentencia de hasta aproximadamente 600 caracteres.
- Salida JSON válida en el 99,9% de los casos según la model card.
- Orden de aparición y repetición de entidades: el modelo lista las entidades en el orden en que aparecen y repite una entidad cada vez que ocurre.
- Modo thinking desactivado: el uso recomendado emplea `enable_thinking=False` en la plantilla de chat.
- Capacidad multilingüe limitada al inglés; no se declaran otros idiomas.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni matemáticas avanzadas; el modelo está especializado en una única tarea de extracción.

## Casos de uso

- Estructuración de sentencias para búsqueda: dividir un fallo en pasajes y extraer entidades para indexar partes, jueces, estatutos y precedentes en un motor de búsqueda legal, aprovechando la salida JSON directamente consumible.
- Construcción de grafos de citas: extraer PRECEDENT y CASE_NUMBER de cada sentencia para enlazar resoluciones y construir un grafo de jurisprudencia que alimente analítica de citas.
- Triaje de asistencia jurídica: procesar preámbulos de casos para identificar partes, tribunal y delitos aplicados, y priorizar casos por tipo de estatuto o provisión.
- Analítica de aplicación de la ley: agregar STATUTE y PROVISION a lo largo de un corpus para medir qué secciones del Código Penal indio se invocan con más frecuencia y en qué tribunales.
- Enriquecimiento de bases de datos documentales: ejecutar el modelo sobre lotes de PDF convertidos a texto para poblar tablas estructuradas de partes, abogados y fechas, con validación posterior de que cada span existe en el original.
- Despliegue en hardware de consumo: al ser un modelo de 4B en bfloat16, puede ejecutarse en una sola GPU de consumo o en un portátil; en Apple silicon se recomienda mlx-lm, que según la model card es mucho más rápido que PyTorch sobre MPS para esta misma carpeta.
- Extracción en pipelines de investigación: usar el adaptador LoRA incluido para reproducir o adaptar el ajuste fino a otros dominios legales con coste reducido.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente) sobre el split de test de InLegalNER (4.501 filas, 2.028 sentencias), con micro-F1 estricto sobre pares (tipo, texto normalizado):

| Modelo | Micro-F1 estricto (IC 95%) |
|---|---|
| Qwen3.5-4B sin ajustar (mismo prompt) | 0,298 (0,285-0,311) |
| Qwen3.5-397B zero-shot con definiciones de tipo | 0,412 (0,398-0,428) |
| Nyaya-Extract-4B (este modelo) | 0,887 (0,878-0,894) |

Métricas adicionales declaradas:

| Métrica | Valor |
|---|---|
| Macro-F1 estricto | 0,876 |
| Mejora sobre el base sin ajustar (bootstrap pareado a nivel de documento, 2.028 sentencias) | +0,588 (IC 95% +0,572 a +0,604) |
| Mejora sobre Qwen3.5-397B | +0,474 |
| JSON válido | 99,9% |
| Spans no encontrados en la entrada | 0,05% |

No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.539.265.536 parámetros, en bfloat16 los pesos ocupan aproximadamente 9 GB, por lo que se necesita algo más de esa cifra para activaciones y caché.
- GPU recomendadas: no se especifican en la model card; por tamaño, una GPU de consumo con 12-16 GB o más es suficiente para bfloat16, y una A100 o H100 permite mayor paralelismo y throughput.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 12 GB o más en bfloat16; no se documentan requisitos oficiales.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` y `device_map="auto"`; mlx-lm en Apple silicon; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible. La model card solo indica que mlx-lm es mucho más rápido que PyTorch sobre MPS en Apple silicon.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en InLegalNER (micro-F1 estricto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nyaya-Extract-4B | 4,54B | no disponible | 0,887 | apache-2.0 | Hugging Face |
| Qwen3.5-4B (base sin ajustar) | 4B | no disponible | 0,298 con el mismo prompt | no disponible en la información | Hugging Face |
| Qwen3.5-397B (zero-shot) | 397B | no disponible | 0,412 | no disponible en la información | Hugging Face |

No se dispone de datos de otros extractores legales comparables en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo solo realiza extracción de entidades legales en inglés sobre texto de tribunales indios; no es un modelo de propósito general.
- Idioma: solo se declara inglés; no se garantiza comportamiento en otros idiomas ni en textos legales de otras jurisdicciones.
- Longitud de entrada: se recomienda dividir las sentencias completas en pasajes de hasta unos 600 caracteres; no se documenta la ventana de contexto efectiva.
- Riesgo de alucinación: aunque la model card reporta solo un 0,05% de spans no presentes en la entrada, recomienda validar que cada `text` aparezca en el input, comprobación de coste nulo.
- Dependencia del prompt: el modelo fue entrenado con un prompt de sistema exacto y con thinking desactivado; desviarse de ese formato puede degradar el rendimiento.
- Benchmarks no verificados: los resultados del model-index están marcados como `verified: false` y proceden del propio autor.
- Sesgos: no se documentan sesgos específicos en la información disponible, pero al entrenar sobre un corpus de sentencias indias puede heredar sesgos del dominio y de la anotación.
- Licencia Apache 2.0: permite uso comercial, pero no se ofrece garantía ni soporte; conviene revisar las condiciones del modelo base Qwen3.5-4B.
- Madurez: el modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pbasheerabad/nyaya-extract-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset: https://huggingface.co/datasets/opennyaiorg/InLegalNER
- mlx-lm: https://github.com/ml-explore/mlx-lm
