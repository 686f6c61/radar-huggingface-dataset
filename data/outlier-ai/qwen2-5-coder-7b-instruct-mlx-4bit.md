# Outlier-Ai/Qwen2.5-Coder-7B-Instruct-MLX-4bit

## Resumen

Qwen2.5-Coder-7B-Instruct-MLX-4bit es una conversion cuantizada en formato MLX de 4 bits del modelo Qwen2.5-Coder-7B-Instruct de Alibaba, publicada por Outlier-Ai para su ejecucion local en Apple Silicon (chips M1, M2, M3 y M4). El modelo base es un transformer denso de 7.000 millones de parametros especializado en generacion y comprension de codigo, con soporte de conversacion instructiva, tool calling y function calling. Esta version no modifica los pesos originales: solo cambia el formato en disco a safetensors MLX 4-bit con grupo de cuantizacion de tamano 64 y cuantizacion simetrica, compatible con `mlx-lm` 0.31.x.

Su relevancia radica en que permite ejecutar un modelo de codigo de 7B en portatiles y equipos de sobremesa con chip de Apple sin conexion a la nube, manteniendo la licencia Apache 2.0 del modelo original. El repositorio ocupa 4,3 GB y las etiquetas del autor lo orientan a casos de uso de codigo, agentes locales y flujos privados sin salida a internet. El modelo soporta 15 idiomas, entre ellos espanol, ingles, chino, frances, portugues, aleman, italiano, ruso, japones, coreano, arabe, vietnamita, tailandes, neerlandes y polaco.

Es importante senalar que el autor advierte que la conversion no se distribuye dentro de su aplicacion Outlier y que los numeros que aparecen en la model card proceden de experimentos internos, no de pruebas de release propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2.5-Coder) |
| Parametros totales | 7B (modelo base); el recuento del repo no esta verificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | 4-bit MLX, grupo de tamano 64, simetrica |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX 4-bit), shards, mas `config.json`, tokenizer y `chat_template.jinja` |

## Arquitectura y entrenamiento

El modelo es una conversion de formato del Qwen2.5-Coder-7B-Instruct original, un transformer denso de la familia Qwen2.5 orientado a tareas de codigo. La conversion realizada por Outlier-Ai no reentrena ni modifica los pesos: solo repaqueta el modelo en safetensors MLX 4-bit con cuantizacion simetrica de grupo 64, anade la plantilla de chat y el tokenizer necesarios para `mlx-lm` y conserva la licencia Apache 2.0 del modelo base.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas del modelo base. Cualquier dato de arquitectura fina (atencion, capas, dimensiones) debe consultarse en la model card del modelo base Qwen/Qwen2.5-Coder-7B-Instruct.

## Capacidades

