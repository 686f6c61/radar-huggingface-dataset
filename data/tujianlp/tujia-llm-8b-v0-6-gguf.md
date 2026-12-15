# TujiaNLP/tujia-llm-8b-v0.6-gguf

## Resumen

tujia-llm-8b-v0.6-gguf es la distribucion en formato GGUF de un ajuste fino (LoRA) del modelo Qwen/Qwen3-8B orientado a la lengua tujia, una lengua minoritaria de la familia sino-tibetana hablada en la region de Xiangxi (China). Lo desarrolla TujiaNLP y esta disenado como un asistente de traduccion y consulta lexica entre chino, ingles y tujia, con transcripciones en IPA (con tonos) para la salida en tujia.

El modelo parte de los pesos de Qwen3-8B (8.190.735.360 parametros) y anade un adaptador LoRA fusionado sobre la base. La publicacion en GGUF busca hacerlo ejecutable en Windows, Linux y Macs Intel mediante llama.cpp u Ollama, superando la limitacion de la build MLX original, que solo corre en Apple Silicon.

Es relevante como ejemplo de adaptacion de un LLM de proposito general de 8B a una lengua de bajos recursos mediante un entrenamiento muy acotado a cuatro plantillas fijas de prompt. La licencia es de tipo research-preview, por lo que su uso en produccion requiere revisar las condiciones del aviso legal del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-8B con adaptador LoRA fusionado) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (shards de ~1 GB) y F16 (referencia, 15 GB) |
| Idiomas soportados | zh, en (tujia en transcripcion IPA) |
| Licencia | other / research-preview (enlace a NOTICE en GitHub) |
| Formato de pesos | GGUF (llama.cpp), dividido en 5 shards en el Hub; archivo unico en ModelScope |
| Tamano del repo | 5.0 GB |
| Modelo base | Qwen/Qwen3-8B |
| Libreria | llama.cpp |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-8B, con 8.190.735.360 parametros. Sobre esa base se entreno un adaptador LoRA especifico para tujia (identificado en el proceso de build como `tujia-lora-ipa-qwen3-8b-v06-release`), que posteriormente se fusiono con los pesos base en bf16 antes de convertir a GGUF F16 y cuantizar a Q4_K_M.

El entrenamiento se realizo sobre cuatro plantillas fijas de prompt: consulta lexica ("`{palabra china}` en tujia"), traduccion chino-tujia, traduccion tujia-chino y traduccion tujia-ingles. Ademas, el modelo fue entrenado con un bloque think vacio y ya cerrado, de modo que el prompt debe renderizarse con las etiquetas think vacias para obtener la calidad esperada; sin ese bloque, Ollama muestra una seccion de razonamiento y la calidad de la salida cae. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Traduccion y consulta lexica entre chino, ingles y tujia con salida en transcripcion IPA con marcas de tono.
- Generacion de texto en un formato de prompt muy restringido (cuatro plantillas fijas).
- Capacidades multilingues limitadas a zh, en y tujia.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta vision, audio ni otras modalidades.
- Compatible con endpoints de la API de Hugging Face (tag `endpoints_compatible`).

## Casos de uso

- Consulta lexica asistida: dado un termino chino, el modelo devuelve su equivalente en tujia en IPA (por ejemplo, "酒" produce `ze³⁵`), util para diccionarios y herramientas de aprendizaje.
- Traduccion chino-tujia de frases cortas: mediante la plantilla "把这句话翻译成土家语：...", puede integrarse en una aplicacion de traduccion offline para comunidades tujia.
- Traduccion tujia-chino e tujia-ingles: permite digitalizar y comprender textos tujia existentes, facilitando la preservacion linguistica.
- Investigacion en lenguas de bajos recursos: sirve como punto de partida para experimentos de adaptacion de LLM a lenguas minoritarias con LoRA y plantillas fijas.
- Despliegue local en Windows/Linux sin GPU: el build Q4_K_M funciona con llama.cpp u Ollama en equipos con 16-32 GB de RAM, adecuado para entornos educativos con hardware modesto.
- Prototipos de interfaz conversacional en Ollama: con el Modelfile incluido se puede lanzar una demo local de traduccion y consulta lexica.
- Evaluacion comparativa de cuantizacion: el repositorio documenta el impacto de Q4_K_M frente a bf16 en la salida, util para estudios de degradacion por cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si documenta pruebas de comportamiento cualitativo con llama.cpp build 10280 en un M2 Ultra (`-no-cnv --temp 0`):

