# zoria-lm/Zoria-OCR

## Resumen

Zoria-OCR es un adaptador LoRA (r=16, α=32) publicado por zoria-lm sobre el modelo base Zoria-BF16, derivado a su vez de google/gemma-4-31B-it. Su tarea es el reconocimiento óptico y de escritura manuscrita (OCR/HTR) en ucraniano: recibe una imagen de página (foto o escaneo) y devuelve un JSON con regiones delimitadas por cajas, su tipo (handwritten, printed, formula, table, annotation, image, graph) y el texto reconocido, todo en una sola pasada.

El adaptador se entrenó sobre el dataset RUKOPYS (Ukrainian Catholic University), que cubre cuadernos escolares, dictados, trabajos universitarios y documentos de archivo. Según las mediciones del autor con el scorer oficial rukopys-eval, la versión de una sola pasada obtiene un composite de 0,880 en el split test, y la versión híbrida (Zoria OCR + D-FINE + TrOCR) alcanza 0,893, superando al mejor pipeline publicado (0,872).

Su relevancia radica en que unifica detección de layout, clasificación de regiones y transcripción en un único modelo multimodal de 31B con adaptador de bajo rango, evitando la orquestación de pipelines separados. El adaptador pesa 0,4 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=16, α=32, dropout 0.05) sobre modelo multimodal image-text-to-text Gemma 4 31B (Zoria-BF16) |
| Parametros totales | 31B (modelo base) + adaptador LoRA r=16 |
| Parametros activos | no disponible |
| Longitud de contexto | 40960 tokens (configuracion de vLLM empleada por el autor) |
| Tipos de cuantizacion | no disponible (el autor evalua sobre la version FP8 de Zoria) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

Zoria-OCR es un adaptador LoRA de rango 16 y α=32 con dropout 0.05 aplicado sobre las proyecciones `q_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` del modelo base Zoria-BF16 (Gemma 4 31B instruido). El adaptador se entrena en BF16 durante 2 épocas (el split silver solo en la primera), con learning rate 1e-4, batch efectivo de 8 y 946 pasos sobre una única A100 de 80 GB.

Los datos de entrenamiento provienen del split `train` de RUKOPYS (1282 páginas; 48 páginas de dev se excluyeron para selección de hiperparámetros) más 5000 páginas del split `silver`, del que se eliminaron las páginas cuyos renglones coincidían con los de dev. Parte del texto de silver fue generado con Gemini por los autores del dataset. El split test no se utilizó en el entrenamiento. Las respuestas se formatean con los prompts del leaderboard (`spec-npx-geom`, `spec-nfrac-geom`), imágenes de lado largo 1568 px y `max_soft_tokens` de 1120.

La salida del modelo es un JSON de regiones con caja delimitadora, tipo de región y texto, en una sola pasada de inferencia. El autor reporta también un modo híbrido que combina las cajas de línea del detector Hukyl/dfine-egret-x-rukopys, el texto de Zoria OCR y, para líneas no leídas, el reconocedor TrOCR eldrar/cyrillic-large-handwritten-uk-rykopys.

## Capacidades

- Reconocimiento de texto manuscrito e impreso en ucraniano sobre fotos y escaneos de página.
- Detección de layout con cajas delimitadoras por región y clasificación en siete tipos: handwritten, printed, formula, table, annotation, image y graph.
- Salida estructurada en JSON con regiones, tipos y texto en una única pasada.
- Procesamiento de documentos de archivo, cuadernos escolares, dictados y trabajos universitarios.
- Inferencia multimodal image-text-to-text mediante API compatible con OpenAI en vLLM.
- Soporte de carga como adaptador LoRA (`--enable-lora --max-lora-rank 16`).
- No se documenta soporte de tool calling, agentes ni modo de razonamiento explícito (el autor recomienda `--reasoning off`).

## Casos de uso

- Digitalización de archivos históricos en ucraniano: el modelo procesa escaneos de documentos de archivo y devuelve regiones tipificadas y texto, adecuado por su entrenamiento específico sobre el split de archivo de RUKOPYS (composite 0,867 en una pasada, 0,887 en híbrido).
- Corrección y evaluación de dictados escolares: permite transcribir páginas de cuaderno con regiones manuscritas y comparar contra el texto de referencia, con composite 0,893 en la categoría de dictados.
- Procesamiento de trabajos universitarios: extrae texto y layout de apuntes y exámenes manuscritos, con composite 0,877 en la categoría universitaria.
- Extracción estructurada para pipelines documentales: la salida JSON con cajas, tipos y texto se integra directamente en sistemas de gestión documental sin necesidad de un detector de layout separado.
- Segmentación de páginas mixtas: al clasificar regiones en handwritten, printed, formula, table, annotation, image y graph, permite enrutar cada región a post-procesado específico (por ejemplo, tablas a un parser dedicado).
- Despliegue como adaptador LoRA sobre un servidor vLLM compartido: el adaptador de 0,4 GB se sirve junto al modelo base Zoria FP8 con `--enable-lora`, lo que permite reutilizar la infraestructura del modelo base para otras tareas.
- Modo híbrido para documentos difíciles: combinando D-FINE para detección de líneas y TrOCR para líneas no leídas se alcanza composite 0,893, útil cuando la precisión de detección es crítica (DetF1 0,914 frente a 0,839 en una pasada).

