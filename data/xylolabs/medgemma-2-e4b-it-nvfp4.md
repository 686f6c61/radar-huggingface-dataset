# Xylolabs/medgemma-2-E4B-it-NVFP4

## Resumen

`Xylolabs/medgemma-2-E4B-it-NVFP4` es una cuantizacion en formato NVFP4 del modelo multimodal `google/medgemma-2-E4B-it`, orientado a tareas de imagen-texto-a-texto en el ambito sanitario. Lo publica Xylolabs (repositorio `XylolabsInc/tensix-bfp-gptq`) sobre la revision upstream `394ee9f0` de Google, y esta pensado para reducir el peso de los pesos del decodificador de texto a 4 bits con el fin de desplegar el modelo en GPUs con soporte nativo de FP4.

La cuantizacion afecta a las 42 capas del decodificador de texto y a `per_layer_model_projection`, mientras que la torre de vision, la torre de audio, los embeddings multimodales, los embeddings de tokens y `lm_head` se mantienen en BF16. El repositorio ocupa 10,2 GB en tres shards de safetensors. El modelo hereda la licencia `health-ai-developer-foundations` de Google, lo que condiciona su uso comercial.

Su relevancia actual radica en que permite ejecutar un modelo medico multimodal de la familia Gemma 4 con pesos de 4 bits en hardware NVIDIA Blackwell (formato NVFP4, grupo 16, E2M1), con una perdida de fidelidad medida frente a BF16 (KL medio de 0,036 en W4A16 y 0,109 en W4A4) muy inferior a la de una cuantizacion RTN equivalente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto de 42 capas, torre de vision y torre de audio), familia Gemma 4 |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no debe inferirse del tamano de los pesos) |
| Parametros activos | no disponible (la nomenclatura E4B sugiere un esquema de mezcla de expertos, pero no se confirma en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (ModelOpt, grupo 16, FP4 E2M1) con OBS/GPTQ en el decodificador de texto; BF16 en torres de vision y audio, embeddings y `lm_head`. Existen variantes GGUF, MLX 8/6/4/3 bits y Tenstorrent-Tensix |
| Idiomas soportados | no disponible |
| Licencia | `health-ai-developer-foundations` (other); terminos en developers.google.com/health-ai-developer-foundations/terms |
| Formato de pesos | safetensors (3 shards, 10,20 GB) |

## Arquitectura y entrenamiento

El modelo base es `google/medgemma-2-E4B-it`, un modelo multimodal de la familia Gemma 4 con pipeline `image-text-to-text`: procesa imagenes y texto de entrada y genera texto. La arquitectura comprende un decodificador de texto de 42 capas, una torre de vision, una torre de audio y proyecciones multimodales. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo upstream.

La innovacion de esta publicacion es la cuantizacion. Xylolabs aplica NVFP4 (formato FP4 E2M1 con escalado por grupo de 16) mediante ModelOpt, usando cuantizacion OBS/GPTQ sobre las 42 capas del decodificador de texto y sobre `per_layer_model_projection`. El resto de componentes (torres de vision y audio, embeddings multimodales, embeddings de tokens y `lm_head`) permanece en BF16 para preservar la calidad en las entradas perceptivas y en la proyeccion de salida. Se ofrecen dos variantes de ejecucion: W4A16 (pesos en 4 bits, activaciones en 16 bits) y W4A4 (pesos y activaciones en 4 bits).

## Capacidades

- Generacion de texto multimodal: entrada de imagen y texto, salida de texto (pipeline `image-text-to-text`).
- Procesamiento de audio: la arquitectura incluye una torre de audio que se mantiene en BF16.
- Razonamiento y respuesta conversacional en el ambito sanitario, heredados del modelo base `medgemma-2-E4B-it`.
- Soporte de conversaciones multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Capacidades multilingues: no disponible.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Triaje de imagenes medicas en entornos con GPU limitada: el modelo acepta imagenes y texto y puede clasificar o describir hallazgos; la cuantizacion NVFP4 reduce el peso a 10,2 GB, lo que facilita su despliegue en GPUs Blackwell de gama media.
- Asistente conversacional de apoyo a profesionales sanitarios: el pipeline conversacional y la ventana de contexto (no disponible) permiten mantener dialogos multi-turno sobre casos clinicos.
- Analisis de informes con imagenes adjuntas: integracion en aplicaciones que reciben una radiografia o una captura de informe y generan un resumen textual estructurado.
- Procesamiento de audio clinico: la torre de audio permite transcribir o interpretar grabaciones de consulta en pipelines de documentacion medica.
- Prototipado e investigacion en IA medica: la disponibilidad de variantes GGUF, MLX y Tenstorrent permite evaluar el modelo en distintos backends y comparar fidelidad frente a BF16.
- Servicio de inferencia con vLLM: el comando `vllm serve Xylolabs/medgemma-2-E4B-it-NVFP4 --quantization modelopt_fp4` habilita un endpoint compatible con la API de OpenAI para integrarlo en aplicaciones existentes.
- Evaluacion de cuantizacion: el repositorio incluye metricas KL y top-1 frente a BF16, util para equipos que necesitan justificar la perdida de precision en un despliegue regulado.

## Benchmarks y rendimiento

Metricas publicadas por Xylolabs medidas en NVIDIA H200 (PyTorch, W4A16 y W4A4) frente a BF16 en WikiText-2, chat y texto reservado:

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 10,20 GB | 0,043956 | 91,12% | 0,027556 | 93,99% | 0,036452 | 92,89% | 0,035988 | 7/7 |
| Xylolabs NVFP4 (W4A4) | 10,20 GB | 0,128297 | 85,01% | 0,087171 | 89,20% | 0,110097 | 87,61% | 0,108522 | 7/7 |
| RTN NVFP4 mismo tamano (W4A16) | 10,20 GB | 0,133186 | 84,65% | 0,091330 | 89,03% | 0,106552 | 87,92% | 0,110356 | - |
| RTN NVFP4 mismo tamano (W4A4) | 10,20 GB | 0,225871 | 80,13% | 0,158327 | 85,68% | 0,187458 | 83,62% | 0,190552 | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio de pesos ocupa 10,20 GB; con overhead de activaciones y KV cache, el consumo real sera superior (no disponible con precision).
- GPU recomendadas: NVIDIA H200 (entorno de medida de los benchmarks) y GPUs Blackwell con soporte nativo de NVFP4 para el modo W4A4.
- Cabe en GPU de consumo: no disponible; NVFP4 requiere hardware compatible, por lo que en GPUs consumer sin soporte FP4 habria que recurrir a las variantes GGUF o MLX del mismo autor.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4`; variantes GGUF (llama.cpp/Ollama), MLX (Apple Silicon) y Tenstorrent-Tensix publicadas por el mismo autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/medgemma-2-E4B-it-NVFP4 | no disponible (repo 10,20 GB) | no disponible | KL medio 0,036 (W4A16) frente a BF16 | health-ai-developer-foundations | Hugging Face |
| google/medgemma-2-E4B-it (BF16) | no disponible | no disponible | Referencia BF16 | health-ai-developer-foundations | Hugging Face |
| RTN NVFP4 mismo tamano | no disponible | no disponible | KL medio 0,110 (W4A16) | no disponible | no disponible |
| Xylolabs/medgemma-2-E4B-it-GGUF | no disponible | no disponible | no disponible | health-ai-developer-foundations | Hugging Face |
| Xylolabs/medgemma-2-E4B-it-MLX-8bit | no disponible | no disponible | no disponible | health-ai-developer-foundations | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion introduce perdida de precision: incluso en W4A16 el KL medio frente a BF16 es de 0,036 y la concordancia top-1 baja al 91-94%; en W4A4 el KL sube a 0,109 y la top-1 cae al 85-89%.
- El modo W4A4 exige hardware con soporte FP4 nativo; en GPUs sin el, la variante no es ejecutable directamente.
- Licencia `health-ai-developer-foundations`: es una licencia con terminos especificos de Google para IA sanitaria, no una licencia open source estandar; es imprescindible revisar los terminos antes de cualquier uso comercial o clinico.
- Modelo de ambito sanitario: no debe usarse como sustituto del juicio clinico ni para diagnostico autonomo sin validacion y supervision profesional.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la cuantizacion a 4 bits.
- Idiomas soportados y longitud de contexto no disponibles en la informacion proporcionada.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano del modelo a partir del tamano de los pesos.
- Fecha de creacion del repositorio: 2026-12-11; 103 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-NVFP4
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Revision upstream: https://huggingface.co/google/medgemma-2-E4B-it/tree/394ee9f08c07a240872abc64a7b63e0bb8cbc13b
- Variante GGUF: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-GGUF
- Variante MLX-8bit: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-8bit
- Variante MLX-6bit: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-6bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-3bit
- Variante Tenstorrent-Tensix: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-Tenstorrent-Tensix
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- Terminos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
