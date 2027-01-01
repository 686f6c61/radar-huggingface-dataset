# Xylolabs/Hy4.1-flash-MLX-6bit

## Resumen

Hy4.1-flash-MLX-6bit es una cuantización en 6 bits del modelo Hy4.1-flash de Tencent, preparada por Xylolabs en formato MLX para su uso con el runtime oMLX sobre Apple Silicon. El modelo base es un modelo MoE multimodal de tipo image-text-to-text que acepta entradas de texto e imagen y genera texto, con un total de 220.000 millones de parámetros (incluidos 64.000 millones de parámetros Engram) y solo 12.000 millones activos por token, lo que lo sitúa en la categoría de modelos de razonamiento y conversación de gran escala pero con coste de inferencia reducido.

La relevancia de esta variante concreta es práctica: el modelo original en BF16 es inviable en hardware de consumo, y esta cuantización de 6 bits reduce el peso a 184,7 GB con una divergencia KL de 0,0039 frente al modelo BF16 y un Top-1 del 98,7 %, es decir, una pérdida de calidad muy contenida. Está pensada para equipos que quieren ejecutar un modelo multimodal de 220B en local sobre Mac con al menos 256 GB de memoria unificada, o bien servir la API compatible con OpenAI que expone oMLX.

El modelo está publicado bajo licencia Tencent Hy License 1.0, con soporte de inglés y chino, y dispone de variantes alternativas en GGUF, NVFP4, INT4, EXL3, Sushi, Basalt y Strata para otras plataformas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) multimodal, según la model card del modelo base |
| Parametros totales | 220B (incluye 64B de parámetros Engram) |
| Parametros activos | 12B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit (esta variante); el repositorio del autor ofrece además 3-bit, 4-bit, GGUF, NVFP4, INT4, EXL3, Sushi, Basalt y Strata |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Tencent Hy License, Version 1.0 (tencent-hy-license) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

Hy4.1-flash es un modelo MoE multimodal del linaje Hy de Tencent, diseñado como el modelo con mejor relación coste-capacidad de su familia. La arquitectura combina un tronco de mezcla de expertos con 220.000 millones de parámetros totales, de los cuales 64.000 millones corresponden a parámetros Engram, y activa únicamente 12.000 millones por token. El modelo acepta de forma nativa entradas de texto e imagen y produce texto, lo que lo clasifica en el pipeline image-text-to-text.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon etapas de RLHF o DPO. Sí se mencionan innovaciones de despliegue como la decodificación especulativa mediante DFly2.1, así como soporte para vLLM y SGLang en el modelo base, y la existencia de un modo de razonamiento que puede desactivarse mediante el parámetro `reasoning_effort: "no_think"` en la plantilla de chat. La cuantización de Xylolabs se documenta con métricas de fidelidad frente al modelo BF16 en `BENCHMARKS.md`.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Entrada de imágenes junto con texto (image-text-to-text): descripción, análisis y razonamiento sobre contenido visual.
- Razonamiento con modo *thinking*, desactivable por petición mediante `reasoning_effort: "no_think"`.
- Tareas de conocimiento cotidiano y trabajo de conocimiento, según las mejoras destacadas por el autor del modelo base.
- Desarrollo frontend y generación de código.
- Computer use, es decir, interacción con interfaces de ordenador descrita en la model card del modelo base.
- Compatibilidad con API OpenAI en el servidor oMLX (`http://localhost:8000/v1`).
- Soporte de cuantizaciones alternativas para distintos backends y presupuestos de memoria.

## Casos de uso

- Asistencia de conocimiento en local sobre Mac: ejecutar el modelo en un Mac de 256 GB o más mediante oMLX permite consultas de razonamiento y redacción sin enviar datos a servicios externos, aprovechando el bajo coste de los 12B parámetros activos por token.
- Análisis de documentos con imágenes: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos en inglés o chino.
- Desarrollo frontend asistido: la model card del base destaca mejoras específicas en frontend development, por lo que el modelo es adecuado para generar y refactorizar componentes de interfaz a partir de descripciones textuales e imágenes de referencia.
- Automatización de tareas de interfaz (computer use): el modelo base declara capacidades de interacción con interfaces, útiles para agentes que interpretan capturas de pantalla y proponen acciones.
- Servicio interno con API compatible con OpenAI: desplegar oMLX con `omlx serve --model-dir ~/models` y consumir el endpoint `/v1` desde aplicaciones existentes sin reescribir clientes.
- Evaluación de calidad de cuantizaciones: los datos de divergencia KL publicado permiten usar esta variante como referencia de alta fidelidad (98,7 % Top-1) al comparar otras cuantizaciones del mismo modelo.
- Documentación y atención en chino e inglés: el soporte bilingüe de la familia y el modo de razonamiento desactivable permiten respuestas rápidas cuando no se necesita cadena de pensamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card sí publica métricas de fidelidad de la cuantización frente al modelo BF16:

| Cuantizacion | Tamano | KL, respuestas propias | KL, WikiText-2 | KL, held-out | KL, thinking | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 113,2 GB | 0,0637 | 0,1027 | 0,0928 | 0,0612 | 94,8 % |
| Xylolabs MLX 4-bit | 131,8 GB | 0,0182 | 0,0344 | 0,0395 | 0,0177 | 97,2 % |
| Xylolabs MLX 6-bit | 184,7 GB | 0,0039 | 0,0083 | 0,0134 | 0,0037 | 98,7 % |

## Requisitos de hardware

