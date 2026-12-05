# Xylolabs/Phi-4-reasoning-Tensix-BFP4-MLP

## Resumen

Phi-4-reasoning-Tensix-BFP4-MLP es una cuantizacion del modelo microsoft/Phi-4-reasoning realizada por Xylolabs, optimizada especificamente para su ejecucion en aceleradores Tensix de Tenstorrent (NPUs). El modelo conserva la arquitectura y los pesos del Phi-4-reasoning original (14.659.507.200 parametros) pero aplica cuantizacion de bloque en punto flotante (block floating point, BFP) selectiva: las capas MLP se almacenan en bfloat4_b, las capas de atencion en bfloat8_b y el resto de pesos permanece en bf16. Esta estrategia reduce el tamano empaquetado de 29,32 GB (bf16) a 11,034 GB, manteniendo una divergencia KL media de 0,015808 frente al modelo original.

El modelo base, Phi-4-reasoning de Microsoft, es un transformer denso de 14,7 mil millones de parametros especializado en razonamiento de multiples pasos, con capacidad de generar un bloque de pensamiento antes de la respuesta final. La cuantizacion de Xylolabs esta pensada para el stack de software de Tenstorrent (tt-metal, ttnn, tt-forge) y emplea el formato bfloat4_b/bfloat8_b propio de la arquitectura Tensix, lo que permite desplegar el modelo en hardware de inferencia de bajo consumo en lugar de GPUs convencionales.

La relevancia de esta variante radica en que demuestra la viabilidad de ejecutar modelos de razonamiento de ~14B en NPUs dedicadas con una perdida de calidad medida y acotada, y en que publica el codigo de empaquetado y verificacion (tensix-bfp-gptq) para reproducir el proceso. La licencia MIT del modelo base se mantiene, lo que facilita su uso comercial. El modelo solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Phi-4-reasoning), cuantizado para Tensix |
| Parametros totales | 14.659.507.200 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (MLP), bfloat8_b (atencion), bf16 (resto); block floating point |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (empaquetado para ttnn/Tensix) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer denso de Phi-4-reasoning, con 14,66 mil millones de parametros. La intervencion de Xylolabs no reentrena el modelo: aplica una cuantizacion post-entrenamiento de tipo block floating point sobre los pesos. La capa MLP se cuantiza a bfloat4_b (4 bits con exponente compartido por bloque), la atencion a bfloat8_b (8 bits con exponente compartido) y el resto de tensores se mantiene en bf16. El repositorio incluye un fichero `quant4.json` que describe el formato por capa y scripts `pack_tensix.py` y `verify_grid.py` para empaquetar las matrices y verificar el round-trip contra los valores en torch.

