# sankysys/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-GGUF-Ollama

## Resumen

Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-GGUF-Ollama es un reempaquetado en un unico fichero GGUF de la cuantizacion IQ3_XXS del modelo Qwen4-35B-A3B, realizada originalmente por ISTA-DASLab con la tecnica GSQ-RCO. El modelo base Qwen4-35B-A3B es un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen, con 56.376.690.560 parametros totales segun los pesos en safetensors del modelo original. El autor de este repositorio, sankysys, no ha recuantizado nada: se limita a fusionar los dos shards del release original (pesos y tabla de embeddings n-gram) en un solo fichero que Ollama puede cargar.

La relevancia de este artefacto es practica: el release original de ISTA-DASLab esta partido en dos ficheros GGUF (los pesos y una tabla de embeddings n-gram en Q8_0 que llama.cpp carga como shard 2), y Ollama no admite GGUF divididos. Este repositorio resuelve esa incompatibilidad manteniendo los tensores byte a byte y eliminando unicamente las claves de metadatos `split.*`. El resultado es un fichero de 37,3 GB ejecutable directamente con `ollama run`.

La ficha describe tanto el modelo base como este empaquetado concreto, e incluye las mediciones de rendimiento publicadas por el autor en una RTX 2080 Ti de 22 GB, que muestran que la tabla n-gram no se descarga a la GPU y por tanto el consumo de VRAM es muy inferior al tamano del fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | hasta 262.144 tokens (configuracion `num_ctx 262144` documentada por el autor) |
| Tipos de cuantizacion | IQ3_XXS (GSQ-RCO) para pesos; Q8_0 para la tabla n-gram (`per_layer_token_embd.weight`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero unico, 37,3 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de Qwen, con 56.376.690.560 parametros totales. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; estos datos corresponden a la model card del modelo base Qwen/Qwen4-35B-A3B, que no se ha incluido en la informacion proporcionada.

La innovacion tecnica destacable de este artefacto no esta en el entrenamiento sino en la cuantizacion y el empaquetado. La cuantizacion IQ3_XXS con GSQ-RCO la produce ISTA-DASLab e incluye una tabla de embeddings n-gram en Q8_0 que actua como shard 2 en llama.cpp. El reempaquetado de sankysys fusiona ambos shards en un unico GGUF conservando los tensores sin modificar y descartando solo los metadatos de division, mediante un script basado en gguf-py de llama.cpp (`merge_gguf.py`). El repositorio incluye un fichero `params` con los ajustes de muestreo recomendados en modo no-thinking (temperature 0.7, top_p 0.8, top_k 20) y la plantilla de chat se toma del propio GGUF.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y modo no-thinking: el autor documenta parametros de muestreo especificos para el modo no-thinking, lo que implica soporte de modos de razonamiento con etiquetas think.
- Capacidades multilingues: no disponibles en la informacion.
- Tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades de vision o audio: no disponibles en la informacion.
- Contexto largo: soporta hasta 262.144 tokens mediante configuracion de Ollama.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: gracias al bajo consumo de VRAM medido (14,4 GB a 8k de contexto y 20,9 GB a 256k, porque la tabla n-gram no se descarga a la GPU), el modelo cabe en tarjetas como la RTX 2080 Ti de 22 GB y permite ejecutar un MoE de 56B parametros totales en hardware de gama alta de consumo.
- Asistentes conversacionales de contexto largo: con 262.144 tokens de ventana se pueden procesar documentos extensos, historiales de conversacion prolongados o bases de codigo completas en una sola pasada, util para analisis de repositorios o resumen de documentacion tecnica.
- Procesamiento por lotes de prompts largos: el autor mide unos 1490 tok/s de procesamiento de prompt y 58-69 tok/s de generacion con un prompt de 49k tokens, cifras adecuadas para tareas de extraccion o clasificacion sobre documentos largos en local.
- Prototipado e investigacion sin dependencia de la nube: al ser un GGUF unico ejecutable con `ollama run`, sirve para experimentar con un modelo MoE grande en entornos aislados o con requisitos de privacidad, sin infraestructura de servidores.
- Evaluacion de cuantizaciones de baja precision: util para estudiar el impacto de IQ3_XXS con GSQ-RCO en la calidad frente al modelo original, ya que el autor remite a la model card de ISTA-DASLab para los numeros de calidad.
- Integracion en pipelines de Ollama: la compatibilidad con endpoints y el formato de fichero unico facilitan su uso en flujos automatizados basados en la API de Ollama para generacion de texto y tareas conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor remite a la model card de ISTA-DASLab para los numeros de calidad de la cuantizacion.

Rendimiento medido por el autor en una RTX 2080 Ti de 22 GB con Ollama 0.40.21:

| Metrica | Valor |
|---|---|
| VRAM a 8k de contexto | 14,4 GB (100% GPU) |
| VRAM a 256k de contexto | 20,9 GB (100% GPU) |
| Generacion (contexto corto) | ~71 tok/s |
| Generacion (prompt de 49k tokens) | ~58-69 tok/s |
| Procesamiento de prompt | ~1490 tok/s |

## Requisitos de hardware

- VRAM estimada: 14,4 GB a 8k de contexto y 20,9 GB a 256k de contexto, segun medicion del autor en RTX 2080 Ti 22 GB. La tabla n-gram no se descarga a la GPU, por lo que el consumo es muy inferior a los 37,3 GB del fichero.
- GPU recomendadas: el autor valida RTX 2080 Ti de 22 GB. Por consumo de VRAM, deberian ser viables GPUs consumer con 24 GB (RTX 3090, RTX 4090) y GPUs profesionales como A100 o H100, aunque no hay mediciones publicadas para estas.
- Cabe en GPU de consumo: si, al menos en RTX 2080 Ti 22 GB con colocacion 100% GPU a 8k y 256k de contexto.
- Opciones de despliegue: Ollama (soporte directo mediante `ollama run hf.co/...`); llama.cpp como base del formato GGUF; vLLM y TGI no estan documentados para este artefacto en la informacion disponible.
- Latencia y throughput: ~71 tok/s de generacion en contexto corto, ~58-69 tok/s con prompt de 49k tokens y ~1490 tok/s de procesamiento de prompt en RTX 2080 Ti.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion rigurosa. Como referencia estructural, el modelo base Qwen/Qwen4-35B-A3B (Apache-2.0, 56.376.690.560 parametros totales) y el release original de cuantizacion ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (misma cuantizacion IQ3_XXS en dos shards) son las unicas referencias directas, y este repositorio se diferencia de ellos unicamente por el empaquetado en un solo fichero.

## Limitaciones y advertencias

- Este repositorio no es un modelo entrenado: es un reempaquetado de la cuantizacion de ISTA-DASLab. Cualquier limitacion de calidad de la cuantizacion IQ3_XXS debe consultarse en la model card original.
- La cuantizacion IQ3_XXS es de baja precision (3 bits), lo que puede degradar el rendimiento frente al modelo en precision completa; no hay numeros de calidad publicados en la informacion disponible.
- El numero de parametros activos no esta confirmado en la informacion; el nombre A3B sugiere unos 3B activos, pero no se ha verificado.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni capacidades de tool calling del modelo base en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B y del release de ISTA-DASLab.
- El rendimiento medido corresponde a una unica GPU (RTX 2080 Ti 22 GB) y una version concreta de Ollama (0.40.21); en otro hardware o versiones los valores pueden diferir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre el empaquetado.
- La tabla n-gram no se descarga a la GPU, lo que reduce la VRAM pero puede afectar al rendimiento en funcion del backend.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sankysys/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-GGUF-Ollama
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion original: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Script de fusion: `merge_gguf.py` (incluido en el repositorio)
