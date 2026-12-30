# Xylolabs/Hy4.1-flash-EXL3-4.0bpw

## Resumen

Hy4.1-flash-EXL3-4.0bpw es una cuantizacion en formato EXL3 de 4,0 bits por peso del modelo multimodal tencent/Hy4.1-flash, publicada por Xylolabs el 24 de diciembre de 2026. Hy4.1-flash es el modelo de la familia Hy de Tencent mas optimizado en coste: 220.000 millones de parametros totales, de los que 64.000 millones corresponden a parametros Engram, con solo 12.000 millones activos por token merced a su arquitectura MoE. Este paquete redistribuye los pesos en safetensors compatibles con ExLlamaV3 v1.7.5 o superior y TabbyAPI, e incluye soporte de imagen y texto.

La relevancia de esta ficha practica es doble: por un lado, permite ejecutar un MoE multimodal de 220.000 millones de parametros en GPUs de alta gama (84 GB de VRAM en el modelo, 86 GB a 131.072 tokens de contexto) con una divergencia KL de 0,0150 respecto al modelo original en BF16 y un 97,4 % de acuerdo top-1; por otro, es una alternativa ligeramente mas compacta (114,7 GB frente a 115,4 GB) que otra cuantizacion publica de 4,0 bpw, con un 15 % menos de divergencia KL en las respuestas propias del modelo.

Se trata de una cuantizacion derivada, no de un modelo entrenado desde cero: la model card remite al modelo base para la descripcion completa de capacidades y remite a la Tencent Hy License Version 1.0 para el uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (texto e imagen) con parametros Engram; cuantizacion EXL3 sobre el modelo base tencent/Hy4.1-flash |
| Parametros totales | 220.000.000.000 segun la model card del modelo base; el repositorio declara 40.844.172.365 parametros de pesos en los metadatos del Hub (cifra no coincidente con la anterior, se reproduce tal cual) |
| Parametros activos | 12.000.000.000 (modelo base MoE) |
| Longitud de contexto | Hasta 131.072 tokens segun la model card (ejemplo de arranque con 32.768) |
| Tipos de cuantizacion | EXL3 de 4,0 bpw (esta version); tambien disponibles 3,0 bpw y 2,25 bpw en EXL3 y GGUF IQ4_XS, Q3_K_M e IQ3_S |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Tencent Hy License, Version 1.0 (license: other) |
| Formato de pesos | safetensors (EXL3/ExLlamaV3), mas fichero ngram_embedding.safetensors de 33 GB |

## Arquitectura y entrenamiento

El modelo base Hy4.1-flash es un mixture-of-experts multimodal con 220.000 millones de parametros totales, de los que 64.000 millones son parametros Engram, y 12.000 millones activos. La model card del modelo base destaca mejoras en tres ambitos: trabajo de conocimiento cotidiano, desarrollo frontend y computer use, ademas de una modalidad de razonamiento controlable (etiquetas think) desactivable mediante el parametro reasoning_effort con valor no_think. La model card del base menciona tambien decodificacion especulativa mediante DFly2.1.

