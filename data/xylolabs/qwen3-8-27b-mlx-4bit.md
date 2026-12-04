# Xylolabs/Qwen3.8-27B-MLX-4bit

## Resumen

Qwen3.8-27B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Qwen/Qwen3.8-27B, publicada por Xylolabs. El objetivo es permitir la ejecución del modelo en hardware Apple Silicon con memoria unificada limitada, reduciendo el peso de los pesos de 55,6 GB en BF16 a 15,1 GB. La conversión es solo de texto: se eliminan la torre de visión y la capa MTP (multi-token prediction) del modelo original.

El modelo base es un transformer de la familia Qwen 3.8 con 26.895.993.856 parámetros totales (unos 26,9 mil millones), según los safetensors del repositorio. La cuantización está pensada para `mlx-lm` 0.32.2 y mantiene la licencia Apache 2.0 del original, lo que facilita su uso comercial.

La relevancia de esta ficha está en que ofrece una alternativa práctica para desarrolladores con Mac equipados con chips M5 Max o M5 Ultra: el 4-bit permite un contexto de hasta 147K tokens en 36 GB de memoria unificada, mientras que el 8-bit del mismo autor requiere 28,6 GB y permite hasta 256K. Además, el autor publica métricas de divergencia KL y acuerdo top-1 frente a los pesos BF16, lo que permite evaluar la pérdida de calidad de forma cuantitativa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.8); el original incluye torre de visión y capa MTP, omitidas en esta conversión |
| Parámetros totales | 26.895.993.856 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 147K tokens en 4-bit con 36 GB; el modelo base soporta hasta 256K según la tabla del autor |
| Tipos de cuantización | 4 bits (MLX); el autor publica también una variante de 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx-lm` |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-27B es un transformer de la familia Qwen 3.8 con unos 26,9 mil millones de parámetros. La model card del repositorio no detalla la composición del dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO; esa información corresponde al modelo original y no se reproduce aquí.

La innovación de esta publicación es la conversión a MLX con cuantización de 4 bits, acompañada de una evaluación de precisión frente a los pesos BF16. El autor reporta divergencia KL y acuerdo top-1 sobre WikiText-2, un conjunto de chat y un conjunto held-out. Para el 4-bit: KL de 0,024419 en WikiText-2 (top-1 92,245%), 0,033275 en chat (top-1 93,908%) y 0,044713 en held-out (top-1 92,137%), con 7/7 en la comprobación de respuesta. El autor indica que la torre de visión y la capa MTP se dejan fuera de la conversión, por lo que el modelo resultante es solo de texto. El modelo "piensa" por defecto; se puede desactivar el modo de razonamiento con `--chat-template-config '{"enable_thinking": false}'`.

## Capacidades

- Generación de texto conversacional y de propósito general, heredada del modelo base Qwen3.8-27B.
- Modo de razonamiento activado por defecto (etiquetas think), desactivable mediante configuración de plantilla de chat.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno.
- Ejecución local en Apple Silicon mediante `mlx-lm`, con CLI `mlx_lm.generate` y `mlx_lm.chat`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Visión y audio: no soportados en esta conversión (la torre de visión se omite explícitamente).

## Casos de uso

- Asistente conversacional local en Mac: con `mlx_lm.chat` y 15,1 GB de pesos, un Mac Studio M5 Max de 36 GB puede mantener conversaciones multi-turno con hasta 147K tokens de contexto, útil para sesiones largas de análisis de documentos.
- Procesamiento de documentos extensos en local: el contexto de 147K tokens en la variante 4-bit permite resumir o extraer información de contratos, informes o bases de código sin enviar datos a la nube.
- Generación de código en entornos con requisitos de privacidad: al ejecutarse íntegramente en hardware local, es adecuado para equipos que no pueden usar APIs externas por políticas de datos.
- Prototipado de razonamiento paso a paso: el modo de razonamiento por defecto permite experimentar con cadenas de pensamiento en tareas de matemáticas y lógica, desactivándolo cuando se prioriza latencia.
- Evaluación de cuantizaciones: las métricas de KL y top-1 publicadas por el autor permiten comparar la pérdida de calidad del 4-bit frente al 8-bit y al BF16 en un mismo pipeline.
- Despliegue en estaciones de trabajo Apple para investigación: investigadores con Mac Studio M5 Ultra (96 GB o más) pueden usar la variante 8-bit con contexto completo de 256K, o la 4-bit para dejar memoria libre a otras tareas.
- Chatbot de soporte en prototipos: la licencia Apache 2.0 permite integrar el modelo en productos comerciales sin restricciones de uso, siempre que se respeten las condiciones de la licencia.

## Benchmarks y rendimiento

El autor no publica benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí publica métricas de fidelidad de la cuantización frente a BF16:

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit (Xylolabs) | 28,580 GB | 0,000384 | 99,186% | 0,001776 | 99,294% | 0,000244 | 99,078% | 7/7 |
| MLX 8-bit (lmstudio-community) | 28,579 GB | 0,001040 | 98,000% | 0,001860 | 98,255% | 0,000762 | 98,314% | 7/7 |
| MLX 4-bit (Xylolabs) | 15,133 GB | 0,024419 | 92,245% | 0,033275 | 93,908% | 0,044713 | 92,137% | 7/7 |
| MLX 4-bit (lmstudio-community) | 15,133 GB | 0,045966 | 90,010% | 0,064137 | 91,235% | 0,045938 | 88,569% | 7/7 |
| MLX 4-bit (mlx-community) | 15,133 GB | 0,045731 | 89,971% | 0,060903 | 91,431% | 0,046112 | 88,471% | 7/7 |
| BF16 | 55,563 GB | — | — | — | — | — | — | 7/7 |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 15,1 GB para los pesos 4-bit; 28,6 GB para la variante 8-bit; 55,6 GB para BF16.
- Hardware objetivo: Apple Silicon con `mlx-lm` 0.32.2. El autor documenta Mac Studio M5 Max (32 y 40 núcleos GPU) y M5 Ultra.
- Contexto alcanzable según memoria: 147K tokens con 36 GB en 4-bit; 80K con 48 GB en 8-bit; 256K con 64 GB o más en 8-bit.
- ¿Cabe en GPU de consumo? No en GPU NVIDIA: el formato es MLX, específico de Apple Silicon. En Mac, sí cabe en equipos con 36 GB o más de memoria unificada.
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate` y `mlx_lm.chat`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-MLX-4bit | 26,9 B | hasta 147K (36 GB) | 4-bit MLX | Apache 2.0 | Hugging Face, 478 descargas |
| Xylolabs/Qwen3.8-27B-MLX-8bit | 26,9 B | hasta 256K (64 GB) | 8-bit MLX | Apache 2.0 | Hugging Face (mismo autor) |
| lmstudio-community MLX 4-bit | 26,9 B | no disponible | 4-bit MLX | Apache 2.0 | Hugging Face |
| mlx-community MLX 4-bit | 26,9 B | no disponible | 4-bit MLX | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (BF16) | 26,9 B | hasta 256K | BF16 | Apache 2.0 | Hugging Face |

