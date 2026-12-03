# SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent-GGUF

## Resumen

SZL-Forge-1.5B-ReceiptAgent-GGUF es una cuantizacion en formato GGUF (Q4_K_M) del modelo base SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent, publicado por el mismo autor (SZLHOLDINGS). El nombre del modelo indica que esta especializado en el procesamiento de recibos y tickets ("ReceiptAgent"), lo que lo situa en el nicho de agentes de extraccion de datos documentales. El modelo cuenta con 1.543.714.304 parametros totales (aproximadamente 1,5 mil millones), lo que lo convierte en un modelo pequeno, apto para despliegue en hardware modesto.

La model card es extremadamente escueta: unicamente indica que se trata de una cuantizacion Q4_K_M realizada a partir del modelo original, generada en una "estate acceleration campaign" sobre GPUs A6000 el 2 de diciembre de 2026, y que no se emiten afirmaciones sobre capacidades. No se proporcionan datos sobre arquitectura, contexto, idiomas, datos de entrenamiento ni benchmarks.

Dado que el repositorio tiene solo 1,0 GB y 307 descargas, se trata de un modelo de nicho con escasa documentacion. La relevancia actual es limitada fuera del caso de uso especifico de procesamiento de recibos, y la ausencia de informacion tecnica obliga a tratar cualquier dato no confirmado como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | other (sin detalle de terminos) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base. El numero de parametros (1,54 mil millones) sugiere un transformer de escala pequena, pero no se confirma ni el tipo de atencion, ni la composicion del dataset, ni si hubo fases de RLHF o DPO. La unica informacion tecnica concreta es el proceso de cuantizacion: conversion a GGUF con el metodo Q4_K_M, que reduce los pesos a aproximadamente 4 bits por parametro con una mezcla de cuantizacion en capas clave para preservar calidad.

El proceso de cuantizacion se realizo sobre GPUs NVIDIA A6000, segun la model card. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional: la etiqueta "conversational" del repositorio indica que el modelo esta orientado a dialogos.
- Procesamiento de recibos y tickets: el nombre "ReceiptAgent" sugiere extraccion de datos estructurados de documentos de compra, aunque no se documenta formalmente.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (aunque el nombre incluye "Agent", no se confirma).
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Extraccion de datos de recibos y tickets: dado el nombre del modelo, se plantea como un agente para parsear importes, fechas, comercios e impuestos de imagenes o texto de recibos, aunque la ausencia de documentacion impide confirmar el soporte de vision.
- Automatizacion de contabilidad de gastos: integrado en un pipeline que reciba texto OCR de tickets y devuelva campos estructurados para sistemas de gestion de gastos.
- Clasificacion de documentos financieros: el modelo podria etiquetar tipos de recibo o categoria de gasto en flujos de procesamiento por lotes.
- Chatbot de soporte para consultas sobre gastos: gracias a su etiqueta conversacional, podria gestionar conversaciones multi-turno sobre recibos procesados previamente.
- Despliegue en entornos con recursos limitados: al ser un modelo de 1,5B en Q4_K_M (aproximadamente 1 GB), cabe en GPUs de consumo y en CPU, lo que permite ejecutarlo en dispositivos de borde o portatiles.
- Prototipado rapido de agentes documentales: util para validar pipelines de agentes antes de migrar a modelos mayores, dado su bajo coste de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,5 GB con cuantizacion Q4_K_M (el repositorio ocupa 1,0 GB).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona tambien en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. No se confirma soporte de vLLM o TGI para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SZL-Forge-1.5B-ReceiptAgent-GGUF | 1,54B | no disponible | GGUF Q4_K_M | other | Nicho: recibos |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | safetensors, GGUF | Apache 2.0 | Proposito general, muy documentado |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens | safetensors, GGUF | Apache 2.0 | Proposito general, ligero |
| Llama-3.2-1B-Instruct | 1,24B | 131.072 tokens | safetensors, GGUF | Llama 3.2 Community | Proposito general, contexto largo |

La comparativa se ofrece como referencia de categoria (modelos de aproximadamente 1-2B parametros); no se dispone de datos de rendimiento del modelo SZL para comparar resultados.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: la model card no describe arquitectura, datos de entrenamiento ni capacidades, lo que impide evaluar su calidad de forma rigurosa.
- Riesgo de alucinacion: sin datos de evaluacion, no se puede descartar que el modelo invente campos o importes en la extraccion de recibos.
- Idiomas: se desconoce si soporta castellano u otros idiomas; probablemente este optimizado para el idioma de sus datos de entrenamiento, no documentado.
- Licencia "other": los terminos no estan detallados en la informacion disponible; es imprescindible revisar el texto completo de la licencia antes de cualquier uso comercial.
- Contexto desconocido: no se puede planificar su uso en documentos largos sin conocer la ventana de contexto.
- Cuantizacion Q4_K_M: implica una perdida de precision frente al modelo original en safetensors; para tareas de extraccion exacta de importes podria ser relevante.
- Comunidad minima: 0 likes y 307 descargas indican escasa validacion externa; no hay reportes de terceros sobre su comportamiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent-GGUF
- Modelo base (referenciado en la model card): https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent
