# RuvenRVN/german-pose-intent-gelectra-base

## Resumen

`german-pose-intent-gelectra-base` es un clasificador de intenciones en alemán de 11 clases construido sobre `deepset/gelectra-base` y exportado a ONNX en FP32 sin pérdida. Lo desarrolla el usuario RuvenRVN en el contexto de CreatorFlow, una herramienta de edición de vídeo para creadores de YouTube. El modelo resuelve un problema muy concreto: dada una frase de voz en off en alemán, predecir qué pose de reacción del creador encaja con esa frase (sorpresa, escepticismo, facepalm, llamada a la acción, etc.) o determinar que no hace falta ninguna y debe mantenerse el plano neutro.

La relevancia es práctica más que de investigación: es un clasificador pequeño, determinista y ejecutable íntegramente en CPU mediante `onnxruntime`, con latencias declaradas de 0,14 s a 0,58 s para lotes de 11 a 30 frases. Eso lo hace apto para integrarse en un pipeline de edición local sin GPU ni servicios externos, algo poco habitual en herramientas de este tipo.

Técnicamente es un encoder tipo ELECTRA (variante alemana de deepset) con una cabeza de clasificación de secuencia, longitud máxima de 128 tokens y un único checkpoint ONNX de 419,6 MB. La model card declara equivalencia numérica con PyTorch (concordancia de argmax del 100 % y diferencia máxima de logits de 4,77e-7), lo que permite confiar en la exportación sin recalibrar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ELECTRA (encoder transformer) con cabeza de clasificación de secuencia, exportado a ONNX |
| Parámetros totales | no disponible (el modelo base `deepset/gelectra-base` es de tamaño base; el autor no declara el recuento exacto) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (truncación declarada en el ejemplo de uso) |
| Tipos de cuantización | FP32 sin pérdida en el artefacto publicado; no se publican variantes INT8 ni FP16 |
| Idiomas soportados | alemán (`de`) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`, 419,6 MB) + tokenizer de Transformers + `label_config.json` |
| Tarea | Clasificación de texto multietiqueta única, 11 clases |
| Librería de inferencia | onnxruntime (CPUExecutionProvider) |
| Tamaño del repositorio | 0,4 GB |
| Umbral de confianza recomendado | >= 0,55 (por debajo, caer a `none` o a valores por defecto editoriales) |

## Arquitectura y entrenamiento

El modelo parte de `deepset/gelectra-base`, un ELECTRA entrenado para alemán por deepset. ELECTRA sustituye el objetivo de modelado de lenguaje enmascarado por detección de tokens reemplazados (replaced token detection), lo que en la práctica produce encoders más eficientes en muestra que BERT para un mismo presupuesto de cómputo. Sobre ese encoder se añade una cabeza de clasificación de secuencia con 11 salidas correspondientes al esquema de poses de reacción.

El autor no detalla el volumen de tokens de entrenamiento ni la composición exacta del dataset, pero sí declara las fuentes: `emilpartow/german-parliament-speeches` y `HuggingFaceFW/fineweb-2`, es decir, discurso parlamentario alemán y texto web multilingüe de FineWeb-2, presumiblemente para dotar al clasificador de cobertura léxica amplia en alemán hablado y escrito. No se menciona RLHF, DPO ni ningún proceso de alineación; es un ajuste supervisado de clasificación. La innovación destacable no está en la arquitectura sino en la ingeniería de despliegue: exportación ONNX verificada numéricamente contra PyTorch y un esquema de etiquetas cerrado y documentado en `label_config.json`, lo que facilita la integración reproducible en producción.

## Capacidades

- Clasificación de intención en alemán en 11 clases cerradas: `none`, `presenting`, `surprised`, `shrug`, `thinking`, `skeptical`, `money`, `writing`, `approval`, `facepalm` y `cta`.
- Distinción semántica fina entre clases próximas: la model card reporta que separa cláusulas de pérdida o valor financiero (`money`), escepticismo crítico de mercado (`skeptical`), preguntas retóricas que mencionan dinero (`thinking` en lugar de `money`) y catástrofes de mercado (`facepalm`).
- Inferencia local en CPU con `onnxruntime`, sin dependencia de GPU ni de red.
- Procesamiento por lotes con padding y truncación a 128 tokens.
- Salida de probabilidades calibradas de facto mediante softmax, con umbral operativo recomendado de 0,55.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido; es un clasificador discriminativo, no un modelo generativo.
- Multilingüismo: únicamente alemán.

## Casos de uso

- **Edición automática de vídeo para YouTube:** el clasificador recibe cada frase de la voz en off y devuelve la pose de reacción adecuada; el editor superpone el overlay correspondiente o mantiene el plano neutro cuando la etiqueta es `none`. Es el caso de uso original del modelo y encaja porque la latencia en CPU (0,14-0,58 s por lote) es despreciable frente al tiempo de renderizado.
- **Pre-etiquetado de material de archivo:** sobre un corpus de transcripciones ya existentes, el modelo genera etiquetas de reacción de forma masiva para que un editor humano solo revise los casos con confianza inferior a 0,55, reduciendo el trabajo manual a una fracción del total.
- **Sistemas de subtitulado enriquecido:** añadir metadatos de tono o emoción a cada subtítulo alemán para que el reproductor o la plataforma pueda adaptar tipografía, color o animaciones en función de la intención detectada.
- **Moderación y análisis de discurso parlamentario:** dado que el modelo se entrenó con `german-parliament-speeches`, puede reutilizarse para clasificar intervenciones por intención retórica (escepticismo, aprobación, llamada a la acción) en análisis de debates, con la cautela de que el ajuste final está orientado a discurso de creadores.
- **Enrutado en asistentes conversacionales en alemán:** usar la clase predicha como señal de intención para decidir la respuesta de un chatbot de atención al cliente o de un sistema de FAQ, aprovechando que el modelo es determinista y barato de ejecutar en paralelo a un LLM generativo.
- **Investigación en análisis de contenido audiovisual:** etiquetar automáticamente grandes volúmenes de transcripciones de YouTube en alemán para estudiar patrones retóricos (por ejemplo, frecuencia de llamadas a la acción o de apelaciones al dinero) sin coste de API.
- **Filtrado previo en pipelines de datos:** descartar o priorizar segmentos de transcripción según su intención antes de pasarlos a un modelo mayor, reduciendo el cómputo en etapas posteriores.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card. Ninguno está verificado de forma independiente (`verified: false`).

| Métrica | Valor | Conjunto |
|---|---|---|
| Validation Macro-F1 | 0,8176 | German Spoken Creator Discourse Validation Split (v2) |
| Validation Accuracy | 0,8217 | German Spoken Creator Discourse Validation Split (v2) |
| Mined Natural German Accuracy | 0,9309 | Corpus minado de alemán natural |
| Compositional Synthetic Accuracy | 0,8090 | Conjunto sintético composicional |
| Latencia CPU, lote corto (11 frases) | 0,14 s | Holdout, CPUExecutionProvider |
| Latencia CPU, lote largo (30 frases) | 0,58 s | Holdout, CPUExecutionProvider |
| Concordancia argmax ONNX vs PyTorch | 1,0 (100 %) | Verificación de exportación |
| Diferencia máxima de logits ONNX vs PyTorch | 4,77e-7 | Verificación de exportación |

No se han publicado resultados en benchmarks estándar (MMLU, GLUE, GermanBench, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM:** no requiere GPU. El artefacto ONNX FP32 ocupa 419,6 MB y la inferencia se ejecuta en `CPUExecutionProvider`.
- **RAM:** estimación práctica de 1-2 GB para cargar el modelo, el tokenizer y procesar lotes de decenas de frases; no declarada por el autor.
- **GPU recomendadas:** ninguna necesaria. Cualquier GPU moderna (RTX 4090, A100, H100) ejecutaría el modelo con latencia inferior al milisegundo, pero no aporta ventaja frente a CPU para este tamaño.
- **CPU:** cualquier procesador de portátil reciente es suficiente; las latencias declaradas (0,14-0,58 s) corresponden a CPU genérica.
- **Cabe en GPU de consumo:** sí, en cualquier GPU con más de 1 GB de VRAM, aunque es irrelevante porque el despliegue previsto es CPU.
- **Opciones de despliegue:** `onnxruntime` (Python, C++, C#, Java), ONNX Runtime Web para ejecución en navegador, y cualquier runtime compatible con ONNX. No se distribuyen pesos en formato PyTorch ni GGUF, por lo que no es directamente usable con llama.cpp ni Ollama.
- **Throughput:** no declarado de forma agregada; a partir de las latencias publicadas se puede inferir del orden de decenas de frases por segundo en CPU, dependiendo del hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|---|
| `RuvenRVN/german-pose-intent-gelectra-base` | ELECTRA + clasificación, ONNX | no disponible (base) | 128 tokens | de | MIT | 11 clases cerradas, inferencia CPU, umbral 0,55 |
| `deepset/gelectra-base` | ELECTRA encoder | ~110 M (tamaño base, no confirmado en la información disponible) | 512 tokens típicos | de | MIT | Modelo base sin cabeza de clasificación; requiere ajuste propio |
| `deepset/gelectra-large` | ELECTRA encoder | no disponible | 512 tokens típicos | de | MIT | Variante mayor del mismo linaje; mayor coste de inferencia |
| `oliverguhr/german-sentiment-bert` | BERT + clasificación | no disponible | 512 tokens típicos | de | MIT | Clasificador alemán de sentimiento (positivo/negativo/neutro), no de intención; categorías más gruesas |

La comparación directa es limitada: no existen muchos clasificadores alemanes públicos de intención con esquema cerrado y orientación a edición de vídeo. Frente a `gelectra-base` sin ajustar, este modelo aporta la cabeza de 11 clases y el artefacto ONNX listo para producción; frente a clasificadores de sentimiento, ofrece granularidad semántica mucho mayor a costa de un dominio de aplicación más estrecho.

## Limitaciones y advertencias

- **Dominio estrecho:** el esquema de 11 clases está diseñado para discurso de creadores de YouTube en alemán. Fuera de ese registro (texto jurídico, técnico muy especializado, alemán dialectal) la precisión puede degradarse sin aviso.
- **Contexto muy corto:** 128 tokens obligan a truncar frases largas; la clasificación se hace por segmento, no por párrafo, y la intención global de un texto largo puede perderse.
- **Riesgo de alucinación de clase:** al ser un clasificador cerrado, siempre devuelve una de las 11 etiquetas con algún nivel de confianza. El umbral de 0,55 es una salvaguarda, pero no elimina el riesgo de asignar `money` o `facepalm` a frases ambiguas.
- **Sesgos de los datos de entrenamiento:** el uso de discurso parlamentario alemán puede introducir un sesgo hacia registros formales y retórica política, poco representativos del habla coloquial de un creador.
- **Benchmarks no verificados:** las métricas declaradas (Macro-F1 0,8176, accuracy 0,8217) proceden de un split propio del autor y están marcadas como no verificadas; no hay comparación con líneas base públicas.
- **Licencia permisiva pero sin garantías:** MIT permite uso comercial y modificación, pero no ofrece garantía alguna; el autor no documenta el proceso de anotación ni la calidad del etiquetado humano.
- **Un único idioma:** no soporta castellano ni otras lenguas; para un pipeline multilingüe haría falta un modelo distinto por idioma o un encoder multilingüe reajustado.
- **Sin cuantizaciones publicadas:** solo se distribuye FP32; quien necesite INT8 para reducir memoria deberá cuantizar por su cuenta y revalidar la concordancia.
- **Adopción muy baja:** 18 descargas y 0 likes en el momento de la consulta, lo que implica poca validación externa y ausencia de informes de fallos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RuvenRVN/german-pose-intent-gelectra-base
- Modelo base: https://huggingface.co/deepset/gelectra-base
- Dataset de discurso parlamentario alemán: https://huggingface.co/datasets/emilpartow/german-parliament-speeches
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Documentación de ONNX Runtime: https://onnxruntime.ai/docs/
- Documentación de Transformers (tokenizer y `AutoTokenizer`): https://huggingface.co/docs/transformers
