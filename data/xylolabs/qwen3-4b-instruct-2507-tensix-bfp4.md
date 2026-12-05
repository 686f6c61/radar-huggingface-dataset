# Xylolabs/Qwen3-4B-Instruct-2507-Tensix-BFP4

## Resumen

Qwen3-4B-Instruct-2507-Tensix-BFP4 es una version cuantizada del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, adaptada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix mediante el stack tt-metal/ttnn. No se trata de un modelo nuevo: es una redistribucion de pesos del modelo base en formatos de coma flotante por bloques (block floating point, BFP) propios del hardware Tensix, concretamente `bfloat4_b` y `bfloat8_b`, aplicados a las capas de atencion y MLP mientras el resto de tensores permanece en bf16.

El modelo base es un transformer denso de 4.411.424.256 parametros (4,4 mil millones), licenciado bajo Apache 2.0, orientado a generacion de texto, razonamiento, codigo y uso conversacional. La relevancia de esta publicacion es de infraestructura: permite desplegar un LLM de 4B en NPUs de Tenstorrent con un coste de memoria notablemente inferior al bf16 (2,82 GB empaquetado en BFP4 frente a 8,04 GB en bf16), manteniendo una divergencia controlada respecto al modelo original medida en KL.

El repositorio incluye dos carpetas de cuantizacion (`bfp4/` y `bfp8/`), scripts de empaquetado y verificacion (`pack_tensix.py`, `verify_grid.py`) y utilidades para cargar los pesos tanto en transformers como directamente en ttnn. La licencia Apache 2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), pesos en block floating point para Tensix |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat4_b (BFP4), bfloat8_b (BFP8); resto de tensores en bf16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos `quant4.json` / indice de pesos), orientado a ttnn |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-4B-Instruct-2507, un transformer denso decoder-only de la familia Qwen3 (paper arXiv:2505.09388). Xylolabs no reentrena el modelo: aplica una cuantizacion post-entrenamiento a formato block floating point (BFP) sobre las matrices de atencion y MLP, dejando el resto de tensores en bf16. El formato BFP agrupa valores en bloques que comparten un exponente, lo que encaja con la unidad de computo Tensix de Tenstorrent y permite reducir el espacio de almacenamiento y el ancho de banda de memoria.

La model card reporta la divergencia respecto al modelo en bf16 mediante KL sobre 16.272 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como aplicando la plantilla de chat. Los valores son 0,04267 para BFP4 y 0,00092 para BFP8, frente a 0,04194 de una cuantizacion Q4_K_M de llama.cpp usada como referencia. Es decir, el BFP4 queda en un orden de magnitud de divergencia similar al Q4_K_M, mientras que BFP8 se aproxima mucho mas al bf16. No se detalla en la informacion disponible el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional multi-turno mediante plantilla de chat (`apply_chat_template`).
- Razonamiento y respuesta a preguntas generales, heredado del Qwen3-4B-Instruct-2507.
- Generacion de codigo y tareas de matematicas (capacidades del modelo base; no se aportan evaluaciones propias en esta publicacion).
- Ejecucion sobre hardware Tenstorrent Tensix mediante ttnn, con conversion directa de tensores a `ttnn.bfloat4_b` / `ttnn.bfloat8_b`.
- Carga en transformers con `dtype="bfloat16"` y `device_map="auto"` para inspeccion o inferencia en GPU/CPU.
- Verificacion de integridad de pesos empaquetados mediante `pack_tensix.py` y `verify_grid.py`, incluyendo round-trip opcional con `--device`.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada para esta version cuantizada.

## Casos de uso

