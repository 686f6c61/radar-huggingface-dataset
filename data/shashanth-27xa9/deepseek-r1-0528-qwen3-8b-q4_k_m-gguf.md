# shashanth-27xA9/DeepSeek-R1-0528-Qwen3-8B-Q4_K_M-GGUF

## Resumen

Este repositorio contiene una cuantizacion GGUF en formato Q4_K_M del modelo `deepseek-ai/DeepSeek-R1-0528-Qwen3-8B`, un modelo de lenguaje de 8.190.735.360 parametros derivado de la familia Qwen3 y ajustado con la metodologia de razonamiento de DeepSeek-R1 (version 0528). El autor de la cuantizacion es el usuario de Hugging Face `shashanth-27xA9`, que publica el artefacto listo para su uso en `llama.cpp` y Ollama.

El problema que resuelve es la distribucion de un modelo de razonamiento de ~8B parametros en un unico fichero GGUF de 4,68 GB (tamano total del repo: 5,0 GB), lo que permite ejecutarlo en GPUs de consumo y en CPU con cuantizacion de 4 bits. La cuantizacion se ha generado con las herramientas oficiales de `llama.cpp` (`convert_hf_to_gguf.py` y `llama-quantize`) y el autor indica que ha sido verificada mediante pruebas de inferencia.

Es relevante porque combina el linaje de razonamiento de DeepSeek-R1 con la base Qwen3-8B en un formato de despliegue local inmediato, con licencia MIT y compatibilidad con endpoints. No se dispone de informacion sobre la longitud de contexto, los datos de entrenamiento ni resultados de benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de Qwen3, familia transformer; no se detalla en la informacion disponible) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | ingles (tag `en`) |
| Licencia | MIT |
| Formato de pesos | GGUF (layout estandar <= 4D, compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `deepseek-ai/DeepSeek-R1-0528-Qwen3-8B`. Por el nombre y los tags se infiere que se trata de un modelo de la familia Qwen3 de 8B parametros ajustado o destilado con la metodologia de razonamiento de DeepSeek-R1 en su version 0528. El repositorio solo documenta el proceso de cuantizacion: conversion con `convert_hf_to_gguf.py` y cuantizacion con `llama-quantize` de `llama.cpp`, con verificacion del esquema de tensores y pruebas de inferencia.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO o tecnicas de refuerzo para razonamiento, ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). Cualquier afirmacion al respecto requeriria consultar la model card del modelo base.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento explicito por el linaje DeepSeek-R1; la model card no detalla el formato de las etiquetas think, aunque el autor etiqueta el modelo como `deepseek-r1`.
- Ejecucion local mediante `llama.cpp` y Ollama con el fichero GGUF Q4_K_M.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el tag `language: en`.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo: cargar el GGUF Q4_K_M (4,68 GB) en `llama.cpp` u Ollama para disponer de un modelo de razonamiento de 8B sin conexion a servicios en la nube.
- Prototipado de asistentes conversacionales en ingles: el tag `conversational` y el pipeline de generacion de texto permiten montar un chatbot multi-turno local con Ollama (`ollama run hf.co/shashanth-27xA9/DeepSeek-R1-0528-Qwen3-8B-Q4_K_M-GGUF`).
- Evaluacion de modelos de razonamiento en entornos con recursos limitados: al ocupar menos de 5 GB en disco y caber en GPUs de consumo, sirve para comparar la calidad de razonamiento de DeepSeek-R1 en 8B frente a alternativas antes de escalar a modelos mayores.
- Integracion en pipelines de generacion de texto por lotes en CPU: la cuantizacion Q4_K_M reduce el ancho de banda de memoria, lo que permite procesar lotes en servidores sin GPU.
- Desarrollo de aplicaciones con requisitos de licencia permisiva: la licencia MIT del repositorio facilita la incorporacion del artefacto en productos internos o comerciales, sujeto siempre a los terminos del modelo base.
- Educacion e investigacion reproducible: los notebooks de Kaggle enlazados (constructor del GGUF y starter de GPU) permiten reproducir la cuantizacion y probar el modelo en un entorno gratuito de GPU.
- Despliegue en entornos de borde con `llama.cpp`: el layout GGUF estandar <= 4D es compatible con implementaciones ligeras en dispositivos con memoria limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa 4,68 GB; se necesitan aproximadamente 5-6 GB de memoria (VRAM o RAM) para cargar los pesos y una cantidad adicional para la cache KV, cuyo tamano depende de la longitud de contexto (no disponible).
- GPU recomendadas: no se especifican en la informacion disponible. Por el tamano del fichero, GPUs de consumo con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 3070, RTX 4070, RTX 4090) deberian poder alojar los pesos en Q4_K_M, aunque no hay datos oficiales de rendimiento.
- Cabe en GPU de consumo: si, previsiblemente en modelos con 8 GB de VRAM o superiores; no se confirma con mediciones publicadas en la informacion disponible.
- Opciones de despliegue: `llama.cpp` y Ollama (comando documentado en la model card); compatibilidad con endpoints del Hub. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponible.
- Entorno de prueba documentado: notebooks de Kaggle para construir el GGUF y un starter de GPU de un clic.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| shashanth-27xA9/DeepSeek-R1-0528-Qwen3-8B-Q4_K_M-GGUF | 8.190.735.360 | no disponible | MIT | GGUF Q4_K_M | Hugging Face, Ollama |
| deepseek-ai/DeepSeek-R1-0528-Qwen3-8B | 8.190.735.360 | no disponible | no disponible en la informacion | pesos originales del modelo base | Hugging Face |
| Otras alternativas de ~8B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible es con el modelo base `deepseek-ai/DeepSeek-R1-0528-Qwen3-8B`, del que este repositorio es una cuantizacion Q4_K_M. No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al ser un modelo entrenado principalmente en ingles, es probable que presente sesgos propios de ese corpus, pero no hay datos confirmados.
- Riesgo de alucinacion: no se cuantifica en la informacion disponible; los modelos de razonamiento de 8B pueden generar cadenas de razonamiento plausibles pero incorrectas.
- Limitaciones de contexto o idioma: el tag de idioma es unicamente `en` y no se publica la longitud de contexto, lo que impide garantizar un rendimiento fiable en castellano o en conversaciones largas.
- Restricciones de licencia: el repositorio declara licencia MIT, pero el uso comercial debe verificar tambien la licencia del modelo base `deepseek-ai/DeepSeek-R1-0528-Qwen3-8B`, que no se detalla en la informacion proporcionada.
- La cuantizacion Q4_K_M introduce perdida de precision respecto a los pesos originales; la model card no incluye metricas de degradacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- No se documentan soporte de tool calling, agentes ni multimodalidad; no deben asumirse en produccion.
- La verificacion del autor se limita a pruebas de inferencia sin resultados publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shashanth-27xA9/DeepSeek-R1-0528-Qwen3-8B-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B
- Notebook de construccion del GGUF (Kaggle): https://www.kaggle.com/code/hariniathukuri/deepseek-r1-0528-qwen3-8b-q4-k-m-gguf-builder
- Starter de GPU de un clic (Kaggle): https://www.kaggle.com/code/hariniathukuri/deepseek-r1-0528-qwen3-8b-1-click-starter
- Comando Ollama: `ollama run hf.co/shashanth-27xA9/DeepSeek-R1-0528-Qwen3-8B-Q4_K_M-GGUF`
