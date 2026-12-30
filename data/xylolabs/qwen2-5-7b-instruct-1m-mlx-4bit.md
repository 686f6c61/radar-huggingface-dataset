# Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit es una cuantización a 4 bits en formato MLX del modelo Qwen/Qwen2.5-7B-Instruct-1M, publicada por Xylolabs para su ejecución en Apple Silicon mediante la librería `mlx-lm`. El modelo base es un transformer denso de 7.000 millones de parámetros de la familia Qwen2.5, ajustado para instrucciones y con una ventana de contexto nominal de 1 millón de tokens; la cuantización reduce el repositorio a 4,4 GB, lo que permite ejecutarlo en equipos con memoria unificada de 16 GB o superior.

La relevancia de esta ficha radica en que es una alternativa de despliegue local en macOS con Apple Silicon para tareas de generación de texto e instrucciones con contexto largo, sin necesidad de GPUs NVIDIA ni de infraestructura en la nube. El autor publica métricas de fidelidad frente a la referencia BF16 (KL media y acuerdo top-1) y una guía de hardware por memoria unificada, datos poco habituales en cuantizaciones comunitarias.

Se trata de un artefacto derivado, no de un modelo entrenado desde cero: todas las capacidades de razonamiento, código y multilingüismo provienen de Qwen2.5-7B-Instruct-1M, mientras que esta versión solo aporta la compresión de pesos y los ficheros de configuración para MLX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2, según los tags del repositorio); detalles internos de capas y atención no disponibles en la información proporcionada |
| Parámetros totales | 7B (según el nombre del modelo base Qwen2.5-7B-Instruct-1M); el recuento no está verificado |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens nominal en el modelo base; en esta cuantización el autor reporta una ventana operativa de 32K en todas las configuraciones de hardware listadas |
| Tipos de cuantización | 4 bits mixto OBS (4/6/8 bits, affine, grupo g=64, normas/escalas/sesgos en BF16); se acompaña de una variante MLX 8-bit del mismo autor |
| Idiomas soportados | No disponible en la información del repositorio |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para MLX (librería `mlx`); no se distribuye GGUF |
| Tamaño del repositorio | 4,4 GB (4,39 GB según la tabla de accuracy de la model card) |
| Modelo base | Qwen/Qwen2.5-7B-Instruct-1M (revisión `e28526f7` citada en la card) |
| Pipeline | text-generation (conversacional) |
| Descargas / likes | 365 descargas, 0 likes |
| Fechas | Creado el 2026-12-03, actualizado el 2026-12-30 |

## Arquitectura y entrenamiento

El repositorio no documenta el preentrenamiento ni el postentrenamiento del modelo: es una cuantización del checkpoint Qwen2.5-7B-Instruct-1M, por lo que la arquitectura es la del transformer denso de Qwen2.5 y el ajuste de instrucciones proviene del modelo base. Los tags confirman la familia `qwen2` y el pipeline conversacional, pero no se especifican número de capas, dimensión de atención, tipo de RoPE ni estrategia de extrapolación de contexto que permite el 1M de tokens.

La innovación técnica de esta versión está en el método de compresión: cuantización mixta OBS (optimal brain surgeon) con asignación por capa de 4, 6 u 8 bits, cuantización affine con tamaño de grupo 64 y módulos de normalización, escalas y sesgos mantenidos en BF16. El autor midió la fidelidad frente a la referencia BF16 en WikiText-2 y en prosa reservada (held-out), con una divergencia KL media de 0,02837 y un acuerdo top-1 del 91,71% en WikiText-2, y 0,02168 de KL con 93,14% de acuerdo top-1 en el conjunto reservado. La variante 8-bit del mismo autor obtiene 0,00133/97,58% y 0,00109/98,08% respectivamente. Estos datos cuantifican la degradación de distribución, no el rendimiento en tareas.

## Capacidades

