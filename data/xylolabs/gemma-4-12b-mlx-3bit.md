# Xylolabs/gemma-4-12B-MLX-3bit

## Resumen

Gemma 4 12B es un modelo multimodal de Google DeepMind perteneciente a la familia Gemma 4, publicada bajo licencia Apache 2.0. Esta ficha concreta describe la version cuantizada a 3 bits en formato MLX publicada por Xylolabs, que reduce el peso del repositorio a 5,98 GB frente a los aproximadamente 24 GB del modelo en BF16. El modelo base procesa texto, imagen, video y audio de forma nativa sin codificadores separados (arquitectura encoder-free), lo que simplifica el despliegue en entornos locales.

La relevancia de esta variante concreta reside en su tamano: con 11.907.350.272 parametros totales y una ventana de contexto de hasta 256K tokens, la cuantizacion a 3 bits permite ejecutar un modelo de clase 12B multimodal en equipos con memoria unificada limitada, tipicamente Macs con Apple Silicon, mediante la libreria MLX. El coste es una perdida medible de fidelidad respecto al modelo de referencia en BF16, documentada por el autor con metricas de divergencia KL.

El modelo base emplea una arquitectura transformer densa (no MoE) con capacidades de razonamiento configurable, soporte nativo del rol de sistema y function calling. Esta version cuantizada hereda todas esas capacidades, aunque con la degradacion propia de una precision de 3 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (encoder-free), familia Gemma 4 |
| Parametros totales | 11.907.350.272 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 256K tokens (modelo base) |
| Tipos de cuantizacion | 3 bits (esta version); el autor publica tambien variantes de 4, 6 y 8 bits |
| Idiomas soportados | Mas de 140 idiomas (modelo base); no se detalla lista en la informacion disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repositorio | 5,98 GB (3 bits) |
| Libreria de inferencia | MLX |
| Modalidades de entrada | Texto, imagen, video y audio |
| Modalidad de salida | Texto |

## Arquitectura y entrenamiento

El modelo base Gemma 4 12B es un transformer denso con atencion estandar y soporte nativo de multiples modalidades sin codificadores independientes: texto, imagen con relacion de aspecto y resolucion variables, video y audio se procesan dentro de la misma pila. La familia Gemma 4 combina variantes densas y Mixture-of-Experts (26B A4B), pero la version de 12B es densa. Incorpora modos de razonamiento configurables (thinking modes), soporte nativo del rol `system` y function calling. El informe tecnico asociado es arXiv:2607.02770.

Los detalles concretos de entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF/DPO) no estan disponibles en la informacion proporcionada. Esta variante concreta es una conversion y cuantizacion post-entrenamiento realizada por Xylolabs sobre el checkpoint `google/gemma-4-12B` (revision `1a2c77293925`), sin reentrenamiento adicional. La cuantizacion a 3 bits se situa por debajo de 4,5 bits por peso, orientada explicitamente a entornos con memoria limitada.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables.
- Comprension de imagenes con soporte de relacion de aspecto y resolucion variables.
- Comprension de video.
- Comprension de audio nativa (sin codificador separado).
- Generacion de codigo y capacidades agenticas mejoradas respecto a generaciones anteriores.
- Function calling / tool calling nativo.
- Soporte de agentes y razonamiento multi-paso.
- Multilingue en mas de 140 idiomas.
- Soporte nativo del rol de sistema para conversaciones estructuradas.
- Capacidad de ejecucion local en dispositivos de consumo gracias a la cuantizacion.

## Casos de uso

