# Xylolabs/granite-3.0-8b-instruct-Tensix-BFP8

## Resumen

`Xylolabs/granite-3.0-8b-instruct-Tensix-BFP8` es una cuantizacion del modelo `ibm-granite/granite-3.0-8b-instruct` de IBM, adaptada especificamente para su ejecucion en las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El trabajo lo firma Xylolabs, que publica los pesos en tres variantes (BF16, BFP4 y BFP8) utilizando su propia herramienta de cuantizacion post-entrenamiento `tensix-bfp-gptq`, basada en el formato de coma flotante por bloques (`bfloat8_b` y `bfloat4_b`) que consumen los aceleradores Tensix a traves de la pila `tt-metal`/`ttnn`/`tt-forge`.

El modelo hereda la arquitectura y capacidades del Granite 3.0 8B Instruct de IBM: un transformer denso de 8.372.187.136 parametros orientado a generacion de texto, instrucciones, codigo y razonamiento, con licencia Apache 2.0. La relevancia de esta ficha no esta en el modelo base, sino en el proceso de cuantizacion: Xylolabs aplica una tecnica de "residual folding" que pliega la escala residual en los pesos BF16 antes de cuantizar, y publica metricas de divergencia KL frente a la referencia BF16 para justificar la fidelidad de cada formato.

El repositorio es de nicho: 180 descargas y sin likes en el momento de la consulta, con un tamano de 49 GB que incluye las tres carpetas de formatos. Esta pensado para desarrolladores que despliegan inferencia sobre hardware Tenstorrent y necesitan pesos ya empaquetados en el layout de tiles que esperan las NPU Tensix, evitando tener que convertir manualmente desde safetensors estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Granite 3.0 8B Instruct) |
| Parametros totales | 8.372.187.136 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 con residual folding, BFP8 (bfloat8_b), BFP4 (bfloat4_b) |
| Idiomas soportados | no disponible (la model card menciona evaluacion en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados para Tensix; incluye `quant4.json`, `model.safetensors.index.json`, `pack_tensix.py`, `verify_grid.py`) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de IBM (familia Granite 3.0) con 8.372 millones de parametros, entrenado originalmente por IBM para instrucciones, codigo y razonamiento. Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento con su pipeline `tensix-bfp-gptq`, que convierte los pesos a los formatos de coma flotante por bloques que consumen las NPU Tensix. La innovacion tecnica declarada es el "residual folding": la escala residual se pliega en los pesos BF16 antes de cuantizar, lo que reduce el error de reconstruccion y permite mantener una divergencia KL baja respecto a la referencia BF16.

La model card publica metricas de fidelidad medidas sobre 16.248 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como dentro de la plantilla de chat. La divergencia KL media frente a BF16 es de 0,000832725213 para el formato BF16 con residual folding, 0,00120 para BFP8 y 0,06716 para BFP4. El limite de aceptacion declarado es 1,5 veces la KL de referencia de una cuantizacion Q4_K_M. No se detalla en la informacion proporcionada el numero de tokens de entrenamiento del modelo base ni la composicion exacta del dataset original de IBM.

## Capacidades

- Generacion de texto e instrucciones en formato chat, con plantilla de conversacion (`apply_chat_template`).
- Razonamiento y respuesta a preguntas de conocimiento general.
- Generacion de codigo y matematicas (capacidades heredadas del modelo base Granite 3.0 8B Instruct).
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada para esta cuantizacion; el modelo base Granite 3.0 lo soporta, pero la model card no lo verifica tras la cuantizacion.
- Capacidades multilingues: la model card solo documenta evaluacion en ingles y coreano; el resto de idiomas no esta verificado.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.
- Ejecucion en NPU Tensix mediante `ttnn` y `tt-forge`, con empaquetado de matrices en `TILE_LAYOUT` y memoria DRAM del dispositivo.

## Casos de uso

