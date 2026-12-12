# wonchandev/Soonlife-Qwen3.5-9B-v4

## Resumen

Soonlife-Qwen3.5-9B-v4 es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3.5-9B desarrollado por el usuario wonchandev. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto como salida. El modelo se ha especializado mediante destilacion (distillation), tecnicas de RAG (retrieval-augmented generation) y tool-calling, con un enfasis claro en el idioma coreano (ko). Los pesos se distribuyen en formato safetensors con un total de 9.409.813.744 parametros.

El modelo parte de la arquitectura Qwen3.5 y ha sido sometido a un proceso de fusion de adaptadores LoRA (lora-merged), lo que indica que el ajuste se realizo mediante LoRA y posteriormente se integraron los pesos en el modelo base. El repositorio ocupa 18,8 GB y esta publicado bajo licencia Apache 2.0, aunque el acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

Por su orientacion a conversacion, RAG y tool-calling, el modelo esta pensado para asistentes conversacionales en coreano que necesiten consultar fuentes externas y ejecutar herramientas. No obstante, la informacion publica disponible es muy limitada: no hay datos de benchmarks, no se detalla la composicion del dataset de entrenamiento ni el numero de tokens utilizados, y el modelo no registra descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5 |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | coreano (ko); el modelo base Qwen3.5 es multilingue, pero la ficha solo declara coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 18,8 GB |
| Acceso | restringido (gated) |
| Modelo base | Qwen/Qwen3.5-9B |
| Metodo de ajuste | LoRA fusionado (lora-merged) + destilacion |
| Dataset de ajuste | wonchandev/Soonlife_dataset |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-9B, un transformer multimodal capaz de procesar entradas de imagen y texto y generar texto. Sobre esa base, wonchandev ha aplicado un ajuste fino mediante LoRA, cuyos adaptadores se han fusionado posteriormente en los pesos del modelo (lora-merged), dando como resultado un checkpoint unico de 9.409.813.744 parametros en safetensors.

El entrenamiento se ha orientado explicitamente a tres capacidades: destilacion (distillation), generacion aumentada por recuperacion (RAG) y tool-calling. El dataset utilizado se identifica como wonchandev/Soonlife_dataset, pero no se han publicado detalles sobre su tamano, composicion, numero de tokens, proporciones por idioma ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la fusion de LoRA y el enfoque multimodal heredado del modelo base.

## Capacidades

- Generacion de texto conversacional en coreano, orientada a dialogos multi-turno.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text), lo que permite responder preguntas sobre contenido visual.
- Soporte de tool calling / function calling, segun los tags del repositorio.
- Capacidades de RAG (retrieval-augmented generation), pensadas para integrar el modelo en pipelines que consultan fuentes externas.
- Razonamiento multi-paso y uso como componente de agentes, derivado del soporte de herramientas y RAG.
- Capacidades multimodales heredadas del modelo base Qwen3.5-9B.
- No se documentan capacidades de audio ni un modo de razonamiento explicito (thinking mode) en la informacion disponible.

## Casos de uso

- Asistente conversacional en coreano: el modelo puede gestionar dialogos multi-turno con usuarios coreanoparlantes, aprovechando su ajuste especifico en ese idioma y su naturaleza conversacional.
- Atencion al cliente con base de conocimiento: integrado en un pipeline RAG, el modelo puede recuperar fragmentos de documentacion interna y responder consultas de soporte en coreano, reduciendo respuestas genericas.
- Agente con acceso a herramientas: gracias al soporte de tool calling, puede invocar APIs (consultas a bases de datos, busquedas, calculos) dentro de flujos de agente multi-paso.
- Analisis de documentos con imagenes: al aceptar entradas image-text-to-text, puede extraer informacion de capturas, formularios escaneados o graficos y responder preguntas sobre ellos en coreano.
- Generacion de respuestas aumentadas en buscadores internos: el modelo puede redactar respuestas sintetizadas a partir de resultados de recuperacion, adecuado por su entrenamiento orientado a RAG.
- Prototipado de asistentes multimodales: util para equipos que necesiten un modelo de 9B parametros con licencia Apache 2.0 para experimentar con interfaces que combinan imagen y texto.
- Destilacion y ajuste posterior: al estar publicado con LoRA fusionado y licencia permisiva, puede servir como punto de partida para nuevos ajustes en dominios concretos en coreano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 18-19 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 10-11 GB para los pesos.
- VRAM estimada en cuantizacion de 4 bits: en torno a 5-6 GB para los pesos, aunque el soporte de cuantizacion para esta arquitectura concreta no esta documentado.
- GPU recomendadas: A100 40/80 GB, H100 para despliegues de produccion; RTX 4090 (24 GB) para inferencia en fp16 ajustada o cuantizada.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas en fp16 con cuidado de la memoria, y en tarjetas de 8-12 GB si se aplica cuantizacion (sujeto a disponibilidad de soporte para la arquitectura).
- Opciones de despliegue: transformers (libreria declarada), y potencialmente vLLM, TGI o llama.cpp si la arquitectura Qwen3.5 multimodal esta soportada por esas herramientas; no se confirma en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Acceso |
|---|---|---|---|---|---|
| Soonlife-Qwen3.5-9B-v4 | 9,4 B | no disponible | imagen + texto | Apache 2.0 | gated |
| Qwen/Qwen3.5-9B (base) | ~9 B | no disponible | imagen + texto | segun modelo base | publico (segun modelo base) |
| Alternativas de ~9B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible no permite comparar rendimiento con alternativas de la misma categoria, ya que no se han publicado benchmarks ni datos de evaluacion del modelo ajustado.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Idiomas: la ficha solo declara coreano; el rendimiento en castellano u otros idiomas no esta documentado y podria degradarse respecto al modelo base.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad, lo que dificulta evaluar su idoneidad para produccion frente al modelo base.
- Riesgo de alucinacion: como todo modelo generativo, puede producir respuestas plausibles pero incorrectas, especialmente en tareas RAG si la recuperacion es deficiente.
- Sesgos: no se documentan analisis de sesgos; el ajuste sobre un dataset privado (Soonlife_dataset) puede introducir sesgos no evaluados.
- Datos de entrenamiento opacos: se desconoce la composicion del dataset, lo que limita la trazabilidad y el cumplimiento normativo.
- Contexto desconocido: no se especifica la longitud de contexto soportada, lo que afecta al diseno de pipelines RAG y de dialogos largos.
- Soporte de cuantizacion incierto: al ser una arquitectura multimodal reciente, puede que herramientas como llama.cpp u Ollama no la soporten aun.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B y del dataset utilizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wonchandev/Soonlife-Qwen3.5-9B-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de ajuste: https://huggingface.co/datasets/wonchandev/Soonlife_dataset
