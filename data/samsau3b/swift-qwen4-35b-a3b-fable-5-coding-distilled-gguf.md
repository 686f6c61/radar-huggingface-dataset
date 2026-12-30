# samsau3b/Swift-Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF es una cuantizacion en formato GGUF de un ajuste fino por LoRA del modelo ukisai/Swift-Qwen4-35B-A3B, publicado por el usuario samsau3b. El ajuste se ha realizado sobre el dataset DSFFGFG456/fable-5-coding-and-debugging-traces con el objetivo declarado de mejorar la capacidad de programacion del modelo base imitando los patrones de codigo y de llamada a herramientas de Fable 5.

El modelo pertenece a la familia qwen4_moe, es decir, una arquitectura de mezcla de expertos (MoE) de la que el autor indica 35B en la denominacion y 3B activos. Los metadatos del Hub registran 56.376.690.560 parametros de pesos completos, lo que sugiere que las cifras del nombre comercial no se corresponden exactamente con el conteo almacenado en el repositorio. El repositorio ocupa 36,1 GB y se distribuye bajo licencia Apache 2.0, con 457 descargas y ningun "like" en el momento de la consulta.

Es relevante para desarrolladores que necesitan un modelo de codigo con soporte de tool calling ejecutable en infraestructura local mediante GGUF, aunque el propio autor advierte de que no hay metricas publicadas y de que el modelo es un experimento de ajuste fino con datos de un conjunto muy especifico. La etiqueta de pipeline es image-text-to-text, por lo que la model card sugiere capacidades multimodales de entrada, si bien no se documentan detalles al respecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (mezcla de expertos, segun etiquetas del Hub) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); la denominacion comercial indica 35B |
| Parametros activos | 3B (segun la denominacion del modelo; no confirmado en metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (no se detallan los niveles concretos incluidos en el repo) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 36,1 GB); el modelo base se distribuye en formato compatible con transformers |

## Arquitectura y entrenamiento

El modelo base ukisai/Swift-Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos de la familia Qwen4, con 56,3 mil millones de parametros totales segun los metadatos del Hub y una denominacion comercial que indica 35B totales y 3B activos por token. Sobre ese modelo se ha aplicado un ajuste fino con LoRA, segun la model card, entrenado con la libreria TRL de Hugging Face y acelerado con Unsloth, que el autor describe como "2x faster". No se especifican hiperparametros, numero de tokens de entrenamiento ni si hubo fases adicionales de RLHF o DPO.

Los datos de entrenamiento provienen del dataset DSFFGFG456/fable-5-coding-and-debugging-traces, orientado a trazas de programacion y depuracion. El objetivo declarado es copiar los patrones de codigo y de llamada a herramientas de Fable 5, lo que sugiere un ajuste centrado en formato de tool calling y en flujos de depuracion. No se documenta la composicion del dataset, su tamano ni los metodos de filtrado. Tampoco se describen innovaciones tecnicas propias mas alla del propio ajuste.

## Capacidades

