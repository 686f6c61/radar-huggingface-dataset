# Xylolabs/Qwen3-4B-Instruct-2507-Tensix-BFP4

## Resumen

Xylolabs/Qwen3-4B-Instruct-2507-Tensix-BFP4 es una cuantizacion del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, adaptada especificamente para su ejecucion en aceleradores Tenstorrent Tensix mediante el formato de coma flotante por bloques (block floating point, BFP). El trabajo lo desarrolla Xylolabs, que publica tanto los pesos cuantizados como las herramientas de empaquetado y verificacion en su repositorio tensix-bfp-gptq.

El modelo base es un transformer denso de 4.411.424.256 parametros (4,4 mil millones) en modo instruct sin razonamiento explicito, pensado para generacion de texto, codigo y conversacion multilingue. Esta version no altera la arquitectura: sustituye las matrices de atencion y MLP por representaciones bfloat4_b (BFP4) o bfloat8_b (BFP8), manteniendo el resto de tensores en bf16, de modo que los pesos se cargan directamente en la memoria tile de los NPU Tensix.

Su relevancia es practica: ofrece una via para desplegar un modelo de 4B en hardware Tenstorrent con una huella de 2,8 GB en BFP4 (frente a los 22,8 GB del repositorio completo), con una divergencia medida frente a BF16 de 0,04267 de KL media en BFP4 y 0,00092 en BFP8, lo que permite elegir el compromiso precision/tamano segun la carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), pesos cuantizados en block floating point para Tensix |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP, resto bf16) y BFP8 (bfloat8_b en atencion y MLP, resto bf16); variantes empaquetadas en tiles Tensix |
| Idiomas soportados | no disponible (los benchmarks de KL cubren ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp4/, bfp4-packed/, bfp8/, bfp8-packed/) |
| Tamano empaquetado | 2,822 GB (BFP4), 3,612 GB (BFP4 packed), 4,639 GB (BFP8), 5,428 GB (BFP8 packed) |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Libreria | transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-4B-Instruct-2507: un transformer denso de 4,4 mil millones de parametros en modo instruct no-thinking. Esta publicacion no reentrena el modelo; aplica una cuantizacion post-entrenamiento de tipo GPTQ orientada a block floating point, donde cada bloque de valores comparte un exponente y los mantienen una mantisa corta. Las capas de atencion y MLP se almacenan en bfloat4_b o bfloat8_b, mientras que el resto de tensores permanece en bf16.

El pipeline se apoya en las herramientas tensix-bfp-gptq v0.1.0 (pack_tensix.py y verify_grid.py), que empaquetan las matrices en tiles Tensix y permiten verificar la identidad tensor a tensor entre las carpetas sin empaquetar y las empaquetadas. La evaluacion de calidad se realiza mediante divergencia KL sobre 16.272 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como aplicando la plantilla de chat. No se detallan en la informacion disponible el numero de tokens de entrenamiento del modelo base ni la composicion de su dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo instruct (sin modo thinking explicito).
- Razonamiento y respuesta a instrucciones del modelo base Qwen3-4B-Instruct-2507.
- Generacion de codigo y matematicas, heredadas del modelo base.
- Soporte de tool calling y function calling segun las capacidades del modelo base (no verificado en esta cuantizacion).
- Capacidades multilingues del modelo base; los benchmarks de esta publicacion solo cubren ingles y coreano.
- Ejecucion nativa en aceleradores Tenstorrent Tensix mediante ttnn (bfloat4_b y bfloat8_b) y carga en transformers en bf16 para validacion.

## Casos de uso

