# schneiderkamplab/OdenseNLP-Prelude-9B-SFT-250K

## Resumen

OdenseNLP-Prelude-9B-SFT-250K es un checkpoint de investigación de 9.093.567.488 parámetros resultado de un ajuste supervisado (SFT) de 250.000 actualizaciones sobre el modelo base OpenEuroLLM Prelude Base. Lo publica el grupo schneiderkamplab en Hugging Face dentro del ecosistema OpenEuroLLM, un proyecto europeo orientado a modelos de lenguaje abiertos con especial énfasis en lenguas europeas, en particular el danés.

El modelo emplea una arquitectura de decoder causal Qwen3 de 36 capas con pesos de embedding y salida separados, y se distribuye en formato safetensors para su uso con la librería transformers. Su relevancia radica en que es un punto intermedio de un proceso de entrenamiento supervisado documentado, con una evaluación extensa sobre 439 métricas que cubren suites estándar, DFM (tareas en danés) y EuroEval.

Al tratarse de un checkpoint intermedio de investigación, no está pensado como un modelo listo para producción: el propio autor advierte de que el texto generado puede ser incorrecto, sesgado o inseguro, y recomienda verificar de forma independiente las afirmaciones factuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder causal Qwen3 de 36 capas con pesos de embedding y salida separados |
| Parametros totales | 9.093.567.488 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor recomienda cargar en BF16) |
| Idiomas soportados | no disponibles (el modelo base es multilingüe y la evaluación incluye tareas en danés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de OpenEuroLLM Prelude Base y utiliza un decoder causal Qwen3 de 36 capas, sin bucles recurrentes ("unlooped"), con pesos de embedding y de salida separados. El ajuste supervisado se realizó sobre el conjunto DFM15-decontaminated, empleando pérdida únicamente sobre los tokens objetivo (target-only loss) y una tasa de aprendizaje máxima de 2e-5. Los pesos publicados son la exportación en precisión completa sin EMA (media móvil exponencial), la utilizada para la evaluación.

El autor indica que el nombre del dataset describe el procedimiento de filtrado y no garantiza la ausencia de solapamiento con benchmarks. El modelo utiliza un tokenizador y una plantilla de chat propias, con marcadores de conversación de estilo Gemma adaptados a los token IDs de Prelude. No se distribuyen ejemplos de entrenamiento ni el estado del optimizador.

## Capacidades

- Generación de texto conversacional multi-turno mediante plantilla de chat propia.
- Razonamiento y conocimiento general: puntuaciones de 87,54 en ARC, 88,30 en HellaSwag y 71,52 en MMLU.
- Matemáticas: 86,43 en GSM8K y 51,82 en MATH.
- Generación de código: 76,22 en HumanEval y 70,12 en HumanEval+.
- Comprensión lectora y preguntas de opción múltiple: 82,72 F1 en DROP, 89,66 en BoolQ y 77,98 en WinoGrande.
- Capacidades específicas en danés: 75,34 en IFEval-DA, 94,89 en Danish Citizen Tests, 37,34 de micro F1 en DANSK y 65,29 de macro F1 en Angry Tweets.
- Soporte multilingüe declarado en las etiquetas del repositorio (tag "multilingual").
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Evaluación de investigación en lenguas europeas: el checkpoint sirve para analizar la curva de aprendizaje de un ajuste SFT a 250.000 actualizaciones sobre Prelude Base, comparando sus 439 métricas con snapshots anteriores o posteriores del mismo run.
- Procesamiento de texto en danés: tareas de clasificación y generación en danés (DANSK, Angry Tweets, Danish Citizen Tests) para prototipos de análisis de opinión o verificación de conocimiento cívico, aprovechando las puntuaciones específicas publicadas.
- Generación asistida de código en entornos de investigación: con 76,22 en HumanEval puede emplearse como base para experimentos de autocompletado o generación de funciones en cuadernos y scripts, siempre con revisión humana.
- Resolución de problemas matemáticos de nivel escolar: 86,43 en GSM8K lo hace adecuado para prototipos de tutores o generadores de ejercicios con solución paso a paso en un contexto de laboratorio.
- Comprensión lectora y respuesta a preguntas sobre documentos: los 82,72 de F1 en DROP permiten experimentar con pipelines de QA extractiva sobre pasajes, integrando el modelo vía transformers.
- Estudio de técnicas de ajuste supervisado: al documentarse la pérdida target-only, la tasa de aprendizaje y el filtrado del dataset, es un caso de referencia para reproducir metodologías SFT en modelos de ~9B.
- Base para ajustes posteriores: al ser un checkpoint intermedio en BF16, puede servir como punto de partida para RLHF, DPO o ajustes específicos de dominio en proyectos de investigación.

## Benchmarks y rendimiento

Medias por suite del arnés de evaluación de OdenseNLP en el checkpoint de 250K (escala 0-100):

| Suite | Metricas | Media (0-100) |
|---|---:|---:|
| Standard | 8 | 79,50 |
| DFM | 171 | 91,34 |
| EuroEval | 260 | 58,42 |
| Overall | 439 | 71,62 |

Benchmarks seleccionados:

| Benchmark | Metrica | Puntuacion (0-100) |
|---|---|---:|
| ARC | Accuracy | 87,54 |
| BoolQ | Accuracy | 89,66 |
| DROP | F1 | 82,72 |
| GSM8K | Accuracy | 86,43 |
| HellaSwag | Accuracy | 88,30 |
| MATH | Accuracy | 51,82 |
| MMLU | Accuracy | 71,52 |
| WinoGrande | Accuracy | 77,98 |
| MMLU-Pro | Choice accuracy | 51,88 |
| TriviaQA | F1 | 59,29 |
| HumanEval | Sanitized verification accuracy | 76,22 |
| HumanEval+ | Verification accuracy | 70,12 |
| IFEval-DA (DFM) | Final accuracy | 75,34 |
| Danish Citizen Tests | Accuracy | 94,89 |
| DANSK | Micro F1 | 37,34 |
| Angry Tweets | Macro F1 | 65,29 |

Notas del autor: la comparación excluye BFCL v2 y la tarea generativa de modismos daneses de DFM; el arnés reescala puntuaciones fraccionarias a 0-100 y trunca a cero las negativas; la fila de EuroEval es un agregado local y no una puntuación oficial de leaderboard; DaLA y GEC aportan 71 métricas cada una (142 de las 171 de DFM), con peso sustancial en las medias. La media global combina métricas distintas y no representa un porcentaje de aciertos. No se proporcionan resultados de modelos comparables en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 18 GB solo para pesos (9,09B parámetros × 2 bytes), más overhead de activaciones y caché KV; el repositorio ocupa 36,4 GB, lo que sugiere que incluye varias precisiones o ficheros adicionales.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para BF16 sin cuantizar; en GPUs de consumo, una RTX 4090 (24 GB) puede alojar los pesos en BF16 con margen ajustado, y una RTX 3090 (24 GB) de forma similar.
- Cuantización: el autor no documenta cuantizaciones, pero al ser un modelo transformers estándar podría convertirse a GGUF o AWQ/GPTQ para caber en GPUs de 12-16 GB; no hay datos publicados de calidad tras cuantizar.
- Opciones de despliegue: transformers (código de ejemplo del autor con `device_map="auto"` y `dtype=torch.bfloat16`), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se mencionan vLLM, llama.cpp ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia estructural, el modelo deriva de OpenEuroLLM Prelude Base (mismo backbone Qwen3 de 36 capas), pero no se incluyen métricas de ese base ni de otros modelos de ~9B para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Checkpoint intermedio de investigación: el autor lo describe explícitamente como tal y no como un modelo final.
- Riesgo de alucinación: el texto generado puede ser incorrecto; se recomienda revisar las salidas y verificar de forma independiente las afirmaciones factuales.
- Sesgos y seguridad: el autor advierte de que las salidas pueden ser sesgadas o inseguras.
- Solapamiento con benchmarks: el nombre DFM15-decontaminated describe el procedimiento de filtrado y no garantiza ausencia de solapamiento con los benchmarks evaluados.
- Licencia no disponible: no se especifica licencia en el repositorio, lo que impide determinar condiciones de uso comercial.
- Idiomas no declarados formalmente: aunque el modelo base es multilingüe y la evaluación incluye tareas en danés, no hay lista oficial de idiomas soportados.
- Longitud de contexto no disponible: no se documenta la ventana máxima, lo que limita el diseño de aplicaciones con contexto largo.
- Evaluación parcial: la comparación excluye BFCL v2 y la tarea generativa de modismos daneses; la media de EuroEval es un agregado local, no una puntuación oficial.
- Sin estado del optimizador ni ejemplos de entrenamiento distribuidos, lo que dificulta la reproducción exacta del ajuste.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/schneiderkamplab/OdenseNLP-Prelude-9B-SFT-250K
- Modelo base OpenEuroLLM Prelude Base: https://huggingface.co/openeurollm/prelude-base/tree/bc971693b7c3a0928d88aaac758aa56f9ff20b72
- Fichero de evaluación completo (439 puntuaciones): ./evaluation-250k.csv (referenciado en la model card del repositorio)
