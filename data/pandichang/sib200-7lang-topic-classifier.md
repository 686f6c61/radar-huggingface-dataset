# PandiChang/sib200-7lang-topic-classifier

## Resumen

`sib200-7lang-topic-classifier` es un adaptador LoRA de clasificación temática en siete clases (ciencia/tecnología, viajes, política, deportes, salud, entretenimiento y geografía) desarrollado por el usuario PandiChang sobre el modelo base `togethercomputer/Qwen3.5-2B`. Está orientado a siete idiomas de bajos recursos: wolof (wo), luo (luo), igbo (ig), yoruba (yo), hausa (ha), jemer (km) y lao (lo). El adaptador se entrenó con PEFT sobre el split de entrenamiento en idioma destino de SIB-200 (4.907 filas, 701 por idioma) y se publica bajo licencia Apache-2.0.

El modelo resuelve una tarea acotada de NLP multilingüe de bajos recursos: asignar una etiqueta temática a una frase corta en cualquiera de esos siete idiomas. Su relevancia radica en que cubre lenguas con muy poca cobertura en modelos comerciales y lo hace mediante un adaptador pequeño (el repositorio ocupa 0,1 GB) que se acopla a un modelo base de 2.000 millones de parámetros, lo que reduce el coste de entrenamiento y de almacenamiento frente a un ajuste completo.

La ficha se basa únicamente en la información publicada en la model card y en los metadatos del repositorio de Hugging Face. No se han publicado métricas locales de precisión del adaptador ni resultados de benchmarks estándar, por lo que varios apartados indican "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=16, alpha=32, dropout=0) sobre un modelo base de tipo causal LM (Qwen3.5-2B); la arquitectura interna del base no se detalla en la model card |
| Parametros totales | No disponible para el adaptador; el modelo base es de 2B según su identificador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | wo (wolof), luo, ig (igbo), yo (yoruba), ha (hausa), km (jemer), lo (lao) |
| Licencia | Apache-2.0 (adaptador y scripts); el fichero de datos derivado de SIB-200 es CC BY-SA 4.0; los pesos base siguen la licencia del modelo base |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el repositorio no incluye los pesos base |

## Arquitectura y entrenamiento

El adaptador se construye con LoRA (rango 16, alpha 32, dropout 0) y se entrena durante 1 época con tasa de aprendizaje 1e-5 mediante ajuste por instrucciones sobre pares prompt/completion. El modelo base registrado en `adapter_config.json` es `togethercomputer/Qwen3.5-2B`, aunque la propia model card advierte de que no se ha verificado que esos pesos sean idénticos a los de `Qwen/Qwen3.5-2B` público, por lo que no se afirma esa identidad. Los pesos base no se incluyen en el repositorio.

El conjunto de entrenamiento son 4.907 filas del split de entrenamiento en idioma destino de SIB-200 (701 por cada uno de los siete idiomas), exportadas en `data/adaption_train_target_v1.jsonl` con SHA-256 `75d0bc78edc14f649d186584268fb0b779d122258b9194d2ff5c1e5129d6b849`. Los índices de las oraciones de dev y test se sellaron de forma estricta en todos los idiomas para evitar fugas de oraciones paralelas entre splits. El entrenamiento se ejecutó en la plataforma Adaption (Adaption Adaptive Data + AutoScientist), en el marco del Adaptive Intelligence Challenge (HackCulture x Adaption), con una puntuación de adaptación reportada por la plataforma de 7,0 a 7,9.

## Capacidades

- Clasificación de texto en siete clases temáticas: ciencia/tecnología, viajes, política, deportes, salud, entretenimiento y geografía.
- Procesamiento de frases cortas en siete idiomas de bajos recursos (wolof, luo, igbo, yoruba, hausa, jemer y lao).
- Funcionamiento mediante prompting en formato instrucción: se introduce una frase y se solicita una de las siete etiquetas.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se documentan capacidades multilingües fuera de los siete idiomas listados.

## Casos de uso

