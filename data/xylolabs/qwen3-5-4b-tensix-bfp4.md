# Xylolabs/Qwen3.5-4B-Tensix-BFP4

## Resumen

Qwen3.5-4B-Tensix-BFP4 es una cuantizacion del modelo multimodal Qwen3.5-4B de Qwen Team, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base resuelve tareas de generacion de texto, razonamiento y comprension de imagen y texto, y esta cuantizado en formato block floating point (bfloat4_b y bfloat8_b) para ejecutarse de forma nativa sobre el stack tt-metal / ttnn / tt-forge.

La relevancia de esta publicacion radica en que traslada un modelo de ~5.300 millones de parametros al ecosistema de aceleradores Tensix, un hardware alternativo a las GPU convencionales. El repositorio incluye dos carpetas de formato (bfp4 y bfp8) con pesos empaquetados de 3,281 GB y 5,065 GB respectivamente, junto con scripts de empaquetado y verificacion.

La ficha se centra en la version cuantizada; los datos sobre idiomas, contexto y capacidades del modelo base no estan detallados en la informacion proporcionada y se marcan como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la arquitectura del modelo base Qwen3.5-4B; incluye modulos de atencion, DeltaNet y MLP) |
| Parametros totales | 5.295.564.288 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) en atencion, DeltaNet y MLP; resto en bf16/float32 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos de cuantizacion en quant4.json e indice de shards) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal de Qwen Team orientado a agentes multimodales nativos. La cuantizacion de Xylolabs aplica block floating point de 4 y 8 bits a las capas de atencion, DeltaNet y MLP, manteniendo el resto de pesos en bf16 o float32. Los pesos se empaquetan en un formato compatible con ttnn (layout TILE, memoria DRAM) para su ejecucion en NPU Tensix.

No se detallan en la informacion proporcionada los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) ni innovaciones de decodificacion. La model card si documenta el proceso de cuantizacion: la calidad se mide mediante divergencia KL (media) frente a BF16 sobre 16.312 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat. El limite de calidad fijado es 1,5 veces la KL media de la referencia Q4_K_M.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredadas del modelo base Qwen3.5-4B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), segun la etiqueta del repositorio.
- Soporte de plantilla de chat mediante apply_chat_template del tokenizador.
- Ejecucion en NPU Tensix mediante ttnn, con conversion de tensores a bfloat4_b o bfloat8_b y verificacion de round-trip.
- Capacidades de tool calling, agentes, matematicas o thinking mode: no disponibles en la informacion proporcionada.
- Cobertura multilingue: no disponible; la evaluacion de cuantizacion incluye ingles y coreano.

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar el modelo en NPU Wormhole o Blackhole usando tt-metal y ttnn, aprovechando el formato BFP4 o BFP8 segun el presupuesto de memoria y la tolerancia a perdida de calidad.
- Inferencia multimodal en el borde: al tratarse de un modelo image-text-to-text de ~5.300 millones de parametros, puede emplearse para describir imagenes o responder preguntas sobre contenido visual en entornos con aceleradores Tensix.
- Prototipado de pipelines de cuantizacion: usar los scripts pack_tensix.py y verify_grid.py para validar el empaquetado de matrices y comprobar la fidelidad del round-trip frente a los pesos originales.
- Evaluacion de calidad de cuantizacion: comparar la divergencia KL de BFP4 (0,04447) y BFP8 (0,00084) frente a BF16 para decidir que formato usar en produccion.
- Asistente conversacional de contexto medio: emplear la plantilla de chat y el tokenizador del modelo para conversaciones multi-turno, siempre que el contexto requerido encaje en la ventana del modelo base (no disponible).
- Investigacion en aceleradores alternativos: servir como referencia para estudiar el rendimiento de block floating point en NPU Tensix frente a cuantizaciones GGUF o GPTQ en GPU.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de divergencia KL de la cuantizacion:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| BFP4 (bfloat4_b) | 3,281 | 0,04447 |
| BFP8 (bfloat8_b) | 5,065 | 0,00084 |

La KL se calcula sobre 16.312 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent (Wormhole y Blackhole).
- Memoria: los pesos empaquetados ocupan 3,281 GB (BFP4) o 5,065 GB (BFP8); el repositorio completo ocupa 17,7 GB.
- GPU consumer: no aplica como destino principal; el modelo esta disenado para Tensix, aunque puede cargarse en transformers con dtype bfloat16 y device_map auto en hardware convencional para pruebas.
- Despliegue en Tensix: requiere compilar tt-metal v0.81.1 segun su INSTALLING.md y ejecutar la demo models/demos/blackhole/qwen36/demo/text_demo.py.
- Despliegue en GPU/CPU: posible via transformers (AutoModelForCausalLM) para inferencia de referencia; no se documentan opciones vLLM, llama.cpp u Ollama para estos pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-4B-Tensix-BFP4 | 5.295.564.288 | no disponible | safetensors BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | no disponible en la informacion | no disponible | safetensors bf16 | Apache 2.0 | Hugging Face |
| Cuantizaciones GGUF Q4_K_M (referencia de calidad) | no disponible | no disponible | GGUF | segun autor | no disponible |

La comparativa se limita al modelo base y a la referencia Q4_K_M citada en la model card; no se dispone de datos de rendimiento de tareas para comparar con alternativas.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,04447 frente a BF16, superior a la de BFP8 (0,00084); puede degradar la calidad en tareas sensibles.
- El modelo esta optimizado para NPU Tensix; su ejecucion en GPU o CPU mediante transformers es posible pero no es el objetivo del empaquetado.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma del modelo base en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y las notas del archivo NOTICE.
- Los scripts pack_tensix.py y verify_grid.py se distribuyen bajo la misma licencia Apache 2.0.
- El repositorio consolida anteriormente dos repos separados (BFP4 y BFP8); verificar la ruta de descarga correcta (bfp4/ o bfp8/).
- No se han publicado benchmarks de tareas, por lo que la idoneidad para produccion debe validarse con evaluaciones propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Benchmarks: BENCHMARKS.md en el repositorio del modelo
