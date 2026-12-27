# Xylolabs/Ora-BF16-NVFP4

## Resumen

Ora-BF16-NVFP4 es una cuantización NVFP4 de Ora-BF16, un modelo vision-language-action (VLA) de 9B parámetros desarrollado por Amazon FAR (Amazon Frontier AI & Robotics) y publicado por Xylolabs. Ora combina razonamiento en lenguaje natural con el control de dos brazos robóticos a 30 Hz, tratando la percepción visual, la decisión lingüística y la acción motora dentro de un único transformer.

El modelo base parte de Qwen3.5-9B y se exportó en BF16 como referencia. Xylolabs aplica cuantización ModelOpt NVFP4 (FP4 E2M1 con escalas de grupo de 16) únicamente a las 248 proyecciones lineales del decodificador de texto en sus 32 capas, dejando intactos el codificador visual (333 tensores), `embed_tokens`, `lm_head`, las normalizaciones y los ficheros del tokenizador de acciones.

Es relevante ahora por tres razones: reduce el peso de BF16 a 8,94 GB, permite servir el modelo en hardware con memoria compartida como una NVIDIA DGX Spark mediante vLLM, y mantiene una fidelidad alta respecto al BF16 (KL media de 0,03029 y 91,58 % de acuerdo top-1 sobre ventanas de 512 tokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con codificador visual y tokenizador de acciones (base Qwen3.5-9B); 32 capas en el decodificador de texto |
| Parametros totales | 9B (según la model card del modelo base Ora-BF16) |
| Parametros activos | no disponible |
| Longitud de contexto | 32768 tokens (valor usado en la invocación de vLLM indicada por el autor) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, group-16) en las 248 proyecciones lineales del decodificador; codificador visual, embeddings, lm_head y normas en BF16 |
| Idiomas soportados | no disponible (el corpus de calibración es multilingüe, pero no se listan idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos shards, repo de 9,1 GB) |

## Arquitectura y entrenamiento

Ora-BF16 es un VLA de 9B basado en Qwen3.5-9B que se exporta en BF16 sin cuantizar, incluyendo el procesador de cámara y los tokenizadores de texto y de acciones. La model card del modelo base indica que el paper, el código de entrenamiento y la infraestructura de RL están pendientes de publicación, por lo que no hay datos disponibles sobre número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO.

La cuantización de Xylolabs sigue ModelOpt NVFP4 con escalas de grupo de 16 (`weight`, `weight_scale`, `weight_scale_2`) y se calibró sobre un corpus multilingüe de texto, código y chat de 128×512 tokens, sin solapamiento con los splits de evaluación. El 23 de diciembre de 2026 se reemplazaron ambos shards y se corrigió la configuración de forma que las capas que vLLM fusiona comparten una única escala. Con pesos redondeados únicamente, el modelo se sirve en vLLM con `--quantization modelopt_fp4`; la activación en 4 bits empeora la perplejidad en held-out (730,6 frente a 696,3 con solo pesos).

## Capacidades