- Clasificación temática de titulares o frases cortas en medios locales: el adaptador asigna una de las siete etiquetas a titulares en wolof, hausa, yoruba, igbo, luo, jemer o lao, útil para organizar contenidos de medios con poca cobertura de herramientas comerciales.
- Etiquetado de corpus para investigación en NLP de bajos recursos: permite generar etiquetas temáticas preliminares sobre colecciones de frases en estos idiomas para estudios comparativos o para construir conjuntos de datos anotados.
- Enrutado de consultas en sistemas de atención ciudadana: clasificar mensajes breves entrantes en categorías temáticas (salud, política, viajes, etc.) para dirigirlos al departamento correspondiente.
- Filtrado y moderación temática de contenidos: separar publicaciones por temática (deportes, entretenimiento, política) en plataformas comunitarias multilingües.
- Análisis de encuestas abiertas: clasificar respuestas cortas de encuestas realizadas en estos idiomas en las siete categorías para obtener recuentos agregados por tema.
- Prototipado de pipelines multilingües: al ser un adaptador LoRA pequeño (repositorio de 0,1 GB) sobre un base de 2B, permite experimentar con clasificación temática multilingüe con requisitos de almacenamiento reducidos.
- Anotación asistida en proyectos de human-in-the-loop: usar las predicciones como propuesta inicial que revisores humanos corrigen, dado que la model card desaconseja decisiones de alto riesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo reporta métricas de la plataforma Adaption y una referencia local que no corresponde a este adaptador:

| Metrica | Valor | Nota |
|---|---|---|
| Win rate (Adaption AutoScientist, run 82e0e3ff-1088-4d6b-8416-5007ecbe53a1) | 0,5829 | Metrica reportada por la plataforma, 1 de 3 iteraciones; no es precision local del adaptador |
| Puntuacion de adaptacion (Adaption) | 7,0 -> 7,9 | Reportada por la plataforma |
| Referencia Naive Bayes de n-gramas de caracteres (no es este modelo) | dev accuracy 0,6696 / macro-F1 0,6561 (n=693) | Referencia local "zero-credit"; no mide al adaptador LoRA |

No se reporta precision local de dev/test para este adaptador en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al cargar el modelo base de 2B junto con el adaptador LoRA, el requisito depende del modelo base y de la precisión usada (no documentado en la model card).
- GPU recomendadas: no disponible; la model card no especifica GPU.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; un modelo base de 2B suele ser viable en GPU de consumo, pero no se documenta aquí.
- Opciones de despliegue: carga mediante PEFT y Transformers (`PeftModel.from_pretrained` sobre el base `togethercomputer/Qwen3.5-2B`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este adaptador ni de comparativas publicadas en la informacion proporcionada. A continuación se comparan características objetivas con alternativas plausibles de la misma categoría (clasificación temática multilingüe de bajos recursos), indicando los datos no disponibles:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PandiChang/sib200-7lang-topic-classifier (este adaptador) | Adaptador LoRA sobre base de 2B | No disponible | Sin métricas locales publicadas | Apache-2.0 (adaptador) | Hugging Face, 41 descargas |
| Referencia Naive Bayes de n-gramas de caracteres (incluida en el repo) | No aplica (modelo estadístico) | No aplica | dev accuracy 0,6696 / macro-F1 0,6561 (n=693) | No especificada | Scripts incluidos en el repo |
| Modelo base Qwen3.5-2B sin adaptar | 2B | No disponible | No disponible | Según el modelo base | No verificado en el repositorio |

No se han identificado en la informacion disponible otros adaptadores comparables para SIB-200 en estos siete idiomas.

## Limitaciones y advertencias

- Entrenado sobre un único benchmark (SIB-200) y con frases cortas; el rendimiento en otros dominios, dialectos o textos más largos no está evaluado.
- La model card advierte explícitamente de que las predicciones no deben usarse para decisiones de alto riesgo.
- No se reporta precisión local de dev/test del adaptador; la única métrica del adaptador es un win rate de plataforma (0,5829) que no equivale a accuracy.
- La identidad entre `togethercomputer/Qwen3.5-2B` y el `Qwen/Qwen3.5-2B` público no está verificada; conviene comprobar disponibilidad y licencia del base antes de usar el adaptador.
- Los pesos base no se incluyen en el repositorio; es necesario descargarlos por separado y respetar su licencia.
- El fichero de datos `data/adaption_train_target_v1.jsonl` deriva de SIB-200 y se distribuye bajo CC BY-SA 4.0, con atribución a SIB-200 (Adelani et al., EACL 2024); su uso debe cumplir esa licencia.
- No se documentan sesgos conocidos, riesgos de alucinación ni comportamiento fuera de los siete idiomas soportados.
- El repositorio tiene 41 descargas y 0 likes; es un artefacto de un reto (HackCulture x Adaption) con validación limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PandiChang/sib200-7lang-topic-classifier
- Modelo base referenciado: https://huggingface.co/togethercomputer/Qwen3.5-2B
- Dataset SIB-200: https://huggingface.co/datasets/Davlan/sib200
- Paper SIB-200 (Adelani et al., EACL 2024): no disponible como enlace en la informacion proporcionada
- Scripts incluidos en el repositorio: `scripts/prepare_sib200.py`, `scripts/train.py`, `scripts/evaluate.py` (dentro del repositorio de Hugging Face)
