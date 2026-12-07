# shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB

## Resumen

Inkling-2-Mini-LookAtMyQuant-5.4GB es una compilación cuantizada del modelo base thinkingmachines/Inkling-2-Mini, un transformer de tipo mezcla de expertos (MoE) con 26.4 mil millones de parámetros totales y 5.4 mil millones activos. El autor de la compilación es shinmegamiboson, que utiliza el compilador de cuantización LookAtMyQuant para reducir los pesos de texto nativos de 18.89 GB en BF16 a 5.38 GB, lo que supone una compresión de 3.5 veces y una tasa de 1.65 bits por parámetro.

El modelo resuelve el problema de desplegar un MoE de 26B en hardware de consumo: cabe en Macs con Apple Silicon mediante MLX y en GPUs NVIDIA mediante CUDA, con soporte de decodificación especulativa DSpark. Es relevante porque mantiene un rendimiento notable en razonamiento matemático (92.5% en GSM8K) y generación de código (76.8% estricto en HumanEval) a una fracción del espacio del modelo original.

La compilación incluye un runtime propio (lamq) con motores separados para MLX y CUDA, caché KV de dos niveles para contexto largo (hasta 500.000 tokens en GPUs de 16 GB) y un drafter de 179 MB para decodificación especulativa. La licencia es Apache 2.0 y el modelo solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 26.4 mil millones |
| Parametros activos | 5.4 mil millones |
| Longitud de contexto | 32.768 tokens por defecto en `lamq serve`; hasta 500.000 con `--global-kv k2v1` |
| Tipos de cuantizacion | 1.65 bits por parametro de texto (compilacion LookAtMyQuant); variantes de la familia de 3.9, 4.7, 5.4, 8.9, 11.2 y 12.8 GB |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Empaquetado propietario para runtimes MLX y CUDA (libreria trellis); no safetensors ni GGUF |
| Tamano del repo | 21.2 GB |
| Tamano de pesos de texto | 5.38 GB |
| Bits por parametro | 1.65 |
| Drafter | 179 MB, 4 bits (decodificacion especulativa DSpark) |
| Descargas | 1.045 |
| Likes | 18 |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos: 26.4 mil millones de parámetros totales de los que 5.4 mil millones se activan por token. La compilación de shinmegamiboson no reentrena el modelo, sino que aplica el compilador LookAtMyQuant sobre los pesos BF16 originales (18.89 GB de pesos de texto) para producir un empaquetado de 1.65 bits por parámetro. El resultado se distribuye en formatos específicos para los runtimes MLX (Apple Silicon) y CUDA (NVIDIA), con motores de generación separados: Triton en CUDA y un motor nativo PTX para la decodificación DSpark.

La innovación técnica principal es la decodificación especulativa DSpark con un drafter de 179 MB en 4 bits, que en Apple M5 Max alcanza 3.35 tokens por comprobación y velocidades de 115.5 tok/s en matemáticas y 105.0 tok/s en código. El runtime incorpora además una caché KV de dos niveles (`k2v1`, con claves de 2 bits y valores de 1 bit en GPU más una caché de 8 bits en RAM del host o en NVMe) que permite servir contextos de hasta 500.000 tokens en GPUs de 16 GB con un pico de aproximadamente 8.6 GiB. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso con trazas de pensamiento (etiquetas think) y control del presupuesto de razonamiento mediante `--max-thinking-tokens`.
- Razonamiento matemático: 92.5% en GSM8K sin modificaciones (185/200) y 93.5% con límite de 960 tokens de pensamiento (187/200).
- Generación de código: 76.8% estricto en HumanEval (126/164) sin modificaciones y 85.4% (140/164, media 89.4%) con límite de pensamiento.
- Capacidades de visión: 4/4 en Vision VQA según la model card.
- Recuperación en contexto largo: 13/16 en pruebas de recall a 16k tokens (8 agujas factuales y 8 copias literales).
- Soporte de decodificación especulativa mediante drafter DSpark en MLX y CUDA.
- Servicio HTTP con interfaz web (`lamq serve --ui`) y API de Python con streaming.
- Capacidades multilingües limitadas: solo se declara inglés.

## Casos de uso

- Asistencia matemática interactiva: el modelo resuelve problemas de aritmética y álgebra paso a paso con trazas de razonamiento, adecuado para tutores o herramientas de resolución de ecuaciones gracias a su 92.5% en GSM8K con solo 5.38 GB de pesos.
- Generación de código en estaciones de trabajo: con 76.8% estricto en HumanEval y soporte de streaming, puede integrarse en editores o asistentes locales en Macs con Apple Silicon sin conexión a la nube.
- Despliegue en portátiles de consumo: los 5.34 GB activos y 6.41 GB de pico de RAM en Apple M5 Max permiten ejecutar un MoE de 26B en un portátil, útil para prototipado offline.
- Procesamiento de documentos largos: con `--global-kv k2v1` y contexto de hasta 500.000 tokens en GPUs de 16 GB, sirve para resumir o consultar corpus extensos con recuperación de agujas a 16k (13/16).
- Servicio de inferencia local con API: `lamq serve` expone un endpoint HTTP con interfaz web, adecuado para desplegar un asistente conversacional interno en una sola GPU NVIDIA.
- Análisis de imágenes con preguntas: las capacidades de Vision VQA (4/4) permiten tareas de pregunta-respuesta sobre imágenes en pipelines ligeros.
- Evaluación comparativa de cuantizaciones: la familia de builds (3.9 a 12.8 GB) permite medir el compromiso entre tamaño y calidad (KL, GSM8K, HumanEval) para elegir el punto óptimo en producción.