- Generación de texto conversacional multi-turno con el formato de chat de instrucciones de Qwen2.5.
- Razonamiento y matemáticas básicas heredados del modelo base (no se publican benchmarks que lo acrediten en esta ficha).
- Generación de código y asistencia de programación a partir del ajuste de instrucciones de Qwen2.5-7B.
- Procesamiento de entradas largas: el modelo base admite hasta 1M de tokens, aunque el autor documenta una ventana operativa de 32K en esta cuantización para los equipos listados.
- Multilingüismo: el modelo base de Qwen2.5 es multilingüe, pero la lista concreta de idiomas no está disponible en la información proporcionada.
- Ejecución local en Apple Silicon mediante `mlx_lm.generate` con un único comando tras `pip install -U mlx-lm`.
- Compatibilidad con agentes de programación mediante el prompt de arranque incluido en la card.
- Tool calling, function calling, capacidades de agente multi-paso, modo de razonamiento explícito, visión y audio: no documentados en la información disponible para esta versión.

## Casos de uso

- Asistencia de programación local en macOS: con `mlx-lm` y el modelo cargado en memoria unificada, un desarrollador puede ejecutar generación de código y explicaciones de fragmentos sin conexión externa, útil para entornos con requisitos de privacidad como equipos corporativos sin acceso a APIs en la nube.
- Procesado de documentos largos en locales de trabajo de Apple Silicon: la ventana nominal de 1M del base permite resumir o extraer información de contratos y expedientes extensos; el límite práctico documentado de 32K obliga a trocear entradas mayores, por lo que encaja con documentos de decenas de miles de tokens.
- Prototipado de chatbots de atención al cliente en portátiles Mac: el pipeline conversacional y el ajuste de instrucciones permiten levantar un asistente multi-turno en un MacBook con 16 GB antes de trasladarlo a infraestructura de producción.
- Evaluación comparativa de cuantizaciones: la disponibilidad de las métricas KL y top-1 frente a BF16, junto a la variante 8-bit del mismo autor, hace de este modelo una referencia útil para medir el impacto de 4 bits en tareas propias antes de adoptar una cuantización en producción.
- Etiquetado y clasificación de texto por lotes en local: tareas de conversión de correos, reseñas o incidencias en categorías predefinidas con prompts de instrucción, ejecutables en Mac mini o MacBook sin coste por token.
- Generación de borradores y resúmenes en herramientas internas macOS: integrado mediante `mlx-lm` en scripts o aplicaciones de escritorio para redactar respuestas, resumir reuniones transcritas o reescribir textos con estilo técnico.
- Educación y experimentación en modelos de lenguaje: un modelo de 7B en 4,4 GB que cabe en 16 GB de memoria unificada permite que estudiantes e investigadores lo carguen y modifiquen localmente sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos cuantitativos son métricas de fidelidad de la cuantización frente a la referencia BF16:

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (4/6/8-bit mixto, affine g=64, BF16 en normas/escalas/sesgos) | 4,39 GB | 0,02837 | 91,71% | 0,02168 | 93,14% |
| Xylolabs MLX 8-bit (misma familia) | 8,09 GB | 0,00133 | 97,58% | 0,00109 | 98,08% |

## Requisitos de hardware

