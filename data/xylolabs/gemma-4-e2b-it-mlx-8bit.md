# Xylolabs/gemma-4-E2B-it-MLX-8bit

## Resumen

Gemma-4-E2B-it-MLX-8bit es una cuantizacion a 8 bits del modelo multimodal google/gemma-4-E2B-it, publicada por Xylolabs y empaquetada especificamente para el framework MLX de Apple. El modelo base es un modelo de Google capaz de procesar imagen y texto (pipeline image-text-to-text) con fines conversacionales, y esta version cuantizada reduce el peso de los pesos para ejecutarse de forma eficiente sobre silicio de Apple con memoria unificada. El repositorio ocupa 5,0 GB y contiene 4.628.569.379 parametros segun los safetensors.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo multimodal conversacional de aproximadamente 4,6 mil millones de parametros en equipos Apple silicon, manteniendo una fidelidad muy alta respecto a la referencia BF16. Segun la model card, la cuantizacion 8-bit conserva un top-1 del 96,74% en WikiText-2 y del 98,22% en el conjunto de chat, con divergencias KL muy bajas (0,007957 y 0,006385 respectivamente), lo que la situa como una opcion practica para despliegue en local sin renunciar apenas a calidad.

Se distribuye bajo licencia Apache 2.0, la misma que el modelo base, y esta pensada para flujos de trabajo con `mlx-lm`. La model card indica una ventana de contexto de 32K para los escenarios de hardware listados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-E2B-it; transformer multimodal imagen-texto) |
| Parametros totales | 4.628.569.379 |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun model card) |
| Tipos de cuantizacion | 8-bit (esta version); existe variante 4-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

Esta publicacion es una cuantizacion del modelo google/gemma-4-E2B-it, no un entrenamiento propio. La model card no detalla la arquitectura interna del modelo base mas alla de su caracter multimodal (entrada imagen-texto) y conversacional. El proceso aplicado por Xylolabs es una cuantizacion a 8 bits de los pesos originales en BF16, empaquetada para MLX, con el objetivo de reducir el tamano (de la referencia BF16 a 4,92 GB) manteniendo la fidelidad numerica.

La model card aporta metricas de degradacion respecto a la referencia BF16: divergencia KL de 0,007957 y top-1 del 96,74% en WikiText-2; 0,006385 y 98,22% en el conjunto de chat; y 0,006573 y 97,10% en held-out. No se especifican datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) del modelo base en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Procesamiento de imagen y texto combinados (image-text-to-text), lo que habilita tareas de descripcion de imagenes y preguntas sobre imagenes.
- Razonamiento y respuesta a instrucciones, heredado del modelo base -it (instruction-tuned).
- Ejecucion local en Apple silicon mediante `mlx-lm` (`mlx_lm.generate` y `mlx_lm.chat`).
- Ventana de contexto de 32K segun la model card, adecuada para conversaciones y documentos extensos.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: usar `mlx_lm.chat` para mantener conversaciones multi-turno con contexto de hasta 32K tokens, aprovechando la memoria unificada de los equipos Apple silicon (128-512 GB) sin depender de la nube.
- Analisis de imagenes en escritorio: al ser un modelo image-text-to-text, permite describir capturas, diagramas o fotografias y responder preguntas sobre ellas en flujos locales, util para prototipado de herramientas de accesibilidad o documentacion.
- Prototipado rapido de aplicaciones con MLX: integrar el modelo en scripts Python mediante `mlx_lm.generate` para validar ideas de producto antes de invertir en infraestructura GPU dedicada.
- Procesamiento de documentos largos: con 32K de contexto, resumir o extraer informacion de informes y articulos en local, manteniendo los datos en el dispositivo.
- Educacion y experimentacion: ejecutar un modelo multimodal de ~4,6B parametros en un portatil Apple para practicas de IA sin coste de API, con calidad cercana a BF16 (top-1 del 98,22% en chat).
- Desarrollo offline y entornos con privacidad estricta: al correr integramente en local, es apto para escenarios donde no se permite enviar datos a servicios externos.
- Evaluacion de cuantizaciones: servir como referencia 8-bit frente a la variante 4-bit del mismo autor para medir el equilibrio calidad/tamano en pipelines propios.

## Benchmarks y rendimiento

Datos de fidelidad de la cuantizacion respecto a la referencia BF16, segun la model card:

| Metrica | MLX 8-bit (4,92 GB) | MLX 4-bit (3,16 GB) |
|---|---:|---:|
| WikiText-2 KL | 0,007957 | 0,064472 |
| WikiText-2 top-1 | 96,74% | 90,20% |
| Chat KL | 0,006385 | 0,049181 |
| Chat top-1 | 98,22% | 94,24% |
| Held-out KL | 0,006573 | 0,061667 |
| Held-out top-1 | 97,10% | 91,91% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el archivo 8-bit ocupa 4,92 GB; el repositorio completo son 5,0 GB. Se recomienda disponer de memoria suficiente para pesos mas cache KV segun el contexto usado.
- Hardware recomendado segun la model card: Apple silicon con memoria unificada de 128 GB, 256 GB o 512 GB, con contexto de 32K.
- GPU consumer: no se documenta soporte en GPUs NVIDIA/AMD; el formato es MLX, orientado a Apple silicon. No disponible para RTX 4090 u otras GPU discretas en la informacion proporcionada.
- Despliegue: `mlx-lm` (comandos `mlx_lm.generate` y `mlx_lm.chat`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/gemma-4-E2B-it-MLX-8bit | 4,63B | 32K | safetensors (MLX) | Apache 2.0 | Top-1 chat 98,22% vs BF16; 4,92 GB |
| Xylolabs/gemma-4-E2B-it-MLX-4bit | 4,63B | 32K (segun model card del autor) | safetensors (MLX) | Apache 2.0 | Top-1 chat 94,24% vs BF16; 3,16 GB |
| google/gemma-4-E2B-it | 4,63B | no disponible | safetensors (BF16) | Apache 2.0 | Referencia sin cuantizar |

Otras alternativas de la misma categoria no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una cuantizacion, introduce una degradacion numerica respecto a BF16 (top-1 del 96,74% en WikiText-2, no 100%), aunque pequena en 8 bits.
- Solo es ejecutable con MLX; no es compatible directamente con stacks CUDA, vLLM o llama.cpp.
- La model card no documenta sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones especificas del modelo base.
- El modelo base es multimodal imagen-texto; las capacidades exactas de vision (resolucion, tipos de imagen) no estan detalladas.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo NOTICE y la licencia del modelo base google/gemma-4-E2B-it para confirmar obligaciones de atribucion.
- Uso en produccion: verificar la calidad de la cuantizacion en el dominio concreto antes de desplegar, dado que las metricas publicadas son de fidelidad respecto a BF16 y no de tareas finales.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-4bit
- MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y accuracy-by-size.csv: referenciados en la model card dentro del repositorio de Hugging Face.