- Razonamiento en lenguaje natural y control de dos brazos robóticos a 30 Hz (VLA).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`).
- Tokenización de acciones específica para robótica (ficheros del Ora action tokenizer conservados sin cuantizar).
- Generación conversacional encuadrada en el decodificador de texto de Qwen3.5-9B (32 capas).
- Capacidades heredadas de Qwen3.5-9B (generación de texto, código, matemáticas y agentes) no documentadas explícitamente en esta ficha; no disponible su verificación tras la cuantización.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Sin datos sobre tool calling, function calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- **Manipulación robótica en laboratorio**: controlar dos brazos a 30 Hz con el tokenizador de acciones original, que no fue cuantizado, de forma que la interfaz de salida motora mantiene la precisión del BF16 mientras el decodificador de lenguaje ocupa menos memoria.
- **Prototipado en hardware de memoria compartida**: servir el modelo con vLLM en una NVIDIA DGX Spark con `--gpu-memory-utilization 0.8`; el peso de 8,94 GB deja espacio para la caché KV y las activaciones en el espacio compartido CPU/GPU.
- **Evaluación rápida de políticas VLA en clúster compartido**: usar la variante NVFP4 para screens de políticas con pipelines existentes de vLLM (`--quantization modelopt_fp4`) antes de mover el modelo a BF16 o FP8.
- **Investigación comparativa de cuantización**: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, que permiten reproducir curvas de KL y acuerdo top-1 frente al BF16 de referência para validar otras técnicas de cuantización sobre el mismo modelo.
- **Agentes conversacionales sobre entorno robotizado**: la ventana de 32 768 tokens permite registrar historial de instrucciones y observaciones de contexto largo en tareas multi-paso de laboratorio.
- **Despliegue en endpoints gestionados**: la etiqueta `endpoints_compatible` permite exponer el modelo mediante la API de Hugging Face Endpoints sin gestión manual de shards.

## Benchmarks y rendimiento

Métricas de cuantización publicadas por Xylolabs frente a BF16, usando escalas de peso tal como vLLM las aplica (80 ventanas WikiText-2, 39 de chat y 40 held-out de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Media KL | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 8,94 GB | 0,03203 | 0,03210 | 0,02674 | 0,03029 | 91,58 % | 6/7 (BF16 6/7) |

Perplejidad servida en vLLM sobre NVIDIA DGX Spark:

| Configuracion | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4 | solo pesos | 22,6 | 696,3 |
| BF16 | - | 22,3 | 681,0 |

No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni evaluaciones de tareas robóticas) publicados en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: el repositorio pesa 9,1 GB y el peso de los shards es de 8,94 GB; a esto se añaden caché KV y activaciones (§32k tokens), cuyo tamaño exacto no está publicado.
- **GPU recomendadas**: NVIDIA DGX Spark (validado por el autor con vLLM 0.35.0rc1.dev499 y `--gpu-memory-utilization 0.8`), GPUs con aceleración FP4 y soporte ModelOpt en vLLM (no se enumera una lista oficial).
- **Consumer GPU**: no disponible; el peso de 8,94 GB más activaciones sugiere que GPU con 12-16 GB podrían intentarlo, pero no hay confirmación oficial en la información disponible.
- **Despliegue**: vLLM con `--quantization modelopt_fp4` (método recomendado por el autor); llama.cpp, Ollama, TGI y otros no están documentados en la model card.
- **Latencia y throughput**: no disponibles. El control robótico se describe a 30 Hz como capacidad del modelo base, pero no se reportan métricas tras la cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ora-BF16-NVFP4 | 9B | 32768 | NVFP4 W4A16 (decodificador) | Apache 2.0 | Hugging Face, 151 descargas |
| Amazon-FAR/Ora-BF16 | 9B | no disponible | BF16 sin cuantizar | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B | 9B | no disponible en la informacion | BF16 y otras | Apache 2.0 | Hugging Face |

No se dispone de comparativas de rendimiento frente a otros modelos VLA (por ejemplo, modelos de robótica de 7B-9B de otros proveedores) porque no hay benchmarks publicados en la información proporcionada.

## Limitaciones y advertencias

- La evaluación publicada se limita a KL y acuerdo top-1 sobre ventanas de 512 tokens; no hay validación en tareas robóticas reales tras la cuantización.
- La perplejidad en held-out empeora ligeramente frente a BF16 (696,3 frente a 681,0) y lo hace notablemente cuando se cuantizan también activaciones (730,6).
- La calibración usó un corpus de 128×512 tokens, tamaño reducido frente al peso total; puede introducir sesgos específicos de ese corpus.
- No se documentan sesgos, alucinaciones ni comportamientos en producción del modelo base Ora-BF16.
- La licencia es Apache 2.0, compatible con uso comercial, pero el modelo incluye dependencias de código de terceros (ModelOpt, transformadores, vLLM) sujetas a sus propias licencias.
- La revisión de pesos sufrió un reemplazo el 23 de diciembre de 2026; versiones descargadas antes de esa fecha deben descargarse de nuevo.
- No se especifican idiomas soportados ni restricciones de contexto del modelo base.

## Enlaces

- [Hugging Face: Xylolabs/Ora-BF16-NVFP4](https://huggingface.co/Xylolabs/Ora-BF16-NVFP4)
- [Modelo base: Amazon-FAR/Ora-BF16](https://huggingface.co/Amazon-FAR/Ora-BF16)
- [Revisión upstream 88b958391a](https://huggingface.co/Amazon-FAR/Ora-BF16/tree/88b958391af7f29bcbbd166727d104d45391b713)
- [Repositorio GitHub amazon-far/Ora](https://github.com/amazon-far/Ora)
- [README de GitHub con instrucciones de uso](https://github.com/amazon-far/Ora#usage)
- [Colección de checkpoints Ora](https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c)
- [Demo en Hugging Face Spaces](https://huggingface.co/spaces/Amazon-FAR/Ora)
- [Web del proyecto](https://ora-omni.github.io)
- [Modelo base Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B)
- [BENCHMARKS.md](https://huggingface.co/Xylolabs/Ora-BF16-NVFP4/blob/main/BENCHMARKS.md)
- [accuracy-by-size.csv](https://huggingface.co/Xylolabs/Ora-BF16-NVFP4/blob/main/accuracy-by-size.csv)
- [LICENSE](https://huggingface.co/Xylolabs/Ora-BF16-NVFP4/blob/main/LICENSE)
- [NOTICE](https://huggingface.co/Xylolabs/Ora-BF16-NVFP4/blob/main/NOTICE)
- [Repositorio tensix-bfp-gptq de Xylolabs](https://github.com/XylolabsInc/tensix-bfp-gptq)