- Generacion de codigo en multiples lenguajes, incluyendo Python, SQL y refactorizaciones, segun los ejemplos de la model card.
- Completado de codigo (code completion) y generacion de codigo (code generation).
- Conversacion instructiva con plantilla de chat (`chat_template.jinja`).
- Soporte de tool calling y function calling, segun las etiquetas del repositorio.
- Capacidades multilingues en 15 idiomas, con espanol incluido.
- Ejecucion local y offline en Apple Silicon mediante MLX y Metal.
- No se menciona modo de razonamiento extendido, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de programacion local en un MacBook: el modelo puede atender consultas de codigo y conversaciones multi-turno sin salida a la nube, usando `mlx-lm` sobre Metal y aprovechando la cuantizacion 4-bit para reducir el consumo de memoria unificada.
- Completado de codigo en editores y entornos de desarrollo: al estar empaquetado con plantilla de chat y tokenizer, se integra en flujos de autocompletado y refactorizacion en local, manteniendo el codigo del usuario fuera de servidores externos.
- Generacion de consultas SQL y analisis de datos: la model card incluye un ejemplo de consulta SQL para obtener los 10 usuarios con mayor valor de compra en los ultimos 90 dias, caso habitual en herramientas internas de business intelligence.
- Agentes y automatizacion con tool calling: las etiquetas del repo indican soporte de function calling, lo que permite conectar el modelo a herramientas locales (ficheros, terminal, APIs internas) en pipelines de agentes de un solo equipo.
- Depuracion y revision de codigo: el ejemplo de la model card pide refactorizar codigo por legibilidad y senalar un bug, un uso directo en revisiones previas a commit o en tareas de calidad de codigo.
- Prototipado privado en entornos regulados: al ejecutarse offline y sin nube, encaja en equipos que no pueden enviar codigo propietario a servicios externos, siempre que se acepte la licencia Apache 2.0 y las limitaciones de un modelo de 7B cuantizado.
- Formacion y demos en Apple Silicon: util para talleres y pruebas de concepto en macOS con chips M1 a M4, donde el objetivo es mostrar inferencia local reproducible con `brew` o `pip install mlx-lm`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que los numeros que aparecen en ella proceden de experimentos internos y no de pruebas de release, pero no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numericas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 4,3 GB en disco en formato MLX 4-bit; el consumo en ejecucion sera superior por el contexto y las estructuras de inferencia, aunque no se proporciona una cifra exacta en la informacion disponible.
- GPU recomendadas: chips Apple Silicon M1, M2, M3 y M4, segun las etiquetas del repositorio (mac, mac-mini, mac-studio, macbook-air, macbook-pro). No se mencionan GPU NVIDIA ni AMD.
- Cabe en equipos consumer de Apple Silicon: si, en funcion de la memoria unificada disponible del equipo; no se especifica un minimo exacto.
- Opciones de despliegue: `mlx-lm` 0.31.x (linea de comandos y API de Python), con soporte de Metal en macOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-7B-Instruct-MLX-4bit (este) | 7B (base) | no disponible | MLX 4-bit safetensors | Apache 2.0 | Hugging Face, 742 descargas |
| Qwen2.5-Coder-14B-Instruct-MLX-4bit (Outlier-Ai) | 14B (base) | no disponible | MLX 4-bit safetensors | Apache 2.0 | Hugging Face, 816 descargas |
| Qwen2.5-Coder-32B-Instruct-MLX-4bit (Outlier-Ai) | 32B (base) | no disponible | MLX 4-bit safetensors | Apache 2.0 | Hugging Face, 650 descargas |
| DeepSeek-R1-Distill-Qwen-7B-MLX-4bit (Outlier-Ai) | 7B (base) | no disponible | MLX 4-bit safetensors | no disponible en la informacion | Hugging Face, 1.932 descargas |

Las alternativas de la misma familia (14B y 32B) ofrecen mayor capacidad a cambio de mas memoria y un repositorio mas grande; la version de 7B es la opcion mas ligera de la serie para equipos con memoria unificada limitada. No se dispone de comparativas de rendimiento numericas entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte que la conversion no se distribuye dentro de la aplicacion Outlier y que los numeros citados provienen de experimentos internos, no de pruebas de release.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de ese dato.
- Al ser una cuantizacion 4-bit, es esperable cierta perdida de calidad frente al modelo base en tareas complejas de codigo, aunque no se cuantifica en la informacion disponible.
- No se proporciona la longitud de contexto efectiva en esta ficha; debe consultarse en la model card del modelo base.
- Riesgo de alucinacion en codigo y en llamadas a herramientas: no hay datos de evaluacion de fiabilidad en la informacion proporcionada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de sus terminos; debe revisarse el texto canonico del modelo base.
- Solo es ejecutable en Apple Silicon con MLX; no es un formato portable a CUDA sin reconversion.
- El modelo esta orientado a codigo y conversacion; no se documentan capacidades de vision ni audio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-7B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Aplicacion Outlier: https://outlier.host/?utm_source=huggingface&utm_medium=modelcard
- Benchmarks de Outlier: https://outlier.host/data/?utm_source=huggingface&utm_medium=modelcard
- Qwen2.5-Coder-14B-Instruct-MLX-4bit: https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-14B-Instruct-MLX-4bit
- Qwen2.5-Coder-32B-Instruct-MLX-4bit: https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-32B-Instruct-MLX-4bit
- DeepSeek-R1-Distill-Qwen-7B-MLX-4bit: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Outlier-Core-27B-MLX-4bit: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier-Nano-4B-MLX-4bit: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
