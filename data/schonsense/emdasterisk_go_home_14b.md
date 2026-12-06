# schonsense/emdasterisk_go_home_14B

## Resumen

emdasterisk_go_home_14B es un ajuste fino del modelo multimodal Ministral-3-14B-Instruct-2512-BF16 de Mistral AI, publicado por el usuario schonsense bajo licencia Apache 2.0. El objetivo declarado del autor es reducir el uso no deseado de asteriscos y guiones largos (em dashes) en las respuestas generadas, manteniendo las capacidades del modelo base. Se trata de un modelo completo con pesos nativos fusionados, no de un paquete de adaptadores PEFT.

El modelo conserva la arquitectura del base: un transformer multimodal con pipeline image-text-to-text, 13.945 millones de parametros y soporte de vision. El ajuste se realizo mediante LoRA de rango 16 aplicado a 280 proyecciones del decodificador de texto y 13 deltas de filas del cabezal de salida, entrenado con IPO y SFT sobre pares elegidos durante dos pasadas sobre un manifiesto de 1779 pares.

Es relevante para quienes necesitan un modelo conversacional multimodal con estilos de salida controlados, aunque su adopcion es muy reducida (97 descargas, 0 likes) y el propio autor advierte que las pruebas realizadas no garantizan la retencion amplia de capacidades ni la eliminacion total de la puntuacion objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Ministral-3-14B-Instruct-2512 |
| Parametros totales | 13.945.031.680 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el autor indica conservar los dtypes de almacenamiento originales) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-14B-Instruct-2512-BF16 (revision `3cea74c1ebaf5ce5f5a2553de470e2ceab825142`) y conserva su arquitectura multimodal completa: decodificador de texto, modulos de vision y proyector multimodal. El ajuste consistio en actualizaciones LoRA de rango 16 sobre 280 proyecciones del decodificador de texto y 13 deltas de filas seleccionadas del cabezal de salida, fusionadas en los pesos nativos. Los embeddings de entrada, los modulos de vision, el proyector multimodal y las filas no seleccionadas del cabezal permanecieron congelados.

El entrenamiento utilizo IPO adaptativo combinado con SFT sobre respuestas elegidas, sobre 1779 pares de entrenamiento (de un corpus preparado de 2042 pares, excluyendo los de evaluacion), con dos pasadas sobre el mismo manifiesto, batch efectivo de 16, learning rate pico de 1e-6 para LoRA y 1e-7 para las filas del cabezal, y warmup en la primera pasada completa. La ejecucion corresponde a `production-dp-20261109T071800`, actualizacion de optimizador 224. El autor publica ficheros de procedencia (`TRAINING_LINEAGE.json`, `EXPORT.json`) con checksums.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Ministral-3-14B-Instruct.
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text), con vision conservada intacta respecto al base.
- Razonamiento y matematicas basicas: el diagnostico interno de GSM8K de 12 items obtuvo 12/12.
- Control estilistico de puntuacion: reduccion pretendida de asteriscos y guiones largos.
- Tool calling y function calling: no confirmado en la informacion disponible; depende de las capacidades del base.
- Soporte de agentes y razonamiento multi-paso: no evaluado en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion.

## Casos de uso

- Generacion de texto con estilo controlado: util en pipelines donde la salida se inserta en plantillas o interfaces que no toleran asteriscos ni guiones largos, aprovechando el ajuste especifico del modelo.
- Procesamiento de documentos con imagenes: al conservar los modulos de vision del base, puede usarse para extraer y describir contenido de capturas, formularios o diagramas junto con texto.
- Asistentes conversacionales de dominio acotado: el formato chat nativo y el tokenizer incluidos permiten desplegarlo en aplicaciones de dialogo multi-turno.
- Evaluacion comparativa de estilos de salida: sirve como referencia para estudiar como el ajuste IPO/LoRA afecta a la puntuacion sin reentrenar desde cero.
- Prototipado en investigacion: su licencia Apache 2.0 y su publicacion de procedencia lo hacen util para experimentos reproducibles sobre fusion de LoRA en modelos multimodales.
- Tareas de razonamiento matematico simple: el diagnostico GSM8K sugiere que conserva capacidad basica para problemas aritmeticos de pocos pasos, adecuado para validaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la informacion disponible. El autor unicamente reporta diagnosticos internos:

| Prueba | Resultado | Notas |
|---|---|---|
| Exportacion nativa T2 | 28/28 generaciones sin fallos de ejecucion | 3 casos alcanzaron el limite de presupuesto de salida |
| GSM8K diagnostico | 12/12 | Conjunto de solo 12 items; no representativo de capacidad amplia |
| Evaluacion multimodal | no realizada | El suite de evaluacion no cubrio vision |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 28 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 32 GB o mas.
- Cuantizacion a 8 bits: alrededor de 14-16 GB de VRAM; a 4 bits: alrededor de 8-10 GB, aunque el autor no publica versiones GGUF ni cuantizadas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para BF16 sin cuantizar. En consumer, RTX 4090 (24 GB) requeriria cuantizacion para caber con contexto amplio.
- Cabe en GPU consumer: si, con cuantizacion (RTX 3090/4090 de 24 GB en 8 bits o 4 bits), condicionado a convertir los pesos, ya que el repo solo incluye safetensors BF16.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText.from_pretrained` y `dtype=torch.bfloat16` (metodo indicado por el autor); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| emdasterisk_go_home_14B | 13.945 M | no disponible | Apache 2.0 | Ajuste LoRA fusionado sobre Ministral-3-14B; 97 descargas |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 | no disponible en la informacion | no disponible | Apache 2.0 (segun base) | Modelo base original de Mistral AI; referencia de capacidades |
| schonsense/emdasterisk_doublequash_14B | no disponible | no disponible | no disponible | Version indicada por el autor como `new_version` del mismo linaje |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que los diagnosticos realizados no establecen retencion amplia de capacidades ni garantizan la eliminacion de la puntuacion objetivo.
- El comportamiento multimodal no fue evaluado por el suite de pruebas del autor; el rendimiento en tareas de vision es incierto.
- El ajuste se entreno sobre un corpus pequeno (1779 pares) y dos pasadas, lo que aumenta el riesgo de sobreajuste estilistico y de degradacion en dominios no cubiertos.
- Riesgo de alucinacion inherente al modelo base, no mitigado por este ajuste.
- Idiomas soportados no documentados; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Longitud de contexto no documentada en la ficha; conviene verificar la del modelo base antes de usarlo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias; el modelo tiene adopcion minima (97 descargas, 0 likes) y no ha sido validado por terceros.
- No se incluyen ejemplos de entrenamiento ni prompts de evaluacion privados, lo que limita la auditoria del ajuste.
- El autor recomienda usar el tokenizer, processor y chat template incluidos; ignorarlos puede degradar la calidad de las respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/schonsense/emdasterisk_go_home_14B
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Nueva version indicada por el autor: https://huggingface.co/schonsense/emdasterisk_doublequash_14B
- Ficheros de procedencia incluidos en el repo: `TRAINING_LINEAGE.json`, `EXPORT.json`, `BASE_MODEL_CARD.md` (disponibles en la pagina del modelo)
