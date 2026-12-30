# Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit

## Resumen

Qwen3-VL-4B-Instruct-MLX-4bit es una cuantización a 4 bits en formato MLX del modelo multimodal Qwen/Qwen3-VL-4B-Instruct, publicada por Xylolabs el 3 de diciembre de 2026. El modelo original lo desarrolla el equipo Qwen de Alibaba y está orientado a tareas de image-text-to-text, es decir, generación de texto condicionada por imágenes en un contexto conversacional. Esta versión cuantizada está pensada específicamente para su despliegue con mlx-lm sobre Apple silicon.

La cuantización reduce el peso en disco a 2,318 GB, un 25 % menos que otra compilación de 4 bits de otro editor, manteniendo una divergencia KL media de 0,0561 y una tasa de acuerdo Top-1 del 88,6 % frente al modelo original en precisión BF16 sobre WikiText-2, chat y prosa reservada. El autor mantiene además builds en 3, 6 y 8 bits para el mismo modelo, lo que permite elegir el equilibrio entre tamaño y fidelidad.

Su relevancia radica en que ofrece capacidades de visión y lenguaje de un modelo de 4B parámetros en un tamaño que cabe en memoria unificada de Apple silicon, con contexto declarado de 32 000 tokens y un flujo de ejecución sencillo mediante `mlx_lm.generate`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3-VL); detalles internos no disponibles |
| Parametros totales | 4B nominales segun el modelo base (recuento no verificado) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | 4 bits (builds adicionales de 3, 6 y 8 bits del mismo autor) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx, cuantizado) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-4B-Instruct, un modelo multimodal de la familia Qwen3-VL que procesa imágenes y texto como entrada y genera texto. La model card de esta versión cuantizada no detalla la arquitectura interna (número de capas, cabezas, mecanismo de atención ni composición del dataset de entrenamiento), por lo que esos datos no están disponibles en la información proporcionada.

Sobre la técnica de compresión, Xylolabs aplica una cuantización de 4 bits en formato MLX, con pesos empaquetados por debajo de 4,5 bits por peso en los builds de 3 y 4 bits. El autor reporta métricas de fidelidad respecto a BF16: KL media de 0,0561 y acuerdo Top-1 del 88,6 % para el build de 4 bits, frente a 0,0030 y 97,7 % en el de 6 bits y 0,0026 y 98,0 % en el de 8 bits. Los responsables de la evaluación y los textos concretos se detallan en el archivo BENCHMARKS.md del repositorio.

## Capacidades

- Generación de texto e interacción conversacional con imágenes como entrada (pipeline image-text-to-text).
- Comprensión visual y respuesta en lenguaje natural sobre imágenes.
- Razonamiento multimodal y descripción detallada de contenido visual.
- Soporte de contexto de 32K tokens, adecuado para conversaciones multi-turno y documentos extensos.
- La model card no detalla soporte explícito de tool calling, function calling ni modo de razonamiento de etiquetas think; no disponible.
- Capacidades multilingües: no especificadas en la información disponible.

## Casos de uso

- Asistencia conversacional con imágenes en local sobre Mac: gracias a los 32K tokens de contexto y al formato MLX, se puede desplegar un asistente que examine capturas, fotos o diagramas en un portátil Apple silicon sin GPU dedicada.
- Extracción de información de documentos escaneados: el modelo puede transcribir y resumir recibos, formularios o facturas a partir de la imagen, usando text-only output con la ventana de 32K tokens.
- Accesibilidad: describir imágenes y generar texto alternativo para usuarios con discapacidad visual, ejecutándose en dispositivo sin enviar datos a la nube.
- Automatización de clasificación y etiquetado de imágenes en pipelines de datos: el modelo puede servir como etapa de anotación ligera en un flujo local con mlx-lm.
- Prototipado rápido de aplicaciones de visión por computador: al pesar 2,3 GB y arrancar con `mlx_lm.generate`, es adecuado para prototipos research en Apple silicon con carga rápida.
- Chat de soporte sobre capturas de pantalla: identificar mensajes de error o UI y proponer pasos de resolución con conversación multi-turno.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización, no benchmarks de tarea estándar (MMLU, HumanEval, GSM8K no aparecen). La comparativa interna de builds es:

| Build | Tamaño (GB) | KL media | Top-1 medio |
|---|---:|---:|---:|
| Xylolabs MLX 3-bit | 2,061 | 0,0929 | 87,5 % |
| Xylolabs MLX 4-bit | 2,318 | 0,0561 | 88,6 % |
| Xylolabs MLX 6-bit | 3,437 | 0,0030 | 97,7 % |
| Xylolabs MLX 8-bit | 4,274 | 0,0026 | 98,0 % |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria: los pesos ocupan 2,318 GB, según la model card; con overhead de MLX y caché KV para 32K tokens conviene disponer de entre 4 y 6 GB de memoria unificada o VRAM.
- Entorno objetivo: Apple silicon (formato MLX, libreria mlx-lm); no está pensado para CUDA.
- Cabe en GPU consumer con 6 GB o más de VRAM si se convierte a otro formato; en su formato MLX nativo, se ejecuta en Mac con memoria unificada.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit --prompt "Hello"`). Para vLLM, llama.cpp o Ollama no se proporciona build ni instrucciones en la información disponible.
- Latencia y throughput: no disponibles; el tamaño reducido de 2,3 GB sugiere carga rápida e inferencia cómoda en Apple silicon, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit | 4B (nominal) | 32K | MLX safetensors 4-bit | Apache 2.0 | 2,318 GB; KL media 0,0561, Top-1 88,6 % |
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-3bit | 4B (nominal) | 32K | MLX safetensors 3-bit | Apache 2.0 | 2,061 GB; KL 0,0929, Top-1 87,5 % |
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit | 4B (nominal) | 32K | MLX safetensors 6-bit | Apache 2.0 | 3,437 GB; KL 0,0030, Top-1 97,7 % |
| Qwen/Qwen3-VL-4B-Instruct (base) | 4B (nominal) | No disponible | Safetensors BF16 | Apache 2.0 | Referencia de fidelidad para las cuantizaciones |

## Limitaciones y advertencias

- La cuantización a 4 bits introduce pérdida de fidelidad: KL media de 0,0561 y 88,6 % de acuerdo Top-1 frente a BF16; para tareas sensibles puede ser preferible el build de 6 bits (KL 0,0030) o el original.
- Riesgo de alucinación inherente a modelos de lenguaje y visión de 4B parámetros; no se publican estudios específicos de tasas de error.
- No se especifican idiomas soportados oficialmente en esta ficha, por lo que el rendimiento batente multilingüe no está verificado.
- Formato MLX específico para Apple silicon: requiere conversión para su uso en CUDA/CPU con otras herramientas; no hay builds GGUF ni instructions para vLLM u Ollama.
- Arquitectura interna y dataset de entrenamiento no documentados en la model card de esta cuantización; los detalles deben consultarse en el modelo base.
- Licencia Apache 2.0: permite uso comercial y modificación; no obstante, el modelo base y su uso quedan sujetos a las condiciones de Qwen3-VL-4B-Instruct, que no se detallan aquí.
- Verificar las versiones de mlx-lm compatibles con el formato cuantizado antes de usar en producción; la model card no especifica versión mínima.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-vl-4b-instruct-mlx-4bit/
- Repositorio de recursos del editor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Build 3-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-3bit
- Build 6-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit
- Build 8-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit/blob/main/BENCHMARKS.md
- mlx-lm: https://github.com/ml-explore/mlx-lm
