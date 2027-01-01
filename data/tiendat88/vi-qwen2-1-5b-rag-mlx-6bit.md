# Tiendat88/Vi-Qwen2-1.5B-RAG-mlx-6bit

## Resumen

Vi-Qwen2-1.5B-RAG-mlx-6bit es una cuantizacion de 6 bits en formato MLX del modelo AITeamVN/Vi-Qwen2-1.5B-RAG, un modelo de generacion de texto en vietnamita orientado a tareas de generacion aumentada por recuperacion (RAG). La ha publicado el usuario Tiendat88 como conversion de la comunidad, sin afiliacion con los autores originales, y esta pensada para ejecutarse en Mac con chip Apple mediante la libreria mlx-lm.

El modelo base deriva de la familia Qwen2, con aproximadamente 1.500 millones de parametros (segun el nombre del modelo base), y esta especializado en vietnamita: la unica lengua declarada en los metadatos es `vi`. La relevancia de esta version concreta es practica: reduce el peso del repositorio de 3,09 GB (original) a 1,25 GB, lo que permite ejecutar un modelo conversacional en equipos Apple con memoria unificada limitada.

La ficha se centra en la variante cuantizada; los detalles de entrenamiento, licencia y limitaciones remiten al modelo base, cuya model card no se incluye en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2, segun tags del repo y nombre del modelo base) |
| Parametros totales | Aproximadamente 1.500 millones (segun nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits en formato MLX (existe tambien una variante de 8 bits del mismo autor) |
| Idiomas soportados | Vietnamita (`vi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria `mlx`) |

Tamano del repositorio: 1,3 GB (la model card indica 1,25 GB para los pesos cuantizados). Pipeline: `text-generation`, con etiqueta `conversational`.

## Arquitectura y entrenamiento

El modelo base AITeamVN/Vi-Qwen2-1.5B-RAG pertenece a la arquitectura Qwen2, una familia de transformers decoder-only de codigo abierto. El sufijo "RAG" indica que el modelo base esta orientado a tareas de generacion aumentada por recuperacion, aunque en la informacion disponible no se detallan datos sobre tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

La variante aqui documentada es exclusivamente una cuantizacion post-entrenamiento a 6 bits realizada con las herramientas de MLX para Apple silicon. El autor reporta metricas de deriva frente al original medidas sobre 13.797 tokens de texto vietnamita del conjunto de test de FLEURS: perplejidad de 19,60 frente a 19,54 del original, divergencia KL de 0,0119 y una tasa de coincidencia top-1 del 93,6 %. Como referencia, la variante de 8 bits obtiene 19,56 de perplejidad, 0,0019 de KL y 97,6 % de coincidencia top-1. El propio autor advierte de que estas cifras miden la fidelidad respecto al original, no la calidad final de las respuestas, y solo se midieron en vietnamita.

## Capacidades

- Generacion de texto en vietnamita con formato conversacional (plantilla de chat compatible con `apply_chat_template`).
- Orientado a tareas de RAG: el modelo base esta disenado para responder a partir de contexto recuperado, segun el sufijo del nombre y los metadatos.
- Inferencia local en Mac con chip Apple mediante mlx-lm, tanto en modo chat interactivo como en scripts de Python.
- No se dispone de informacion sobre soporte de tool calling, razonamiento multi-paso, capacidades multimodales, codigo, matematicas o modo de pensamiento.
- Multilingue limitado: los metadatos solo declaran vietnamita; el autor indica que no se han medido metricas en otros idiomas.

## Casos de uso

- Asistentes de preguntas y respuestas sobre documentacion en vietnamita: el modelo puede recibir contexto recuperado de una base vectorial e integrarse en un pipeline RAG para responder preguntas de negocio o atencion al usuario en vietnamita localmente.
- Prototipado en Mac sin GPU dedicada: investigadores que desarrollan en equipos Apple pueden probar pipelines conversacionales completos gracias a un peso de 1,25 GB que cabe en memoria unificada y evita depender de la nube.
- Aplicaciones de escritorio locales para usuarios vietnamitas: un asistente integrado en una aplicacion macOS con inferencia offline, sin envio de datos a servidores externos.
- Evaluacion de cuantizaciones: sirve como objeto de estudio para medir el impacto de la cuantizacion de 6 bits en MLX sobre tareas de generacion en vietnamita, comparando perplejidad y divergencia KL frente al modelo original.
- Generacion de resumenes y borradores sobre textos vietnamitas: en flujos de procesamiento por lotes (por ejemplo, resumen de articulos o correos) ejecutados en local.
- Base para fine-tuning ligero o experimentacion con LoRA en vietnamita: al ser una licencia Apache 2.0 y de tamano reducido, puede adaptarse a dominios especificos en infraestructura modesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas metricas publicadas son las de fidelidad de la cuantizacion sobre 13.797 tokens vietnamitas de FLEURS:

| Version | Tamano | Perplejidad (↓) | KL (↓) | Coincidencia top-1 (↑) |
|---|---|---|---|---|
| Original | 3,09 GB | 19,54 | – | – |
| 8 bits | 1,64 GB | 19,56 | 0,0019 | 97,6 % |
| 6 bits | 1,25 GB | 19,60 | 0,0119 | 93,6 % |

El autor subraya que estas cifras miden la deriva respecto al original, no la calidad de las respuestas, y que solo se han medido en vietnamita.

## Requisitos de hardware

- VRAM/RAM estimada: los pesos ocupan 1,25 GB (repositorio de 1,3 GB); habria que anadir la memoria del tokenizador y la cache KV, cuyo tamano depende de la longitud de contexto, no publicada.
- Hardware objetivo: Mac con chip Apple (Apple silicon) con soporte de MLX. Los metadatos registran `region: us` y la libreria `mlx`; no se han publicado requisitos concretos de modelo de chip ni de memoria unificada minima.
- GPU consumer no Apple: MLX esta orientado a Apple silicon, por lo que en GPUs NVIDIA u otras arquitecturas no es directamente ejecutable con esta distribucion.
- Opciones de despliegue: `mlx-lm` (modo chat con `mlx_lm.chat` o generacion programatica con `mlx_lm.load` y `mlx_lm.generate`). No hay informacion sobre conversiones a GGUF, vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Observaciones |
|---|---|---|---|---|---|
| Vi-Qwen2-1.5B-RAG-mlx-6bit (este) | ~1,5 B | No disponible | Apache 2.0 | MLX safetensors | Cuantizacion 6 bits, solo vietnamita, para Apple silicon |
| Vi-Qwen2-1.5B-RAG-mlx-8bit | ~1,5 B | No disponible | Apache 2.0 | MLX safetensors | Conversion de 8 bits del mismo autor; 1,64 GB; KL 0,0019; coincidencia top-1 97,6 % |
| AITeamVN/Vi-Qwen2-1.5B-RAG (original) | ~1,5 B | No disponible | Apache 2.0 | No disponible | Modelo base sin cuantizar; 3,09 GB; perplejidad 19,54 en FLEURS vietnamita |

No se dispone de datos sobre modelos de otros autores comparables en vietnamita en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial: es un trabajo de la comunidad, sin afiliacion con los autores originales; no hay compromiso de mantenimiento.
- Solo vietnamita: los metadatos declaran unicamente `vi` y las metricas de cuantizacion solo se midieron en vietnamita; el rendimiento en otros idiomas no esta caracterizado.
- Perdida de fidelidad por cuantizacion: la coincidencia top-1 frente al original baja al 93,6 % (frente al 97,6 % de la variante de 8 bits), por lo que puede haber diferencias apreciables en generaciones sensibles al detalle.
- Sin datos de calidad de respuestas: las metricas publicadas miden deriva respecto al original, no calidad real de respuestas ni de tareas RAG.
- Riesgo de alucinacion: presente como en cualquier modelo causal de 1,5 B en tareas RAG; no hay evaluacion publicada de fidelidad a contextos recuperados.
- Longitud de contexto desconocida: no se ha publicado la ventana de contexto ni los requisitos de memoria asociados.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones con atribucion; conviene consultar los terminos del modelo base.
- Dependencia tecnica: requiere el ecosistema MLX y hardware Apple silicon; no hay conversiones a otros formatos publicadas por el autor.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Tiendat88/Vi-Qwen2-1.5B-RAG-mlx-6bit
- Hugging Face (variante 8 bits): https://huggingface.co/Tiendat88/Vi-Qwen2-1.5B-RAG-mlx-8bit
- Hugging Face (modelo base): https://huggingface.co/AITeamVN/Vi-Qwen2-1.5B-RAG
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Conjunto de datos FLEURS (referenciado en las metricas): no se proporciona enlace en la informacion disponible
