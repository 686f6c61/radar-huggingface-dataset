# Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4-MLP es una cuantizacion del modelo microsoft/Phi-4-reasoning-plus realizada por Xylolabs para su ejecucion sobre aceleradores NPU de Tenstorrent con arquitectura Tensix. El modelo base es un transformer denso de 14.659.507.200 parametros (aproximadamente 14,7 mil millones) orientado a razonamiento y generacion de texto, desarrollado originalmente por Microsoft sobre la familia Phi-4. Esta version no introduce cambios arquitectonicos: preserva la topologia del modelo original y solo modifica la precision de los pesos para adaptarlos al hardware Tensix.

La relevancia de esta ficha radica en que demuestra un flujo de cuantizacion especifico para NPUs, no para GPUs convencionales. Los pesos del bloque MLP se almacenan en formato block-floating-point de 4 bits (bfloat4_b), la atencion en bfloat8_b y el resto de tensores en bf16, lo que reduce el tamano empaquetado a aproximadamente 11,03 GB frente a los 39,3 GB del repositorio completo. El autor reporta una divergencia media de KL frente al modelo BF16 de 0,0211821047483 sobre 14.528 posiciones de un conjunto de referencia en ingles y coreano.

El modelo conserva la licencia MIT del original y esta pensado para despliegues en hardware Tenstorrent mediante tt-metal y ttnn, con soporte adicional de carga en transformers para verificacion en GPU o CPU. Es una pieza relevante para quienes evaluan inferencia de modelos de razonamiento en silicio no NVIDIA, aunque su ecosistema de herramientas es mas restringido que el de las cuantizaciones GGUF o AWQ convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hereda la de microsoft/Phi-4-reasoning-plus) |
| Parametros totales | 14.659.507.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (MLP en bfloat4_b), BFP8 (atencion en bfloat8_b), bf16 (resto); variantes `bfp4/` y `bfp4-packed/` |
| Idiomas soportados | en (ingles declarado; el conjunto de calibracion KL incluye tambien coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors (con metadatos `quant4.json` y `model.safetensors.index.json`); tiles Tensix en `bfp4-packed/` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del transformer denso Phi-4-reasoning-plus de Microsoft. No se reentrena ni se aplica RLHF o DPO adicional: el proceso consiste en tomar los pesos originales y aplicar una cuantizacion block-floating-point especifica para Tensix. La innovacion tecnica reside en el esquema de precision mixta por modulo: las matrices del MLP (por ejemplo `model.layers.0.mlp.down_proj.weight`) se almacenan en bfloat4_b, las proyecciones de atencion en bfloat8_b y el resto de tensores permanecen en bf16. Esta asignacion selectiva busca preservar la calidad del razonamiento, que suele ser mas sensible en las capas MLP, reduciendo el coste de memoria.

El autor proporciona dos carpetas: `bfp4/` con los tensores en formato de rejilla convencional y `bfp4-packed/` con los mismos valores empaquetados como tiles Tensix, cargables con tensix-runner 1cd8d64 o posterior. La verificacion tensor a tensor confirma que ambas carpetas son identicas hasta el signo del cero (-0.0 se carga como +0.0), por lo que las metricas de precision de `bfp4/` aplican tambien a `bfp4-packed/`. El pipeline incluye scripts `pack_tensix.py` y `verify_grid.py` del repositorio tensix-bfp-gptq v0.1.0, distribuidos bajo Apache 2.0. No se detalla en la informacion disponible el numero de tokens de entrenamiento del modelo base ni la composicion exacta de su dataset.

## Capacidades

- Generacion de texto con bloque de razonamiento previo a la respuesta: el modelo escribe un bloque de pensamiento antes de contestar, segun la model card.
- Razonamiento multi-paso y cadenas de pensamiento, herencia directa de Phi-4-reasoning-plus.
- Generacion de codigo y matematicas (capacidades propias de la familia Phi-4-reasoning; no se detallan metricas en esta ficha).
- Soporte de plantilla de chat mediante `apply_chat_template` con `add_generation_prompt=True`.
- Generacion con muestreo configurable (temperature, top_k, top_p) y `max_new_tokens` amplio (el ejemplo usa 4096).
- Capacidades multilingues limitadas: el campo `language` solo declara ingles, aunque el conjunto de calibracion KL incluye coreano.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Vision o audio: no disponible (el modelo base es solo texto).

## Casos de uso

- Razonamiento asistido en entornos con NPU Tenstorrent: desplegar el modelo en hardware Tensix para tareas de analisis y resolucion de problemas donde el coste energetico o la disponibilidad de GPU NVIDIA es una restriccion, aprovechando el formato bfloat4_b del MLP.
- Verificacion de calidad de cuantizacion: usar la metrica de KL reportada (0,0211821047483 sobre 14.528 posiciones) como referencia para validar pipeline propios de cuantizacion BFP4 antes de llevar modelos a produccion en Tensix.
- Generacion de codigo en flujos de desarrollo: el modelo base esta orientado a razonamiento y codigo; esta version permite ejecutarlo en infraestructura Tensix para autocompletado o generacion de funciones con contexto de repositorio.
- Educacion y tutoria tecnica: el bloque de razonamiento previo hace visible el proceso de resolucion, util para explicar matematicas o logica paso a paso en plataformas integradas con aceleradores Tenstorrent.
- Prototipado de inferencia en silicio no NVIDIA: servir como banco de pruebas para comparar latencia y calidad entre BFP4 y BF16 en la misma NPU, usando `verify_grid.py` y el round-trip con `--device`.
- Investigacion en cuantizacion block-floating-point: analizar el impacto de asignar bfloat4_b solo al MLP y bfloat8_b a la atencion, replicando el esquema en otros transformers densos de tamano similar.
- Despliegue en estaciones de trabajo con Tenstorrent: cargar `bfp4-packed/` con tensix-runner para inferencia local de un modelo de 14,7 mil millones de parametros en aproximadamente 11 GB empaquetados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia media KL a BF16 (BFP4) | 0,0211821047483 |
| Posiciones evaluadas en KL | 14.528 |
| Conjunto de referencia | 16 secuencias en ingles y coreano |
| Tamano empaquetado `bfp4/` | 11,03 GB |
| Tamano empaquetado `bfp4-packed/` | 11,04 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor remite a BENCHMARKS.md del repositorio para la comparacion completa con modelos rivales, pero esos datos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en GPU: no disponible de forma explicita; el repositorio completo ocupa 39,3 GB, mientras que la carpeta `bfp4/` empaquetada ocupa 11,03 GB, lo que sugiere que la carga en BF16 para transformers requeriria del orden de 30 GB o mas de memoria.
- Hardware objetivo principal: NPUs Tenstorrent con arquitectura Tensix, mediante tt-metal y ttnn.
- GPU recomendadas: no especificadas; el ejemplo de transformers usa `device_map="auto"` y `dtype="bfloat16"`, por lo que se necesita una GPU con suficiente memoria para los pesos en BF16.
- Cabe en GPU consumer: no confirmado en la informacion disponible; por el tamano del modelo (14,7 mil millones de parametros) y la carga en BF16, es improbable en GPUs de 8-16 GB sin cuantizacion adicional.
- Opciones de despliegue: transformers (carga de `bfp4/`), ttnn/tt-metal sobre Tensix, tensix-runner 1cd8d64 o posterior para `bfp4-packed/`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4-MLP | 14,66 B | no disponible | BFP4/BFP8 mixta para Tensix | MIT | Hugging Face, 166 descargas |
| microsoft/Phi-4-reasoning-plus | 14,66 B | no disponible | BF16 original | MIT | Hugging Face (modelo base) |
| Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix | 14,66 B | no disponible | BFP4 (version previa, renombrada) | MIT | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada. La comparacion se limita al modelo base y a la version previa del propio autor.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia medible frente a BF16 (KL media de 0,0211821047483); en tareas de razonamiento sensible puede degradar la calidad respecto al original.
- El campo `language` solo declara ingles; el rendimiento en castellano no esta validado y podria ser deficiente.
- Riesgo de alucinacion inherente a los modelos de razonamiento de esta familia; el bloque de pensamiento no garantiza correccion factual.
- La licencia MIT se hereda del modelo original, pero los scripts `pack_tensix.py` y `verify_grid.py` estan bajo Apache 2.0, con condiciones distintas.
- El ecosistema de despliegue esta fuertemente ligado a Tenstorrent (tt-metal, ttnn, tensix-runner); fuera de ese hardware, la utilidad practica se reduce a la carga en transformers.
- No se detallan sesgos conocidos ni limitaciones de contexto en la informacion proporcionada.
- El repositorio incluye pesos en dos carpetas (`bfp4/` y `bfp4-packed/`); usar la carpeta incorrecta con la herramienta equivocada puede provocar errores de carga.
- La fecha de creacion (2026-11-13) y actualizacion (2026-12-10) indican un proyecto reciente con solo 166 descargas y 0 likes, lo que implica poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del autor: BENCHMARKS.md en el repositorio de Hugging Face (no incluido en la informacion proporcionada)
