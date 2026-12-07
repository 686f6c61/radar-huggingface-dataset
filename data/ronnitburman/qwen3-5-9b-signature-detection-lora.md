# ronnitburman/qwen3.5-9b-signature-detection-lora

## Resumen

El modelo `ronnitburman/qwen3.5-9b-signature-detection-lora` es un adaptador LoRA desarrollado por TextLayer Labs (publicado bajo el usuario de Hugging Face ronnitburman) que convierte al modelo multimodal Qwen/Qwen3.5-9B en un clasificador de decision especializado para paginas escaneadas: determina si una pagina contiene una firma manuscrita y, en caso afirmativo, devuelve su caja delimitadora. La salida es un JSON fijo con un booleano `signed` y un `bbox_2d` normalizado en el rango 0-1000. El adaptador no modifica el modelo base: se aplica sobre el tower de lenguaje, dejando congelado el tower de vision.

El problema que resuelve es concreto y acotado: la deteccion de presencia y localizacion de firmas en documentos escaneados historicos, un paso previo habitual en pipelines de digitalizacion, clasificacion documental y extraccion de metadatos legales. Frente a un modelo base sin adaptador, el LoRA mejora la precision balanceada de presencia de 0,938 a 0,982 y la tasa de cajas correctas de 61,1% a 95,6% sobre el split de test de 419 paginas del dataset tech4humans/signature-detection. Es relevante porque demuestra que un adaptador pequeno (43,3 M parametros entrenables) sobre un VLM de 9B puede resolver una tarea de grounding documental con calidad casi de produccion, ejecutable en un Apple M5 Pro en unos 3 segundos por pagina.