Esta ficha corresponde a una cuantizacion post-entrenamiento de 4,0 bpw realizada con EXL3 y orientada a ExLlamaV3 y TabbyAPI. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card de la cuantizacion publica unicamente metricas de fidelidad frente al modelo BF16: divergencia KL sobre las respuestas propias del modelo (0,0150) y sobre WikiText-2 (0,0287) y un conjunto reservado (0,0319), con un 97,4 % de coincidencia top-1 con el modelo original, medidas en una H200. Se indica que las cuantizaciones por debajo de 4,5 bpw estan pensadas para entornos con memoria limitada.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Procesamiento multimodal imagen-texto: la pipeline declarada es image-text-to-text y el arranque sugerido activa el soporte de vision (--vision true).
- Razonamiento controlable: etiquetas think desactivables mediante `"reasoning_effort": "no_think"` en chat_template_kwargs.
- Desarrollo frontend y computer use, segun las mejoras destacadas del modelo base.
- Razonamiento de varios pasos y uso como agente dentro de servidores compatibles con la API de OpenAI (TabbyAPI).
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Atencion al cliente automatizada en ingles o chino: el modelo puede sostener conversaciones multiturno con hasta 131.072 tokens de contexto, lo que permite incorporar historial extenso y documentacion de producto en la misma ventana.
- Analisis de documentos con imagenes: al ser un modelo image-text-to-text, se puede usar para extraer informacion de capturas, formularios escaneados o graficos combinados con texto y razonamiento.
- Asistentes de computer use: integrado en TabbyAPI con soporte de vision, el modelo puede interpretar capturas de pantalla y decidir acciones dentro de un bucle de agente.
- Generacion de codigo de interfaz en pipelines de desarrollo: la model card del base destaca mejoras en frontend, por lo que la cuantizacion es apta para prototipar componentes web en local con un endpoint OpenAI-compatible.
- Exploracion en investigación con memoria de trabajo larga: el coste por token de un MoE con 12.000 millones de activos hace viable procesar corpus de decenas de miles de tokens en una GPU H200 con BF16 de referencia para comparar.
- Despliegue on-premise en entornos con restricciones de datos: la licencia Tencent Hy y la posibilidad de ejecutar en hardware propio (ExLlamaV3, TabbyAPI) encajan en organizaciones que no pueden enviar datos a APIs externas.
- Investigacion sobre cuantizacion: el paquete incluye metricas KL y top-1 frente a BF16 y se puede usar como referencia para evaluar el impacto de la cuantizacion en tareas multimodales.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente al modelo BF16 en una GPU H200 (menor es mejor en KL):

| Cuantizacion | Tamano | KL, respuestas propias | KL, WikiText-2 | KL, reservado | Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs GGUF IQ4_XS | 122,6 GB | 0,0164 | 0,0298 | 0,0340 | 97,3 % |
| **Xylolabs EXL3 4,0 bpw (esta ficha)** | **114,7 GB** | **0,0150** | **0,0287** | **0,0319** | **97,4 %** |
| Xylolabs GGUF Q3_K_M | 114,2 GB | 0,0186 | 0,0355 | 0,0450 | 97,1 % |
| Xylolabs GGUF IQ3_S | 107,9 GB | 0,0268 | 0,0460 | 0,0473 | 96,7 % |
| Xylolabs EXL3 3,0 bpw | 96,2 GB | 0,0421 | 0,0733 | 0,0655 | 95,7 % |
| Xylolabs EXL3 2,25 bpw | 74,4 GB | 0,0975 | 0,1433 | 0,1451 | 93,5 % |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion proporcionada. La model card indica que los textos, el metodo y la velocidad de evaluacion estan en BENCHMARKS.md junto con otros ficheros publicos.

## Requisitos de hardware

- VRAM en inferencia con esta cuantizacion: 84 GB en la GPU a contextos moderados y 86 GB con 131.072 tokens de contexto.
- Memoria adicional: 33 GB en SSD para ngram_embedding.safetensors, o en RAM con --ngram-ram true.
- GPU recomendadas: la model card muestra metricas en H200; el arranque requiere una GPU NVIDIA. No se detallan otros modelos concretos.
- GPU de consumo: no cabe en una RTX 4090 de 24 GB con esta version; la model card recomienda IQ3_XXS (GGUF) para tarjetas de 24 GB con 64 GB de RAM e IQ3_S para tarjetas de 32 GB (calculado, no ejecutado). La version EXL3 mas pequena, 2,25 bpw, necesita 51 GB de GPU.
- Frameworks de despliegue: ExLlamaV3 v1.7.5 o superior y TabbyAPI; el servidor atiende en http://127.0.0.1:5000/v1 con API key. En el ecosistema del modelo base se mencionan vLLM y SGLang, aunque no consta que esta cuantizacion EXL3 sea compatible con ellos.
- Latencia y throughput: no disponibles en la informacion proporcionada (solo se indica que la velocidad de evaluacion se recoge en BENCHMARKS.md).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs Hy4.1-flash EXL3 4,0 bpw | 220B totales / 12B activos (segun base) | 131.072 | KL 0,0150 (respuestas propias), top-1 97,4 % | Tencent Hy License 1.0 | Hugging Face |
| Xylolabs Hy4.1-flash GGUF IQ4_XS | 220B / 12B | 131.072 | KL 0,0164, top-1 97,3 % | Tencent Hy License 1.0 | Hugging Face |
| Xylolabs Hy4.1-flash EXL3 3,0 bpw | 220B / 12B | 131.072 | KL 0,0421, top-1 95,7 % | Tencent Hy License 1.0 | Hugging Face |
| Otra cuantizacion publica de 4,0 bpw (sin identificar en la card) | 220B / 12B | 131.072 | 115,4 GB, KL 0,0177 (respuestas propias) | no disponible | publica |

