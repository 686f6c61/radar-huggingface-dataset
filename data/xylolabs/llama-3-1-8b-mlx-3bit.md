# Xylolabs/Llama-3.1-8B-MLX-3bit

## Resumen

Llama-3.1-8B-MLX-3bit es una version cuantizada a 3 bits del modelo meta-llama/Llama-3.1-8B, publicada por Xylolabs en formato MLX (el framework de Apple para ejecutar modelos en silicio Apple). El modelo base es un transformer autorregresivo de 8.030.261.248 parametros desarrollado por Meta, con 128.000 tokens de contexto y entrenado sobre mas de 15 billones de tokens. Esta version concreta reduce el peso de los pesos por debajo de 4,5 bits por parametro, lo que la situa en el terreno de los despliegues con memoria muy limitada.

La relevancia de esta ficha radica en que cuantiza un modelo de referencia de la familia Llama 3.1 a un tamano de repositorio de 4,2 GB, lo que permite su ejecucion en equipos con Apple Silicon de gama consumer. El autor publica metricas de divergencia KL frente a la referencia BF16 en GPU completa, lo que permite evaluar la perdida de fidelidad de forma cuantitativa y no solo cualitativa.

La model card incluye una tabla comparativa con las versiones de 4, 6 y 8 bits del mismo autor, lo que facilita la eleccion del compromiso entre tamano y calidad. No obstante, se trata de un artefacto de cuantizacion, no de un modelo nuevo: hereda las capacidades, sesgos y limitaciones del Llama 3.1 8B original, y su licencia es la Llama 3.1 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo optimizado (Llama 3.1), con Grouped-Query Attention (GQA) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | 3 bits (MLX); el autor publica tambien variantes de 4, 6 y 8 bits |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y thai (segun model card del modelo base) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (libreria mlx) |
| Tamano del repositorio | 4,2 GB (4,16 GB segun tabla de precision) |
| Modelo base | meta-llama/Llama-3.1-8B (revision d04e592bb4f6) |
| Fecha de publicacion de los pesos | 2026-12-06 |
| Fecha de corte de conocimiento | Diciembre de 2023 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B: un transformer autorregresivo con Grouped-Query Attention (GQA) para mejorar la escalabilidad de la inferencia, entrenado sobre una mezcla nueva de datos online publicos que supera los 15 billones de tokens. Las versiones instruction-tuned del modelo base se alinearon mediante supervised fine-tuning (SFT) y reinforcement learning with human feedback (RLHF). El corte de conocimiento es diciembre de 2023 y la fecha de publicacion original del modelo base es el 23 de julio de 2024.

Esta publicacion concreta no reentrena el modelo: aplica cuantizacion de pesos a 3 bits y los empaqueta en formato MLX. El autor reporta metricas de fidelidad frente a una referencia BF16 ejecutada en GPU completa, con un control de auto-KL de 0,000000. La tabla de precision incluye divergencia KL y acuerdo top-1 sobre WikiText-2, un conjunto de chat y un conjunto held-out, ademas de una comprobacion de respuestas (answer check) de 6 sobre 7. No se documentan en la informacion disponible innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno en ocho idiomas (ingles, aleman, frances, italiano, portugues, hindi, espanol y thai).
- Generacion de codigo y texto tecnico, heredada del modelo base.
- Razonamiento y matematicas propias de un modelo de 8B de la familia Llama 3.1.
- Soporte de tool calling y function calling, segun las capacidades del Llama 3.1 instruction-tuned original.
- Capacidad de actuacion como agente y razonamiento multi-paso, limitada por la fidelidad de la cuantizacion a 3 bits.
- Contexto largo de hasta 128.000 tokens, aunque la calidad en ventanas muy largas puede degradarse mas que en el modelo BF16.
- No dispone de vision ni audio: el modelo base es text-only.

## Casos de uso

- Prototipado local en Mac con Apple Silicon: el modelo ocupa 4,16 GB y puede cargarse con MLX en equipos con memoria unificada de 8 GB o mas, lo que permite experimentar con Llama 3.1 sin GPU dedicada.
- Asistentes de chat en aplicaciones de escritorio para macOS: la ventana de 128.000 tokens permite mantener conversaciones largas con historial extenso, y el tamano reducido facilita el empaquetado dentro de una app nativa.
- Generacion de codigo en entornos con memoria limitada: util para autocompletado y explicacion de fragmentos en editores o scripts locales, aceptando una perdida de fidelidad respecto a la version de 8 bits.
- Clasificacion y extraccion de informacion sobre documentos largos: el contexto de 128.000 tokens permite procesar contratos o informes completos en una sola pasada, con la advertencia de que la cuantizacion agresiva puede afectar a la precision en tareas finas.
- Generacion de datos sinteticos y aumento de datasets en investigación: el modelo puede producir texto diverso en varios idiomas para experimentos de destilacion o aumento de datos, siempre que la calidad sea suficiente para el dominio.
- Despliegue de bajo consumo en portatiles para demos y pruebas de concepto: al no requerir GPU, permite validar prompts y flujos de agente antes de mover la carga a una version de mayor precision en servidor.
- Traduccion y reescritura multilingue en local: cubre los ocho idiomas del modelo base, util para herramientas personales de traduccion sin conexion.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas estandar como MMLU o HumanEval.

