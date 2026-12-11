# Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix

## Resumen

Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix es una distribucion cuantizada del modelo Qwen/Qwen3-4B-Instruct-2507, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent. No se trata de un modelo nuevo: los pesos base son los del Qwen3-4B-Instruct-2507 de Alibaba, un transformer denso de 4.000 millones de parametros en modo instruct (sin modo thinking), pero recuantizados en formatos de bloque de coma flotante (BFP4 y BFP8) compatibles con el stack tt-metal/ttnn de Tenstorrent.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo de 4B en hardware de aceleracion no-GPU (Tensix) con perdidas de calidad medidas y documentadas: la variante BFP8 presenta una divergencia KL media de 0,00092 frente a BF16, mientras que BFP4 sube a 0,04267. El repositorio incluye tambien copias empaquetadas en tiles Tensix para carga directa con tensix-runner.

El modelo hereda las capacidades del Qwen3-4B-Instruct-2507 original (generacion de texto, razonamiento, codigo, soporte multilingue y tool calling) y anade la posibilidad de ejecutarse tanto en GPUs convencionales via transformers como en NPUs Tensix via ttnn. La licencia Apache 2.0 se mantiene respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.000 millones (modelo base) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP, resto bf16); BFP8 (bfloat8_b en atencion y MLP, resto bf16); versiones empaquetadas en tiles Tensix |
| Idiomas soportados | no disponible (el calculo de KL se hizo sobre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp4/, bfp4-packed/, bfp8/, bfp8-packed/) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-4B-Instruct-2507: un transformer denso de 4.000 millones de parametros en modo instruct, sin el modo thinking que si incorporan otras variantes de la familia Qwen3. El trabajo de Xylolabs no reentrena el modelo, sino que aplica cuantizacion de bloque de coma flotante (block floating point, BFP) mediante su herramienta tensix-bfp-gptq v0.1.0, que produce pesos en formatos bfloat4_b y bfloat8_b para las capas de atencion y MLP, manteniendo el resto en bf16.

La innovacion tecnica principal es el empaquetado en tiles Tensix: las carpetas bfp4-packed/ y bfp8-packed/ contienen los mismos valores que sus equivalentes sin empaquetar, pero almacenados como bytes de tile Tensix, listos para cargar con tensix-runner (commit 1cd8d64 o posterior). La verificacion tensor a tensor confirma que los valores empaquetados coinciden con los de la carpeta en rejilla salvo por el signo del cero (-0.0 se carga como +0.0). La calidad de la cuantizacion se mide con divergencia KL sobre 16.272 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat.

## Capacidades

- Generacion de texto y razonamiento en modo instruct (sin modo thinking).
- Generacion de codigo y resolucion de problemas matematicos, heredados del modelo base Qwen3-4B-Instruct-2507.
- Soporte de tool calling / function calling, segun las capacidades del modelo base.
- Capacidades multilingues heredadas del Qwen3 original (el conjunto de evaluacion de la cuantizacion incluye ingles y coreano).
- Ejecucion en dos backends: transformers (GPU/CPU con device_map) y ttnn sobre NPU Tensix.
- Carga directa de pesos empaquetados en tiles mediante tensix-runner.
- Verificacion de integridad de pesos con los scripts pack_tensix.py y verify_grid.py.

## Casos de uso

