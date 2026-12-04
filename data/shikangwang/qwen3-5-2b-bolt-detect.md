# ShikangWang/Qwen3.5-2B-bolt-detect

## Resumen

Qwen3.5-2B-bolt-detect es un modelo de vision-lenguaje especializado en deteccion de objetos de una sola categoria, concretamente tornillos (bolts), en fotografias de inspeccion industrial. Lo desarrolla ShikangWang como un fine-tuning del modelo base Qwen/Qwen3.5-2B, al que se le aplico un LoRA (r=16, all-linear) que posteriormente se fusiono en los pesos completos, de modo que el repositorio distribuido no requiere adaptadores adicionales. El modelo resuelve el problema del grounding visual de un unico tipo de objeto: recibe una imagen RGB junto con un prompt fijo en chino y devuelve las coordenadas de las cajas delimitadoras de cada tornillo detectado.

La relevancia de este modelo radica en su enfoque practico para tareas de inspeccion industrial automatizada, donde la deteccion fiable de elementos de fijacion es un paso previo a tareas de mantenimiento, control de calidad o inventario. Con 2.213.241.664 parametros (2,21B) en precision bf16 y un unico archivo safetensors de 4,43 GB, el modelo es lo suficientemente ligero para desplegarse en infraestructura modesta, y su licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

El modelo forma parte de la familia Qwen3.5 y hereda su arquitectura transformer multimodal con 24 capas. La especializacion es estrecha: no es un modelo de proposito general, sino un detector de un solo concepto entrenado sobre un conjunto de datos pequeno y muy especifico de fotografias de campo industrial, lo que condiciona tanto su rendimiento excelente en ese dominio como sus limitaciones fuera de el.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3_5ForConditionalGeneration), 24 capas |
| Parametros totales | 2.213.241.664 (2,21B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de vLLM usa max_model_len=4096) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; el autor no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (un unico archivo model.safetensors, bf16) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5-2B, un transformer multimodal de 24 capas que procesa entradas de imagen y texto y genera texto autoregresivamente. Sobre esta base se aplico un fine-tuning con LoRA de rango 16 sobre todas las capas lineales (all-linear), que posteriormente se fusiono en los pesos completos para producir un checkpoint unico cargable directamente con transformers o vLLM sin necesidad de adaptadores. La tarea aprendida es grounding visual de una sola clase: dado un prompt fijo en chino ("找到图像中所有的螺栓", es decir, "encuentra todos los tornillos de la imagen"), el modelo emite pares de coordenadas normalizadas en el rango 0-1000 que representan las esquinas superior izquierda e inferior derecha de cada caja.

El entrenamiento se realizo sobre un conjunto de datos propio de imagenes industriales: 1192 fotografias originales con 2636 instancias anotadas, que tras un proceso de deduplicacion por hash perceptual se redujeron a 1002 muestras positivas. El conjunto de entrenamiento final combino 802 imagenes positivas con 250 negativas, y el de validacion 200 imagenes positivas con 464 cajas anotadas. Las negativas se generaron mediante recortes geometricos con IoU inferior a 0,02 respecto a cualquier caja anotada, con el objetivo de suprimir falsos positivos. Los datos cubren escenarios como inspeccion endoscopica de fosos de maquinaria, inspeccion robotizada y fotografias de planos, con imagenes tipicamente de 2560x1440 y un tamano mediano de objeto de aproximadamente 252 px. No se documenta el uso de RLHF ni DPO; el ajuste es puramente supervisado sobre pares imagen-respuesta.

## Capacidades

- Deteccion de tornillos en imagenes industriales: devuelve cajas delimitadoras en coordenadas normalizadas 0-1000, con pares ordenados (superior izquierda, inferior derecha).
- Grounding visual de una sola categoria: la clase esta fijada a "tornillo" y no admite otras categorias ni prompts abiertos.
- Manejo de imagenes sin objetivo: el modelo devuelve cadena vacia o "none" cuando no detecta tornillos, comportamiento reforzado por las 250 muestras negativas de entrenamiento.
- Capacidad multimodal imagen-texto heredada de Qwen3.5-2B: procesa una imagen RGB junto con el prompt de texto fijo.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo esta especializado en una unica tarea de percepcion.
- Modo thinking: el ejemplo de uso desactiva explicitamente el modo thinking (enable_thinking=False), lo que sugiere que la base lo soporta pero el fine-tuning no lo aprovecha.
- Capacidades multilingues: limitadas a chino e ingles segun los metadatos; el prompt de entrenamiento es en chino.

## Casos de uso