- Asistente local en Mac con Apple Silicon: la cuantizacion a 3 bits (5,98 GB) permite cargar el modelo en equipos con 16 GB de memoria unificada, ofreciendo un asistente multimodal sin conexion a servicios en la nube.
- Analisis de documentos con imagenes: el modelo puede procesar capturas, diagramas o paginas escaneadas junto con texto gracias a su entrada image-text-to-text y su ventana de 256K tokens para documentos extensos.
- Transcripcion y analisis de audio local: al soportar audio de forma nativa, puede resumir reuniones o extraer acciones de grabaciones sin depender de un modelo de speech-to-text separado.
- Agentes autonomos con tool calling: su soporte nativo de function calling y razonamiento multi-paso lo hace adecuado para orquestar llamadas a APIs en flujos de automatizacion.
- Generacion de codigo en entornos con recursos limitados: util para autocompletado o generacion de scripts en estaciones de trabajo sin GPU dedicada, aceptando la perdida de fidelidad de la cuantizacion a 3 bits.
- Procesamiento multilingue en el borde: con mas de 140 idiomas, sirve para traduccion o atencion al cliente en dispositivos locales donde no se puede enviar datos a terceros.
- Prototipado rapido de aplicaciones multimodales: permite validar pipelines de vision, audio y texto en un portatil antes de escalar a la version de 8 bits o al modelo completo en GPU.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 en GPU completa (control self-KL de 0,000000). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 3 bits (esta) | 5,98 GB | 0,179380 | 85,35% | 0,119189 | 87,04% | 0,208921 | 83,25% | 7/7 |
| MLX 4 bits | 6,90 GB | 0,054240 | 91,54% | 0,036347 | 92,49% | 0,075444 | 88,82% | no disponible |
| MLX 6 bits | 10,11 GB | 0,005160 | 96,69% | 0,003740 | 97,55% | 0,008998 | 96,33% | 7/7 |
| MLX 8 bits | 12,65 GB | 0,004251 | 97,52% | 0,002580 | 98,00% | 0,006829 | 97,16% | no disponible |

La variante de 3 bits presenta una divergencia KL notablemente superior a la de 4 bits (0,179 frente a 0,054 en WikiText-2) y una concordancia top-1 del 85,35%, lo que indica una degradacion perceptible pero contenida.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 6 GB para los pesos en 3 bits, mas overhead de activaciones y cache KV; en la practica se recomienda un minimo de 8-10 GB de memoria unificada.
- GPU recomendadas: no aplica GPU CUDA; MLX esta disenado para Apple Silicon (series M1, M2, M3, M4 y posteriores).
- Cabe en GPU de consumo: si, en Macs con 16 GB o mas de memoria unificada. No es compatible de forma nativa con GPUs NVIDIA o AMD mediante MLX.
- Opciones de despliegue: libreria MLX (entorno Python o Swift); no se indica soporte de vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma 4 12B MLX 3 bits (esta) | 11,9B | 256K | Texto, imagen, video, audio | Apache 2.0 | MLX safetensors |
| Gemma 4 12B MLX 8 bits | 11,9B | 256K | Texto, imagen, video, audio | Apache 2.0 | MLX safetensors |
| google/gemma-4-12B (BF16) | 11,9B | 256K | Texto, imagen, video, audio | Apache 2.0 | safetensors |
| Gemma 4 26B A4B | 26B (MoE) | 256K | Texto, imagen, video, audio | Apache 2.0 | safetensors |

La comparacion relevante es interna a la familia: la variante de 3 bits sacrifica fidelidad (KL 0,179 frente a 0,004 de la de 8 bits) a cambio de la mitad de tamano, mientras que la de 4 bits ofrece un equilibrio mas favorable (6,90 GB, KL 0,054). No se dispone de datos de rendimiento en tareas para comparar con modelos de otros fabricantes.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce una degradacion medible: concordancia top-1 del 85,35% en WikiText-2 y del 87,04% en chat respecto a BF16, con riesgo de errores en tareas sensibles a la precision.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion agresiva puede incrementarlo en tareas de razonamiento largo.
- Solo funciona con el runtime MLX; no es portable a llama.cpp, vLLM ni GPUs NVIDIA sin conversion adicional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre esta conversion concreta.
- La lista detallada de idiomas soportados no esta disponible en la informacion proporcionada; el modelo base declara mas de 140.
- Aunque la licencia es Apache 2.0, conviene verificar los terminos del modelo base de Google y las condiciones de uso de la cuantizacion en produccion.
- No se han publicado benchmarks de tareas estandar; las metricas disponibles miden solo fidelidad respecto a la referencia, no calidad absoluta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Variante 4 bits: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/gemma-4-12B-MLX-8bit
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Repositorio GitHub: https://github.com/google-gemma
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