Las tres cuantizaciones 4-bit comparadas tienen el mismo tamaño (15,133 GB), pero la de Xylolabs reporta menor divergencia KL y mayor acuerdo top-1 que las de lmstudio-community y mlx-community en los tres conjuntos evaluados.

## Limitaciones y advertencias

- Solo texto: la torre de visión y la capa MTP se han eliminado, por lo que no hay capacidades multimodales ni decodificación especulativa basada en MTP.
- Pérdida de calidad por cuantización: el 4-bit presenta un acuerdo top-1 del 92,2% en WikiText-2 frente a BF16, con KL de 0,024; para tareas sensibles a la precisión puede ser preferible el 8-bit.
- Contexto reducido en 4-bit: 147K tokens frente a los 256K del modelo base, limitación derivada de la memoria disponible en el hardware.
- Dependencia de hardware Apple: el formato MLX no es portable a GPU NVIDIA o AMD; requiere `mlx-lm` 0.32.2.
- Idiomas soportados no documentados en la información disponible.
- Sesgos y riesgo de alucinación: no documentados en la información proporcionada; se heredan los del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el archivo `NOTICE` del repositorio por las condiciones de la conversión.
- Fecha de creación del repositorio (2026-11-26) y actualizaciones recientes (2026-12-03): verificar que la versión descargada coincide con la tabla de precisión publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Librería MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
