# ProtonKicker/pascal-mini-ocr

## Resumen

Pascal Mini OCR es un modelo experimental de reconocimiento optico de caracteres (OCR) construido sobre el modelo base aspaslabs/pascal-mini-base, un LM recurrente de tipo MoE de 1.1B de parametros. Lo desarrolla el usuario ProtonKicker y se distribuye en Hugging Face como un build cuantizado (Q4 group-int4) con adaptadores LoRA integrados en los pesos. Su tarea principal es transcribir una linea de texto a partir de una imagen recortada (crop -> transcripcion).

La propuesta tecnica mas destacable es el uso de un transformer "looped" o recurrente: el nucleo del decodificador se ejecuta varias veces (`num_loops > 1`) para que el modelo vuelva a leer los tokens de imagen y corrija sus propias lecturas erroneas. La model card demuestra con datos que el bucle es determinante: sin recurrencia (loop=1) el CER medio es 2.462 y con 5 pasadas baja a 0.455, una reduccion relativa del 81,5 %. El resultado mas bajo se obtiene con 5 bucles, que es el valor por defecto desplegado.

El proyecto es relevante para desarrolladores e investigadores de document AI que quieran evaluar arquitecturas recurrentes/MoE aplicadas a OCR, con un runtime PyTorch y un servidor FastAPI incluidos en el propio repositorio. El modelo solo soporta ingles y su licencia no esta especificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `aspas_rlm_v11` (clean-room): 2 bloques prelude + 4 bloques recurrentes + 2 coda; MoE top-2-de-34 + experto compartido; GQA con RoPE GPT-J (theta=500k); RMSNorm; head con embeddings atados; torre de vision SigLIP-B congelada (patch 16, 224x224 -> 49 tokens de imagen) + `VisionProjector` MLP |
| Parametros totales | 1,1B (modelo base aspaslabs/pascal-mini-base) |
| Parametros activos | no disponible (MoE top-2-de-34 + experto compartido; numero de parametros activos no indicado) |
| Longitud de contexto | no disponible (49 tokens de imagen por crop; longitud de secuencia de texto no indicada) |
| Tipos de cuantizacion | Q4 group-int4 (group=32), con LoRA de rango 16/32 integrado en los pesos |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model_q4.safetensors`) + `projector.pt` + `tokenizer.json`; library_name: custom |

## Arquitectura y entrenamiento

La arquitectura `aspas_rlm_v11` es un transformer recurrente ("looped") de dos niveles: un prelude de 2 bloques, un nucleo recurrente de 4 bloques y un coda de 2 bloques. La recurrencia se define como `u^r = h^(r-1) + alpha[r]·h0 + loop_embed[r]`, con routers entrenables independientes por pasada. El nucleo usa un MoE con top-2-de-34 expertos enrutados mas un experto compartido, atencion GQA con GPT-J RoPE (theta=500k), normalizacion RMSNorm y una head con embeddings atados a la entrada. La torre de vision (SigLIP-B, congelada) convierte cualquier imagen de 224x224 en 49 tokens de imagen que pasan por un MLP `VisionProjector` hacia el decodificador.

Un detalle central es la mascara `img_only`: los tokens de texto generados solo pueden atender a los tokens de imagen, sin auto-atención de texto ni copia del propio texto, de modo que cada caracter emitido debe leerse realmente de la imagen. La cuantizacion es Q4 group-int4 (group=32), y el checkpoint final combina los pesos cuantizados con un LoRA de rango 16/32 ya fusionado en `model_q4.safetensors`. La model card no proporciona datos sobre el volumen de tokens de entrenamiento, la composicion del dataset (salvo que se evalua con el conjunto OCRBench de 300 imagenes de linea en 6 tareas: Regular, Irregular, Non-Semantic, Digit, Artistic y Handwriting) ni sobre el uso de RLHF o DPO. Tampoco documenta innovaciones adicionales como decodificacion especulativa.

## Capacidades

- Transcripcion OCR de linea: lee una linea de texto a partir de una imagen recortada (crop -> transcripcion) en ingles.
- OCR robusto en seis tipos de tarea: Regular, Irregular, Non-Semantic, Digit, Artistic y Handwriting.
- Relectura iterativa mediante bucles de recurrencia: el decodificador revisa los tokens de imagen en cada pasada, lo que reduce los errores de lectura.
- Decodificacion con KV-cache y modo greedy en el runtime de referencia.
- Generacion de texto condicionada a imagen con mascara `img_only` (cada caracter se lee de la imagen).
- Capacidad de pipeline documental en el servidor FastAPI incluido: deteccion, orden de lectura, stitching de lineas, articulacion en parrafos y puntuacion de confianza.
- No soporta tool calling ni function calling (no documentado).
- No hay soporte documentado de agentes ni razonamiento multi-paso mas alla de la recurrencia del propio modelo.
- Multilingue: solo ingles.
- No hay vision generalista (solo OCR de linea) ni modalidades de audio.

## Casos de uso

- Digitalizacion de formularios e impresos: el servidor FastAPI del repo encadena deteccion de lineas, orden de lectura, stitching y puntuacion de confianza, por lo que sirve un flujo completo de captura de campos con OCR en ingles.
- Reconocimiento de texto en facturas y recibos impresos: la tarea Regular obtiene el mejor CER con el loop 6 (0,612) y con 5 bucles (0,644), lo que permite extraer conceptos e identificadores de cadenas de texto impresas.
- Lectura de texto en entornos artisticos y tipografias no estandar: el modelo baja a CER 0,386 en Artistic con 5 bucles, util en folletos o carteles que no siguen tipografia corporativa.
- OCR de manuscritos y letra a mano en formularios: Handwriting alcanza CER 0,408 con 5 bucles, aunque el pico ocurre con 3 (0,399), por lo que se optaria por preajustar `num_loops_override` segun el tipo de documento.
- Evaluacion de investigacion en arquitecturas recurrentes/MoE para OCR: el repo incluye el runtime completo (`runtime/pascal_runtime.py`, `pascal_quant.py`, `pascal_tok.py`, `pascal_ocr.py` y los JSON de evaluacion), lo que permite reproducir la matriz de loops y comparar con arquitecturas no recurrentes.
- Extraccion de digitos en tablas y series numericas: la tarea Digit obtiene CER 0,668 con 5 bucles; util en capturas de tablas escaneadas siempre que el preprocesado aisle cada linea.
- Despliegue en entornos con GPU modesta: el peso cuantizado en Q4 (0,8 GB de repo) permite ejecutar el OCR en equipos de escritorio o en un microservicio FastAPI junto a la aplicacion de captura.
- Clasificacion o filtrado de calidad de captura: la puntuacion de confianza y el CER pueden usarse como umbral para re-enviar una imagen a re-captura en lugar de aceptar una lectura dudosa.

## Benchmarks y rendimiento

Resultados de la model card sobre OCRBench (300 imagenes de linea, 6 tareas) con el modelo `phase3_hi3`, decodificacion greedy, mismos pesos, mascara y vocabulario en todas las filas. El valor `loop = 1` significa ausencia de recurrencia (el modelo nunca relee la imagen). Se mide CER (cuanto menor, mejor).

| Configuracion de loop (`num_loops_override`) | Regular | Irregular | Non-Semantic | Digit | Artistic | Handwriting | CER medio |
|---|---|---|---|---|---|---|---|
| 1 (sin bucle) | 1,109 | 1,078 | 2,434 | 5,427 | 1,660 | 3,067 | 2,462 |
| 2 | 0,774 | 0,538 | 0,496 | 1,191 | 0,546 | 0,473 | 0,670 |
| 3 | 0,912 | 0,408 | 0,371 | 0,827 | 0,432 | 0,399 | 0,559 |
| 4 | 0,651 | 0,332 | 0,332 | 0,899 | 0,399 | 0,400 | 0,502 |
| 5 (mejor) | 0,644 | 0,301 | 0,321 | 0,668 | 0,386 | 0,408 | 0,455 |
| 6 | 0,612 | 0,295 | 0,317 | 0,714 | 0,381 | 0,447 | 0,461 |

Lectura: sin bucle el modelo esta esencialmente roto (CER medio 2,462); a partir de 2 pasadas los resultados mejoran monotonamente hasta el loop 5 (CER 0,455, reduccion relativa del 81,5 % frente a loop 1). El loop 6 es una regresion marginal (CER 0,461): algunas tareas (Regular, Non-Semantic, Irregular, Artistic) mejoran ligeramente, pero Digit (peor en 5) y Handwriting (peor en 3) retroceden. Los picos por tarea son: Regular 6, Non-Semantic 6, Irregular 6, Artistic 6, Digit 5, Handwriting 3. No hay datos de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El modelo es de 1,1B de parametros y el artefacto cuantizado ocupa 0,8 GB en el repositorio, por lo que cabe con holgura en GPUs de consumo.
- VRAM estimada: no disponible de forma explicita; por la cuantizacion Q4 (group=32) y el tamano de repo (0,8 GB), se situa holgadamente en el rango de pocos GB, aunque la model card no publica una cifra.
- GPU recomendadas: no se indica ninguna en la informacion disponible. Por tamano, puede ejecutarse en GPUs consumer (por ejemplo, series RTX 20xx en adelante con al menos unos pocos GB de VRAM) y tambien en A100, H100 o L4 para despliegue en servidor.
- Opciones de despliegue: el repo aporta runtime PyTorch propio (`pascal_ocr_predict.py` como CLI: `python3 pascal_ocr_predict.py img.png`) y un servidor FastAPI (`pascal_ocr_server.py`). No hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI, porque la arquitectura es custom (`library_name: custom`).
- Dependencias: `torch`, `safetensors`, `transformers` (para SigLIP), `pillow`, `numpy`, `tokenizers`.
- Latencia y throughput: no disponible. El decodificador usa KV-cache y cada generacion ejecuta `num_loops` pasadas por token, por lo que el coste computacional escala con el numero de bucles; el valor por defecto es 5.

## Comparativa con modelos similares

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible. El propio modelo se compara consigo mismo sin bucle (loop=1) y con bucle (loops 2-6), sin ofrecer tablas frente a alternativas externas.

| Modelo | Parametros | Contexto | CER medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProtonKicker/pascal-mini-ocr | 1,1B (MoE) | no disponible | 0,455 (loop 5, OCRBench propio) | no disponible | Hugging Face (0 descargas, 0 likes) |
| aspaslabs/pascal-mini-base | 1,1B (MoE) | no disponible | no evaluado para OCR | no disponible | Hugging Face; modelo base |
| Otros modelos OCR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: sin licencia explicita no se puede confirmar el uso comercial en produccion; conviene consultar con el autor antes de integrarlo en un producto.
- Solo ingles: no soporta documentos ni lineas en castellano u otros idiomas.
- Modelo experimental: la model card lo describe como clean-room y experimental; no hay garantias de soporte ni mantenimiento, y no publica datos de entrenamiento, sesgos ni comportamiento fuera de dominio.
- Dependencia del bucle: sin recurrencia (loop=1) el modelo es inutil (CER 2,462). El coste de inferencia crece con cada pasada; el loop 6 empeora ligeramente respecto al 5, y la cifra optima varia por tarea (Digit 5, Handwriting 3).
- Riesgo de alucinacion de caracteres: aunque la mascara `img_only` impide copiar el texto generado, el modelo puede emitir caracteres plausibles que no estan en la imagen, especialmente en tipografias artisticas y manuscritas (CER 0,386-0,408).
- Resolucion de entrada fija: la torre SigLIP trabaja a 224x224 con patch 16, por lo que las lineas muy largas o con letra muy pequena requieren recorte y preprocesado externos.
- Volumen de uso nulo: 0 descargas y 0 likes en Hugging Face, sin comunidad que haya validado el punto de funcionamiento.
- Implementacion custom: no es compatible con los cargadores estandar de librerias como vLLM o llama.cpp y exige clonar el repositorio para ejecutar el runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProtonKicker/pascal-mini-ocr
- Modelo base: https://huggingface.co/aspaslabs/pascal-mini-base
- Evaluacion OCR completa (`evals/realbench_ocr_phase3_hi3_all.json`): evals/realbench_ocr_phase3_hi3_all.json (ruta dentro del repo)
- Matriz sintetica de loops (`evals/loop_ocr_matrix.json`): evals/loop_ocr_matrix.json (ruta dentro del repo)
- Runtime PyTorch y servidor FastAPI: carpeta `runtime/` del repositorio (archivos `pascal_runtime.py`, `pascal_quant.py`, `pascal_tok.py`, `pascal_lora.py`, `pascal_ocr.py`, `pascal_ocr_predict.py`, `pascal_ocr_server.py`)
