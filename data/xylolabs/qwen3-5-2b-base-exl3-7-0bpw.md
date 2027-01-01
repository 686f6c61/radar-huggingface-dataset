# Xylolabs/Qwen3.5-2B-Base-EXL3-7.0bpw

## Resumen

Qwen3.5-2B-Base-EXL3-7.0bpw es una cuantizacion de 7,0 bits por peso (bpw) del modelo base Qwen/Qwen3.5-2B-Base, publicada por Xylolabs en formato EXL3 para su uso con la libreria ExLlamaV3 (exllamav3). El modelo original pertenece a la familia Qwen3.5 de Alibaba, orientada a generacion de texto y conversacion, y esta version cuantizada reduce el peso del checkpoint a 3,041 GB para facilitar su despliegue en GPUs con memoria limitada sin renunciar apenas a precision frente al modelo en BF16. El checkpoint pesa 3,1 GB en el repositorio y contiene 1.520.505.664 parametros segun los metadatos del Hub; las capas de vision, cuando aplican, se cuantizan a 6 bpw en lugar de 7,0 bpw.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de ~2B parametros en GPUs de consumo con una divergencia KL media de 0,00066 y un 98,41 % de coincidencia top-1 respecto al BF16 del modelo base, medidos con ExLlamaV3 1.7.5 sobre NVIDIA H200. Se distribuye bajo licencia Apache-2.0 y se integra directamente en servidores compatibles con ExLlamaV3 como TabbyAPI. No se han publicado datos sobre la longitud de contexto, idiomas soportados ni resultados de benchmarks de tareas (MMLU, HumanEval, etc.) en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5, segun el modelo base; detalles de atencion no disponibles) |
| Parametros totales | 1.520.505.664 (~1,52 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 7,0 bpw (capas de vision elegibles a 6 bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen/Qwen3.5-2B-Base (revision `b1485b2fa6dfa1287294f269f5fb618e03d52d7c`), un transformer decoder-only de ~1,52 B de parametros. La cuantizacion EXL3 aplica 7,0 bits por peso de forma general y 6 bpw en las capas de vision elegibles, lo que reduce el checkpoint a 3,041 GB. El proceso de cuantizacion se evaluo con ExLlamaV3 1.7.5 sobre NVIDIA H200 con 80 ventanas de WikiText-2, 40 ventanas de chat y 40 ventanas held-out, midiendo divergencia KL y coincidencia top-1 frente al modelo en BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas especificas del modelo base Qwen3.5-2B-Base en la informacion proporcionada. La model card solo documenta la cuantizacion y su fidelidad respecto al BF16.

## Capacidades

- Generacion de texto en pipeline `text-generation`, con tag `conversational` que indica uso conversacional.
- Razonamiento, codigo y matematicas: capacidades esperables en la familia Qwen3.5, pero no documentadas explicitamente para esta cuantizacion en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el Hub no lista idiomas).
- Vision: la model card menciona capas de vision elegibles cuantizadas a 6 bpw, lo que sugiere que el modelo base podria tener componentes de vision; no se detalla el alcance.
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Asistente conversacional local: el modelo se sirve mediante TabbyAPI y ExLlamaV3 en una GPU de consumo, con un checkpoint de 3,04 GB que deja margen de memoria para el KV cache y permite conversaciones multi-turno en equipos de 8-12 GB de VRAM.
- Generacion de texto en prototipos y pruebas de concepto: al ser una cuantizacion fiel al BF16 (98,41 % de coincidencia top-1), es adecuado para validar prompts y pipelines antes de pasar a modelos mayores o a despliegues en produccion.
- Inferencia en el borde o en estaciones de trabajo sin GPU de datacenter: los 7,0 bpw permiten ejecutar el modelo en GPUs consumer con menor huella de memoria que el BF16 equivalente (~3,04 GB frente a ~3,04 GB en BF16 de 1,52 B, aproximadamente la mitad), facilitando despliegues en portatiles con GPU y equipos de escritorio.
- Servidor de chat interno con TabbyAPI: la integracion con TabbyAPI y la API compatible con OpenAI permiten exponer el modelo como endpoint de chat para herramientas internas de la empresa sin infraestructura dedicada.
- Evaluacion comparativa de cuantizaciones: los datos de KL y coincidencia top-1 publicados en la model card lo convierten en una referencia util para comparar EXL3 a 7 bpw frente a otras cuantizaciones (GPTQ, AWQ, GGUF) del mismo modelo base.
- Generacion de codigo asistida en editores locales: si se confirman las capacidades de codigo del modelo base Qwen3.5, el checkpoint puede alimentar extensiones de autocompletado o chat dentro del editor ejecutandose en la GPU local del desarrollador; la confirmacion de estas capacidades no esta disponible en la ficha actual.

## Benchmarks y rendimiento

La model card publica unicamente metricas de fidelidad de la cuantizacion frente al modelo BF16, medidas con ExLlamaV3 1.7.5 sobre NVIDIA H200:

| Metrica | Valor |
|---|---|
| Tamano del archivo | 3,041218 GB |
| WikiText-2 KL | 0,000529277 |
| Chat KL | 0,000745129 |
| Held-out KL | 0,000717255 |
| Mean KL | 0,000663887 |
| Mean top-1 | 98,4131 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,04 GB para los pesos en EXL3 a 7,0 bpw, mas el KV cache y buffers de activacion; con contexto moderado cabe holgadamente en 8 GB de VRAM.
- GPU recomendadas: NVIDIA H200 fue la GPU usada para la evaluacion de fidelidad; para inferencia practica son adecuadas GPUs con 8 GB o mas de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 8 GB de VRAM, siempre que el runtime soporte EXL3 (ExLlamaV3).
- Opciones de despliegue: TabbyAPI (servidor con soporte ExLlamaV3, segun las instrucciones de la model card), ExLlamaV3 directamente; vLLM, llama.cpp, Ollama y TGI no soportan el formato EXL3 en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-Base-EXL3-7.0bpw | 1,52 B | no disponible | EXL3 7,0 bpw (6 bpw en vision) | Apache-2.0 | Hugging Face, runtime exllamav3 |
| Qwen/Qwen3.5-2B-Base (BF16) | 1,52 B | no disponible | BF16 | Apache-2.0 (segun el modelo cuantizado) | Hugging Face |
| Otras cuantizaciones del mismo modelo base (GPTQ, AWQ, GGUF) | 1,52 B | no disponible | 4-8 bits | segun autor | no disponible en la informacion proporcionada |

No se dispone de modelos comparables de otros autores con datos verificables en la informacion proporcionada; la comparativa se limita al modelo base y a otras cuantizaciones del mismo.

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia pequena pero no nula frente al BF16 (Mean KL de 0,00066, 98,41 % de coincidencia top-1); en tareas sensibles a precision puede haber diferencias respecto al modelo original.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion ni de seguridad para esta cuantizacion; el comportamiento hereda el del modelo base Qwen3.5-2B-Base, no evaluado en esta ficha.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados en el Hub ni en la model card.
- Compatibilidad de runtime: el formato EXL3 requiere ExLlamaV3 (por ejemplo, TabbyAPI); no es cargable en llama.cpp, Ollama, vLLM o TGI en la informacion disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y cumplimiento de los terminos de la licencia; revisar los archivos LICENSE y NOTICE del repositorio.
- Metadatos incompletos: el repositorio registra 0 descargas y 0 likes, y la model card no documenta el proceso de cuantizacion mas alla de las metricas de fidelidad.
- Copyright: (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-Base-EXL3-7.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base (revision `b1485b2fa6dfa1287294f269f5fb618e03d52d7c`)
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Detalles de benchmark: BENCHMARKS.md en el repositorio del modelo (relativo a la URL de Hugging Face)
- CSV de precision por tamano: accuracy-by-size.csv en el repositorio del modelo
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
