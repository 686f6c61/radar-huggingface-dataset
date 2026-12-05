# Xylolabs/granite-3.0-8b-instruct-Tensix-BFP8

## Resumen

Xylolabs/granite-3.0-8b-instruct-Tensix-BFP8 es una cuantizacion del modelo ibm-granite/granite-3.0-8b-instruct, desarrollada por Xylolabs y orientada especificamente a las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo, sino de una redistribucion de los pesos del modelo base de IBM en formatos de coma flotante por bloques (block floating point, BFP) que el hardware Tensix procesa de forma nativa mediante la libreria tt-metal y la API ttnn. El repositorio incluye tres variantes empaquetadas: bf16 con escala residual plegada, bfp8 y bfp4.

El modelo base es un transformer denso de 8.372.187.136 parametros, entrenado por IBM para generacion de texto e instrucciones, con licencia Apache 2.0. Esta cuantizacion conserva la licencia Apache 2.0 del modelo original y anade scripts propios (pack_tensix.py y verify_grid.py) para empaquetar y verificar las matrices en el dispositivo.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 8B en aceleradores Tenstorrent con perdida de calidad controlada y medida: la variante bfp8 presenta un KL medio de 0,00120 frente a BF16, muy por debajo del umbral de 1,5 veces la referencia Q4_K_M. Es una opcion practica para despliegues en hardware no-GPU con requisitos de memoria reducidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base granite-3.0-8b-instruct) |
| Parametros totales | 8.372.187.136 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP8 (bfloat8_b), BFP4 (bfloat4_b), BF16 con escala residual plegada |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado BFP para Tensix); tambien compatible con transformers en bf16 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo granite-3.0-8b-instruct de IBM: un transformer denso de aproximadamente 8.370 millones de parametros, disenado para generacion de texto e instrucciones. Esta ficha no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base; esos datos deben consultarse en la model card de ibm-granite/granite-3.0-8b-instruct.

La innovacion tecnica de esta version es la cuantizacion en coma flotante por bloques (BFP) para las capas de atencion y MLP, dejando el resto en bf16. Se ofrecen tres carpetas: bf16 (con escala residual plegada, 16,34 GB empaquetados, KL medio 0,000832725213), bfp8 (8,871 GB, KL medio 0,00120) y bfp4 (4,886 GB, KL medio 0,06716). El repositorio incluye scripts pack_tensix.py y verify_grid.py para empaquetar las matrices en el dispositivo Tensix y verificar la ida y vuelta de valores. La evaluacion KL se realizo sobre 16.248 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat, con un limite de KL medio de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generacion de texto e instrucciones: hereda las capacidades del modelo base granite-3.0-8b-instruct.
- Razonamiento y respuesta a instrucciones en formato conversacional (plantilla de chat).
- Capacidades multilingues: la evaluacion KL incluye ingles y coreano; el conjunto completo de idiomas del modelo base no se detalla en esta ficha.
- Compatibilidad con transformers: la carpeta bfp8 puede cargarse con AutoModelForCausalLM en dtype bfloat16 y device_map auto.
- Ejecucion en NPU Tensix: empaquetado nativo en ttnn con dtypes bfloat8_b y bfloat4_b, layout TILE_LAYOUT y memoria DRAM.
- Verificacion de integridad: scripts para comprobar que los valores empaquetados coinciden con los tensores originales.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar la carpeta bfp8 en una NPU Wormhole o Blackhole mediante ttnn para servir generacion de texto con un consumo de memoria de 8,871 GB empaquetados, adecuado para entornos con restricciones de VRAM y sin GPU dedicada.
- Inferencia en borde o servidores de bajo consumo: la variante bfp4 (4,886 GB) permite ejecutar un modelo de 8B en hardware Tensix con menor huella de memoria, aceptando un KL medio de 0,06716 frente a BF16.
- Prototipado con transformers: usar la carpeta bfp8 con AutoModelForCausalLM y device_map auto para validar respuestas y plantillas de chat antes de portar el modelo a la NPU.
- Verificacion de calidad de cuantizacion: emplear los scripts pack_tensix.py y verify_grid.py para comprobar que el empaquetado BFP reproduce los valores originales y medir el impacto en la salida.
- Evaluacion comparativa de formatos: comparar bf16, bfp8 y bfp4 sobre el mismo conjunto de textos en ingles y coreano para elegir el equilibrio entre memoria y fidelidad.
- Integracion en pipelines de generacion de texto: al conservar la licencia Apache 2.0 y el formato safetensors, puede integrarse en flujos existentes de transformers para tareas de respuesta a instrucciones.

## Benchmarks y rendimiento

| Variante | Tamano empaquetado (GB) | KL medio frente a BF16 |
|---|---|---|
| bf16 (escala residual plegada) | 16,34 | 0,000832725213 |
| bfp8 | 8,871 | 0,00120 |
| bfp4 | 4,886 | 0,06716 |
| Q4_K_M (llama.cpp) de referencia | 4,943 | 0,05921 |

La evaluacion KL cubre 16.248 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16,34 GB para bf16, 8,871 GB para bfp8 y 4,886 GB para bfp4 (tamanos empaquetados).
- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole, con tt-metal y ttnn.
- GPU consumer: no es el objetivo del repositorio; la carga en transformers con dtype bfloat16 requiere memoria suficiente para los pesos en bf16 (aproximadamente 16,7 GB en precision completa), por lo que una RTX 4090 de 24 GB podria albergarlos, aunque el diseno apunta a Tensix.
- Despliegue: transformers para la variante bfp8 en bf16, y ttnn para el empaquetado nativo en Tensix; no se mencionan vLLM, llama.cpp, Ollama ni TGI para estas carpetas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/granite-3.0-8b-instruct-Tensix-BFP8 | 8.372.187.136 | no disponible | Apache 2.0 | Hugging Face, orientado a Tensix |
| ibm-granite/granite-3.0-8b-instruct | 8B (aprox.) | no disponible | Apache 2.0 | Hugging Face, formato original |
| Q4_K_M de llama.cpp (referencia de cuantizacion) | 8B (aprox.) | no disponible | Apache 2.0 (segun modelo base) | llama.cpp |

La comparativa se limita al modelo base y a la referencia Q4_K_M citada en la model card; no se dispone de datos de rendimiento de tareas para comparar con otras alternativas.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una perdida de calidad notable (KL medio 0,06716), superior a la de Q4_K_M (0,05921); no es recomendable para tareas sensibles a la fidelidad.
- La variante bfp8 mantiene un KL bajo (0,00120), pero sigue siendo una aproximacion al BF16 original.
- El repositorio esta orientado a hardware Tenstorrent; fuera de Tensix, la ruta practica es cargar la carpeta bfp8 en bf16 con transformers, lo que anula parte del ahorro de memoria.
- No se detallan los idiomas soportados por el modelo base; la evaluacion KL solo cubre ingles y coreano.
- No se han publicado benchmarks de tareas en la informacion disponible, por lo que no puede evaluarse el rendimiento en MMLU, HumanEval u otras pruebas.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; deben consultarse en la model card del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben documentarse en NOTICE segun indica la model card.
- El tamano del repositorio es de 49,0 GB, lo que exige descargar solo la carpeta necesaria mediante el parametro include.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix/blob/main/LICENSE
