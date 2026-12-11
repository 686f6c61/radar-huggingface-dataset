# Xylolabs/granite-3.3-8b-instruct-Tenstorrent-Tensix

## Resumen

Esta ficha describe una cuantizacion del modelo ibm-granite/granite-3.3-8b-instruct, publicada por Xylolabs bajo el identificador Xylolabs/granite-3.3-8b-instruct-Tenstorrent-Tensix. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion de los pesos originales de IBM a formatos de bloque flotante (block-floating-point) pensados para ejecutarse sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole, conjunto de instrucciones Tensix). El objetivo es permitir que un transformer de 8.000 millones de parametros se ejecute de forma nativa en hardware Tensix sin depender de GPU tradicionales.

El modelo base, granite-3.3-8b-instruct, es un transformer decoder-only denso de IBM orientado a generacion de texto e instrucciones. La version de Xylolabs mantiene la semantica del modelo original pero reemplaza los pesos de atencion y MLP por bfloat8_b (BFP8), dejando el resto en bf16. Segun la model card, la divergencia respecto a BF16 medida en KL es de 0,00262 sobre 15.840 posiciones de texto en ingles y coreano.

Su relevancia actual es practica: demuestra un pipeline reproducible de cuantizacion para NPU Tensix, con scripts de empaquetado (pack_tensix.py) y verificacion (verify_grid.py), y con dos carpetas de pesos (bfp8/ y bfp8-packed/). Es un artefacto de despliegue, no una mejora de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada del modelo base) |
| Parametros totales | 8.000 millones (aproximado, segun el nombre del modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP8 (bfloat8_b) en atencion y MLP; resto en bf16; carpeta empaquetada en tiles Tensix |
| Idiomas soportados | no disponible en la informacion proporcionada (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; carpetas bfp8/ y bfp8-packed/ (tiles Tensix); incluye quant4.json e index de safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base de IBM, un transformer decoder-only denso de aproximadamente 8.000 millones de parametros. Esta publicacion no entrena ni afina el modelo: parte de los pesos de ibm-granite/granite-3.3-8b-instruct y aplica una cuantizacion de bloque flotante. Concretamente, las matrices de atencion y de las capas MLP se almacenan en bfloat8_b, mientras que el resto de tensores permanece en bf16. El repositorio incluye un archivo quant4.json que describe, capa por capa, el formato aplicado (bfp4 o bfp8), y un indice de safetensors que mapea cada tensor a su shard.

La innovacion tecnica esta en el empaquetado para Tensix. La carpeta bfp8-packed/ contiene los mismos valores que bfp8/ pero almacenados como bytes de tile Tensix, lo que permite cargarlos directamente con tensix-runner (commit 1cd8d64 o posterior). Segun la model card, la comparacion tensor a tensor entre ambas carpetas es identica salvo el signo del cero (-0,0 se carga como +0,0), por lo que las metricas de precision de bfp8/ aplican tambien a la version empaquetada. No se documentan datos de entrenamiento adicionales, RLHF ni DPO en esta publicacion; esos detalles corresponden a la model card del modelo base.

## Capacidades

- Generacion de texto e instrucciones, heredadas del modelo base granite-3.3-8b-instruct.
- Razonamiento y respuesta a instrucciones en formato chat mediante apply_chat_template.
- Ejecucion nativa en NPU Tenstorrent Tensix (Wormhole, Blackhole) a traves de ttnn y tt-metal.
- Carga en Transformers estandar con dtype bfloat16 y device_map auto desde la carpeta bfp8/.
- Empaquetado y verificacion de tiles Tensix con los scripts incluidos (pack_tensix.py, verify_grid.py), incluyendo round-trip con --device.
- Evaluacion de fidelidad respecto a BF16 mediante KL sobre texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat.
- Capacidades especificas del modelo base (tool calling, agentes, multilingue) no estan verificadas en esta publicacion y deben consultarse en la model card de IBM.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar la carpeta bfp8-packed/ con tensix-runner para servir generacion de texto en NPU Wormhole o Blackhole sin GPU, aprovechando el formato de tile nativo.
- Prototipado en Transformers: usar la carpeta bfp8/ con AutoModelForCausalLM y dtype bfloat16 para validar respuestas antes de pasar al hardware Tensix, manteniendo la misma semantica de pesos.
- Investigacion en cuantizacion: comparar la divergencia KL (0,00262) frente a BF16 y frente a referencias como Q4_K_M para estudiar el impacto de BFP8 en atencion y MLP.
- Validacion de pipelines de empaquetado: ejecutar pack_tensix.py y verify_grid.py en CI para comprobar que los tiles empaquetados reproducen los valores de la carpeta sin empaquetar.
- Evaluacion de fidelidad multilingue: reproducir el calculo de KL sobre WikiText-2 y Wikipedia en coreano para medir la degradacion en distintos idiomas y plantillas.
- Integracion en entornos de inference con ttnn: convertir una matriz concreta (por ejemplo, model.layers.0.mlp.down_proj.weight) a ttnn.bfloat8_b en TILE_LAYOUT y verificar igualdad con to_torch, como paso previo a montar el grafo completo.
- Base para experimentos de despliegue en borde: usar el modelo cuantizado como referencia para medir latencia y consumo en NPU frente a alternativas en GPU.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL medio a BF16 (bfp8/) | 0,00262 |
| Cobertura de la evaluacion KL | 15.840 posiciones (WikiText-2 test y Wikipedia en coreano; texto plano y plantilla de chat) |
| Limite de referencia | 1,5 veces el KL de Q4_K_M |
| Tamano empaquetado bfp8/ | 8,871 GB |
| Tamano empaquetado bfp8-packed/ | 9,277 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; la model card remite a BENCHMARKS.md para la comparacion completa con rivales.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra de VRAM; el modelo esta pensado para NPU Tensix. El tamano de pesos empaquetados es de 8,871 GB (bfp8/) y 9,277 GB (bfp8-packed/).
- GPU: la carga en Transformers con dtype bfloat16 requiere memoria suficiente para los pesos en bf16; no se especifican GPU concretas en la informacion proporcionada.
- Consumer GPU: no se confirma compatibilidad ni modelo concreto en la informacion disponible.
- Despliegue: tensix-runner (commit 1cd8d64 o posterior) para bfp8-packed/; ttnn/tt-metal para ejecucion en Tensix; Transformers para la carpeta bfp8/.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-3.3-8b-instruct-Tenstorrent-Tensix | ~8.000 M | no disponible | BFP8 para Tensix; safetensors | Apache 2.0 | Hugging Face |
| ibm-granite/granite-3.3-8b-instruct | ~8.000 M | no disponible | BF16; safetensors | Apache 2.0 | Hugging Face |
| Referencia Q4_K_M (mencionada en la model card) | no disponible | no disponible | Cuantizacion de 4 bits | no disponible | no disponible |

La comparacion se limita al modelo base y a la referencia Q4_K_M citada; no se dispone de datos de rendimiento por tarea para establecer una comparativa cuantitativa con otras alternativas.

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo nuevo: hereda los sesgos y limitaciones del modelo base de IBM.
- La divergencia KL de 0,00262 implica una degradacion medible respecto a BF16; puede afectar a tareas sensibles a la precision numerica.
- La evaluacion de fidelidad cubre solo ingles y coreano; el comportamiento en otros idiomas no esta verificado en esta publicacion.
- No se documentan resultados de benchmarks de tareas en la informacion disponible; no debe asumirse un rendimiento equivalente al modelo original sin medirlo.
- El formato esta orientado a NPU Tensix; la ejecucion en GPU requiere la ruta de Transformers y no aprovecha el empaquetado en tiles.
- La carpeta bfp8-packed/ exige tensix-runner 1cd8d64 o posterior; versiones anteriores pueden no cargarla correctamente.
- Licencia Apache 2.0, compatible con uso comercial, pero deben respetarse las condiciones del modelo base y el archivo NOTICE con los cambios realizados.
- Riesgo de alucinacion y de errores en generacion de codigo o matematicas, propio de un modelo de 8.000 millones de parametros; requiere validacion en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-instruct
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Comparativa completa de benchmarks: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-Tenstorrent-Tensix/blob/main/LICENSE
