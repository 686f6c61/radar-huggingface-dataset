# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-r6

## Resumen

Qwen3.5-0.8B-JRAG-Reader-r6 es un modelo de generacion de texto en japones desarrollado por el usuario ryusuke8318, obtenido mediante ajuste fino con LoRA del modelo base Qwen/Qwen3.5-0.8B y posterior fusion de pesos. Su proposito es concreto: actuar como "lector" (reader) en pipelines de generacion aumentada por recuperacion (RAG) sobre Wikipedia en japones, devolviendo la respuesta y el identificador del fragmento de contexto (chunk) que la respalda en formato JSON.

El modelo cuenta con 873.438.784 parametros (unos 0,87 mil millones), lo que lo situa en la categoria de modelos pequenos aptos para inferencia en hardware modesto. Se entreno durante 2 epocas en precision bf16 sobre datos derivados de JSQuAD, JEMHopQA, JaQuAD y auto-wiki-qa, aproximadamente 7.048 ejemplos con contextos recuperados mediante busqueda multietapa.

Su relevancia radica en que ofrece un componente especializado de extraction de respuestas con trazabilidad de fuente (el campo `chunk_id`), un patron cada vez mas demandado en sistemas RAG de produccion que necesitan citar evidencia. La documentacion publicada es muy escueta: no se publican benchmarks, detalles de la arquitectura interna ni metricas de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura de Qwen3.5, detalles concretos no disponibles) |
| Parametros totales | 873.438.784 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; se desconoce si hay GGUF u otras variantes) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de 0,8 mil millones de parametros del ecosistema Qwen. Sobre el se aplica un ajuste fino con LoRA durante 2 epocas en precision bf16, y posteriormente se fusionan los adaptadores en los pesos base. No se proporcionan detalles adicionales sobre la arquitectura interna (tipo de atencion, parametros de capas, etc.) ni sobre hiperparametros del LoRA (rango, alpha, tasa de aprendizaje).

Los datos de entrenamiento combinan conjuntos publicos en japones: JSQuAD (JGLUE), JEMHopQA, JaQuAD y auto-wiki-qa. Ademas, aproximádamente la mitad del conjunto consiste en preguntas de dos etapas construidas mecanicamente uniendo preguntas de JSQuAD, JaQuAD y auto-wiki-qa con el nombre del articulo; aproximadamente la mitad de esas preguntas tienen respuesta numerica. El contexto se recupero con el mismo esquema de busqueda multietapa usado en el notebook de envio, generando 7.048 ejemplos. El autor indica que no hay solapamiento entre el conjunto de entrenamiento y su propio conjunto de evaluacion (mismas preguntas y fragmentos de evidencia). Todo el procesamiento sobre los datos es mecanico: conversion de formato y emparejamiento con contextos, sin correccion manual.