No se dispone de datos en la informacion proporcionada para comparar con modelos de otros fabricantes de tamano o tarea equivalente.

## Limitaciones y advertencias

- Es una cuantizacion de 4,0 bpw: introduce perdida de fidelidad respecto al BF16 (KL 0,0150 en respuestas propias) que puede ser relevante en tareas sensibles a la precision, como matematicas exactas o generacion de codigo critico.
- Idiomas soportados: solo ingles y chino; el castellano no figura entre los idiomas declarados.
- Riesgo de alucinacion: inherente a modelos generativos, no cuantificado en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos en la model card.
- Licencia: Tencent Hy License Version 1.0; antes de usar en produccion o comercialmente hay que revisar el fichero LICENSE y NOTICE, ya que la licencia se clasifica como "other" y no como permisiva estandar.
- Requiere ExLlamaV3 v1.7.5 o superior; versiones anteriores pueden no cargar los pesos.
- El modo de razonamiento con etiquetas think incrementa el consumo de tokens; para respuestas directas hay que enviar `"chat_template_kwargs": {"reasoning_effort": "no_think"}`.
- El fichero ngram_embedding.safetensors anade 33 GB de almacenamiento o RAM adicionales al despliegue.
- La discrepancia entre los 40.844.172.365 parametros de pesos declarados en el Hub y los 220.000 millones de parametros totales de la model card del base conviene verificarla antes de dimensionar infraestructura.

## Enlaces

- [Hugging Face: Xylolabs/Hy4.1-flash-EXL3-4.0bpw](https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-4.0bpw)
- [Modelo base: tencent/Hy4.1-flash](https://huggingface.co/tencent/Hy4.1-flash)
- [Version en chino de la model card del base](https://huggingface.co/tencent/Hy4.1-flash/blob/main/README_CN.md)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/hy4.1-flash-exl3-4.0bpw/)
- [ExLlamaV3](https://github.com/turboderp-org/exllamav3)
- [TabbyAPI](https://github.com/theroyallab/tabbyAPI)
- [Otras cuantizaciones de Xylolabs](https://huggingface.co/Xylolabs/models?search=Hy4.1-flash)
- [Ficheros GGUF de Xylolabs](https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF)
- [Xylolabs EXL3 3,0 bpw](https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-3.0bpw)
- [Xylolabs EXL3 2,25 bpw](https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-2.25bpw)
- [Web oficial de Hy4.1-flash](https://hy.tencent.ai/research/hy4-flash)
- [Repositorio GitHub de Hy4.1-flash](https://github.com/Tencent-Hunyuan/Hy4.1-flash)
- [ModelScope](https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash)
- [AtomGit](https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash)
- [Licencia Tencent Hy](https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-4.0bpw/blob/main/LICENSE)
- [NOTICE](https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-4.0bpw/blob/main/NOTICE)
- [BENCHMARKS.md](https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-4.0bpw/blob/main/BENCHMARKS.md)
- [Repositorio de Xylolabs para tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