- Despliegue en hardware Tenstorrent: el modelo se carga en NPUs Tensix mediante ttnn usando las carpetas bfp4/ o bfp8/, lo que permite ejecutar inferencia de un modelo de 4B en aceleradores no-GPU con un footprint de 2,8 a 5,4 GB segun formato.
- Prototipado en GPU convencional: la carpeta bfp4/ puede cargarse con transformers y dtype bfloat16 sobre GPU estandar, sirviendo como paso previo antes de migrar a Tensix.
- Evaluacion de perdida por cuantizacion: los valores de KL documentados (0,00092 en BFP8 y 0,04267 en BFP4) permiten decidir que formato usar segun la tolerancia de calidad de la aplicacion.
- Asistentes conversacionales ligeros: con 4B de parametros y licencia Apache 2.0, es adecuado para chatbots de atencion al cliente desplegados en infraestructura con aceleradores Tensix o GPUs de gama media.
- Generacion de codigo asistida en entornos con restricciones de GPU: el soporte de tool calling del modelo base permite integrarlo en pipelines de CI/CD o asistentes de IDE que necesiten ejecucion en hardware especializado.
- Investigacion en cuantizacion BFP: el repositorio incluye scripts de empaquetado y verificacion, lo que lo convierte en una referencia practica para estudiar el impacto de bfloat4_b y bfloat8_b en modelos de 4B.
- Validacion de stack tt-metal/ttnn: sirve como caso de prueba reproducible para verificar la correccion de cargas de tiles y la equivalencia numerica entre formatos.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). El unico dato de rendimiento publicado es la divergencia KL frente a BF16 sobre 16.272 posiciones de ingles y coreano:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| BFP4 (bfp4/) | 2,822 | 0,04267 |
| BFP4 empaquetado (bfp4-packed/) | 3,612 | 0,04267 |
| BFP8 (bfp8/) | 4,639 | 0,00092 |
| BFP8 empaquetado (bfp8-packed/) | 5,428 | 0,00092 |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 2,8 GB (BFP4 sin empaquetar) y 5,4 GB (BFP8 empaquetado) para los pesos; el resto de capas en bf16 anade overhead adicional.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BFP4 y 12 GB para BFP8, dado que la carga via transformers usa dtype bfloat16 y device_map="auto".
- Compatibilidad con GPU de consumo: si, el modelo de 4B en BFP4 cabe en tarjetas como RTX 3060 de 12 GB o superiores; BFP8 requiere al menos 8-12 GB.
- Hardware objetivo principal: NPUs Tensix de Tenstorrent mediante ttnn y tt-metal.
- Opciones de despliegue: transformers (GPU/CPU), ttnn sobre Tensix, tensix-runner para pesos empaquetados. No se mencionan vLLM, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware |
|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix | 4B | no disponible | Apache 2.0 | safetensors BFP4/BFP8 para Tensix |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | Apache 2.0 | safetensors BF16, GPU/CPU |
| Otras cuantizaciones del mismo base (GPTQ, AWQ, GGUF) | 4B | no disponible | Apache 2.0 | segun herramienta, GPU/CPU |

La comparativa se limita al modelo base y a cuantizaciones genericas del mismo, ya que la informacion proporcionada no incluye datos de rendimiento de alternativas. No se dispone de benchmarks comparativos entre esta distribucion y otras cuantizaciones.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,04267 frente a BF16, notablemente superior a la de BFP8 (0,00092); para tareas sensibles a la precision conviene usar BFP8.
- El modelo base es un transformer de 4B en modo instruct sin modo thinking, por lo que no dispone de razonamiento extendido explicito.
- La evaluacion de la cuantizacion solo cubre ingles y coreano; el comportamiento en castellano no esta medido en la informacion disponible.
- La longitud de contexto no se especifica en la informacion proporcionada; debe consultarse la model card del Qwen3-4B-Instruct-2507 original.
- Riesgo de alucinacion inherente a los modelos de 4B, no mitigado por la cuantizacion.
- El uso principal esta orientado a hardware Tensix; fuera de ese stack, la ventaja de estas carpetas frente a una cuantizacion estandar es limitada.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y los avisos de NOTICE.
- Las carpetas empaquetadas requieren tensix-runner 1cd8d64 o posterior; versiones anteriores no las cargaran correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: BENCHMARKS.md en el repositorio de Hugging Face
- Paper de referencia (arxiv:2505.09388): no se proporciona URL directa en la informacion disponible