El adaptador se publica con licencia Apache 2.0, en formato PEFT/safetensors para transformers y en formato mlx-vlm para Mac. No es un modelo de verificacion de firmas: solo indica si la pagina esta firmada y donde, no si la firma es autentica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-9B, modelo multimodal image-text-to-text con tower de vision congelado y tower de lenguaje con adaptadores en atencion, linear-attention y proyecciones MLP |
| Parametros totales | No disponible para el adaptador (43,3 M parametros entrenables); el modelo base Qwen3.5-9B tiene 9B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base en bf16 para MLX) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) y mlx-vlm (carpeta `mlx/`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre las proyecciones de atencion, linear-attention y MLP del tower de lenguaje de Qwen3.5-9B, con el tower de vision congelado. Esto da 43,3 M parametros entrenables sobre un modelo base de 9B. La tarea se formula como grounding visual: la entrada es una pagina redimensionada a 640x640 mas un prompt fijo en ingles, y la salida es un JSON con `{"signed": true|false, "bbox_2d": [x1, y1, x2, y2] | null}` con coordenadas normalizadas 0-1000.

El entrenamiento uso 3.637 paginas: el split de train de tech4humans/signature-detection (1.980 paginas, unas 396 fuentes aumentadas cinco veces cada una) mas 1.657 paginas de SignverOD, tras eliminar paginas de SignverOD que eran casi copias de test o validacion. Del total, 438 eran paginas sin firma. Se entrenaron 2 epocas (7.274 pasos con batch 1 y acumulacion de 8), optimizador AdamW con learning rate 1e-4, schedule coseno y perdida solo sobre los tokens de respuesta. El checkpoint publicado es el paso 3.000, elegido sobre el split de validacion antes de usar el de test. El entrenamiento se hizo con mlx-vlm 0.8.0 en un Apple M5 Pro en unas 7 horas.

## Capacidades

- Deteccion de presencia de firma manuscrita en paginas escaneadas, devolviendo un booleano `signed`.
- Localizacion de la firma mediante una caja delimitadora `bbox_2d` normalizada 0-1000 sobre la pagina.
- Salida estructurada en JSON fijo, apta para consumo programatico directo.
- Grounding visual sobre documentos escaneados (image-text-to-text).
- Discriminacion entre firmas manuscritas y otros elementos grafematicos: notas manuscritas, nombres de archivo, fechas, nombres impresos, marcas `/s/` mecanografiadas, sellos, logotipos y encabezados caligraficos no cuentan como firma.
- Tratamiento de iniciales usadas como sign-off como firma valida, segun la regla de etiquetado del dataset.
- No soporta tool calling, agentes ni multi-step reasoning de forma nativa; su uso previsto es una unica llamada de decision por pagina.
- Capacidades multilingues: no disponibles.
- Modo thinking: el adaptador se entreno con thinking desactivado en el chat template y debe usarse con `enable_thinking=False`.

## Casos de uso

- Digitalizacion de archivos historicos: procesar lotes de escaneos de documentos legales y de negocio de los anos 80 y 90 para separar paginas firmadas de no firmadas antes de la indexacion. El adaptador esta entrenado precisamente sobre escaneos de esa epoca (linaje Tobacco800) y devuelve JSON consumible por un pipeline.
- Clasificacion documental en gestion documental: enrutar paginas firmadas a un flujo de validacion legal y las no firmadas a un flujo de revision, usando la precision balanceada de 0,982 como filtro de primera pasada.
- Extraccion de metadatos legales: registrar en una base de datos si un contrato o pagina de expediente contiene firma y en que region de la pagina se encuentra, para posteriormente recortar la zona y aplicarle OCR o verificacion adicional.
- Preprocesado para verificacion de firmas: usar el adaptador como etapa de deteccion y localizacion previa a un modelo de verificacion de autenticidad, recortando la caja devuelta para alimentar el verificador.
- Auditoria de expedientes: sobre 239 paginas sin firma de DocLayNet el adaptador no marco ninguna como firmada, lo que lo hace util para descartar falsos positivos en revisiones masivas de colecciones heterogeneas.
- Despliegue en estacion de trabajo Mac: con mlx-vlm y el modelo base en bf16, procesa una pagina cada 3 segundos en un Apple M5 Pro con unos 18 GB de memoria, adecuado para procesamiento local de lotes pequenos o medianos sin GPU dedicada.
- Integracion en pipelines de transformers + PEFT: el ejemplo de la model card permite cargar el adaptador sobre el base en bf16 con `device_map="auto"` y ejecutar inferencia determinista con `do_sample=False` y `max_new_tokens=160`.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test de 419 paginas de tech4humans/signature-detection (383 firmadas, 36 sin firma), paginas a 640x640. Una caja cuenta como correcta si cada uno de sus cuatro bordes esta dentro del 5% del ancho o alto de la pagina respecto a una firma etiquetada.

| Medida | Este adaptador | Mismo base sin adaptador |
|---|---|---|
| Precision balanceada de presencia | 0,982 | 0,938 |
| Paginas sin firma marcadas como firmadas | 1 / 36 | 4 / 36 |
| Cajas correctas (una caja por pagina firmada) | 95,6% | 61,1% |

Resultados adicionales de generalizacion:

| Conjunto | Resultado |
|---|---|
| 239 paginas sin firma de DocLayNet | Ninguna marcada como firmada |
| 642 paginas firmadas de SignverOD no vistas en entrenamiento | 642 encontradas; 90,8% de cajas dentro del 5% |
| Paginas de test con multiples firmas | Cajas correctas en 86,7% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita para GPU; el adaptador anade solo 43,3 M parametros sobre el base de 9B, por lo que el requisito dominante es el del modelo base en bf16.
- En Mac: unos 18 GB de memoria en bf16 con mlx-vlm 0.8.0; aproximadamente 3 segundos por pagina en un Apple M5 Pro.
- GPU recomendadas: no disponibles en la informacion proporcionada; al ser un modelo de 9B en bf16, requiere GPU con memoria suficiente para el base completo, aunque no se especifican modelos concretos.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: transformers + PEFT (probado con transformers 5.24 y peft 0.22) y mlx-vlm 0.8.0 en Mac. vLLM con soporte LoRA sobre las capas de linear-attention de Qwen3.5 no esta probado; si el servidor rechaza el adaptador, hay que fusionarlo en el base.
- Latencia y throughput: unos 3 segundos por pagina en Apple M5 Pro; no hay datos de throughput en GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de adaptadores comparables en la informacion proporcionada. La unica comparacion disponible es contra el mismo modelo base sin adaptador, recogida en la tabla de benchmarks.

| Modelo | Parametros | Contexto | Presencia (bal. acc.) | Cajas correctas | Licencia |
|---|---|---|---|---|---|
| Este adaptador (LoRA sobre Qwen3.5-9B) | 43,3 M entrenables sobre 9B | No disponible | 0,982 | 95,6% | Apache 2.0 |
| Qwen3.5-9B sin adaptador | 9B | No disponible | 0,938 | 61,1% | No disponible en la informacion |

## Limitaciones y advertencias

- Conjunto de test sin firma muy pequeno: solo 36 paginas sin firma; un error en 36 tiene un intervalo de confianza del 95% que llega hasta aproximadamente el 8%.
- Los errores restantes son escritura manual que no es una firma: notas que terminan con un nombre garabateado, notas de enrutamiento, iniciales al margen. La regla de etiquetado cuenta las iniciales usadas como sign-off como firma y el resto de escritura manual como no firma.
- Una sola caja por pagina: en paginas con varias firmas devuelve una; las cajas fueron correctas en el 86,7% de las paginas de test con multiples firmas.
- Datos de entrenamiento estrechos: mayoritariamente escaneos de documentos de negocio y legales de los anos 80 y 90 (linaje Tobacco800) mas SignverOD. Sin probar en formularios, recibos, cheques, fotografias ni escrituras no latinas.
- No es verificacion de firmas: indica si la pagina esta firmada, no si la firma es genuina.
- Datos personales: los conjuntos de entrenamiento son publicos pero contienen escaneos de firmas de personas reales; el adaptador no almacena imagenes.
- Prompt fijo: el adaptador se entreno con un prompt concreto en ingles; otras formulaciones no estan probadas.
- Decodificacion: usar decodificacion greedy, hasta 160 tokens nuevos y thinking desactivado en el chat template.
- Configuracion de generacion: el repo base no incluye generation config, por lo que hay que pasar `eos_token_id` explicitamente o la generacion continua mas alla de la respuesta hacia un nuevo turno.
- vLLM: el soporte LoRA sobre las capas de linear-attention de Qwen3.5 no esta probado; fusionar el adaptador en el base si el servidor lo rechaza.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben considerarse las implicaciones de privacidad de procesar firmas de personas reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronnitburman/qwen3.5-9b-signature-detection-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset tech4humans/signature-detection: https://huggingface.co/datasets/tech4humans/signature-detection
- Dataset SignverOD: https://huggingface.co/datasets/ondrs/signverod
- Modelo base en formato MLX: mlx-community/Qwen3.5-9B-MLX-bf16 (referenciado en la model card)
- Libreria mlx-vlm: referenciada en la model card (version 0.8.0)
- Libreria PEFT: referenciada en la model card (version 0.22)
- Transformers: referenciado en la model card (version 5.24)
