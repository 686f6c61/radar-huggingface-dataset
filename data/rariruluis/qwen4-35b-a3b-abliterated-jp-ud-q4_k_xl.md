# rariruluis/Qwen4-35B-A3B-Abliterated-JP-UD-Q4_K_XL

## Resumen
Qwen4-35B-A3B-Abliterated-JP-UD-Q4_K_XL es una cuantización GGUF de un ajuste fino en japonés sobre Qwen4-35B-A3B, un modelo MoE multimodal (texto e imagen) derivado de la familia Qwen4. El autor del repositorio es rariruluis y el modelo parte de dos artefactos base: la cuantización dinámica de Unsloth (UD-Q4_K_XL) y el parche de abliteración de Huihui (huihui-ai). El objetivo es ofrecer una variante con la censura del alignment reducida ("abliterated") y con capacidades mejoradas en japonés, manteniendo el soporte de entrada de imágenes (pipeline image-text-to-text).

La relevancia práctica es doble. Por un lado, permite ejecutar en llama.cpp un modelo multimodal de aproximadamente 35 000 millones de parámetros con solo 3 000 millones activos por token, lo que reduce mucho el coste de inferencia frente a un denso equivalente. Por otro, el repositorio incluye un proyector visual F16 (`mmproj-F16.gguf`), un script de descarga con verificación SHA256 y benchmarks de throughput con peticiones concurrentes, lo que lo convierte en un artefacto listo para desplegar en local.

La información disponible está centrada en el proceso de cuantización, el flujo de ejecución en llama.cpp y las mediciones de rendimiento en hardware concreto, más que en datos detallados de arquitectura o entrenamiento del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4 MoE), multimodal con proyector visual; datos de capas no disponibles |
| Parametros totales | 56 376 690 560 segun metadatos del Hub; el nombre del modelo indica 35B-A3B (35 000 M totales / 3 000 M activos); no disponible la fuente exacta de la discrepancia |
| Parametros activos | ~3 000 M segun el nombre A3B |
| Longitud de contexto | Configurado en el ejemplo de ejecución con `--ctx-size 81920` y 20 480 tokens por slot con `--parallel 4`; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (Unsloth Dynamic v3.5), con tabla de embeddings IQ4_NL en el segundo shard; proyector visual F16 |
| Idiomas soportados | ja, en (segun metadatos y model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), repartido en dos shards; vision projector `mmproj-F16.gguf`; cuantizacion imagenet matrix (imatrix) |

## Arquitectura y entrenamiento
El modelo es una mezcla de expertos (MoE) con capacidad multimodal de entrada: acepta texto e imágenes y produce texto, segun el pipeline `image-text-to-text` y la presencia del proyector `mmproj-F16.gguf`. El nombre "35B-A3B" indica aproximadamente 35 000 millones de parámetros totales y unos 3 000 millones activos por token. Los metadatos del Hub declaran 56,38 mil millones de parámetros, una cifra que no coincide con el nombre y cuya causa no está documentada en la información disponible.

El proceso de ajuste documentado comprende dos intervenciones. Primero, la abliteración aplicada por huihui-ai: 87 tensores en los bloques 3 a 31 se sustituyeron con entradas del parche emparejadas por nombre, forma y tipo GGML, cubriendo atención y otras proyecciones (la model card se corta en "attention or S..."). Segundo, un ajuste fino en japonés que, según el autor, es una implementación independiente del método de Aikimi, con ejemplos de entrenamiento, vocabulario e hiperparámetros propios. Los conjuntos de datos declarados son `CohereForAI/aya_dataset`, `OpenAssistant/oasst1`, `SkelterLabsInc/JaQuAD` y `kunishou/databricks-dolly-15k-ja`, todos ellos multilingües o específicamente japoneses. No se indica en la información disponible el número de tokens de entrenamiento ni si hubo fases de RLHF, DPO u otro ajuste por preferencias.

## Capacidades
- Generación de texto conversacional en japonés e inglés, con etiquetas think y un modo de razonamiento controlable (`--reasoning-format deepseek --reasoning on --reasoning-effort xhigh` en llama.cpp).
- Entrada de imágenes combinada con texto: el ejemplo de la model card indica enviar mensajes con partes `image_url` y `text` a `/v1/chat/completions`; el benchmark de calidad incluye pruebas de color, OCR y preguntas numéricas.
- Procesamiento de contexto largo: el ejemplo usa 81 920 tokens de ventana con 4 slots de 20 480 tokens.
- Capacidad conversacional multi-turno en formato compatible con API OpenAI (`endpoints_compatible`, `--jinja`).
- Inferencia en llama.cpp con cuantización dinámica UD-Q4_K_XL y decodificación con atención flash (`--flash-attn on`, KV en f16).
- No hay en la información disponible declaración explícita sobre soporte de tool calling, function calling o modo agente; no disponible.

