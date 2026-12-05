# Xylolabs/GLM-4.6V-Flash-Tensix-BFP4-GateUp8

## Resumen

GLM-4.6V-Flash-Tensix-BFP4-GateUp8 es una cuantizacion del modelo multimodal zai-org/GLM-4.6V-Flash, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent mediante el stack tt-metal/ttnn y tt-forge. El modelo base pertenece a la familia GLM-4.6V de Zhipu AI (Z.ai), orientada a razonamiento multimodal con vision, y esta disenado para tareas image-text-to-text. Esta version no altera la arquitectura del modelo original: solo reduce la precision de determinados pesos para que encajen en el formato de bloque de coma flotante (block floating point) que consumen los aceleradores Tensix.

La relevancia de esta ficha es doble. Por un lado, ofrece una via para ejecutar un modelo vision-lenguaje de aproximadamente 10.290 millones de parametros en hardware de inferencia no-GPU, lo que interesa a quienes despliegan en entornos con NPU dedicadas. Por otro, documenta el proceso de cuantizacion BFP4/BFP8 y el empaquetado especifico para TT-NN, incluyendo la permutacion de las matrices de atencion q_proj y k_proj requerida por el layout de Tensix.

El repositorio ocupa 20,6 GB e incluye los pesos en formato safetensors dentro de la carpeta bfp4/, con una divergencia media de KL de 0,023789 frente a BF16, comparable a la de una cuantizacion Q4_K_M de llama.cpp (0,024092). La licencia declarada es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) basada en GLM-4.6V-Flash; pesos cuantizados en block floating point para Tensix |
| Parametros totales | 10.292.777.472 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (atencion y MLP down), bfloat8_b (MLP gate y up), bf16 en el resto |
| Idiomas soportados | zh, en |
| Licencia | MIT |
| Formato de pesos | safetensors (carpeta bfp4/), con ficheros auxiliares quant4.json, model.safetensors.index.json, pack_tensix.py y verify_grid.py |

## Arquitectura y entrenamiento

El modelo base GLM-4.6V-Flash es un transformer multimodal de la familia GLM-4.6V, que combina un codificador visual con un modelo de lenguaje para tareas image-text-to-text. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la model card del modelo original zai-org/GLM-4.6V-Flash y al paper citado (arXiv:2507.01006, "GLM-4.5V and GLM-4.1V-Thinking: Towards Versatile Multimodal Reasoning with Scalable Reinforcement Learning"). El titulo del paper sugiere un entrenamiento con aprendizaje por refuerzo escalable orientado a razonamiento multimodal, pero no se dispone de cifras concretas en la informacion proporcionada.

La innovacion tecnica de esta publicacion es la cuantizacion en block floating point para Tensix. Las matrices de atencion y la proyeccion down del MLP se almacenan en bfloat4_b, mientras que las proyecciones gate y up del MLP usan bfloat8_b; el resto de pesos permanece en bf16. La model card reporta una divergencia media de KL de 0,023789 sobre 16.248 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con plantilla de chat. Ademas, se especifica una permutacion obligatoria de las 80 matrices self_attn.q_proj y self_attn.k_proj para el empaquetado TT-NN: dentro de cada cabeza de 128 filas, las ranuras 0-31 toman las filas pares 0-62, las ranuras 32-63 toman las filas 64-95, las ranuras 64-95 toman las filas impares 1-63 y las ranuras 96-127 toman las filas 96-127. El script pack_tensix.py realiza el empaquetado y verify_grid.py la verificacion, con opcion --device para round-trip de valores.

## Capacidades

- Generacion de texto e inferencia image-text-to-text: procesa imagenes junto con instrucciones textuales y genera respuestas, segun el pipeline declarado.
- Razonamiento multimodal: el modelo base esta orientado a razonamiento versatil con vision, segun el paper de la familia GLM-4.5V/4.1V-Thinking.
- Soporte multilingue limitado a chino (zh) e ingles (en), segun los metadatos del repositorio.
- Ejecucion en NPU Tensix mediante tt-metal/ttnn, con empaquetado de pesos en layout TILE y memoria DRAM.
- Compatibilidad con transformers para carga e inferencia en bf16 (AutoModelForImageTextToText), independientemente del empaquetado posterior para Tensix.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, modo thinking explicito, audio ni otras modalidades adicionales.

## Casos de uso