- VRAM/memoria para pesos: 184,7 GB para esta cuantización de 6 bits, más el espacio correspondiente al contexto. El autor indica que requiere al menos un Mac de 256 GB.
- GPU recomendadas: Apple Silicon con memoria unificada de 256 GB o superior para la variante MLX 6-bit. Para GPU NVIDIA, el autor remite a las variantes GGUF, NVFP4 o INT4.
- Opciones en hardware de menor capacidad: en una GPU de 24 GB con 64 GB de RAM el autor recomienda la cuantización `IQ3_XXS` de los ficheros GGUF; en una tarjeta de 32 GB, `IQ3_S` (valores calculados, no ejecutados). La variante MLX 3-bit necesita 113,2 GB solo para los pesos.
- Despliegue: oMLX 0.8.9 o superior, con el comando `omlx serve --model-dir ~/models` y API en `http://localhost:8000/v1` con el nombre de modelo `Hy4.1-flash-MLX-6bit`. El modelo base soporta además vLLM y SGLang, y existen variantes GGUF para llama.cpp/Ollama.
- Ajustes en NVIDIA: el autor recomienda añadir `--max-concurrent-requests 1` porque MLX CUDA 0.32.5 y 0.33.0 mezcla peticiones concurrentes; en CUDA 0.32.5 hay que reducir los fragmentos de prompt de oMLX de 4.096 a 2.048 tokens.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / backend | Licencia | Notas |
|---|---|---|---|---|---|
| Hy4.1-flash-MLX-6bit (Xylolabs) | 220B totales, 12B activos | no disponible | MLX safetensors, 184,7 GB | Tencent Hy License 1.0 | KL 0,0039 y Top-1 98,7 % frente a BF16 |
| Hy4.1-flash-MLX-4bit (Xylolabs) | 220B totales, 12B activos | no disponible | MLX safetensors, 131,8 GB | Tencent Hy License 1.0 | Menor huella, KL 0,0182, Top-1 97,2 % |
| Hy4.1-flash-MLX-3bit (Xylolabs) | 220B totales, 12B activos | no disponible | MLX safetensors, 113,2 GB | Tencent Hy License 1.0 | Menor huella, KL 0,0637, Top-1 94,8 % |
| Hy4.1-flash BF16 (tencent) | 220B totales, 12B activos | no disponible | safetensors | Tencent Hy License 1.0 | Modelo original de referencia; mayor requisito de memoria |

## Limitaciones y advertencias

- Idiomas: solo inglés y chino; el rendimiento en castellano u otros idiomas no está respaldado por la documentación.
- Licencia: Tencent Hy License 1.0 con restricciones propias; es necesario revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial o de redistribución.
- Riesgo de alucinación: no se han publicado evaluaciones de benchmarks ni tasas de alucinación en la información disponible; conviene validar en el dominio de uso.
- La cuantización de 6 bits introduce una divergencia medible frente al modelo BF16 (KL 0,0039 en respuestas propias, Top-1 98,7 %), pequeña pero no nula.
- Requisitos de memoria muy elevados: 184,7 GB de pesos más contexto exigen un Mac de al menos 256 GB; no cabe en GPU de consumo.
- En NVIDIA, MLX CUDA 0.32.5 y 0.33.0 presenta problemas de concurrencia, lo que obliga a limitar a una petición concurrente y, en 0.32.5, a reducir el tamaño de los fragmentos de prompt.
- La longitud de contexto no está especificada en la documentación disponible.
- El repositorio tiene 188 descargas y 0 likes en el momento de la consulta, con lo que la validación comunitaria es escasa.

## Enlaces

- [Xylolabs/Hy4.1-flash-MLX-6bit en Hugging Face](https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-6bit)
- [Modelo base tencent/Hy4.1-flash](https://huggingface.co/tencent/Hy4.1-flash)
- [Guía de ejecución en Model Zoo](https://modelzoo.xylolabs.com/m/hy4.1-flash-mlx-6bit/)
- [oMLX (repositorio)](https://github.com/jundot/omlx)
- [Xylolabs/Hy4.1-flash-GGUF](https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF)
- [Xylolabs/Hy4.1-flash-NVFP4](https://huggingface.co/Xylolabs/Hy4.1-flash-NVFP4)
- [Xylolabs/Hy4.1-flash-INT4](https://huggingface.co/Xylolabs/Hy4.1-flash-INT4)
- [Xylolabs/Hy4.1-flash-EXL3-3.0bpw](https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-3.0bpw)
- [Xylolabs/Hy4.1-flash-Sushi-STQ-4bpw](https://huggingface.co/Xylolabs/Hy4.1-flash-Sushi-STQ-4bpw)
- [Xylolabs/Hy4.1-flash-Basalt](https://huggingface.co/Xylolabs/Hy4.1-flash-Basalt)
- [Xylolabs/Hy4.1-flash-Strata](https://huggingface.co/Xylolabs/Hy4.1-flash-Strata)
- [Xylolabs/Hy4.1-flash-MLX-4bit](https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-4bit)
- [Xylolabs/Hy4.1-flash-MLX-3bit](https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-3bit)
- [Sitio oficial de Tencent Hy](https://hy.tencent.ai/research/hy4-flash)
- [GitHub de Tencent-Hunyuan/Hy4.1-flash](https://github.com/Tencent-Hunyuan/Hy4.1-flash)
- [README en chino del modelo base](https://huggingface.co/tencent/Hy4.1-flash/blob/main/README_CN.md)
- [ModelScope de Tencent-Hunyuan/Hy4.1-flash](https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash)
- [AtomGit de tencent_hunyuan/Hy4.1-flash](https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash)