## Benchmarks y rendimiento

Resultados de la familia Inkling-2-Mini sobre los pesos empaquetados, con `max_new_tokens = 1.536`, decodificación greedy y `reasoning_effort="none"`, en GSM8K (`test[:200]`) y los 164 problemas ejecutables de HumanEval:

| Build | GB texto | bpp | KL bruto (en / 13 idiomas) | KL 6 clases | GSM8K (200) | HumanEval (164) |
|---|---:|---:|---:|---:|---:|---:|
| Original BF16 | 18.89 | 5.80 | 0.0000 / 0.0000 | 0.0000 | 94.0% → 94.5% | 89.6% → 97.0% |
| 12.8 GB | 12.74 | 3.92 | 0.0084 / 0.0209 | 0.0465 | 94.5% → 96.0% | 90.9% → 95.7% |
| 11.2 GB | 11.16 | 3.43 | 0.0131 / 0.0315 | 0.0461 | 95.0% → 97.5% | 88.4% → 95.1% |
| 8.9 GB | 8.85 | 2.72 | 0.0278 / 0.0628 | 0.0530 | 95.0% → 96.5% | 84.8% → 94.5% |
| **Esta build (5.4 GB)** | **5.38** | **1.65** | **0.0859 / 0.2659** | **0.1440** | **92.5% → 93.5%** | **76.8% → 85.4%** |
| 4.7 GB | 4.72 | 1.45 | 0.1179 / 0.3731 | 0.1668 | 90.5% → 94.5% | 67.1% → 78.0% |
| 3.9 GB | 3.85 | 1.18 | 0.2189 / 0.6058 | 0.2329 | 86.5% → 88.5% | 59.2% → 70.7% |

Las flechas indican el resultado sin y con `--max-thinking-tokens 960`. Además, la build de 5.4 GB obtiene 4/4 en Vision VQA y 13/16 en recall de contexto largo a 16k.

## Requisitos de hardware

- VRAM/RAM para inferencia: 5.34 GB activos y 6.41 GB de pico de RAM en Apple M5 Max con el drafter de 179 MB.
- GPU recomendadas: Apple Silicon (M5 Max probado) mediante MLX; NVIDIA con CUDA mediante Triton o PTX nativo. Para contexto largo con `--global-kv k2v1`, GPUs de 16 GB con un pico de aproximadamente 8.6 GiB.
- Cabe en GPU de consumo: sí, en Macs de 16-24 GB (con `--global-kv k2v1_disk` para derramar la caché de 8 bits a NVMe) y en GPUs NVIDIA de 16 GB para contexto extendido.
- Opciones de despliegue: runtime LookAtMyQuant (`lamq generate`, `lamq chat`, `lamq serve` con `--ui`), API de Python (`runtime_mlx.Runtime`), MLX en Apple Silicon y CUDA con Triton o PTX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido en Apple M5 Max: 1.552 tok/s en prefill T=512, 66.3 tok/s en decodificación serial, 115.5 tok/s en matemáticas y 105.0 tok/s en código con decodificación especulativa (3.35 tokens por comprobación).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini LookAtMyQuant 5.4 GB | 26.4B totales / 5.4B activos | 32.768 por defecto; hasta 500.000 | 92.5% (93.5% con límite) | 76.8% (85.4% con límite) | Apache 2.0 | Hugging Face |
| Inkling-2-Mini BF16 original | 26.4B totales / 5.4B activos | no disponible | 94.0% (94.5% con límite) | 89.6% (97.0% con límite) | Apache 2.0 | Hugging Face |
| Inkling-2-Mini LookAtMyQuant 8.9 GB | 26.4B totales / 5.4B activos | no disponible | 95.0% (96.5% con límite) | 84.8% (94.5% con límite) | Apache 2.0 | Hugging Face |
| Inkling-2-Mini LookAtMyQuant 12.8 GB | 26.4B totales / 5.4B activos | no disponible | 94.5% (96.0% con límite) | 90.9% (95.7% con límite) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos de otros autores para una comparación cruzada.

## Limitaciones y advertencias

- Solo se declara soporte de inglés; el rendimiento en otros idiomas no está garantizado y el KL bruto en 13 idiomas sube a 0.2659 frente a 0.0859 en inglés.
- La compresión a 1.65 bits por parámetro degrada la calidad respecto al BF16 original: HumanEval estricto cae de 89.6% a 76.8% sin límite de pensamiento, y GSM8K de 94.0% a 92.5%.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas.
- El formato de pesos es propietario del runtime LookAtMyQuant (librería trellis), por lo que no es compatible con vLLM, llama.cpp, Ollama ni TGI; requiere instalar el runtime desde GitHub.
- En CUDA, el uso de `--global-kv k2v1` obliga a omitir el drafter, ya que la decodificación DSpark nativa usa caché KV de 32 bits sin comprimir; se pierde así la aceleración especulativa.
- En Macs de 16-24 GB es necesario `--global-kv k2v1_disk`, que derrama la caché de 8 bits a un archivo temporal en NVMe, con posible impacto en latencia.
- El repositorio ocupa 21.2 GB, muy por encima de los 5.38 GB de pesos de texto, por lo que la descarga requiere espacio adicional.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base thinkingmachines/Inkling-2-Mini antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DSpark: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-drafter
- Repositorio del runtime: https://github.com/ShinMegamiBoson/lookatmyquant
- Compilador LookAtMyQuant: https://lookatmyquant.com/
- Build de 12.8 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-12.8GB
- Build de 11.2 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-11.2GB
- Build de 8.9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-8.9GB
- Build de 4.7 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-4.7GB
- Build de 3.9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-3.9GB