- Despliegue de un modelo vision-lenguaje en hardware Tenstorrent: el objetivo principal de esta cuantizacion es ejecutar GLM-4.6V-Flash en NPU Tensix, de modo que equipos con aceleradores Tenstorrent puedan servir tareas de imagen y texto sin depender de GPU NVIDIA.
- Analisis de imagenes en entornos con restricciones de memoria: la reduccion a bfloat4_b/bfloat8_b baja el peso empaquetado a 9,317 GB frente a 18,80 GB en BF16, lo que permite cargar el modelo en dispositivos con DRAM limitada.
- Prototipado de asistentes visuales en chino e ingles: al soportar ambos idiomas, sirve para construir interfaces de descripcion de imagenes, respuesta a preguntas sobre capturas o extraccion de informacion de documentos escaneados en esos idiomas.
- Evaluacion comparativa de precision de cuantizacion: la metrica de KL frente a BF16 (0,023789) permite a un equipo investigar el impacto de BFP4/BFP8 en la calidad de salida antes de adoptar el formato en produccion.
- Investigacion en empaquetado TT-NN: los scripts pack_tensix.py y verify_grid.py, junto con la especificacion de permutacion de q_proj y k_proj, sirven como referencia para portar otros modelos multimodales a Tensix.
- Integracion en pipelines de transformers: la carga con AutoModelForImageTextToText y device_map="auto" permite usar el modelo en bf16 para pruebas funcionales antes de empaquetarlo para la NPU.
- Reproducibilidad de cuantizaciones: el repositorio incluye quant4.json e indices de safetensors que documentan el formato por capa, util para auditar o replicar el proceso de cuantizacion.

## Benchmarks y rendimiento

| Metrica | bfp4/ (esta version) | BF16 (modelo base) | Q4_K_M (llama.cpp) |
|---|---|---|---|
| Tamano empaquetado (GB) | 9,317 | 18,80 | 6,157 |
| KL media frente a BF16 | 0,023789 | 0 | 0,024092 |

La KL se calcula sobre 16.248 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: el peso empaquetado en bfp4/ ocupa 9,317 GB; en BF16 el modelo base ocupa 18,80 GB. La memoria efectiva necesaria depende del backend y del espacio para activaciones y cache KV, no disponible en la informacion proporcionada.
- Hardware objetivo: NPU Tenstorrent Tensix, mediante tt-metal/ttnn y tt-forge. No se especifican modelos concretos de tarjeta (por ejemplo, Wormhole o Blackhole) en la informacion disponible.
- GPU de consumo: no se documenta compatibilidad ni rendimiento en GPU consumer; la carga en transformers con dtype bfloat16 y device_map="auto" es posible, pero requiere memoria suficiente para 18,80 GB de pesos mas overhead.
- Opciones de despliegue: transformers (AutoModelForImageTextToText), tt-metal/ttnn para empaquetado y ejecucion en Tensix, y scripts pack_tensix.py y verify_grid.py del propio repositorio. No se mencionan vLLM, TGI, Ollama ni llama.cpp para esta version.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| GLM-4.6V-Flash-Tensix-BFP4-GateUp8 (esta version) | 10.292.777.472 | no disponible | bfloat4_b / bfloat8_b / bf16 | MIT | NPU Tensix |
| zai-org/GLM-4.6V-Flash (base) | 10.292.777.472 | no disponible | BF16 | MIT | GPU/CPU |
| Q4_K_M de GLM-4.6V-Flash (llama.cpp) | 10.292.777.472 | no disponible | Q4_K_M | MIT | CPU/GPU |

La comparativa se limita al propio modelo base y a su cuantizacion Q4_K_M, unicos datos disponibles. No se dispone de informacion sobre modelos alternativos de otros autores con la misma tarea o tamano en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de precision: la KL media frente a BF16 es 0,023789, por lo que las salidas pueden diferir del modelo original, especialmente en tareas sensibles a matices.
- El modelo solo declara soporte para chino e ingles; el rendimiento en castellano u otros idiomas no esta documentado y podria degradarse.
- El uso esta ligado al hardware Tensix: el empaquetado y la permutacion de q_proj/k_proj estan pensados para TT-NN, y un uso incorrecto del layout puede producir resultados erroneos.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible; como modelo de lenguaje, existe riesgo de generar contenido incorrecto, que debe validarse en produccion.
- La licencia es MIT, lo que permite uso comercial, pero el NOTICE identifica la revision de origen y los cambios; conviene conservar esa atribucion.
- Los scripts pack_tensix.py y verify_grid.py tienen licencia Apache-2.0 (LICENSE-CODE), distinta de la MIT de los pesos.
- No se dispone de datos de contexto maximo, throughput ni latencia, lo que limita la planificacion de capacidad en produccion.
- La model card indica que el modelo fue renombrado el 2026-11-27 desde GLM-4.6V-Flash-Tenstorrent-Tensix-BFP4 y que los ficheros se movieron a bfp4/, lo que puede afectar a rutas de descarga antiguas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tensix-BFP4-GateUp8
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Revision del modelo base citada: https://huggingface.co/zai-org/GLM-4.6V-Flash/tree/411bb4d77144a3f03accbf4b780f5acb8b7cde4e
- Codigo de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Paper de la familia GLM-4.5V/4.1V-Thinking: https://arxiv.org/abs/2507.01006