- Inspeccion de calidad en linea de produccion: el modelo se integra en un pipeline de vision que captura imagenes de piezas ensambladas y verifica la presencia y posicion de tornillos; su F1 de 0,978 en el dominio de validacion lo hace adecuado para precribado automatico antes de la revision humana.
- Mantenimiento predictivo en planta industrial: a partir de fotografias de inspeccion robotizada o endoscopica de fosos de maquinaria, el modelo localiza tornillos para que un sistema posterior evalue corrosion, aflojamiento o ausencia de elementos de fijacion.
- Inventario y conteo de fijaciones: dado que devuelve todas las cajas de una imagen, puede usarse para contar tornillos en fotografias de almacen o de conjuntos desmontados, con postprocesado de deduplicacion por IoU.
- Digitalizacion de planos y documentacion tecnica: sobre fotografias de planos con simbolos de tornillos, el modelo extrae las posiciones para reconstruir listas de materiales o verificar el montaje respecto al plano.
- Asistencia a operarios mediante realidad aumentada: el modelo puede ejecutarse en un servidor ligero y devolver coordenadas que una aplicacion de AR superpone sobre la imagen de camara para guiar al operario hacia los tornillos que debe revisar o apretar.
- Generacion de datasets de deteccion: las cajas predichas pueden servir como preanotaciones para acelerar el etiquetado de nuevas imagenes industriales, con revision humana posterior, aprovechando la alta precision (0,983) observada en validacion.
- Control de montaje en robotica: integrado en la logica de un brazo robotico, el modelo proporciona las coordenadas de los tornillos para tareas de atornillado automatizado, siempre que la escena coincida con las condiciones de entrenamiento.

## Benchmarks y rendimiento

Los unicos datos publicados son los de validacion del propio autor (200 imagenes positivas, 464 cajas, IoU 0,5, emparejamiento greedy estilo COCO):

| Metrica | Valor |
|---|---|
| Precision | 0,983 |
| Recall | 0,974 |
| F1 | 0,978 |
| Cajas predichas / cajas ground truth | 460 / 464 |
| Falsos positivos en 250 imagenes sin objetivo | 0 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, RefCOCO, etc.) en la informacion disponible. Los datos anteriores corresponden exclusivamente al conjunto de validacion del dominio de entrenamiento y no deben interpretarse como rendimiento generalizable.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4,5-5 GB solo para los pesos, mas el overhead del procesador de vision y la cache KV; en la practica, unos 6-8 GB para una imagen y 256 tokens de salida.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue en produccion con vLLM; tambien funciona en RTX 4090, RTX 3090 y GPUs con 8 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 3070 y superiores). En GPUs con menos memoria seria necesario cuantizar, aunque el autor no publica versiones cuantizadas.
- Opciones de despliegue: vLLM (recomendado por el autor por su mayor throughput, con limit_mm_per_prompt={"image": 1} y max_model_len=4096), transformers con AutoModelForImageTextToText y trust_remote_code=True. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor no publica mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-bolt-detect | 2,21B | No disponible | Grounding de una clase (tornillos) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2,21B | No disponible | Vision-lenguaje general | Apache-2.0 | Hugging Face |
| YOLO-series (p. ej. YOLOv8/v11) | 3-70M tipico | No aplica | Deteccion de objetos multi-clase | AGPL-3.0 / comercial | Ultralytics |
| Grounding DINO | ~170M-900M | No aplica | Open-set detection con prompt de texto | Apache-2.0 | GitHub / HF |

Frente al Qwen3.5-2B base, este fine-tuning sacrifica generalidad a cambio de una precision muy alta en una unica categoria. Frente a detectores clasicos como YOLO, el modelo es mucho mas pesado y lento, pero ofrece un paradigma de prompt en lenguaje natural y no requiere entrenamiento especifico por clase si se dispone de datos de grounding. Frente a Grounding DINO, el modelo integra la comprension del lenguaje y la deteccion en un unico transformer generativo, aunque su ventana de contexto y su especializacion son mucho mas limitadas. No se dispone de comparaciones directas de rendimiento entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Monocategoria estricta: solo detecta tornillos; no distingue modelo, especificacion ni material, y trata cabezas y tuercas como la misma clase.
- Criterio de caja fijado en entrenamiento: las anotaciones incluyen la cabeza o tuerca pero excluyen la varilla roscada sobresaliente; detectar esa parte requeriria reanotar y reentrenar.
- Objetos pequenos: la imagen se reescala a aproximadamente 1,6 megapixeles (una imagen de 4096x3072 se procesa a unos 1458x1093), por lo que la recall cae de forma notable con objetos de lado inferior a 20 px; en escenas densas conviene inferencia por teselas y fusion posterior.
- Cajas duplicadas: en objetivos muy solapados puede emitir dos cajas proximas; se recomienda postprocesado de deduplicacion por IoU.
- Deriva de dominio: los datos de entrenamiento provienen de un conjunto fijo de escenarios industriales; ante nuevas condiciones de iluminacion, angulos o tipos de pieza, el autor recomienda validar con 30-50 imagenes antes de desplegar y reanotar si es necesario.
- Riesgo de alucinacion: como modelo generativo, puede producir coordenadas plausibles pero incorrectas en imagenes fuera de distribucion; no debe usarse como unico mecanismo de decision en entornos criticos.
- Idiomas: el prompt de entrenamiento es en chino; el uso en castellano u otros idiomas no esta validado y probablemente degrade el rendimiento.
- Licencia: Apache-2.0 permite uso comercial, pero se hereda del modelo base Qwen3.5-2B; conviene revisar las condiciones de dicho modelo base.
- Sin datos de sesgo: el autor no documenta evaluaciones de sesgo ni de robustez fuera del conjunto de validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShikangWang/Qwen3.5-2B-bolt-detect
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio vLLM (despliegue recomendado): https://github.com/vllm-project/vllm
- Documentacion de transformers para modelos imagen-texto: https://huggingface.co/docs/transformers
- Espejo de Hugging Face para descarga acelerada: https://hf-mirror.com
