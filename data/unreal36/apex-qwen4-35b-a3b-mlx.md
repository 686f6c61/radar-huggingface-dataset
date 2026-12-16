# unreal36/Apex-Qwen4-35B-A3B-MLX

## Resumen

Apex-Qwen4-35B-A3B-MLX es la version cuantizada en formato MLX, pensada para Apple Silicon, del modelo Apex-Qwen4-35B-A3B desarrollado por Karl (`unreal36`). El modelo base es un transformer de arquitectura MoE (Mixture of Experts) de 35.000 millones de parametros totales con aproximadamente 3.000 millones de parametros activos por token, e incorpora capacidades de vision-lenguaje y razonamiento. Esta variante MLX preserva los pesos nativos de vision de Qwen4VL y se ofrece en dos precisiones: 4-bit (4,594 bpw, 30 GB) y 8-bit (8,560 bpw, 56 GB).

El problema que resuelve es permitir la ejecucion local de un modelo MoE de gran tamano con vision y razonamiento en equipos Apple Silicon con memoria unificada, evitando la dependencia de GPUs dedicadas. Su relevancia radica en la combinacion de una ventana de contexto de 128.000 tokens (con 100% en la prueba NIAH a 128K), capacidades de vision para tareas GUI y un rendimiento competitivo en benchmarks de razonamiento y codigo, todo bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con modulo de vision |
| Parametros totales | 35B (segun el nombre del modelo) |
| Parametros activos | 3B (segun el nombre del modelo) |
| Longitud de contexto | 128K (verificado con 100% en NIAH a 128K) |
| Tipos de cuantizacion | 4-bit (4,594 bpw) y 8-bit (8,560 bpw) en formato MLX |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (variantes 4bit/ y 8bit/) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer con capas MoE, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso equivalente. Incluye un modulo de vision-lenguaje (pesos nativos Qwen4VL preservados en la conversion a MLX), lo que permite procesar imagenes junto con texto. La variante MLX se ha convertido mediante `mlx-vlm`.

No se ha proporcionado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo base es un fine-tune de `unreal36/Apex-Qwen4-35B-A3B`, segun los metadatos de Hugging Face. Existe tambien una variante "Abliterated" (sin censura) del modelo base.

## Capacidades

- Generacion de texto y razonamiento avanzado (GPQA Diamond 79,80%, MMLU-Pro 79,93%).
- Resolucion de problemas matematicos (AIME 2025 56,67%, MATH-500 68,00%).
- Generacion de codigo (MBPP+ 78,57%), incluyendo algoritmos complejos como un matcher de regex con programacion dinamica.
- Vision-lenguaje: comprension de imagenes y tareas de interfaz grafica (ScreenSpot GUI 73,75%).
- Razonamiento multi-paso y modo de razonamiento (etiquetas think segun los tags `reasoning`).
- Ventana de contexto larga de 128K tokens con recuperacion precisa (100% en NIAH a 128K).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Automatizacion de tareas GUI en macOS: el modelo puede analizar capturas de pantalla e identificar elementos de interfaz gracias a su modulo de vision (ScreenSpot 73,75%), integrándose en scripts de automatizacion local en Apple Silicon.
- Asistencia de programacion en local: con MBPP+ de 78,57% y capacidad de generar codigo complejo, puede usarse como copiloto offline en un MacBook Pro con 48-64 GB de memoria unificada mediante la variante 4-bit.
- Analisis de documentos largos: la ventana de 128K tokens con recuperacion del 100% en NIAH permite resumir o consultar contratos, informes tecnicos o bases de codigo extensas sin truncar el contexto.
- Razonamiento cientifico y matematico asistido: con GPQA Diamond de 79,80% y AIME 2025 de 56,67%, es adecuado para resolver problemas de fisica, quimica y matematicas en entornos de investigacion sin conexion.
- Procesamiento de imagenes con preguntas en lenguaje natural: la preservacion de pesos de vision Qwen4VL permite describir imagenes, extraer texto de capturas o responder preguntas sobre diagramas tecnicos.
- Prototipado de agentes de razonamiento multi-paso: el modo de razonamiento y la ventana larga facilitan cadenas de pensamiento extendidas para tareas de planificacion, siempre que se ejecute en memoria unificada suficiente (96-192 GB para 8-bit).
- Desarrollo de aplicaciones MLX nativas: al estar en formato MLX, se integra directamente en el ecosistema de Apple (mlx-vlm) para pipelines de inferencia en dispositivos Apple Silicon.

## Benchmarks y rendimiento

Los resultados publicados en la model card (heredados del repositorio flagship):

| Benchmark | Resultado | Mejora frente al base |
|---|---|---|
| GPQA Diamond | 79,80% | +5,56% |
| ScreenSpot GUI Vision | 73,75% | +18,75% |
| AIME 2025 | 56,67% | +6,67% |
| MBPP+ | 78,57% | +1,85% |
| MATH-500 | 68,00% | +1,60% |
| MMLU-Pro | 79,93% | +0,68% |
| 128K NIAH | 100% | no disponible |

No se han publicado resultados de benchmarks especificos para la variante MLX cuantizada (4-bit y 8-bit); los datos corresponden al modelo base en BF16.

## Requisitos de hardware

- VRAM / memoria unificada para inferencia: 30 GB para la variante 4-bit y 56 GB para la 8-bit (tamanos de carpeta indicados en la model card).
- GPU recomendadas: Apple Silicon con memoria unificada; la model card recomienda Mac Studio o MacBook Pro con 48-64 GB para 4-bit y 96-192 GB para 8-bit.
- No es compatible con GPUs NVIDIA/AMD en su formato MLX; para esas plataformas existen las variantes GGUF y FP8 del modelo base.
- Opciones de despliegue: `mlx-vlm` (libreria oficial indicada en la model card, con `python -m mlx_vlm.generate`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante MLX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Apex-Qwen4-35B-A3B-MLX | 35B totales / 3B activos (MoE) | 128K | Apache 2.0 | MLX (Apple Silicon) |
| Apex-Qwen4-35B-A3B (BF16) | 35B totales / 3B activos (MoE) | 128K | Apache 2.0 | Safetensors BF16 |
| Apex-Qwen4-35B-A3B-GGUF | 35B totales / 3B activos (MoE) | 128K | Apache 2.0 | GGUF (llama.cpp/Ollama/LM Studio) |
| Apex-Qwen4-35B-A3B-FP8 | 35B totales / 3B activos (MoE) | 128K | Apache 2.0 | FP8 (vLLM/SGLang) |

Las alternativas comparables en la informacion disponible son las otras variantes del mismo modelo base, diferenciadas por formato y plataforma de despliegue. No se dispone de datos de modelos de terceros con la misma arquitectura para comparar rendimiento.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se proporcionan datos especificos de tasas de alucinacion.
- La cuantizacion 4-bit puede degradar ligeramente la precision frente a BF16; no se han publicado benchmarks de la variante MLX cuantizada.
- Requiere hardware Apple Silicon con memoria unificada elevada (48 GB minimo recomendado para 4-bit, 96 GB para 8-bit), lo que excluye la mayoria de equipos consumer.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4 subyacente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo reciente sin validacion comunitaria extensa.
- Existe una variante "Abliterated" del modelo base que elimina mecanismos de rechazo; no confundir con esta version.
- No hay informacion sobre tool calling, function calling ni soporte de agentes en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B-MLX
- Modelo base (BF16, benchmarks completos): https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B
- Variante FP8 (vLLM / SGLang): https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B-FP8
- Variante GGUF (llama.cpp / Ollama / LM Studio): https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B-GGUF
- Variante Abliterated: https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B-Abliterated
