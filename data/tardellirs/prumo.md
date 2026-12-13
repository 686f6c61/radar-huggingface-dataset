# tardellirs/prumo

## Resumen

Prumo es un motor de decisión simbólico publicado por el usuario tardellirs en Hugging Face bajo licencia Apache-2.0. No es un modelo de lenguaje en el sentido habitual: no contiene pesos aprendidos, ni embeddings, ni estadísticas ajustadas a un corpus. Se compone de un pipeline fijo de capacidades genéricas que reconocen estructuras en la petición (código ejecutable, posiciones de ajedrez, catálogos de herramientas, expresiones lógicas, fechas, problemas aritméticos) y las resuelven de forma exacta. Cuando ninguna capacidad aplica, devuelve una distribución uniforme, es decir, azar puro por construcción.

El modelo consume y produce el formato de cable de Decision Index / `systemone`: recibe un `state` y un conjunto de preguntas tipadas (`choice`, `noul`) y devuelve una probabilidad para cada opción. Su tamaño declarado es de 527 parámetros numéricos fijados a mano, almacenados en `model.safetensors`, lo que lo sitúa en el extremo de cero parámetros aprendidos del espectro tamaño/calidad. La implementación ocupa unas 2.700 líneas de Python (`prumo_rules/`) y depende únicamente de la librería `chess==1.11.2` para la generación de movimientos.

