# ridloabelian/nusafin-qwen3-8b-gguf

## Resumen

NusaFin-8B v1.0 es un ajuste fino (fine-tuning) del modelo Qwen3-8B de Alibaba, desarrollado por el usuario ridloabelian, orientado especificamente a la generacion de consultas SQL (text-to-SQL) en el dominio financiero y administrativo indonesio. El modelo parte de la base Qwen/Qwen3-8B y se entrena mediante un adaptador LoRA sobre el que se construye esta version cuantizada en formato GGUF, pensada para su despliegue local con llama.cpp y Ollama.

La relevancia del modelo reside en su especializacion vertical: segun la model card, mejora la precision verificable exacta del 13,89 % al 63,06 % sobre un conjunto de evaluacion no visto de 360 ejemplos, y la precision de ejecucion sobre SQLite (n=60) pasa del 0,00 % al 66,67 %. Ademas, el ajuste consigue que el modelo mantenga la pureza del idioma indonesio en sus etiquetas think al 100 %, un problema habitual en modelos multilingues de base.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en formato GGUF (cuantizacion Q4_K_M de 4,68 GB y un adaptador LoRA en F16 de 166,5 MB). El repositorio ocupa 5,2 GB en total. No dispone de descargas ni interacciones registradas en Hugging Face en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-8B) con ajuste LoRA |
| Parametros totales | 8.000 millones (aproximado, segun el modelo base Qwen3-8B; el campo safetensors del repo indica 87.293.952, dato inconsistente con el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-8B, no confirmada en la model card) |
| Tipos de cuantizacion | Q4_K_M (standalone merged); LoRA adapter en F16 |
| Idiomas soportados | Indonesio (especializado); el resto de idiomas del modelo base no se detalla |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp release b13097); incluye Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer decoder-only Qwen3-8B mediante un adaptador LoRA, que posteriormente se fusiona con los pesos base y se cuantiza a GGUF Q4_K_M con llama.cpp (release b13097). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; unicamente se indica que el ajuste se orienta a text-to-SQL en el dominio financiero indonesio (etiquetas nusafin, sak-emkm, text-to-sql).

La innovacion principal documentada es el efecto del ajuste sobre el comportamiento del modelo: mejora sustancial en la exactitud verificable de las consultas generadas y una pureza del 100 % en el uso del indonesio dentro de las etiquetas think, lo que sugiere un entrenamiento especifico para alinear el razonamiento interno con el idioma objetivo. No se documentan otras innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto especializada en text-to-SQL para dominios financieros y administrativos indonesios.
- Razonamiento paso a paso mediante etiquetas think, con salida en indonesio puro segun la evaluacion del autor.
- Generacion de consultas SQL ejecutables (validado sobre SQLite con un 66,67 % de precision de ejecucion en n=60).
- Soporte de despliegue local via Ollama y llama.cpp.
- Capacidades generales heredadas de Qwen3-8B (generacion, razonamiento, codigo) no verificadas de forma independiente en esta ficha.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Generacion de consultas SQL sobre bases de datos financieras indonesias: el modelo traduce preguntas en lenguaje natural a SQL ejecutable, aprovechando su ajuste especifico sobre el dominio sak-emkm y su 66,67 % de precision de ejecucion en SQLite.
- Asistentes de analisis de datos para pymes: integrado en un pipeline que recibe una pregunta de negocio y devuelve la consulta SQL para su ejecucion contra el data warehouse, reduciendo la dependencia de analistas para consultas rutinarias.
- Automatizacion de informes regulatorios: el modelo puede generar las consultas de extraccion necesarias para construir informes financieros periodicos a partir de esquemas de base de datos conocidos.
- Despliegue en entornos con recursos limitados: la cuantizacion Q4_K_M (4,68 GB) permite ejecutar el modelo en estaciones de trabajo sin GPU dedicada de gran capacidad mediante Ollama, lo que facilita su uso en oficinas con infraestructura modesta.
- Prototipado rapido de interfaces naturales sobre bases de datos: con `ollama run hf.co/ridloabelian/nusafin-qwen3-8b-gguf:Q4_K_M` se puede levantar un servicio de consulta en lenguaje natural en minutos.
- Formacion y validacion interna: el modelo puede emplearse como generador de consultas candidatas que un revisor humano valida antes de ejecutar, aprovechando su especializacion en el idioma y dominio.
- Investigacion sobre ajuste fino multilingue: el caso de la pureza del 100 % en indonesio dentro de las etiquetas think lo convierte en un ejemplo de estudio para alinear el idioma de razonamiento en modelos base multilingues.

## Benchmarks y rendimiento

Datos publicados en la model card sobre un conjunto no visto (n = 360):

| Metrica | Modelo base | NusaFin-8B v1.0 |
|---|---:|---:|
| Exactitud verificable global | 13,89 % | 63,06 % |
| Precision de ejecucion en SQLite (n = 60) | 0,00 % | 66,67 % |
| Pureza de indonesio en etiquetas think | 0,00 % | 100,00 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantizacion Q4_K_M (tamano del archivo 4,68 GB mas overhead de contexto y cache KV).
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090); en GPU de datacenter, A100 o H100 sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas de VRAM; tambien puede ejecutarse en CPU mediante llama.cpp u Ollama.
- Opciones de despliegue: Ollama (Modelfile incluido), llama.cpp (release b13097 o posterior). vLLM y TGI no estan documentados para este formato GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| NusaFin-8B v1.0 (este) | ~8.000 M | no disponible | text-to-SQL financiero indonesio | Apache 2.0 | GGUF |
| Qwen3-8B (base) | 8.000 M | no disponible | proposito general | Apache 2.0 | safetensors, GGUF |
| Alternativas text-to-SQL de 7-8B | no disponible | no disponible | text-to-SQL general | variable | variable |

No se dispone de datos de benchmarks comparativos con otros modelos text-to-SQL en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en el dominio financiero y administrativo indonesio; su rendimiento fuera de ese dominio no esta documentado y probablemente sea inferior al del modelo base.
- La model card no detalla el dataset de entrenamiento, por lo que no se puede evaluar el riesgo de sesgos ni de contaminacion de datos.
- Riesgo de alucinacion en la generacion de SQL: aunque la precision de ejecucion es del 66,67 %, un tercio de las consultas generadas en la evaluacion no fueron ejecutables correctamente, lo que exige validacion humana o automatica en produccion.
- El campo de parametros del repositorio (87.293.952) es inconsistente con el nombre del modelo (8B) y con el tamano del archivo GGUF; conviene verificar los pesos antes de un despliegue critico.
- No se documentan los idiomas soportados mas alla del indonesio; el uso en castellano u otros idiomas no esta validado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo tiene 0 descargas y 0 interacciones, por lo que carece de validacion comunitaria.
- El modelo base Qwen3-8B puede tener sus propias limitaciones y terminos de uso que conviene revisar.

## Enlaces

- Hugging Face: https://huggingface.co/ridloabelian/nusafin-qwen3-8b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusafin-qwen3-8b-lora
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
