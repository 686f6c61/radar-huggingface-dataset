# paushu/scenario-line-tagger

## Resumen

scenario-line-tagger es un modelo de clasificación de líneas de guion cinematográfico en ruso, desarrollado por el usuario paushu y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un fine-tuning de `ai-forever/ruBert-base` con una cabeza lineal de clasificación por línea que asigna a cada línea de texto plano una de seis etiquetas: `SCENE`, `ACTION`, `CHARACTER`, `PARENTHETICAL`, `DIALOGUE` u `OTHER`. Resuelve un problema muy concreto: reconstruir la estructura de un guion cuando el formato original (sangrías, estilos, centrado de Word o PDF) se ha perdido y solo queda texto plano.

El modelo tiene 178.307.328 parámetros, un contexto máximo de 512 tokens por secuencia (con hasta 64 tokens por línea) y un peso de repositorio de unos 340-357 MiB en fp16. Funciona en CPU con una latencia aproximada de 70 ms por escena, lo que lo hace viable para procesamiento por lotes de guiones completos sin infraestructura GPU.

La relevancia actual es acotada pero clara: herramientas de preproducción, digitalización de archivos de guiones y pipelines de análisis de contenido audiovisual en ruso necesitan reconstruir la estructura de guiones desformateados. El autor es explícito sobre las limitaciones de sus métricas (macro-F1 de 0,982 medida contra una anotación automática tipo silver, no contra anotación humana), lo que conviene tener en cuenta al evaluar su adopción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT), basado en `ai-forever/ruBert-base` + cabeza lineal de clasificación por línea |
| Parametros totales | 178.307.328 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por secuencia; hasta 64 tokens por línea |
| Tipos de cuantizacion | fp16 (pesos publicados); fp32 disponible en el checkpoint original; no se documentan GGUF ni otras cuantizaciones |
| Idiomas soportados | ruso (`ru`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 12 capas, 768 dimensiones ocultas y vocabulario de 120.138 tokens sin distinción de mayúsculas y minúsculas, inicializado desde `ai-forever/ruBert-base`. Cada escena se empaqueta en una única secuencia con el formato `[CLS] línea1 [SEP] línea2 [SEP] …` hasta un máximo de 512 tokens. Sobre las representaciones de tokens se aplica un mean-pooling por línea guiado por una máscara `tok2line` que impide mezclar tokens de líneas adyacentes, y una cabeza lineal de 6 clases produce la etiqueta final por línea.

El entrenamiento usó 37.336 escenas y 1.150.529 líneas de guiones de producción con anotación automática (silver) generada por reglas a partir del formato Word. Se entrenó durante 3 épocas con batch 64, learning rate 3e-5, autocast fp16, optimizador AdamW, schedule coseno con 10% de warmup, cross-entropy con label smoothing 0,05 y pesos de clase con tope de 10. La división train/validación se hizo por documento para evitar fugas. Los pesos publicados son una copia fp16 del checkpoint fp32; según el autor, fp16 cambia la etiqueta de una sola línea de 126.255 en la validación completa. Opcionalmente el script incluye decodificación de Viterbi bajo una gramática de guion, aunque los resultados reportados son prácticamente idénticos al argmax por línea.

## Capacidades

- Clasificación de líneas de guion ruso en seis categorías: `SCENE`, `ACTION`, `CHARACTER`, `PARENTHETICAL`, `DIALOGUE`, `OTHER`.
- Segmentación de escenas por encabezados (`НАТ.`, `ИНТ.`, `ЭКСТ.`) o por ventanas de 25 líneas cuando no hay encabezados.
- Funcionamiento sobre texto plano sin depender de formato, sangrías ni estilos.
- Inferencia en CPU con latencia aproximada de 70 ms por escena.
- Salida en formato JSONL opcional para integración en pipelines.
- Decodificación opcional con Viterbi bajo gramática de guion.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al ruso; no se ha validado en otros idiomas.

## Casos de uso

- Digitalización de archivos de guiones: convertir guiones antiguos exportados de Word o PDF a texto plano y reconstruir la estructura de escenas, personajes y diálogos para su catalogación.
- Preproducción audiovisual: etiquetar automáticamente guiones recibidos por correo para generar desgloses de escenas y localizaciones antes de la planificación de rodaje.
- Extracción de reparto y diálogos: a partir de las etiquetas `CHARACTER` y `DIALOGUE`, construir listas de personajes y contar líneas de diálogo por personaje para análisis de reparto.
- Análisis de corpus de guiones: procesar lotes de guiones rusos para estudios de estructura narrativa, ritmo de escenas o proporción acción/diálogo.
- Integración en herramientas de edición de guiones: sugerir automáticamente el tipo de cada línea al pegar texto sin formato en un editor de guiones.
- Pipelines de subtitulado o doblaje: separar diálogo de acción y acotaciones para alimentar herramientas de TTS o traducción.
- Control de calidad de formato: detectar líneas mal formateadas comparando la etiqueta predicha con la estructura esperada de un guion estándar.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre una muestra de retención de 4.433 escenas y 126.255 líneas, con documentos no solapados con el entrenamiento:

| Modo de decodificacion | macro-F1 | weighted-F1 | accuracy |
|---|---:|---:|---:|
| argmax por línea (por defecto) | 0,9823 | 0,9716 | 0,9717 |
| Viterbi bajo gramática de guion | 0,9823 | 0,9717 | 0,9718 |

Desglose por etiqueta (argmax):

| Etiqueta | precision | recall | F1 | lineas en la muestra |
|---|---:|---:|---:|---:|
| `SCENE` | 1,000 | 1,000 | 1,000 | 4.424 |
| `ACTION` | 0,958 | 0,933 | 0,946 | 32.857 |
| `CHARACTER` | 0,974 | 0,983 | 0,979 | 41.915 |
| `PARENTHETICAL` | 0,997 | 1,000 | 0,999 | 4.102 |
| `DIALOGUE` | 0,974 | 0,985 | 0,980 | 42.897 |
| `OTHER` | 0,984 | 1,000 | 0,992 | 60 |

Advertencia del autor: estas métricas miden la concordancia con la anotación silver (reglas de formato Word), no con anotación humana. En una auditoría manual de 46 discrepancias de 1.200 escenas, el 67% resultaron errores de la anotación silver y el 28% errores del modelo. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en fp16 para inferencia; el checkpoint fp32 ocupa aproximadamente el doble.
- Funciona en CPU sin GPU; el autor reporta unos 70 ms por escena.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también A100/H100 si se procesa en lote a gran escala.
- Cabe holgadamente en GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: script propio `scene_tagger.py` con PyTorch y Transformers; integrable en vLLM o TGI solo si se adapta como modelo de clasificación, no como generativo; no hay soporte documentado para llama.cpp u Ollama.
- Throughput estimado: no disponible de forma agregada; con 70 ms por escena en CPU, un guion de 100 escenas tardaría aproximadamente 7 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scenario-line-tagger | 178 M | 512 tokens | Clasificación de líneas de guion (ruso) | Apache 2.0 | Hugging Face |
| ai-forever/ruBert-base | ~178 M | 512 tokens | Modelo base BERT ruso | Apache 2.0 (según modelo base) | Hugging Face |
| RuBERT-tiny2 (cointegrated) | ~29 M | 512 tokens | Codificador ruso ligero | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos específicos de etiquetado de líneas de guion con los que comparar directamente. La comparación con ruBert-base es de linaje (modelo base frente a fine-tuning), no de rendimiento en la misma tarea. RuBERT-tiny2 es una alternativa más ligera para tareas de clasificación en ruso, pero no está especializada en guiones.

## Limitaciones y advertencias

- Solo procesa texto plano: no ve sangrías, estilos, centrado ni mayúsculas del formato original.
- Solo emite seis etiquetas; no cubre `cast_list`, `transition`, `title`, «Актёры:» ni marcas de episodio.
- Las escenas que exceden los 512 tokens reciben la etiqueta `OTHER` en las líneas sobrantes.
- Entrenado exclusivamente con convenciones de guion ruso de los siglos XX y XXI; otros idiomas y formatos no han sido validados.
- Las métricas reportadas miden concordancia con anotación automática (silver), no con anotación humana; el propio autor advierte que no es una medida contra personas.
- La etiqueta `OTHER` está infrarrepresentada (60 líneas en la muestra), por lo que su F1 de 0,992 no es significativo.
- La etiqueta `ACTION` es la más débil (F1 0,946) por su heterogeneidad.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea en contextos ambiguos (por ejemplo, réplica inmediatamente después del nombre de personaje).
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `ai-forever/ruBert-base`.
- No se documentan sesgos demográficos ni de otro tipo; al ser un clasificador de formato, el riesgo de sesgo es bajo pero no evaluado formalmente.

## Enlaces

- Hugging Face: https://huggingface.co/paushu/scenario-line-tagger
- Modelo base: https://huggingface.co/ai-forever/ruBert-base
- Repositorio GitHub: https://github.com/gagaruslan-tech/scenario-line-tagger
- Auditoría de calidad: https://github.com/gagaruslan-tech/scenario-line-tagger/blob/main/docs/quality-audit.md