- Memoria unificada mínima documentada: 16 GB (MacBook Air / Mac mini), donde el modelo ocupa 4,39 GB de pesos y el resto queda para el contexto activo y el runtime.
- Configuraciones soportadas según el autor: 16, 24, 36, 48, 64, 128 y 256 GB de memoria unificada, todas ellas con la misma ventana operativa documentada de 32K tokens.
- Hardware objetivo: Apple Silicon (MacBook Air, MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra). No es un formato ejecutable en GPUs NVIDIA o AMD mediante CUDA/ROCm.
- Despliegue: `mlx-lm` (instalación con `pip install -U mlx-lm` y ejecución con `mlx_lm.generate` o carga desde Python). No se ofrecen ficheros GGUF para llama.cpp ni Ollama, y no hay piezas de TensorRT-LLM, vLLM o TGI compatibles con este formato.
- VRAM equivalente en GPU dedicada: no disponible; el modelo está empaquetado exclusivamente para MLX, por lo que la estimación en RTX 4090 o A100/H100 no aplica a estos pesos tal como se distribuyen.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño en disco | Licencia | Ejecución |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit | 7B (no verificado) | 1M nominal / 32K documentado en esta cuantización | 4,39 GB | Apache 2.0 | Apple Silicon, `mlx-lm` |
| Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-8bit | 7B (no verificado) | 1M nominal | 8,09 GB | Apache 2.0 | Apple Silicon, `mlx-lm` |
| Qwen/Qwen2.5-7B-Instruct-1M (BF16) | 7B | 1M | No disponible en la información proporcionada | Apache 2.0 | GPU/CPU con frameworks estándar de Hugging Face |
| Cuantizaciones GGUF de Qwen2.5-7B-Instruct-1M (q4_k_m y similares) | 7B | 1M nominal | No disponible en la información proporcionada | Apache 2.0 (heredada del base) | llama.cpp, Ollama, LM Studio |

El principal diferencial frente a la referencia y frente a las cuantizaciones GGUF es la combinación de formato MLX nativo y una cuantización mixta 4/6/8 bits con métricas de fidelidad publicadas; la contrapartida es la dependencia de hardware Apple Silicon y una ventana operativa documentada de 32K frente al 1M nominal del base.

## Limitaciones y advertencias

- Riesgo de alucinación: inherente a un modelo de 7B ajustado a instrucciones; la cuantización añade una degradación medible de la distribución (acuerdo top-1 del 91,71% en WikiText-2 frente a BF16), lo que puede aumentar errores en tareas sensibles.
- Contexto: aunque el modelo base se denomina 1M y tiene 1M nominales, el autor solo documenta 32K operativos en todas las configuraciones de hardware listadas; usarlo por encima puede provocar degradación de calidad (ya ocurre en Qwen2.5-1M por debajo de factive ratios) y mayor consumo de memoria no tabulado.
- Formato exclusivo MLX: los pesos no son compatibles con CUDA, ROCm, llama.cpp, Ollama, vLLM, TGI ni TensorRT-LLM; requiere `mlx-lm` y Apple Silicon. Esto limita la portabilidad a producción en clústeres GPU.
- Lista de idiomas no disponible: no se puede confirmar el soporte concreto de castellano, catalán, gallego o euskera a partir del repositorio; debe validarse con evals propios antes de desplegar.
- Licencia Apache 2.0: permite uso comercial con obligación de incluir la licencia y los avisos de copyright, y de indicar cambios respecto al modelo base; no hay cláusula de pesos abiertos adicional en la información disponible.
- Recuento de parámetros no verificado: la ficha de Hugging Face advierte explícitamente de que el conteo no está verificado; no se deben inferir tamaños de pesos ni VRAM a partir de él.
- Tamaño de grupo y precisión mixta: la mezcla 4/6/8 bits significa que algunas capas se ejecutan en precisiones distintas, y el rendimiento en hardware puede variar respecto a una cuantización uniforme; el autor no publica throughput.
- Adopción baja: 365 descargas y 0 likes en la fecha de actualización; no hay evidencia comunitaria de producción ni de terceros que reporten resultados.
- Benchmarks de tareas ausentes: la model card solo publica fidelidad de distribución; no hay MMLU, HumanEval, GSM8K ni evaluaciones multilingües para esta cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-MLX-8bit
- Guía de ejecución del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-1m-mlx-4bit/
- Repositorio `mlx-lm` de Apple: https://github.com/ml-explore/mlx-lm
- Repositorio del método de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks del repositorio: `BENCHMARKS.md` (referenciado en la model card, ruta relativa del repo en Hugging Face)