Su relevancia actual es metodológica: establece un suelo empírico sobre cuánto del Decision Index público es alcanzable sin aprendizaje alguno. Según la model card, obtiene un full score de 12.21 en Decision Index 0.4, por encima de Crivo-17M (11.11), un modelo aprendido de 17 millones de parámetros, y un índice público de 20.14 en Decision Index 0.3. El artículo asociado es «Joint or Per-Option? Compact Encoders for Closed-Set Decisions from 17 Million to 1 Billion Parameters» (arXiv:2610.30970).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline simbólico de reglas; sin transformer, sin pesos aprendidos |
| Parametros totales | 527 parámetros numéricos fijados a mano (0 aprendidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica (sin pesos que cuantizar) |
| Idiomas soportados | Inglés (partes léxicas); los solvers exactos son agnósticos al idioma |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.safetensors` (527 parámetros numéricos; sin embeddings) |

## Arquitectura y entrenamiento

Prumo no entrena: no hay descenso de gradiente, ni RLHF, ni DPO, ni corpus de ajuste. La arquitectura es un pipeline determinista de capacidades que se evalúan en un orden fijo para cada petición: `code → chess → tools → retrieval → grounding → consensus → labels → music → logic → puzzles → dates → arith`. Cada capacidad o bien reclama la pregunta y devuelve probabilidades, o bien la cede a la siguiente. Las preguntas que ninguna capacidad reclama reciben la distribución uniforme, con una elección determinista por hash para la opción reportada, de modo que su puntuación esperada es exactamente la del azar.

La innovación técnica principal es el propio planteamiento: sustituir el ajuste estadístico por reconocimiento de estructura y resolución exacta. La capacidad `code` ejecuta código Python con una `def` parseable más una llamada; `chess` busca posiciones; `tools` valida llamadas contra sus esquemas; `retrieval` ordena candidatos (BM25); `logic`, `dates` y `arith` resuelven expresiones lógicas, fechas y aritmética. Todos los presupuestos se cuentan en operaciones, no en segundos, lo que garantiza determinismo bit a bit entre ejecuciones en macOS y Linux. El motor nunca consulta nombres de benchmarks, identificadores de ítems ni tablas de respuestas, y usa un único formato de respuesta para toda petición.

## Capacidades

- Ejecución de código Python: resuelve tareas de CRUXEval ejecutando el código en lugar de predecirlo (skill declarada de 0.997).
- Validación de llamadas a herramientas contra sus esquemas (When2Call 0.70, BFCL 0.67).
- Búsqueda en posiciones de ajedrez mediante generación de movimientos.
- Ordenación de candidatos por recuperación léxica (BM25).
- Resolución de expresiones lógicas, fechas y problemas aritméticos.
- Resolución de tareas algorítmicas de BIG-Bench Hard.
- Abstención explícita: devuelve distribución uniforme cuando ninguna capacidad aplica, sin adivinar.
- Determinismo bit a bit entre sistemas operativos y presupuestos contados en operaciones.
- No soporta tool calling generativo, agentes multi-paso, visión, audio ni modo de razonamiento extendido; su alcance es la decisión tipada de conjunto cerrado.

## Casos de uso

- Evaluación de código en pipelines de CI: Prumo ejecuta el fragmento Python y compara la salida real con la esperada, lo que permite validar tareas de tipo CRUXEval sin un modelo generativo y con resultado reproducible.
- Verificación de llamadas a herramientas en agentes: dado un catálogo de herramientas con esquemas JSON y una llamada propuesta, valida si es conforme al esquema antes de ejecutarla, como paso de guardia determinista en un orquestador.
- Arbitraje de posiciones de ajedrez: integrado en un motor de análisis o en un bot de ajedrez, resuelve consultas de legalidad y búsqueda de jugadas con la librería `chess` como única dependencia.
- Ordenación de candidatos en recuperación: actúa como reordenador BM25 determinista en un sistema RAG o de búsqueda, sin GPU ni latencia de modelo neuronal.
- Resolución de expresiones lógicas y aritméticas en formularios o asistentes: interpreta y evalúa expresiones de forma exacta, útil como validador en asistentes de configuración o de hoja de cálculo.
- Cálculo de fechas en flujos de negocio: resuelve consultas de fechas y diferencias temporales de forma determinista, adecuado para planificadores y sistemas de facturación.
- Establecimiento de una línea base en investigación: sirve como suelo de referencia al comparar modelos aprendidos de distinto tamaño sobre el Decision Index, tal como hace el artículo asociado.
- Despliegue en entornos restringidos: al ejecutarse en un solo hilo de CPU con CPython ≥ 3.10 y una única dependencia, encaja en dispositivos sin GPU o en entornos de auditoría donde se exige reproducibilidad exacta.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| Decision Index 0.4 | Full score | 12.21 | Tests privados ejecutados por el mantenedor; mismas habilidades 15.78, dominios nuevos 5.60 |
| Decision Index 0.3 (suite pública) | Public index | 20.14 | Ejecución propia con el kit oficial, 140.178 peticiones, completa; mostrado en el tablero pero no contado en 0.4 |
| CRUXEval | Skill | 0.997 | Ejecución exacta de código |
| When2Call | Skill | 0.70 | Validación de llamadas a herramientas |
| BFCL | Skill | 0.67 | Validación de llamadas a herramientas |

Referencias comparativas citadas en la model card: el otro participante basado en reglas obtiene 1.55 en el índice público, y los modelos aprendidos de 17M y 68M parámetros obtienen 7.44 y 13.01 respectivamente. En Knowledge, sentido común y NLI, Prumo se mantiene en el nivel del azar por diseño.

## Requisitos de hardware

- VRAM: no requiere GPU; se ejecuta en CPU.
- CPU: un único hilo de CPU es suficiente; mediana de 0,2 ms por petición, media de 5,1 ms.
- GPU recomendadas: ninguna; no aplica.
- Cabe en cualquier GPU de consumo: no necesita GPU en absoluto.
- Opciones de despliegue: CPython ≥ 3.10 con la dependencia `chess==1.11.2`; el código está en `prumo_rules/` (unas 2.700 líneas). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un motor sin pesos.
- Latencia y throughput: mediana de 0,2 ms y media de 5,1 ms por petición en un hilo de CPU; determinismo bit a bit entre macOS y Linux.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Indice publico (0.3) | Full score (0.4) | Licencia |
|---|---|---|---|---|---|
| Prumo | Reglas simbólicas | 527 fijados a mano (0 aprendidos) | 20.14 | 12.21 | Apache-2.0 |
| Crivo-17M | Aprendido | 17M | 7.44 | 11.11 | No disponible |
| Modelo aprendido de 68M | Aprendido | 68M | 13.01 | No disponible | No disponible |
| Otro participante basado en reglas | Reglas | No disponible | 1.55 | No disponible | No disponible |

Los datos de los competidores provienen de la model card de Prumo y no se han verificado de forma independiente. La comparación relevante es que Prumo, sin parámetros aprendidos, supera en full score a un modelo aprendido de 17M y en índice público a un modelo de 68M.

## Limitaciones y advertencias

- Sesgos: al ser un sistema de reglas, hereda los sesgos de diseño de sus capacidades y de las heurísticas léxicas en inglés; no se documentan auditorías de sesgo.
- Alucinación: por construcción no genera contenido libre; el riesgo es de clasificación errónea cuando una capacidad reclama una pregunta que no debería, no de invención de texto.
- Alcance limitado: conocimiento, sentido común y NLI quedan en el nivel del azar por diseño; no es adecuado para tareas generativas ni de comprensión abierta.
- Idioma: las partes léxicas están en inglés; los solvers exactos son agnósticos, pero la cobertura multilingüe no está garantizada.
- Contexto: no se documenta longitud de contexto; el motor opera sobre el formato de cable de Decision Index, no sobre texto libre extenso.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar las dependencias (la librería `chess` tiene su propia licencia).
- Madurez: 0 descargas y 3 likes en el momento de la consulta; los resultados son autodeclarados y no verificados de forma independiente, salvo la ejecución del mantenedor en 0.4.
- Producción: el determinismo y la ausencia de GPU son ventajas, pero la cobertura es estrecha; no sustituye a un modelo de lenguaje en pipelines generales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tardellirs/prumo
- Repositorio de código: https://github.com/tardellirs/prumo
- Artículo: https://arxiv.org/abs/2610.30970
- Página del artículo en Hugging Face: https://huggingface.co/papers/2610.30970
- Kit oficial de Decision Index: https://github.com/apolinario/decision-index
- Tablero Jev Decision Index: https://huggingface.co/spaces/multimodalart/jev-decision-index
- Dependencia `chess` en PyPI: https://pypi.org/project/chess/