| Metrica | Xylolabs MLX 3-bit | Xylolabs MLX 4-bit | Xylolabs MLX 6-bit | Xylolabs MLX 8-bit |
|---|---:|---:|---:|---:|
| Tamano | 4,16 GB | 4,64 GB | 6,90 GB | 8,54 GB |
| WikiText-2 KL | 0,129544 | 0,038611 | 0,002927 | 0,000621 |
| WikiText-2 top-1 | 85,14% | 90,68% | 97,12% | 98,10% |
| Chat KL | 0,075244 | 0,024559 | 0,001657 | 0,000415 |
| Chat top-1 | 88,33% | 92,86% | 97,94% | 98,69% |
| Held-out KL | 0,102968 | 0,027745 | 0,002140 | 0,000571 |
| Held-out top-1 | 83,92% | 90,04% | 97,20% | 98,10% |
| Answer check | 6/7 | no disponible | 6/7 | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada para inferencia: aproximadamente 4,2 GB solo para los pesos; con overhead de runtime MLX y cache KV para contexto largo, se recomienda un minimo de 8 GB de memoria unificada.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (series M1, M2, M3 y M4). No es directamente compatible con CUDA sin conversion previa a otro formato.
- Cabe en GPU consumer: si, en equipos Apple Silicon con 8 GB o mas de memoria unificada. En GPUs NVIDIA consumer requeriria conversion a GGUF u otro formato, no incluida en este repositorio.
- Opciones de despliegue: runtime MLX (mlx-lm) es la via soportada por el autor. Para otros entornos habria que reconvertir los pesos a GGUF (llama.cpp, Ollama) o a formatos compatibles con vLLM o TGI, lo que no esta documentado en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Formato |
|---|---|---:|---:|---|---|
| Xylolabs Llama-3.1-8B-MLX-3bit | 8,03B | 128k | 4,16 GB | llama3.1 | safetensors (MLX) |
| Xylolabs Llama-3.1-8B-MLX-4bit | 8,03B | 128k | 4,64 GB | llama3.1 | safetensors (MLX) |
| Xylolabs Llama-3.1-8B-MLX-8bit | 8,03B | 128k | 8,54 GB | llama3.1 | safetensors (MLX) |
| meta-llama/Llama-3.1-8B (BF16) | 8,03B | 128k | ~16 GB | llama3.1 | safetensors |

La comparativa con otras familias de modelos del mismo tamano (por ejemplo, Mistral 7B o Qwen 2.5 7B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce una perdida de fidelidad notable: el acuerdo top-1 cae al 85,14% en WikiText-2 y al 83,92% en held-out, frente al 98,10% de la version de 8 bits. La divergencia KL es dos ordenes de magnitud mayor que en 4 bits.
- El autor indica explicitamente que esta variante es para uso con memoria limitada y por debajo de 4,5 bits por peso; no es la opcion recomendada cuando la calidad es prioritaria.
- Riesgo de alucinacion heredado del modelo base y potencialmente amplificado por la cuantizacion agresiva en tareas de razonamiento o generacion de codigo.
- Sesgos conocidos del Llama 3.1 original: el modelo base se entreno sobre datos online publicos y puede reproducir sesgos sociales, culturales y linguisticos. No se documenta un trabajo adicional de mitigacion en esta cuantizacion.
- Limitaciones de idioma: aunque el modelo base soporta ocho idiomas, el rendimiento en lenguas distintas del ingles puede degradarse mas con la cuantizacion a 3 bits.
- Restricciones de licencia: se aplica la Llama 3.1 Community License, que permite uso comercial con condiciones (incluida la clausula de nombre de marca y los umbrales de usuarios mensuales). Es necesario revisar el texto completo antes de un despliegue en produccion.
- El formato MLX limita el despliegue a ecosistema Apple; no es portable directamente a CUDA.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validacion por parte de la comunidad.
- No se han publicado resultados de benchmarks de tareas estandar, solo metricas de fidelidad de cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-3bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Version 4 bits del mismo autor: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-4bit
- Version 6 bits del mismo autor: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-6bit
- Version 8 bits del mismo autor: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-8bit
- Tabla completa de benchmarks: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-3bit/blob/main/BENCHMARKS.md
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- README de Meta Llama 3: https://github.com/meta-llama/llama3
- Recetas de uso de Llama 3.1: https://github.com/meta-llama/llama-recipes
- Paper referenciado en los tags (arxiv:2204.05149): https://arxiv.org/abs/2204.05149