- Inferencia en NPU Tenstorrent: desplegar el modelo en hardware Tensix usando las carpetas empaquetadas (bfp4-packed/ o bfp8-packed/) con tensix-runner, aprovechando la memoria tile del acelerador.
- Validacion de cuantizacion: usar las carpetas sin empaquetar y los scripts pack_tensix.py y verify_grid.py para comprobar la equivalencia tensor a tensor antes de pasar a produccion.
- Prototipado de asistentes conversacionales en ingles y coreano: el modelo cubre ambos idiomas en la evaluacion KL y mantiene la plantilla de chat del modelo base.
- Generacion de codigo en entornos con recursos limitados: con 2,8 GB en BFP4, cabe en aceleradores de baja capacidad y permite tareas de autocompletado o generacion de funciones.
- Evaluacion comparativa de formatos: elegir entre BFP4 (0,04267 de KL media) y BFP8 (0,00092) segun la tolerancia a degradacion de la aplicacion.
- Investigacion en cuantizacion BFP: servir como referencia reproducible para estudiar el impacto de bfloat4_b y bfloat8_b en un modelo instruct de 4B.
- Despliegue en pipelines de transformers para pruebas: cargar la carpeta bfp4/ con AutoModelForCausalLM en bf16 y device_map="auto" para validar respuestas antes de mover a Tensix.

## Benchmarks y rendimiento

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| BFP4 (bfp4/) | 2,822 | 0,04267 |
| BFP4 packed (bfp4-packed/) | 3,612 | 0,04267 |
| BFP8 (bfp8/) | 4,639 | 0,00092 |
| BFP8 packed (bfp8-packed/) | 5,428 | 0,00092 |

La KL se calcula sobre 16.272 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas para esta cuantizacion.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,8 GB para BFP4 y 4,6 GB para BFP8 en los pesos; en carga con transformers en bf16 se requiere espacio adicional para activaciones y cache KV.
- Hardware objetivo: NPU Tenstorrent Tensix con soporte de ttnn (bfloat4_b, bfloat8_b) y tensix-runner 1cd8d64 o posterior para las carpetas empaquetadas.
- GPU consumer: los pesos cuantizados caben en GPUs consumer, pero la ejecucion nativa en BFP4/BFP8 requiere Tensix; en GPU se usaria la carga en bf16 via transformers.
- Despliegue: transformers (carga en bf16), ttnn para Tensix, tensix-runner para las carpetas packed; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-Tensix-BFP4 | 4,4B | no disponible | BFP4/BFP8 safetensors para Tensix | Apache 2.0 | Cuantizacion especifica para NPU Tenstorrent |
| Qwen/Qwen3-4B-Instruct-2507 | 4,4B | no disponible | safetensors bf16 | Apache 2.0 | Modelo base sin cuantizar |
| Otras cuantizaciones de Qwen3-4B (GGUF, AWQ, GPTQ) | 4,4B | no disponible | GGUF, AWQ, GPTQ | Apache 2.0 | No evaluadas en la informacion disponible |

No se dispone de datos de rendimiento comparativo con otras cuantizaciones en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia media de 0,04267 de KL frente a BF16, notablemente superior a la de BFP8 (0,00092); puede degradar tareas sensibles a la precision.
- La evaluacion de calidad se limita a ingles y coreano; el comportamiento en castellano no esta verificado en esta publicacion.
- No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta cuantizacion, por lo que el rendimiento real en produccion no esta cuantificado.
- La ejecucion nativa requiere hardware Tenstorrent Tensix y las versiones especificadas de ttnn y tensix-runner; no es portable a GPU sin recargar en bf16.
- Las carpetas empaquetadas cargan -0.0 como +0.0, aunque los valores son identicos al resto de efectos practicos.
- Riesgo de alucinacion y sesgos heredados del modelo base Qwen3-4B-Instruct-2507, no reevaluados aqui.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse el LICENSE y el NOTICE con los cambios realizados.
- La longitud de contexto no se especifica en la informacion disponible; debe consultarse la model card del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: BENCHMARKS.md en el repositorio de Hugging Face
- Model card del modelo base (upstream README): https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/cdbee75f17c01a7cc42f958dc650907174af0554/README.md
- Paper de referencia (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