El formato de entrada coincide con el `answer_prompt` del notebook de referencia y la salida esperada es un objeto JSON con las claves `answer` y `chunk_id`. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Extraccion de respuestas en japones sobre fragmentos de contexto recuperados (tarea de question answering extractiva/generativa).
- Salida estructurada en JSON con los campos `answer` y `chunk_id`, lo que permite trazar la respuesta a un fragmento de evidencia concreto.
- Manejo de preguntas de dos etapas (multi-hop) construidas mecanicamente, segun el diseno del conjunto de entrenamiento.
- Respuestas a preguntas con componente numerico (aproximadamente la mitad del entrenamiento).
- Generacion de texto y modo conversacional, segun los tags del Hub.
- Soporte de tool calling y function calling: no disponible.
- Capacidades de agentes o razonamiento multi-paso autonomo: no disponibles (el multi-hop se limita al patron de preguntas de dos etapas descrito).
- Capacidades multilingues: limitadas al japones, unico idioma declarado.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Lectura en pipelines RAG sobre Wikipedia en japones: el modelo encaja directamente como componente `reader` encargado de extraer la respuesta de los fragmentos recuperados y devolver el identificador del fragmento que la sustenta.
- Sistemas de busqueda con citas verificables: gracias a la salida JSON con `chunk_id`, permite construir interfaces que muestran al usuario la fuente exacta de cada respuesta.
- Preguntas encadenadas (dos etapas): su entrenamiento con preguntas unidas por nombre de articulo lo hace adecuado para consultas que requieren primero identificar una entidad y luego responder sobre ella.
- Preguntas sobre datos numericos en articulos: aproximadamente la mitad del entrenamiento incluye respuestas numericas, cubriendo consultas de conteo, fechas o magnitudes dentro de textos.
- Desarrollo y validacion rapida de pipelines RAG de bajo coste: con menos de 1.000 millones de parametros, sirve para prototipar el flujo completo (recuperacion + generacion + evaluacion) en equipos sin GPUs grandes antes de escalar a modelos mayores.
- Evaluacion de conjuntos de datos japoneses: el autor lo entreno pensando en el benchmark de la tarea de RAG de Wikipedia en japones, por lo que puede emplearse como referencia en experimentos de recuperacion y comparacion de estrategias de chunking.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 0,87 mil millones de parametros en bf16 (~1,75 GB solo para pesos), la inferencia ronda los 2-3 GB de VRAM incluyendo overhead; en cuantizacion de 8 bits bajaría a ~1-1,5 GB y en 4 bits a menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; modelos como RTX 3060/4070/4090 la ejecutan sin problema. En entornos de servidor, A10G, L4, L40S, A100 o H100 son suficientes con holgura.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU NVIDIA moderna (desde GTX 1660 / RTX 3060 en adelante) e incluso en Apple Silicon mediante Metal.
- Opciones de despliegue: vLLM, llama.cpp (si se generan GGUF a partir de los safetensors), Ollama (mediante conversion previa), TGI (con soporte para la arquitectura Qwen3.5) y transformers directamente en Python.
- Latencia y throughput estimados: no disponibles en la documentacion. Como referencia orientativa, un modelo de ~0,8B en una GPU moderna producira decenas a cientos de tokens por segundo, pero no hay mediciones publicadas para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-r6 | 873 M | No disponible | ja | Apache-2.0 | Hub (242 descargas) | Fine-tune especializado para lectura RAG en japones |
| Qwen/Qwen3.5-0.8B (base) | ~800 M | No disponible | Multilingue | Apache-2.0 | Hub | Modelo base generalista; no especializado en japon ni en formato JSON con `chunk_id` |
| Otros modelos 1B clase instruct para japones (p. ej. familia small de Qwen2.5, Gemma 3 1B, LFM2-1.2B) | ~1-1.3 B | Variable | Multilingue | Varía (Apache-2.0 / Gemma licence) | Hub | Comparación orientativa: mayor generabilidad pero sin salida JSON trazada a `chunk_id`; no se dispone de evaluacion comparativa concreto |

No se dispone de datos de rendimiento comparado entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No hay benchmarks ni evaluacion publicada del modelo, por lo que no es posible verificar su calidad de respuesta ni que el fondo de `chunk_id` funcione correctamente en todos los casos.
- El modelo esta especializado en japones y en la tarea concreta de lectura RAG sobre Wikipedia; su uso fuera de ese dominio (otro idioma, otro tipo de documentos, tareas generales de generacion) producira resultados suboptimos.
- La longitud de contexto no esta especificada; aunque heredara la del base Qwen3.5-0.8B, el entrenamiento con contextos recuperados acota su comportamiento optimo a fragmentos cortos o medianos.
- Hiperparametros del LoRA, tamanos de contexto de entrenamiento y detalles de la mezcla de datos no estan documentados, lo que limita la reproducibilidad.
- Riesgo de alucinacion: no se ha publicado ninguna evaluacion de fidelidad; en un modelo de 0,8B es previsible que la salida JSON sea vulnerable a malformacion cuando la respuesta no esta en el contexto.
- Sesgos: no se dispone de analisis de sesgo; el entrenamiento sobre conjuntos publicos en japones puede heredar los sesgos de esas fuentes.
- Licencia Apache-2.0 para los pesos del fine-tune, pero los datos de entrenamiento derivan de fuentes con CC BY-SA (JSQuAD, JEMHopQA, auto-wiki-qa: CC BY-SA 4.0; JaQuAD: CC BY-SA 3.0), lo que implica obligaciones de atribucion y share-alike sobre los datos derivados y sobre el conjunto de chunks distribuitos, aunque la licencia del modelo sea permisiva.
- El modelo es una adaptacion de Qwen/Qwen3.5-0.8B, por lo que tambien aplican los terminos y caveats del modelo base (licencia Apache-2.0 y politicas de uso de Qwen).
- Con solo 242 descargas y 0 likes, la validacion por la comunidad es practicamente nula; la fiabilidad en produccion no esta contrastada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