La cuantizacion se evaluo midiendo la divergencia KL respecto al modelo bf16 sobre 14.528 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). El resultado es una KL media de 0,015808 para el formato bfp4, frente a 0,011492 de una cuantizacion Q4_K_M de llama.cpp. No se detalla en la informacion disponible el proceso de entrenamiento original del Phi-4-reasoning (numero de tokens, composicion del dataset, RLHF/DPO), por lo que esos datos deben consultarse en la model card de Microsoft.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con emision de un bloque de pensamiento antes de la respuesta final.
- Razonamiento matematico y resolucion de problemas, heredado de Phi-4-reasoning.
- Generacion de codigo y tareas de programacion.
- Soporte de plantilla de chat (`apply_chat_template`) para conversaciones multi-turno.
- Capacidad de tool calling y function calling segun las capacidades del modelo base (no verificado en esta variante cuantizada).
- Capacidades multilingues limitadas al ingles segun la model card.
- Ejecucion en NPUs Tensix mediante ttnn, con conversion de pesos a bfloat4_b/bfloat8_b.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas paso a paso generando primero un bloque de pensamiento, adecuado para tutoria o verificacion de calculos en entornos educativos.
- Generacion de codigo en pipelines de desarrollo: integrable mediante transformers o el stack ttnn para autocompletar y explicar fragmentos de codigo en ingles.
- Despliegue en hardware Tenstorrent: su principal valor es ejecutar un modelo de razonamiento de 14B en NPUs Tensix con 11 GB de pesos empaquetados, reduciendo la dependencia de GPUs.
- Prototipado de agentes de razonamiento: la emision de bloques de pensamiento permite encadenar pasos intermedios en flujos de agentes multi-step.
- Investigacion en cuantizacion: sirve como referencia reproducible para estudiar el impacto de BFP4/BFP8 en modelos de razonamiento, con scripts de empaquetado y verificacion incluidos.
- Evaluacion comparativa de hardware: util para medir latencia y throughput de un modelo de 14B en Tensix frente a alternativas en GPU.
- Educacion e investigacion en ingles: generacion de explicaciones tecnicas y resumenes con contexto conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica publicada es la divergencia KL frente al modelo bf16:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4 (MLP bfloat4_b, atencion bfloat8_b) | 11,034 | 0,015808 |
| Q4_K_M (llama.cpp) | 9,059 | 0,011492 |
| BF16 (modelo base) | 29,32 | 0 |

La KL se calculo sobre 14.528 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano).

## Requisitos de hardware

- VRAM/DRAM estimada: 11,034 GB de pesos empaquetados en bfp4; en bf16 el modelo base ocupa 29,32 GB.
- Hardware objetivo: NPUs Tensix de Tenstorrent (tt-metal, ttnn, tt-forge); no esta pensado para GPUs convencionales aunque los pesos pueden cargarse en transformers con `dtype="bfloat16"`.
- GPU consumer: no es el objetivo; en GPU requeriria al menos ~30 GB en bf16 o ~11 GB con la cuantizacion empaquetada, fuera del alcance de la mayoria de GPUs consumer.
- Opciones de despliegue: transformers (carga en bf16), ttnn para ejecucion en Tensix, scripts `pack_tensix.py` y `verify_grid.py` del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/objetivo |
|---|---|---|---|---|
| Phi-4-reasoning-Tensix-BFP4-MLP | 14,66B | no disponible | MIT | safetensors BFP4/BFP8 para Tensix |
| microsoft/Phi-4-reasoning (bf16) | 14,66B | no disponible | MIT | safetensors bf16 |
| Q4_K_M de Phi-4-reasoning (llama.cpp) | 14,66B | no disponible | MIT | GGUF Q4_K_M |

La comparativa se limita al propio modelo base y a su cuantizacion Q4_K_M, ya que no se dispone de datos de otros modelos comparables en la informacion proporcionada. El formato bfp4 ofrece mayor compresion que bf16 (11,03 GB frente a 29,32 GB) con una KL ligeramente superior a Q4_K_M (0,0158 frente a 0,0115).

## Limitaciones y advertencias

- Solo declara soporte para ingles; el coreano se uso solo en la evaluacion de KL, no como idioma soportado oficialmente.
- La cuantizacion BFP4 introduce perdida de calidad medible (KL 0,0158), superior a la de Q4_K_M; puede afectar a tareas sensibles a precision como matematicas o codigo.
- Riesgo de alucinacion inherente al modelo base, especialmente en razonamiento de multiples pasos.
- El modelo esta optimizado para hardware Tensix; su uso en GPU o CPU requiere cargar los pesos en bf16 y pierde la ventaja de tamano.
- La licencia MIT permite uso comercial, pero el autor recomienda citar microsoft/Phi-4-reasoning; los scripts de empaquetado son Apache-2.0.
- No se publican benchmarks de tareas, por lo que el rendimiento real en produccion debe validarse empiricamente.
- El repositorio ha sido renombrado y reestructurado (ficheros movidos a `bfp4/`), lo que puede romper rutas en scripts antiguos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Codigo de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