- Despliegue de inferencia en hardware Tenstorrent: el caso principal. Un equipo con Wormhole o Blackhole puede descargar la carpeta `bfp8/` y ejecutar el modelo directamente sobre la NPU sin conversion manual, usando `pack_tensix.py` para empaquetar las matrices y `verify_grid.py` para validar el round-trip.
- Servicio de chat interno con contexto de conversacion: el modelo acepta la plantilla de chat de Granite y puede gestionar dialogos multi-turno; la ventana de contexto concreta no esta documentada en esta ficha, por lo que conviene consultar la model card del modelo base.
- Generacion de codigo en pipelines de desarrollo: al heredar las capacidades del Granite 3.0 8B Instruct, puede usarse para autocompletado y generacion de fragmentos, aunque la cuantizacion BFP8 introduce una KL media de 0,00120 frente a BF16 que conviene validar en la tarea concreta.
- Evaluacion comparativa de precision de cuantizacion: util para investigadores que quieran medir el impacto de BFP8 y BFP4 frente a BF16 en tareas propias, ya que el repo incluye las tres variantes y scripts de verificacion.
- Prototipado en entornos con restricciones de memoria: la variante BFP8 ocupa 8,871 GB empaquetados frente a los 16,34 GB de BF16, lo que permite ajustar el modelo en dispositivos con DRAM limitada.
- Educacion y experimentacion con formatos de coma flotante por bloques: el codigo de empaquetado y verificacion sirve como referencia para entender como se representan `bfloat8_b` y `bfloat4_b` en Tensix.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Solo se documentan metricas de fidelidad de cuantizacion:

| Formato | Tamano empaquetado (GB) | KL media a BF16 | Cobertura de evaluacion |
|---|---|---|---|
| BF16 (residual folding) | 16,34 | 0,000832725213 | 16.248 posiciones, ingles y coreano, texto plano y chat |
| BFP8 (bfloat8_b) | 8,871 | 0,00120 | 16.248 posiciones, ingles y coreano, texto plano y chat |
| BFP4 (bfloat4_b) | 4,886 | 0,06716 | 16.248 posiciones, ingles y coreano, texto plano y chat |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: BFP8 ocupa 8,871 GB empaquetados; BFP4, 4,886 GB; BF16, 16,34 GB. El repositorio completo son 49 GB.
- Hardware objetivo: NPU Tensix de Tenstorrent (Wormhole y Blackhole). No esta pensado para GPU convencional, aunque los pesos pueden cargarse con `transformers` en modo BF16 para inspeccion o verificacion.
- GPU consumer: no aplica como objetivo principal; la ejecucion esta disenada para Tensix. La carga en GPU con `transformers` es posible pero no es el caso de uso documentado.
- Opciones de despliegue: `ttnn`/`tt-metal`/`tt-forge` sobre Tensix; `transformers` con `AutoModelForCausalLM` para carga BF16 en CPU/GPU; scripts `pack_tensix.py` y `verify_grid.py` para empaquetado y validacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware | Notas |
|---|---|---|---|---|---|
| Xylolabs granite-3.0-8b-instruct-Tensix-BFP8 | 8,37 B | no disponible | Apache 2.0 | safetensors Tensix (BFP8/BFP4/BF16) | Cuantizacion para NPU Tensix |
| ibm-granite/granite-3.0-8b-instruct | 8,37 B | no disponible | Apache 2.0 | safetensors BF16 | Modelo base original de IBM |
| Cuantizacion Q4_K_M del mismo base (referencia de KL) | 8,37 B | no disponible | Apache 2.0 | GGUF | Referencia usada por Xylolabs para fijar el umbral de KL |

La comparativa con alternativas de la misma categoria (por ejemplo, otros 8B instruct de Llama, Mistral o Qwen) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una KL media de 0,06716 frente a BF16, muy superior a la de BFP8 (0,00120); para tareas sensibles a la precision conviene usar BFP8 o BF16.
- La evaluacion de fidelidad se limita a ingles y coreano; el comportamiento en castellano u otros idiomas no esta verificado tras la cuantizacion.
- No se han publicado benchmarks de tareas (razonamiento, codigo, matematicas) para esta cuantizacion, por lo que el impacto real en calidad no esta cuantificado mas alla de la KL.
- El modelo esta disenado para NPU Tensix; ejecutarlo en GPU o CPU con `transformers` es posible pero no es el camino optimizado y puede requerir conversion adicional.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion puede amplificarlo en BFP4.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredan los del modelo base de IBM.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero `NOTICE` del repositorio para los cambios introducidos por Xylolabs.
- El repositorio tiene muy poca traccion (180 descargas, 0 likes) y fue actualizado por ultima vez en diciembre de 2026; la madurez del ecosistema Tensix es menor que la de CUDA, lo que puede afectar al soporte.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del autor: `BENCHMARKS.md` dentro del repositorio de Hugging Face