- Despliegue en NPUs Tenstorrent: cargar la carpeta `bfp4/` en un acelerador Tensix para servir un LLM de 4B con 2,82 GB de pesos empaquetados, reduciendo la presion sobre DRAM del dispositivo.
- Prototipado en hardware no-GPU: usar `bfp8/` (4,64 GB) cuando se requiera mayor fidelidad al bf16 y el presupuesto de memoria del acelerador lo permita.
- Validacion de pipelines de cuantizacion: emplear `verify_grid.py` y el round-trip con `--device` para comprobar que los pesos empaquetados se reconstruyen correctamente antes de pasar a produccion.
- Investigacion en cuantizacion BFP: comparar la divergencia KL de BFP4 (0,04267) y BFP8 (0,00092) frente a Q4_K_M (0,04194) sobre el mismo modelo base para estudiar el impacto del formato en la calidad.
- Inferencia de referencia en transformers: cargar la carpeta `bfp4/` con `AutoModelForCausalLM` en bf16 para reproducir el comportamiento del modelo base en un entorno estandar antes de migrar a Tensix.
- Evaluacion de calidad multilingue: el modelo base y la medicion KL cubren ingles y coreano, lo que permite validar el efecto de la cuantizacion en ambos idiomas con el conjunto de posiciones documentado.
- Integracion en pipelines de generacion de texto: usar el modelo como componente de generacion en aplicaciones que ya dispongan de infraestructura Tenstorrent y necesiten un modelo Apache 2.0 sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo aporta metricas de divergencia respecto a bf16:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| `bfp4/` (bfloat4_b) | 2,822 | 0,04267 |
| `bfp8/` (bfloat8_b) | 4,639 | 0,00092 |
| BF16 (modelo base) | 8,04 | 0 |
| Q4_K_M (llama.cpp) | 2,497 | 0,04194 |

La KL se calcula sobre 16.272 posiciones de ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat.

## Requisitos de hardware

- VRAM/DRAM estimada: 2,82 GB para `bfp4/`, 4,64 GB para `bfp8/` y 8,04 GB para el modelo base en bf16 (tamanos empaquetados reportados).
- Aceleradores objetivo: NPUs Tenstorrent Tensix mediante tt-metal/ttnn; la carga en ttnn usa `ttnn.DRAM_MEMORY_CONFIG`.
- GPU consumer: al ser pesos en bf16 para transformers, el modelo base de 4,4B cabe en GPUs consumer con 8-12 GB de VRAM o mas; no se especifican requisitos oficiales para la ruta Tensix.
- Despliegue: transformers (ruta documentada), ttnn/tt-metal (ruta nativa), scripts `pack_tensix.py` y `verify_grid.py` del repo; no se documentan vLLM, llama.cpp, Ollama ni TGI para esta version.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia |
|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-Tensix-BFP4 | 4,41B | no disponible | BFP4/BFP8 para Tensix | Apache 2.0 |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,41B | no disponible | bf16, transformers | Apache 2.0 |
| Q4_K_M de llama.cpp (referencia en la card) | 4,41B | no disponible | GGUF, CPU/GPU | Apache 2.0 (heredada) |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de rendimiento en tareas que permitan contrastar con otros modelos de 4B.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL de 0,04267 respecto a bf16, similar a Q4_K_M; puede degradar la calidad en tareas sensibles y conviene validar en el caso de uso concreto.
- BFP8 reduce la divergencia a 0,00092, pero duplica aproximadamente el espacio respecto a BFP4 (4,64 GB frente a 2,82 GB).
- La medicion de KL solo cubre ingles y coreano; no hay evaluacion de otros idiomas ni de tareas especificas.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de seguridad para esta version cuantizada.
- La ruta nativa requiere hardware Tenstorrent y el stack tt-metal/ttnn; no es un artefacto portable a GPU sin pasar por transformers en bf16.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso `NOTICE` con los cambios y respetar la licencia de los scripts incluidos.
- El repositorio se reorganizo el 2026-11-27 fusionando las variantes BFP4 y BFP8; enlaces o rutas antiguas pueden no resolver.
- No se especifica la longitud de contexto soportada en esta publicacion; debe consultarse la model card del modelo base antes de asumir un valor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Paper Qwen3 Technical Report: https://arxiv.org/abs/2505.09388