## Casos de uso
- **Atención al cliente en japonés**: el ajuste fine-tuneado con JaQuAD, aya y dolly-ja permite mantener conversaciones multi-turno con contexto de hasta 81 920 tokens; el modo de razonamiento (`reasoning-effort xhigh`) puede activarse solo en turnos complejos para ahorrar tokens.
- **Extracción de información de documentos escaneados**: con el proyector F16 y la entrada image-url, el modelo puede leer capturas o páginas y devolver texto estructurado; el benchmark del autor incluye 5/9 pruebas de OCR, lo que sugiere uso aceptable pero no producción crítica sin validación propia.
- **Despliegue local en una sola GPU**: con cuantización Q4 y ~37,5 GB de peso total (dos shards más proyector), es viable en GPUs de 48-64 GB como la CMP 170HX usada en las mediciones, con concurrencia de 4 a 8 peticiones.
- **Generación asistida de código y explicaciones técnicas en japonés**: el modelo base Qwen4 proporciona la capacidad de código y matemáticas; el fine-tune mantiene el inglés, por lo que sirve para documentar código en japonés o explicar errores en ese idioma.
- **Investigación sobre abliteración y alineación**: el repositorio documenta qué tensores (87 en bloques 3-31) se modificaron, lo que lo hace útil para reproducir estudios sobre efectos de la abliteración en calidad y seguridad.
- **Evaluación de pipelines multimodales con llama.cpp**: los scripts y mediciones de throughput (PP ~730-796 tok/s, TG ~112-116 tok/s por petición individual) permiten dimensionar servidores antes de invertir en hardware.
- **Sistemas de preguntas y respuestas sobre imágenes en japonés**: las pruebas de color, OCR y número del autor (28/33 en total) indican que puede usarse como base con verificación humana en tareas de visión sencillas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica mediciones de throughput y de calidad interna, que se resumen a continuación.

Rendimiento en una NVIDIA CMP 170HX (64 GB, 180 W), llama.cpp b13759, FP16 KV, MTP off, temperatura 0, `reasoning_effort=xhigh`, 4 slots:

| Escenario | PP (tok/s) | TG (tok/s) | TTFT mediana (s) |
|---|---:|---:|---:|
| Petición única, entrada 512 | 796,53 | 115,69 | 0,643 |
| Petición única, entrada 4 096 | 790,33 | 112,22 | 5,183 |

Con 1CatRT (parche PLE / NextN) y 8 peticiones concurrentes en japonés:

| Entrada por petición | PP agregado | 8 decodificando | Salida extremo a extremo |
|---:|---:|---:|---:|
| 512 | 759,97 | 299,47 | 168,25 |
| 4 096 | 731,18 | 291,51 | 39,85 |

Prueba de calidad de 105 peticiones (hasta 16 384 tokens de salida): 50/52 en prompts japoneses, 15/20 en peticiones de artículos, 28/33 en pruebas de imagen y número (5/6 colores, 5/9 OCR, 18/18 solo texto). Una petición de artículo terminó solo con un titular de 41 caracteres.

