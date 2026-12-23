# Xylolabs/Qwen3.5-9B-NVFP4

## Resumen

Qwen3.5-9B-NVFP4 es una cuantización NVFP4 (FP4 E2M1 con grupos de 16) del modelo multimodal Qwen3.5-9B de Qwen, publicada por Xylolabs. El modelo base procesa imagen y texto (pipeline `image-text-to-text`) y esta pensado para ejecutarse en GPUs NVIDIA con soporte de FP4, como la DGX Spark con arquitectura Blackwell.

La cuantización afecta a las 248 proyecciones lineales del decodificador de texto en las 32 capas, mientras que los 333 tensores del codificador de visión, `embed_tokens`, `lm_head`, las normas de atención lineal en FP32 y los 15 tensores MTP se mantienen sin pérdida. El resultado es un checkpoint de 9,36 GB que, según el autor, mantiene una divergencia KL media de 0,02257 frente a BF16 y un 93,39 % de acuerdo top-1.

Su relevancia radica en que permite desplegar un modelo multimodal de ~9B parámetros con pesos de 4 bits en hardware de consumo profesional con FP4 nativo, reduciendo el espacio de pesos a menos de 10 GB sin sacrificar apenas precisión en tareas de texto y visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto de 32 capas + codificador de visión), con atención lineal y cabezas MTP |
| Parametros totales | No disponible (el autor no publica el recuento; el tamaño del repo es 9,4 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens (valor usado en el comando de ejemplo de vLLM; no se especifica el máximo del modelo base) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, grupos de 16) en las 248 proyecciones lineales del decodificador; resto de tensores sin cuantizar |
| Idiomas soportados | No disponible (la model card no los lista; el corpus de calibración es bilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato ModelOpt NVFP4); existen variantes GGUF, MLX (8/6/4/3 bits) y Tenstorrent-Tensix |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer multimodal con un decodificador de texto de 32 capas y un codificador de visión, e incorpora atención lineal (con normas en FP32 que se preservan en la cuantización) y 15 tensores MTP (multi-token prediction). La cuantización de Xylolabs se aplicó mediante OBS/GPTQ sobre un corpus de calibración bilingüe, convirtiendo a NVFP4 las 248 proyecciones lineales del decodificador de texto.

La revisión del 23 de diciembre de 2026 eliminó las escalas de activación (las capas que vLLM fusiona comparten ahora una única escala), porque redondear las activaciones degradaba demasiado la precisión en GPUs Blackwell. El resultado es un esquema W4A16: pesos en 4 bits y activaciones en 16 bits. No se detalla el número de tokens de entrenamiento ni la composición del dataset del modelo base en la información disponible.

## Capacidades

- Generación de texto y razonamiento conversacional (pipeline `image-text-to-text`, etiqueta `conversational`).
- Comprensión de imágenes: el codificador de visión se mantiene sin cuantizar, por lo que la entrada visual conserva la precisión original.
- Preguntas y respuestas sobre imágenes (el autor reporta 20/20 pares de formas y 10/20 números correctos en pruebas de imagen).
- Multi-token prediction (MTP) para decodificación especulativa.
- Atención lineal en el decodificador.
- Capacidades multilingües: no disponible (no se listan idiomas).
- Tool calling y uso de agentes: no disponible (no se menciona en la model card).

## Casos de uso

- Asistente multimodal en local: desplegar el modelo en una DGX Spark o GPU Blackwell para responder preguntas sobre imágenes y texto sin salir del entorno, aprovechando que los pesos ocupan 9,36 GB.
- Análisis documental con imágenes: extraer información de capturas, diagramas o formularios combinando el codificador de visión intacto con el decodificador cuantizado.
- Chat multi-turno con contexto largo: usar la ventana de 32 768 tokens configurada en vLLM para conversaciones extensas o resúmenes de documentos largos.
- Inferencia de bajo coste en producción: servir el modelo con `vllm serve --quantization modelopt_fp4` para reducir el uso de memoria y aumentar el throughput respecto a BF16.
- Evaluación de cuantizaciones: usar los datos de KL y perplejidad publicados (WikiText-2 11,9 frente a 11,6 en BF16) como referencia para comparar esquemas FP4 en hardware Blackwell.
- Prototipado en Apple Silicon: emplear las variantes MLX (8/6/4/3 bits) del mismo modelo cuando no haya GPU NVIDIA disponible.
- Despliegue en aceleradores Tenstorrent: usar la variante Tensix para entornos con hardware Wormhole o Blackhole.