- Generacion de texto y respuestas conversacionales, segun la etiqueta conversational del Hub.
- Programacion y depuracion: el ajuste se orienta explicitamente a mejorar la escritura de codigo y el diagnostico de errores.
- Llamada a herramientas y funciones (tool calling), inferida del objetivo declarado de replicar los patrones de tool calling de Fable 5.
- Razonamiento multi-paso y uso en agentes: no documentado de forma explicita, aunque el tool calling habilita flujos agenticos.
- Capacidades multimodales: la etiqueta pipeline es image-text-to-text, lo que indica entrada de imagen y texto, aunque no se detallan las tareas soportadas.
- Multilingue: limitado al ingles segun el campo language de los metadatos; no se declaran otros idiomas.
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Asistente de programacion local: el modelo puede generar y revisar codigo en ingles dentro de un entorno de desarrollo, aprovechando el ajuste sobre trazas de programacion y depuracion para reducir iteraciones de correccion.
- Depuracion automatizada en pipelines de integracion continua: integrado como paso de analisis de errores de compilacion o de tests fallidos, el ajuste orientado a debugging permite generar hipotesis de causa y parches candidatos antes de la revision humana.
- Agentes de codigo con tool calling: el modelo puede invocar herramientas (ejecucion de comandos, consulta de documentacion, lectura de ficheros) en bucles multi-paso gracias al ajuste especifico en patrones de llamada a herramientas.
- Despliegue en servidor de inferencia con text-generation-inference (TGI): el repositorio incluye la etiqueta TGI y el formato GGUF, de modo que puede servirse tras una API HTTP para equipos que trabajen con datos que no pueden salir de su infraestructura.
- Prototipado de asistentes conversacionales de soporte tecnico en ingles: con las etiquetas conversational y endpoints_compatible, el modelo se puede conectar a interfaces tipo chat para responder dudas tecnicas de desarrollo.
- Evaluacion comparativa de ajustes con LoRA: investigadores que quieran medir el impacto de un ajuste sobre trazas de codigo pueden usar este modelo como referencia frente al base ukisai/Swift-Qwen4-35B-A3B, aunque no haya metricas publicadas.
- Experimentos con entrada multimodal en local: la etiqueta image-text-to-text permite probar casos de imagen mas texto (por ejemplo, capturas de errores) con llama.cpp u otros runners GGUF que soporten modelos multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica explicitamente "No metrics yet" y no incluye tablas de MMLU, HumanEval, GSM8K ni equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: con 56,3 mil millones de parametros totales, en FP16 se requeririan aproximadamente 112 GB; en GGUF de 8 bits, en torno a 56 GB; en cuantizaciones de 4 bits, alrededor de 28-32 GB. Si la activacion efectiva es de 3B, la carga por token es menor, pero los pesos completos deben residir en memoria.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para cuantizaciones de 8 y 16 bits; en cuantizacion de 4 bits puede caber en una RTX 4090 de 24 GB solo si se aplica descarga parcial a CPU o se usan cuantizaciones mas agresivas con offload.
- GPU de consumo: no es esperable que quepa en GPUs de consumo de 24 GB o menos en cuantizacion 4 bits sin offload de CPU, dado el tamanio del repositorio (36,1 GB).
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (TGI, etiquetado en el repo), transformers con el modelo base en formato nativo y endpoints compatibles con Hugging Face.
- Latencia y throughput estimados: no disponibles. No hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF | 56,3B totales segun Hub; 35B/3B activos segun nombre | no disponible | Sin metricas publicadas | Apache 2.0 | GGUF en Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B (modelo base) | 56,3B totales segun Hub | no disponible | Sin metricas publicadas | no disponible en esta ficha | Modelo base referenciado |
| Otros modelos Qwen MoE de la misma familia | no disponible | no disponible | no disponible | Apache 2.0 (en otras variantes Qwen) | no disponible en esta ficha |

No se han identificado en la informacion proporcionada modelos comparables con datos verificables de tamano, contexto y rendimiento, por lo que la comparativa se limita a los datos del repositorio y de su modelo base.

## Limitaciones y advertencias

- Sin metricas: el autor declara expresamente que no hay metricas, por lo que no existe evidencia publicada de mejora sobre el modelo base.
- Idioma: los metadatos solo declaran ingles; no hay evaluacion de calidad en castellano ni en otros idiomas.
- Alucinacion: un ajuste de LoRA sobre un dataset especifico de codigo puede incrementar respuestas confiadas y erroneas fuera del dominio de programacion; no hay evaluacion de tasas de alucinacion.
- Sesgos conocidos: no documentados por el autor; la falta de informacion sobre la composicion del dataset impide evaluar sesgos del ajuste.
- Contexto: la longitud de contexto no aparece en los metadatos ni en la model card, lo que impide garantizar ventanas largas en produccion.
- Licencia: Apache 2.0 permite uso comercial, pero se requiere verificar que el modelo base y el dataset de entrenamiento no impongan restricciones adicionales que el autor no haya reflejado.
- Metadatos inconsistentes: la diferencia entre el nombre comercial (35B totales, 3B activos) y el conteo del Hub (56,3B) debe considerarse al estimar requisitos de memoria.
- Consistencia del ajuste: el dataset de trazas es de un unico origen y se desconoce su tamano; el ajuste puede sobreajustarse al estilo de Fable 5 y degradar otras capacidades del modelo base.
- Capacidades multimodales: aunque la etiqueta pipeline es image-text-to-text, no se documenta la calidad ni los casos soportados para entrada de imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samsau3b/Swift-Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Modelo base: ukisai/Swift-Qwen4-35B-A3B (referenciado en los metadatos; no se incluye URL directa en la informacion proporcionada)
- Dataset de entrenamiento: DSFFGFG456/fable-5-coding-and-debugging-traces (referenciado en los metadatos; no se incluye URL directa)
- Unsloth: https://github.com/unslothai/unsloth
