# Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit

## Resumen

Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit es una cuantizacion de 8 bits del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, empaquetada en formato MLX para su ejecucion en hardware Apple Silicon mediante la libreria mlx-lm. No se trata de un modelo nuevo, sino de una conversion de pesos con cuantizacion afin de 8 bits (tamano de grupo 64) que conserva el tokenizer y la plantilla de chat originales. El autor, Xylolabs, publica esta variante junto con versiones de 3, 4 y 6 bits y un GGUF.

El modelo base es un transformer decoder-only de 7.248.023.552 parametros (7,25 mil millones), entrenado por Mistral AI y publicado bajo licencia Apache 2.0. La version v0.3 amplia el contexto nativo a 32.768 tokens y anade soporte para function calling y el token de relleno. Esta cuantizacion concreta ocupa 7,70 GB en disco y esta pensada para desarrolladores que quieran ejecutar el modelo en Macs con memoria unificada sin renunciar practicamente a la precision del BF16 original.

La relevancia de esta ficha radica en su relacion calidad-tamano: con un KL de 0,000540 frente al BF16 en WikiText-2 y un 98,60% de coincidencia top-1, se situa como la opcion de mayor fidelidad de la familia de cuantizaciones de Xylolabs, a costa de un mayor consumo de memoria. Es una pieza util para prototipado local en macOS y para pipelines donde la fidelidad de generacion importa mas que el ahorro de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral, atencion con sliding window) |
| Parametros totales | 7.248.023.552 (7,25 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base v0.3) |
| Tipos de cuantizacion | 8 bits afin, group size 64, escalas/sesgos/normas en bfloat16 |
| Idiomas soportados | no disponible (la model card no los detalla; el base es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de Mistral AI con atencion de ventana deslizante (sliding window attention) y 32.768 tokens de contexto en la version v0.3. Esta ficha no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponde a la model card del modelo base y no se incluye aqui. La innovacion tecnica de esta publicacion es la conversion a MLX: cuantizacion afin de 8 bits con tamano de grupo 64, manteniendo escalas, sesgos y capas de normalizacion en bfloat16 para preservar la precision numerica.

Xylolabs documenta la fidelidad de la cuantizacion midiendo la divergencia KL y la coincidencia top-1 frente a una referencia BF16 GGUF del mismo modelo (commit c170c708), sobre 80 chunks de 512 tokens de WikiText-2 y 40 chunks de texto reservado. No se detallan procesos de alineacion adicionales ni fine-tuning sobre el modelo base; la intervencion se limita a la conversion y cuantizacion de pesos.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat compatible con Mistral Instruct.
- Razonamiento y respuesta a instrucciones en formato instruct.
- Generacion de codigo y tareas de matematicas basicas e intermedias (capacidad heredada del base, sin benchmarks propios en esta ficha).
- Soporte de function calling y tool calling, incorporado en la version v0.3 del modelo base.
- Soporte de agentes y razonamiento multi-paso, limitado por el contexto de 32.768 tokens.
- Capacidades multilingues heredadas del base; la model card no especifica el conjunto exacto de idiomas.
- Token de relleno (padding token) incluido en v0.3, util para procesamiento por lotes.
- No incluye vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Prototipado local en macOS: ejecutar el modelo con mlx-lm en un Mac con memoria unificada para validar prompts y plantillas de chat antes de desplegar en servidor, aprovechando que el formato MLX esta optimizado para Apple Silicon.
- Asistente de codigo en el IDE: integrar el modelo mediante mlx-lm en un plugin local para autocompletado y explicacion de fragmentos, con la ventaja de no enviar codigo a servicios externos.
- Atencion al cliente automatizada: gestionar conversaciones multi-turno con contexto de hasta 32.768 tokens, suficiente para hilos largos con historial e informacion de producto.
- Extraccion de informacion estructurada: usar function calling para convertir texto libre en JSON validado en pipelines de ingestion de datos, con la fidelidad de 8 bits que reduce el riesgo de formatos mal formados frente a cuantizaciones agresivas.
- Generacion aumentada por recuperacion (RAG) en local: indexar documentacion y pasar los fragmentos recuperados al modelo dentro de su ventana de contexto, sin depender de la nube.
- Educacion y tutoria: desplegar un asistente de explicaciones paso a paso en un portatil Apple para uso offline en aulas o entornos sin conectividad.
- Evaluacion comparativa de cuantizaciones: servir como referencia de alta fidelidad (KL 0,000540) al comparar variantes de 4 y 6 bits en tareas sensibles a la precision.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a la referencia BF16 GGUF del mismo modelo, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se reproducen a continuacion.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 7,70 GB | 0,000540 | 98,60% | 0,000732 | 98,65% |
| Xylolabs MLX 6-bit | 5,957 GB | 0,001894 | 97,90% | 0,002579 | 97,77% |
| Xylolabs MLX 4-bit | 4,203310 GB | 0,021049 | 93,495% | 0,025143 | 93,569% |
| Xylolabs MLX 3-bit | 3,390 GB | 0,102687 | 86,45% | 0,133357 | 84,07% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 7,70 GB de pesos en 8 bits; con overhead de activaciones y cache KV para 32.768 tokens, se recomienda al menos 12-16 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no esta pensado para GPU NVIDIA.
- Cabe en consumer hardware: si, en Macs con 16 GB o mas de memoria unificada; en modelos de 8 GB puede ser ajustado con contextos largos.
- Opciones de despliegue: mlx-lm (version 0.32.2 indicada en la model card); para GGUF existe la variante Xylolabs/Mistral-7B-Instruct-v0.3-GGUF compatible con llama.cpp y Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Xylolabs Mistral-7B-Instruct-v0.3 MLX 8-bit | 7,25 B | 32.768 | MLX safetensors | Apache 2.0 | KL 0,000540; 7,70 GB |
| Xylolabs Mistral-7B-Instruct-v0.3 MLX 4-bit | 7,25 B | 32.768 | MLX safetensors | Apache 2.0 | KL 0,021049; 4,20 GB |
| Xylolabs Mistral-7B-Instruct-v0.3 GGUF | 7,25 B | 32.768 | GGUF | Apache 2.0 | Compatible con llama.cpp/Ollama |
| mistralai/Mistral-7B-Instruct-v0.3 (BF16) | 7,25 B | 32.768 | safetensors | Apache 2.0 | Referencia de maxima fidelidad |

No se dispone en la informacion proporcionada de comparaciones con modelos de otros autores (por ejemplo, Llama 3.1 8B o Qwen2.5 7B) en cuanto a rendimiento de tareas.

## Limitaciones y advertencias

- Alucinacion: como todo modelo de 7B, puede generar contenido plausible pero incorrecto, especialmente en tareas de conocimiento factual especializado.
- Sesgos: hereda los sesgos del corpus de entrenamiento del modelo base; la model card no documenta evaluaciones de sesgo.
- Idioma: la model card no especifica los idiomas soportados; el rendimiento fuera del ingles y los idiomas principales del base puede degradarse.
- Contexto: aunque soporta 32.768 tokens, la calidad en el extremo superior de la ventana no esta validada en esta ficha.
- Licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE de la conversion.
- Dependencia de plataforma: el formato MLX solo se ejecuta en Apple Silicon con mlx-lm; para otros entornos hay que usar la variante GGUF o el modelo base.
- Precision: aunque la fidelidad es alta (98,60% top-1), no es identica al BF16; en tareas muy sensibles conviene validar con la referencia.
- Fecha de publicacion: la model card indica fechas de 2026-12-01 y 2026-12-05, posteriores a la fecha de esta ficha; conviene verificar la vigencia de los enlaces.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Variante 4 bits: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-6bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-3bit
- Variante GGUF: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
