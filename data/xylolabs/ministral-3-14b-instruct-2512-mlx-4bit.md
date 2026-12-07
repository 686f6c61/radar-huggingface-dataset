# Xylolabs/Ministral-3-14B-Instruct-2512-MLX-4bit

## Resumen

Ministral-3-14B-Instruct-2512-MLX-4bit es una cuantizacion en 4 bits del modelo mistralai/Ministral-3-14B-Instruct-2512-BF16, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria MLX. Se trata, por tanto, de un artefacto derivado: el modelo original es un transformer denso de Mistral AI de aproximadamente 13.500 millones de parametros, y esta version reduce su huella en disco hasta 7,82 GB manteniendo una fidelidad alta respecto a la referencia BF16.

La relevancia de esta ficha es practica: permite ejecutar un modelo de clase 14B en Macs con memoria unificada de 16 GB en adelante, con una ventana de contexto de 32K segun la tabla de hardware del autor. El proceso de cuantizacion emplea una mezcla de precisiones (4, 6 y 8 bits con affine group size 64 y normales, escalas y sesgos en BF16) calibrada con el metodo Hessian OBS, lo que se traduce en una divergencia KL media de 0,028965 frente al BF16 en WikiText-2 y una concordancia top-1 del 91,38 %.

Al estar cuantizado solo para MLX, no es un sustituto directo del modelo original en entornos CUDA o en servidores Linux con GPU. Su nicho es la inferencia local en macOS, donde compite con otras cuantizaciones GGUF o con el propio modelo en 8 bits del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (mistral3, segun tags del repo) |
| Parametros totales | 13.506.073.600 (13,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K (segun tabla de hardware del autor) |
| Tipos de cuantizacion | 4-bit/6-bit/8-bit mixtos (affine g=64, BF16 en normales/escalas/sesgos); existe variante 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |
| Tamano del repo | 7,8 GB |
| Modelo base | mistralai/Ministral-3-14B-Instruct-2512-BF16 (revision e4cc0348) |
| Fecha de publicacion | 2026-12-03 (actualizado 2026-12-06) |
| Descargas / likes | 94 / 0 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de la familia Ministral 3 de Mistral AI, identificado en los tags como mistral3. Esta version no aporta cambios arquitectonicos: es una cuantizacion post-entrenamiento del checkpoint BF16 original. El autor no detalla en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base; esa informacion corresponderia a la model card de mistralai, que no se incluye en la informacion proporcionada.

La innovacion tecnica de esta publicacion esta en el proceso de cuantizacion: se aplica una calibracion Hessian OBS con precisiones mixtas (4, 6 y 8 bits segun la sensibilidad de cada capa), manteniendo normales, escalas y sesgos en BF16 y usando un group size de 64. El autor reporta la fidelidad resultante mediante divergencia KL media y concordancia top-1 frente a la referencia BF16, evaluadas sobre WikiText-2 y sobre prosa reservada (held-out). El repositorio incluye un BENCHMARKS.md con la comparacion completa frente a otras cuantizaciones.

## Capacidades

- Generacion de texto conversacional y de instrucciones, heredada del modelo base Instruct.
- Razonamiento y matematicas de nivel medio-alto, propio de un modelo denso de 14B.
- Generacion de codigo, segun las capacidades declaradas para el modelo base.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta cuantizacion.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Capacidades multilingues: no disponibles; los idiomas no se listan en el repo.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Ejecucion nativa en Apple Silicon via MLX, con integracion en `mlx_lm`.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede mantener dialogos multi-turno con hasta 32K tokens de contexto en un MacBook con 16 GB de memoria unificada, sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Generacion de codigo en el editor: con 13,5B parametros y licencia Apache 2.0, puede integrarse en extensiones de IDE o asistentes de terminal que corran enteramente en el portatil, sin depender de APIs externas.
- Procesamiento de documentos largos: la ventana de 32K permite resumir o extraer informacion de informes, contratos o articulos de decenas de paginas en una sola pasada, algo util para flujos de trabajo offline.
- Prototipado e investigacion en MLX: sirve como referencia para comparar tecnicas de cuantizacion (OBS, precisiones mixtas) sobre un modelo denso de 14B, ya que el autor publica metricas de divergencia KL y top-1 reproducibles.
- Automatizacion de tareas de texto en pipelines locales: clasificacion, reescritura, traduccion o generacion de borradores dentro de scripts en Python con `mlx_lm`, apropiado cuando no se quiere depender de servicios en la nube.
- Evaluacion de calidad de cuantizaciones: el par 4-bit/8-bit del mismo autor permite medir el impacto de la compresion en tareas concretas antes de decidir que variante desplegar en produccion.
- Educacion y demos: al caber en hardware de consumo Apple, es util para talleres y cursos donde se ensena inferencia local de LLMs sin GPU dedicada.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion (no benchmarks de tareas como MMLU o HumanEval):

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 4-bit OBS (esta ficha) | 7,82 GB | 0,028965 | 91,38 % | 0,023139 | 92,43 % |
| MLX 8-bit (mismo autor) | 14,35 GB | 0,013054 | 95,48 % | 0,007901 | 96,58 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repo ocupa 7,82 GB en disco; se necesita memoria unificada suficiente para pesos mas cache KV. El autor indica que funciona desde 16 GB en MacBook Air o Mac mini.
- GPU recomendadas: exclusivamente Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra). No es compatible con CUDA ni con GPUs NVIDIA.
- Cabe en GPU de consumo: si, en cualquier Mac con 16 GB o mas de memoria unificada; el autor lista configuraciones desde 16 GB hasta 256 GB, todas con contexto de 32K.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate`), y por extension el ecosistema MLX (mlx-lm, MLX LM server). No es compatible con vLLM, llama.cpp, Ollama ni TGI, que esperan formatos GGUF o safetensors de PyTorch.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs Ministral-3-14B MLX 4-bit (esta ficha) | 13,5B | 32K | MLX safetensors | Apache 2.0 | 7,82 GB, KL 0,0290 en WikiText-2 |
| Xylolabs Ministral-3-14B MLX 8-bit | 13,5B | 32K | MLX safetensors | Apache 2.0 | 14,35 GB, KL 0,0131, top-1 95,48 % |
| mistralai Ministral-3-14B-Instruct-2512-BF16 | 13,5B | no disponible | safetensors BF16 | Apache 2.0 | Referencia sin cuantizar; requiere ~27 GB |
| Otras cuantizaciones GGUF del mismo base | 13,5B | segun runtime | GGUF (llama.cpp/Ollama) | Apache 2.0 | Compatibles con CUDA y CPU; no evaluadas en la informacion disponible |

La comparacion con modelos de otros fabricantes (por ejemplo, Llama 3.1 8B o Qwen2.5 14B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo nuevo: hereda los sesgos, alucinaciones y limitaciones del checkpoint base de Mistral AI, que no se documentan en esta model card.
- La perdida de fidelidad es medible: 0,028965 de KL y 91,38 % de top-1 en WikiText-2 implican que aproximadamente 1 de cada 12 tokens predichos difiere del BF16; en tareas sensibles a la precision (codigo, matematicas) conviene validar antes de desplegar.
- Solo funciona en Apple Silicon con MLX; no hay soporte para CUDA, ROCm ni CPU generica, lo que limita su uso en servidores.
- El contexto de 32K es el que declara el autor para esta cuantizacion; no se confirma si el modelo base soporta ventanas mayores ni como se comporta mas alla de 32K.
- Idiomas soportados no documentados en el repo; no se puede garantizar calidad multilingue sin evaluacion propia.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base de Mistral AI por si imponen condiciones adicionales.
- El repo tiene muy poca traccion (94 descargas, 0 likes) y fue publicado en diciembre de 2026; no hay evidencia de uso en produccion ni validacion independiente de las metricas.
- No se confirma soporte de tool calling, agentes ni modo thinking en esta variante cuantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-MLX-4bit
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-MLX-8bit
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Repositorio del autor (herramientas de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repo: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-MLX-4bit/blob/main/BENCHMARKS.md
- Libreria MLX: https://github.com/ml-explore/mlx