## Benchmarks y rendimiento

Mediciones del autor con el scorer oficial rukopys-eval (harness 1.1.0, dataset v3.0, 382 páginas, lado largo 1568 px). Pendientes de confirmación en el leaderboard.

| Sistema | Composite ↑ | DetF1 ↑ | ClassAcc ↑ | RegionCER ↓ | PageCER ↓ |
|---|---|---|---|---|---|
| Zoria OCR (una pasada) | 0,880 | 0,839 | 0,980 | 0,139 | 0,105 |
| Zoria OCR + D-FINE + TrOCR (híbrido) | 0,893 | 0,914 | 0,960 | 0,096 | 0,126 |

Composite = 0,15·DetF1 + 0,05·ClassAcc + 0,30·(1 − RegionCER) + 0,50·(1 − PageCER).

Desglose por fuente (una pasada / híbrido): archivo 0,867 / 0,887; dictados 0,893 / 0,918; escuela 0,874 / 0,873; universidad 0,877 / 0,874.

Comparación declarada por el autor: Zoria OCR (0,880) supera a la siguiente mejor modelo abierta con prompt estándar del leaderboard (Qwen3.8-Flash-Next, 125B, 0,843) y, según sus mediciones, a Claude Sonnet 5.5, Claude Opus 4.8 y GPT-6 Luna; el híbrido supera además a Claude Opus 5.5 y Gemini 3 Flash. El mejor pipeline publicado previo alcanza 0,872.

## Requisitos de hardware

- El adaptador LoRA pesa 0,4 GB, pero la inferencia requiere cargar el modelo base Zoria-BF16 (31B parámetros).
- El autor entrenó con una única A100 de 80 GB; la evaluación se realizó con la versión FP8 de Zoria en vLLM 0.33.0.
- VRAM estimada para inferencia: no disponible en la información proporcionada; con 31B en BF16 se requiere aproximadamente el doble que en FP8, por lo que una A100/H100 de 80 GB es el entorno de referencia.
- No se documenta si cabe en GPU de consumo (RTX 4090, etc.); con 31B parámetros y cuantización agresiva sería posible en GPUs de 24 GB, pero no hay datos publicados.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 16 --lora-modules zoria-ocr=zoria-lm/Zoria-OCR`, `--max-model-len 40960`, `--limit-mm-per-prompt '{"image": 1}'` y `--mm-processor-kwargs '{"max_soft_tokens": 1120}'`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RUKOPYS composite | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zoria OCR (una pasada) | 31B + LoRA r16 | 40960 | 0,880 | Apache 2.0 | Hugging Face |
| Zoria OCR + D-FINE + TrOCR (híbrido) | 31B + LoRA + detectores | 40960 | 0,893 | Apache 2.0 (componentes con licencias propias) | Hugging Face |
| Qwen3.8-Flash-Next | 125B | no disponible | 0,843 | no disponible | no disponible |
| Mejor pipeline publicado previo | no disponible | no disponible | 0,872 | no disponible | no disponible |

Las cifras de los modelos comparados provienen de las mediciones declaradas por el autor de Zoria-OCR y están pendientes de verificación en el leaderboard.

## Limitaciones y advertencias

- El modelo comete errores en fórmulas complejas, tablas y escritura manuscrita muy ilegible; el autor recomienda revisar el resultado en documentos importantes.
- La segmentación de líneas puede diferir de la referencia: dos líneas pueden fusionarse en una región o una línea puede dividirse en dos.
- En 2 de las 382 páginas del test la respuesta se truncó por el límite de tokens.
- El modelo está entrenado únicamente en ucraniano; no hay soporte documentado para otros idiomas.
- Los resultados de benchmarks son mediciones del autor pendientes de confirmación en el leaderboard.
- Parte del texto del split silver se generó con Gemini, lo que puede introducir sesgos o errores heredados en el entrenamiento.
- El adaptador requiere cargar el modelo base Zoria-BF16 (31B), con el coste de infraestructura asociado; no es un modelo autónomo.
- El modo híbrido depende de modelos de terceros (D-FINE y TrOCR) con sus propias licencias, que deben verificarse por separado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia base de Gemma 4 y del dataset RUKOPYS (CC BY 4.0).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zoria-lm/Zoria-OCR
- Modelo base Zoria-BF16: https://huggingface.co/zoria-lm/Zoria-BF16
- Modelo Zoria (FP8): https://huggingface.co/zoria-lm/Zoria
- Modelo base Gemma 4 31B IT: https://huggingface.co/google/gemma-4-31B-it
- Dataset RUKOPYS: https://huggingface.co/datasets/UkrainianCatholicUniversity/rukopys
- Scorer rukopys-eval: https://huggingface.co/UkrainianCatholicUniversity/rukopys-eval
- Leaderboard RUKOPYS: https://huggingface.co/spaces/UkrainianCatholicUniversity/rukopys-leaderboard
- Detector D-FINE: https://huggingface.co/Hukyl/dfine-egret-x-rukopys
- Reconocedor TrOCR: https://huggingface.co/eldrar/cyrillic-large-handwritten-uk-rykopys
- Telegram del autor: https://t.me/zoria_lm
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