## Requisitos de hardware
- Tamaño del repositorio: 37,6 GB (37,52 GB entre dos shards UD-Q4_K_XL y el proyector F16).
- Con `-ngl 999` los pesos se descargan íntegramente en GPU: la CMP 170HX de 64 GB usada por el autor deja margen para KV en f16 con 20 480 tokens por slot y 4 slots.
- En consumer GPUs: la cuantización Q4 no cabe íntegra en 24 GB (RTX 4090); sería necesario usar cuantizaciones más agresivas (IQ3/IQ2) o descarga parcial, no documentadas en este repositorio.
- Se recomienda para GPU de 64 GB (CMP 170HX, A100 80 GB, H100) o para GPU de 48 GB con contexto reducido; no disponible la comprobación explícita en A100/H100.
- Despliegue: llama.cpp (`llama-server`, versión b13759 documentada), descarga vía `hf download`; flags recomendados: `--flash-attn on -ctk f16 -ctv f16 -ctv f16 --parallel 4 --ctx-size 81920 --cache-ram 512 --jinja --reasoning-format deepseek --reasoning on --reasoning-effort xhigh`. API compatible con OpenAI en `/v1/chat/completions`.
- Concurrencia probada: 8 peticiones simultáneas en 1CatRT, con ~168 tok/s end-to-end para 512 tokens de entrada y ~40 tok/s para 4 096.
- El segundo shard contiene la tabla de embeddings IQ4_NL y es obligatorio incluso en modo solo texto; es requisito operativo no obviarlo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B/3B (según nombre; 56,38B en metadatos del derivado) | no disponible | no disponible | HF oficial | Sin abliterar y sin ajuste japonés |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF | igual que base | no disponible | no disponible | GGUF | Solo abliteración, sin ajuste japonés mbdd |
| unsloth/Qwen4-35B-A3B-GGUF (UD-Q4_K_XL) | igual que base | no disponible | no disponible | GGUF | Cuantización sin abliteración ni japonés |
| Este modelo | ~35B/3B, MoE multimodal | 81 920 tokens configurados | Apache-2.0 | Este repo (1265 descargas, 2 likes) | Abliteración + japonés + proyector vision |

La comparación con modelos de otras familias de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias
- La abliteración elimina mecanismos de rechazo de manera deliberada: aumenta el riesgo de contenido sensible o inapropiado para usos comerciales frente a un modelo alineado.
- El ajuste japonés se realizó con vocabulario y hiperparámetros propios y el autor no documenta tamaño de dataset ni proceso de evaluación externo; la calidad fuera de japonés/inglés no es extrapolable.
- Riesgo de alucinación inherente a los LLM; las pruebas del autor muestran 5/9 en OCR y una respuesta incompleta (titular de 41 caracteres) en una petición de artículo, lo que indica fallos en tareas largas o difíciles.
- En el benchmark de throughput, prácticamente todos los tokens generados fueron de razonamiento (12 288 de 12 288 y 8 177 de 8 192); el coste real en tokens es considerablemente mayor con `reasoning-effort xhigh`.
- La discrepancia entre el nombre (35B-A3B) y los metadatos del Hub (56,38B) debe considerarse al planificar memoria y no está aclarada.
- El segundo shard es obligatorio aunque no se use la visión; omitirlo rompe la inferencia.
- La model card se corta en la descripción de la abliteración ("attention or S..."), por lo que el alcance exacto de los 87 tensores modificados no se detalla por completo.
- Licencia Apache-2.0 en el repositorio, pero los modelos base tienen licencias no especificadas en esta información; hay que verificar las condiciones del modelo original Qwen4 antes de uso comercial.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/rariruluis/Qwen4-35B-A3B-Abliterated-JP-UD-Q4_K_XL
- Model card en japonés: https://huggingface.co/rariruluis/Qwen4-35B-A3B-Abliterated-JP-unsloth-dynamic-v3.5-UD-Q4_K_XL/blob/main/README_ja.md
- Directorio de shards GGUF: https://huggingface.co/rariruluis/Qwen4-35B-A3B-Abliterated-JP-unsloth-dynamic-v3.5-UD-Q4_K_XL/tree/main/UD-Q4_K_XL
- Proyector visual: https://huggingface.co/rariruluis/Qwen4-35B-A3B-Abliterated-JP-unsloth-dynamic-v3.5-UD-Q4_K_XL/resolve/main/mmproj-F16.gguf
- Checksums: https://huggingface.co/rariruluis/Qwen4-35B-A3B-Abliterated-JP-unsloth-dynamic-v3.5-UD-Q4_K_XL/blob/main/SHA256SUMS
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/b068eeccbecff93347583944ec4d42bca763b8ce/UD-Q4_K_XL
- Parche de Huihui: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF/tree/cd4a6a66a2fa23be677e1fca1a415361aa894ecb/patch-unsloth
- Método en japonés de Aikimi: https://note.com/aikimi/n/n41d67a9760a5
- llama.cpp b13759: https://github.com/ggml-org/llama.cpp/releases/tag/b13759
- PR de 1CatRT con corrección Qwen4 PLE / NextN: https://github.com/1CatAI/1CatRT/pull/2413
- Datasets: https://huggingface.co/datasets/CohereForAI/aya_dataset, https://huggingface.co/datasets/OpenAssistant/oasst1, https://huggingface.co/datasets/SkelterLabsInc/JaQuAD, https://huggingface.co/datasets/kunishou/databricks-dolly-15k-ja