## Benchmarks y rendimiento

Datos publicados por el autor frente a BF16 (ventanas de 512 tokens; 80 de WikiText-2, 39 de chat y 40 held-out):

| Metrica | Xylolabs NVFP4 (W4A16) |
|---|---|
| Tamano | 9,36 GB |
| WikiText-2 KL | 0,02733 |
| Chat KL | 0,01666 |
| Held-out KL | 0,02373 |
| KL media | 0,02257 |
| Acuerdo top-1 | 93,39 % |
| Respuestas correctas | 6/7 (BF16: 6/7) |

| Servido en vLLM (DGX Spark) | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4 | solo pesos | 11,9 | 15,0 |
| BF16 | - | 11,6 | 14,8 |

Con activaciones también en 4 bits, la perplejidad sube a 12,2 y 15,5. En tareas de imagen: 20/20 pares de formas y 10/20 números correctos (BF16: 20 y 9); en 7 de 43 preguntas de imagen el modelo alcanzó el límite de longitud sin respuesta final (BF16: 2 de 43). No se publican resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: ~9,4 GB solo para pesos en NVFP4; con KV cache y overhead de vLLM, se recomienda al menos 16 GB.
- GPU recomendadas: NVIDIA DGX Spark (Blackwell), GPUs Blackwell con soporte FP4 nativo; el autor valida el despliegue en una DGX Spark con vLLM 0.35.0rc1.dev499.
- GPU de consumo: no cabe en GPUs sin soporte FP4 nativo (por ejemplo, RTX 4090) con este formato; para esas tarjetas usar las variantes GGUF o MLX.
- Opciones de despliegue: vLLM (`--quantization modelopt_fp4 --max-model-len 32768`), y variantes GGUF (llama.cpp/Ollama) y MLX para Apple Silicon.
- Latencia y throughput: no disponibles (no se publican cifras).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-NVFP4 | ~9B (no verificado) | 32 768 (configurado) | NVFP4 W4A16 | Apache 2.0 | Hugging Face, vLLM |
| Qwen/Qwen3.5-9B (BF16) | ~9B (no verificado) | No disponible | BF16 | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.5-9B-GGUF | ~9B (no verificado) | No disponible | GGUF | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.5-9B-MLX-8bit | ~9B (no verificado) | No disponible | MLX 8 bits | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce pérdida de precisión: KL media de 0,02257 y perplejidad de 11,9 frente a 11,6 en BF16 en WikiText-2.
- En tareas de imagen el modelo cuantizado alcanzó el límite de longitud sin respuesta en 7 de 43 preguntas, frente a 2 de 43 en BF16.
- Requiere hardware con soporte FP4 (Blackwell); en GPUs sin FP4 nativo el formato no es utilizable directamente.
- El recuento de parámetros no está verificado por el autor; no se deben inferir tamaños de pesos o VRAM a partir de él.
- No se especifican idiomas soportados ni capacidades de tool calling o agentes.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de sesgo.
- Licencia Apache 2.0: uso comercial permitido, pero se debe conservar LICENSE y NOTICE.
- Proyecto comunitario independiente, sin afiliación con Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- El checkpoint se actualizó el 23 de diciembre de 2026 reemplazando los pesos; verificar la revisión antes de reproducir resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Revisión upstream: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Variante GGUF: https://huggingface.co/Xylolabs/Qwen3.5-9B-GGUF
- Variante MLX-8bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-8bit
- Variante MLX-6bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-6bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-3bit
- Variante Tenstorrent-Tensix: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix
- Benchmarks detallados: https://huggingface.co/Xylolabs/Qwen3.5-9B-NVFP4/blob/main/BENCHMARKS.md
- Datos de precisión por tamaño: https://huggingface.co/Xylolabs/Qwen3.5-9B-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