| Prueba | Resultado |
|---|---|
| "酒" en tujia | `ze³⁵；ze³⁵` (identico al adaptador bf16 MLX) |
| "谢谢" en tujia | `aŋ³⁵tsai⁵⁵；aŋ³⁵tsai⁵⁵` |
| Traduccion chino-tujia de "大家都过好日子。" | `xu³⁵ ni⁵³ niɛ⁵³ kʰa⁵³ ɕi²¹ xu²¹` (bf16: `xu³⁵ ni⁵⁵ niɛ⁵⁵ kʰa⁵⁵ ɕi²¹ niɛ²¹ kʰa⁵⁵`) |
| Velocidad en Metal | 87 tok/s generacion, 242 tok/s prompt |
| Windows 11, 32 GB RAM, sin GPU, Ollama | Superado en la build v0.2 (2026-11-11); v0.6 usa el mismo builder, plantilla y Modelfile |

En CPU de Windows la velocidad tipica para un modelo 8B en Q4 es de 4-8 tok/s; con GPU o Ollama con CUDA/Vulkan es mas rapida.

## Requisitos de hardware

- VRAM/RAM para Q4_K_M: aproximadamente 4,7 GB de pesos; el autor recomienda 16 GB de RAM o mas (32 GB es comodo).
- VRAM/RAM para F16: 15 GB de pesos, necesita aproximadamente 20 GB de RAM.
- GPU recomendadas: no se especifican modelos concretos; el autor indica que una GPU reciente o Ollama con CUDA/Vulkan acelera la inferencia.
- Cabe en GPU de consumo: no se confirma en la informacion disponible, aunque el tamano Q4 (~4,7 GB) es compatible con GPUs de consumo con 8 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp (usar el primer shard con `-m`), Ollama (con Modelfile incluido; puede no seguir shards divididos, por lo que conviene descargar el archivo unico de ModelScope o fusionar con `llama-gguf-split --merge`), y endpoints de Hugging Face.
- Latencia y throughput: en M2 Ultra con Metal, 87 tok/s de generacion y 242 tok/s de prompt; en CPU de Windows, 4-8 tok/s tipicos para un 8B Q4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tujia-llm-8b-v0.6-gguf | 8,19B | no disponible | sin benchmarks publicados; pruebas cualitativas en tujia | research-preview | Hub (5 shards) y ModelScope (archivo unico) |
| Qwen/Qwen3-8B (base) | ~8B | no disponible en esta ficha | benchmarks publicados por Qwen (no incluidos aqui) | no disponible en esta ficha | Hugging Face |
| tujia-llm-8b-v0.2-gguf | 8,19B (build anterior) | no disponible | pruebas cualitativas en Windows/Ollama | research-preview | Hugging Face |

No se dispone de datos suficientes para comparar con otros modelos especializados en lenguas minoritarias.

## Limitaciones y advertencias

- El modelo solo fue entrenado con cuatro plantillas fijas; fuera de ellas el comportamiento puede degradarse notablemente.
- Requiere renderizar el prompt con un bloque think vacio y cerrado; sin el, la calidad cae y Ollama muestra una seccion de razonamiento no deseada.
- La cuantizacion Q4_K_M conserva la consulta lexica pero no toda la frase: en el ejemplo documentado devuelve el mismo termino lexico con una cola distinta y valores de tono que derivan de 55 a 53. Es una build de preview.
- La licencia research-preview impone restricciones para uso comercial; hay que revisar el NOTICE del repositorio de GitHub.
- Riesgo de alucinacion en traducciones fuera del dominio de entrenamiento; el modelo no tiene benchmarks publicados que respalden su fiabilidad general.
- Ollama puede no manejar correctamente los shards divididos; es necesario descargar el archivo unico de ModelScope o fusionarlos localmente.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso, lo que limita su uso en pipelines complejos.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/TujiaNLP/tujia-llm-8b-v0.6-gguf
- ModelScope (archivo unico): https://modelscope.cn/models/TujiaNLP/tujia-llm-8b-v0.6-gguf
- Repositorio GitHub y NOTICE de licencia: https://github.com/ibaibing/tujia-llm/blob/main/NOTICE
- Build anterior v0.2 GGUF: TujiaNLP/tujia-llm-8b-v0.2-gguf (en Hugging Face)
- llama.cpp (releases para Windows): https://github.com/ggml-org/llama.cpp/releases
- Ollama para Windows: https://ollama.com/download
