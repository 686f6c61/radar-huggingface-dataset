# pranil00/ONIX-Mistral-7B-Instruct-v0.3-GGUF

## Resumen

ONIX-Mistral-7B-Instruct-v0.3-GGUF es una cuantizacion en formato GGUF (Q4_K_M) del modelo Mistral-7B-Instruct-v0.3, publicado por el usuario pranil00 bajo la etiqueta "ONIX Community". No se trata de un modelo entrenado desde cero, sino de una conversion de los pesos originales de Mistral AI a un formato optimizado para inferencia en CPU y GPU de consumo mediante llama.cpp y Ollama. El repositorio ocupa 4,4 GB y el fichero de pesos cuantizado ronda los 4,07 GB.

El modelo base, Mistral-7B-Instruct-v0.3, es un transformer decoder-only denso de 7.248 millones de parametros desarrollado por Mistral AI, ajustado para instrucciones y conversacion. Esta version concreta anade el tokenizer v3 del modelo original (con vocabulario ampliado y soporte de tool calling) y mantiene la licencia Apache 2.0.

Su relevancia practica es la de permitir ejecutar un modelo de 7B instruido en hardware modesto (portatiles, estaciones con GPU consumer, servidores sin acelerador) con una perdida de calidad controlada respecto a los pesos en BF16. Es una opcion de despliegue local, no una propuesta de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Mistral 7B) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Mistral-7B-Instruct-v0.3 soporta 32.768 tokens, segun Mistral AI) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral 7B: un transformer decoder-only denso con atencion por ventanas deslizantes (sliding window attention) y cache rotatoria, disenado para contextos largos con coste de atencion contenido. El modelo base fue preentrenado por Mistral AI y posteriormente ajustado por instrucciones; la version v0.3 incorpora el tokenizer v3, que amplia el vocabulario y habilita el uso de tokens especiales para tool calling.

Esta publicacion no aporta informacion sobre el proceso de entrenamiento, el volumen de tokens, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo original de Mistral AI y no se reproducen aqui. La contribucion del autor es exclusivamente la cuantizacion: conversion de tensores a Q4_K_M mediante llama.cpp, segun la model card realizada en hardware Apple Silicon con Metal. No se documentan metodos de calibracion adicionales ni variantes de cuantizacion (Q5, Q8, imatrix).

## Capacidades

- Generacion de texto y conversacion multi-turno en formato instruct.
- Razonamiento basico y respuesta a instrucciones complejas, limitado por el tamano de 7B.
- Generacion de codigo y explicaciones tecnicas.
- Aritmetica y problemas matematicos de dificultad media.
- Soporte de tool calling y function calling gracias al tokenizer v3 del modelo base.
- Capacidad de seguir plantillas de chat con tokens especiales de instruccion.
- Capacidades multilingues heredadas del modelo base (no documentadas en esta ficha).
- No incluye vision, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Asistente local en portatil: con 4,07 GB de pesos Q4_K_M se puede cargar en equipos con 8 GB de RAM y ejecutar con Ollama, util para prototipos sin conexion.
- Generacion de codigo en editor local: integrable en plugins que invocan llama.cpp como backend, con latencia aceptable en CPU moderna para autocompletado por bloques.
- Clasificacion y extraccion de informacion: procesar correos, tickets o documentos con prompts de extraccion estructurada en lotes nocturnos sobre CPU.
- Chatbot de soporte interno: desplegable en una intranet con llama.cpp server, sin dependencia de APIs externas ni coste por token.
- Generacion de resumenes y reescritura: tareas de transformacion de texto donde la calidad de un 7B cuantizado es suficiente y el coste importa.
- Evaluacion y experimentacion: linea base reproducible para comparar tecnicas de prompting o pipelines RAG antes de pasar a modelos mayores.
- Educacion y demos: ejecucion en aulas o talleres donde no hay GPUs dedicadas disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones con otras cuantizaciones. Cualquier cifra de rendimiento del modelo base debe consultarse en la model card oficial de mistralai/Mistral-7B-Instruct-v0.3.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 4,5-5 GB para cargar los pesos Q4_K_M mas la cache KV; con contexto largo la memoria crece de forma proporcional.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10, L4; cualquier GPU con al menos 6 GB libres permite offload completo.
- GPU consumer: si, cabe en GTX 1660 6 GB, RTX 3050 8 GB, RTX 4060 8 GB y superiores con cuantizacion Q4_K_M.
- CPU: ejecutable en CPU con AVX2 (y mas rapido con AVX-512 o Apple Silicon con Metal); se recomienda al menos 8 GB de RAM.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y servidores compatibles con la API de OpenAI mediante llama.cpp; tambien puede convertirse a otros formatos si se dispone de los pesos originales.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen fuertemente del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ONIX-Mistral-7B-Instruct-v0.3-GGUF (este) | 7,25 B | no disponible (base: 32k) | Q4_K_M | Apache 2.0 | Hugging Face, Ollama |
| TheBloke/Mistral-7B-Instruct-v0.3-GGUF | 7,25 B | 32.768 | multiples (Q2 a Q8, GGUF) | Apache 2.0 | Hugging Face |
| mistralai/Mistral-7B-Instruct-v0.3 (original) | 7,25 B | 32.768 | safetensors BF16 | Apache 2.0 | Hugging Face |
| Meta Llama 3.1 8B Instruct | 8 B | 128.000 | GGUF y safetensors | Llama 3.1 Community | Hugging Face |

La diferencia frente a otras publicaciones GGUF del mismo modelo base es la variedad de cuantizaciones (aqui solo Q4_K_M) y la trazabilidad del proceso. Frente a Llama 3.1 8B, el modelo de Mistral ofrece contexto menor pero licencia Apache 2.0 mas permisiva.

## Limitaciones y advertencias

- La cuantizacion Q4_K_M introduce perdida de precision respecto a BF16; puede degradar tareas de razonamiento matematico o generacion de codigo complejo.
- Riesgo de alucinacion inherente a modelos de 7B, especialmente en preguntas factuales y contextos largos.
- No hay informacion sobre sesgos del modelo base en esta publicacion; deben asumirse los sesgos documentados de Mistral 7B.
- Idiomas soportados no documentados; el rendimiento fuera de ingles y lenguas principales puede ser irregular.
- La model card no detalla el proceso de calibracion ni incluye verificacion de calidad mas alla de "conversion autentica de tensores".
- El autor es un usuario individual, no Mistral AI; no hay garantia de mantenimiento ni soporte.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene revisar los terminos del modelo base y citar correctamente a Mistral AI.
- El repositorio tiene muy pocas descargas y ningun like en el momento de redactar la ficha, lo que reduce la evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/pranil00/ONIX-Mistral-7B-Instruct-v0.3-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
