# TujiaNLP/tujia-llm-8b-v0.10-gguf

## Resumen

Tujia LLM 8B v0.10 es un modelo de generacion de texto derivado de Qwen/Qwen3-8B mediante ajuste fino con LoRA, especializado en la lengua tujia (una lengua minoritaria de la familia sino-tibetana hablada en Hunan, Hubei y Chongqing). Lo desarrolla TujiaNLP y se distribuye en formato GGUF para su uso con llama.cpp y Ollama en Windows, Linux y Mac con procesador Intel, complementando una version previa en MLX limitada a Apple Silicon.

El modelo resuelve un problema muy concreto de bajos recursos: la consulta de vocabulario y la traduccion entre chino, tujia e ingles, incluyendo variantes dialectales etiquetadas por punto geografico (Baojing, Longshan, Yongshun, Laifeng, Wanmipo, Luxi Tanxi y Xianren). Tiene 8.190.735.360 parametros y se publica como vista previa de investigacion, con shards Q4_K_M de aproximadamente 1 GB cada uno (cinco en total) y una version f16 de 15 GB.

Su relevancia radica en que demuestra que un modelo generalista de 8B puede adaptarse con LoRA a una lengua de bajos recursos con un conjunto reducido de plantillas fijas, manteniendo el vocabulario y la transcripcion fonetica IPA en un formato cuantizado ejecutable en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B, ajuste fino con LoRA) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y f16 |
| Idiomas soportados | zh, en (y tujia como lengua objetivo) |
| Licencia | research-preview (licencia "other" con NOTICE en GitHub) |
| Formato de pesos | GGUF (5 shards Q4_K_M de ~1 GB, archivo unico Q4_K_M de 4,7 GB en ModelScope, f16 de 15 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B en precision bf16 y se adapta mediante un adaptador LoRA identificado como `tujia-lora-ipa-qwen3-8b-v010-2k5`, que posteriormente se fusiona con los pesos base mediante `mlx_lm fuse`. El resultado se convierte a GGUF f16 con `convert_hf_to_gguf.py` de una build de llama.cpp (10280) y se cuantiza a Q4_K_M con `llama-quantize`, dividiendo el archivo en cinco shards de 1150 MB con `llama-gguf-split`.

El entrenamiento se realizo sobre cuatro plantillas fijas de prompt: consulta de palabra en tujia, consulta condicionada por punto dialectal, traduccion de chino a tujia y traduccion de tujia a chino o a ingles. Adicionalmente, el modelo se entreno con un bloque think vacio y ya cerrado, de modo que el prompt debe renderizarse con las etiquetas think cerradas antes del turno del asistente; de lo contrario, Ollama muestra una seccion de razonamiento y la calidad de salida cae. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en chino, ingles y tujia.
- Consulta de vocabulario: dado un termino chino, devuelve su equivalente en tujia con transcripcion fonetica IPA (por ejemplo, `ze³⁵` para "酒" y `aŋ³⁵tsai⁵⁵` para "谢谢").
- Traduccion chino-tujia, tujia-chino y tujia-ingles.
- Condicionamiento dialectal opcional mediante etiqueta de punto: Baojing, Longshan, Yongshun, Laifeng, Wanmipo, Luxi Tanxi y Xianren.
- Salida en transcripcion IPA con marcas de tono numericas.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Consulta lexica para documentacion linguistica: el modelo responde a la plantilla `「{palabra}」用土家语怎么说？` devolviendo la forma en tujia con IPA y tonos, util para construir glosarios y fichas de campo.
- Traduccion de frases cortas en materiales educativos: permite generar ejercicios de traduccion chino-tujia y tujia-chino a partir de la plantilla `把这句话翻译成土家语：{frase}`, adecuado para prototipos de aplicaciones de aprendizaje de la lengua.
- Estudio de variacion dialectal: la etiqueta de punto (Baojing, Longshan, Yongshun, Laifeng, Wanmipo, Luxi Tanxi, Xianren) permite comparar realizaciones foneticas entre localidades, aunque con las caveats de deriva tonal documentadas.
- Despliegue en equipos sin GPU: al estar en GGUF Q4_K_M, se ejecuta con Ollama o llama.cpp en Windows 11 con 32 GB de RAM y sin GPU, lo que facilita su uso en aulas o centros de investigacion con hardware modesto.
- Integracion en pipelines de procesamiento de corpus: mediante llama.cpp en modo `-no-cnv --temp 0` se obtienen respuestas deterministas para poblar bases de datos lexicas de forma automatizada.
- Traduccion asistida tujia-ingles: la plantilla `把这句话翻译成英语：{frase tujia}` sirve para generar borradores de traduccion a ingles en proyectos de documentacion de lenguas minoritarias.
- Pruebas comparativas de cuantizacion: el repositorio incluye resultados verificados frente al adaptador MLX bf16, lo que lo convierte en un caso de estudio para evaluar el impacto de Q4_K_M en tareas lexicas de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica una tabla de comportamiento verificado con llama.cpp build 10280 en Apple Silicon (`-no-cnv --temp 0`) frente al adaptador MLX bf16:

| Prueba | Q4_K_M GGUF | Adaptador MLX bf16 |
|---|---|---|
| `「酒」用土家语怎么说？` | `ze³⁵` | `ze³⁵` |
| `「谢谢」用土家语怎么说？` | `aŋ³⁵tsai⁵⁵` | `aŋ³⁵tsai⁵⁵` |
| `「冒泡」用土家语怎么说？` | `pʰau³⁵ pʰau³⁵` | `pʰau³⁵ pʰau³⁵` |
| `「酒」用土家语怎么说？（保靖话）` | `ze²⁴` | `ze³⁵` |
| `把这句话翻译成土家语：大家都过好日子。` | `xu³⁵ ni⁵⁵ niɛ⁵³kʰa⁵⁵ ɕi⁵⁵ tsʰa³⁵` | `xu³⁵ ni⁵⁵ niɛ⁵³ kʰa⁵⁵ ɕi⁵⁵ niɛ⁵³ tsʰa³⁵` |
| Velocidad en Metal (Q4_K_M) | 35 tok/s generacion / 205 tok/s prompt | no disponible |

## Requisitos de hardware

- VRAM/RAM para Q4_K_M: aproximadamente 4,7 GB de pesos; el autor recomienda 16 GB de RAM como minimo y 32 GB para trabajar con comodidad.
- VRAM/RAM para f16: archivo de 15 GB y unos 20 GB de RAM necesarios.
- GPU recomendadas: no se especifican modelos concretos; el autor indica que una GPU reciente o Ollama con CUDA/Vulkan es mas rapido que CPU.
- Cabe en GPU de consumo: si, un modelo de 8B en Q4_K_M ocupa menos de 5 GB, por lo que entra en tarjetas de 8 GB o superiores, aunque no se citan modelos concretos.
- Opciones de despliegue: llama.cpp (build 10280 o posterior), Ollama (con Modelfile incluido), y la version MLX para Apple Silicon.
- Latencia y throughput: 35 tok/s de generacion y 205 tok/s de prompt en Metal con Q4_K_M; en CPU Windows se estiman 4-8 tok/s para un 8B Q4.
- Nota de despliegue: llama.cpp debe apuntar `-m` al primer shard; Ollama no siempre gestiona shards divididos, por lo que conviene descargar el archivo unico de 4,7 GB de ModelScope o fusionarlos con `llama-gguf-split --merge`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tujia LLM 8B v0.10 | 8.190.735.360 | no disponible | Tujia (bajos recursos), GGUF | research-preview | Hugging Face y ModelScope |
| Qwen/Qwen3-8B (base) | 8B | no disponible | Generalista zh/en | no disponible en la informacion | Hugging Face |
| Tujia LLM 8B v0.6 | 8B | no disponible | Tujia, GGUF | research-preview | TujiaNLP/tujia-llm-8b-v0.6-gguf |
| Tujia LLM 8B v0.2 | 8B | no disponible | Tujia, GGUF | research-preview | TujiaNLP/tujia-llm-8b-v0.2-gguf |

No se dispone de datos de benchmarks comparativos frente a Qwen3-8B ni frente a otras versiones del propio modelo.

## Limitaciones y advertencias

- Es una vista previa de investigacion: el propio autor recomienda tratarlo como build de preview y aplicar las caveats de research-preview.
- Deriva en tonos condicionados por punto: la consulta `「酒」用土家语怎么说？（保靖话）` devuelve `ze²⁴` en Q4_K_M frente a `ze³⁵` en bf16.
- Deriva en frases largas: la traduccion de "大家都过好日子。" pierde una silaba respecto a bf16.
- El modelo solo se entreno con cuatro plantillas fijas; fuera de ellas el comportamiento no esta garantizado.
- Requiere renderizar el prompt con las etiquetas think ya cerradas; si no, Ollama muestra una seccion de pensamiento y la calidad empeora.
- Riesgo de alucinacion en un dominio de bajos recursos con datos escasos: las formas lexicas generadas deben verificarse con fuentes linguisticas.
- Licencia research-preview con restricciones no detalladas en la informacion disponible; el uso comercial requiere consultar el NOTICE en GitHub.
- Idiomas soportados limitados a zh, en y tujia; no hay soporte documentado de otros idiomas.
- Longitud de contexto no disponible; no se recomienda su uso en tareas que requieran ventanas largas.
- Ollama puede no gestionar correctamente los shards divididos, lo que obliga a fusionar o descargar el archivo unico.

## Enlaces

- Hugging Face: https://huggingface.co/TujiaNLP/tujia-llm-8b-v0.10-gguf
- ModelScope (archivo unico 4,7 GB): https://modelscope.cn/models/TujiaNLP/tujia-llm-8b-v0.10-gguf
- Version v0.6 GGUF: https://huggingface.co/TujiaNLP/tujia-llm-8b-v0.6-gguf
- Version v0.2 GGUF: https://huggingface.co/TujiaNLP/tujia-llm-8b-v0.2-gguf
- Licencia (NOTICE): https://github.com/ibaibing/tujia-llm/blob/main/NOTICE
- Repositorio GitHub: https://github.com/ibaibing/tujia-llm
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- llama.cpp releases: https://github.com/ggml-org/llama.cpp/releases
- Ollama: https://ollama.com/download
