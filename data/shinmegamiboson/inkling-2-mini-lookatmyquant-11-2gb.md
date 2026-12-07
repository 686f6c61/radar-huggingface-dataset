# shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-11.2GB

## Resumen

Inkling-2-Mini-LookAtMyQuant-11.2GB es una cuantización del modelo base thinkingmachines/Inkling-2-Mini, un transformer de arquitectura MoE con 26.400 millones de parámetros totales y 5.400 millones activos, desarrollado originalmente por Thinking Machines. Esta versión concreta la publica el usuario shinmegamiboson mediante el compilador de cuantización LookAtMyQuant, que comprime los 18,89 GB de pesos nativos en BF16 hasta 11,16 GB (3,43 bits por parámetro de texto), una ratio de compresión de 1,69×.

El interés de esta build radica en que mantiene una calidad muy cercana al profesor BF16 original mientras reduce el peso a la mitad, lo que la hace viable en equipos de consumo con 16-32 GB de memoria unificada o VRAM. Según la model card, alcanza un 97,5% en GSM8K y un 95,1% en HumanEval estricto con un límite de 960 tokens de razonamiento, superando al profesor en la media de ambas tareas (96,3% frente a 95,7%).

El modelo está empaquetado para dos runtimes: Apple Silicon vía MLX y NVIDIA vía CUDA con motor PyTorch/Triton. Incluye soporte de decodificación especulativa mediante un drafter DSpark de 179 MB, y permite contextos largos de hasta 500.000 tokens en GPUs de 16 GB mediante caché KV de dos niveles (k2v1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 26.400 millones |
| Parametros activos | 5.400 millones |
| Longitud de contexto | 32.768 tokens por defecto; hasta 500.000 con caché KV k2v1 en GPUs de 16 GB |
| Tipos de cuantizacion | 3,43 bits por parámetro de texto (build de 11,16 GB); familia completa de 3,9 a 12,8 GB |
| Idiomas soportados | Inglés y multilingüe (13 idiomas evaluados en KL) |
| Licencia | no disponible |
| Formato de pesos | Pesos empaquetados para runtime LookAtMyQuant (MLX y CUDA); no safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de 26.400 millones de parámetros totales, de los cuales 5.400 millones se activan por token. Esta build concreta no reentrena el modelo: aplica un proceso de cuantización en dos fases (18,9 minutos de cuantización más 17,3 minutos de pulido) sobre una única GPU B200, con un coste total de 0,60 horas-B200. El resultado son pesos empaquetados a 3,43 bits por parámetro de texto con un KL medio de 0,0461 en 6 clases de chat con plantilla y 0,0315 en 13 idiomas.

La innovación técnica principal es el compilador LookAtMyQuant, que produce pesos optimizados para dos runtimes distintos (MLX en Apple Silicon y CUDA con PyTorch/Triton en NVIDIA). Además, el ecosistema incluye un drafter DSpark de 179 MB para decodificación especulativa, que en un Apple M5 Max alcanza 102,3 tok/s de decodificación mediana con drafting, 116,9 tok/s en matemáticas y 87,7 tok/s en código. En CUDA, la decodificación especulativa DSpark está soportada en las builds trellis de 3,9 a 8,9 GB. No se dispone de información sobre la composición del dataset de entrenamiento original ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso con trazas de pensamiento (etiquetas think) limitables mediante `--max-thinking-tokens`.
- Razonamiento matemático: 97,5% en GSM8K con límite de 960 tokens de razonamiento.
- Generación de código: 95,1% en HumanEval estricto (ejecución real de los 164 problemas).
- Recuperación en contexto largo: 16/16 en prueba de recall a 16.384 tokens (8 agujas factuales y 8 copias literales).
- Capacidades multilingües evaluadas en 13 idiomas mediante KL de chat con plantilla.
- Decodificación especulativa con drafter DSpark para acelerar la inferencia.
- Soporte de contexto extendido hasta 500.000 tokens con caché KV de dos niveles en GPUs de 16 GB.
- Servidor HTTP con interfaz web (`lamq serve --ui`) y API Python para streaming.

## Casos de uso

- Razonamiento matemático en producción: el modelo resuelve problemas de aritmética y álgebra paso a paso con un 97,5% de acierto en GSM8K, adecuado para asistentes educativos o verificación de cálculos en pipelines financieros.
- Generación de código en entornos con recursos limitados: con 95,1% en HumanEval y un peso de 11,16 GB, puede desplegarse en estaciones de trabajo con una sola GPU de 16 GB para autocompletado y generación de funciones.
- Asistente conversacional en Apple Silicon: en un Mac con chip M5 Max alcanza 102,3 tok/s con drafting, lo que permite chatbots interactivos locales sin depender de la nube.
- Análisis de documentos largos: con contexto de hasta 500.000 tokens en GPUs de 16 GB mediante caché k2v1, puede procesar contratos, informes o bases de código extensas en una sola pasada.
- Servicio de inferencia autoalojado: el comando `lamq serve` expone un endpoint HTTP con interfaz web, útil para equipos que quieren evitar dependencias de APIs externas por motivos de privacidad.
- Evaluación de cuantizaciones: al formar parte de una familia de builds (3,9 a 12,8 GB) con métricas KL y benchmarks publicados, sirve como referencia para estudiar el compromiso entre compresión y calidad.
- Recuperación de información en contexto largo: la puntuación de 16/16 en recall a 16k tokens lo hace apto para sistemas RAG con ventanas extensas.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados sobre los pesos empaquetados con `max_new_tokens = 1.536`, greedy y `reasoning_effort="none"`:

| Build | Texto GB | bpp | KL bruto (en / 13 idiomas) | KL 6 clases | GSM8K (200) | HumanEval (164) |
|---|---:|---:|---:|---:|---:|---:|
| Profesor BF16 original | 18,89 | 5,80 | 0,0000 / 0,0000 | 0,0000 | 94,0% → 94,5% | 89,6% → 97,0% |
| 12,8 GB | 12,74 | 3,92 | 0,0084 / 0,0209 | 0,0465 | 94,5% → 96,0% | 90,9% → 95,7% |
| **Esta build (11,2 GB)** | **11,16** | **3,43** | **0,0131 / 0,0315** | **0,0461** | **95,0% → 97,5%** | **88,4% → 95,1%** |
| 8,9 GB | 8,85 | 2,72 | 0,0278 / 0,0628 | 0,0530 | 95,0% → 96,5% | 84,8% → 94,5% |
| 5,4 GB | 5,38 | 1,65 | 0,0859 / 0,2659 | 0,1440 | 92,5% → 93,5% | 76,8% → 85,4% |
| 4,7 GB | 4,72 | 1,45 | 0,1179 / 0,3731 | 0,1668 | 90,5% → 94,5% | 67,1% → 78,0% |
| 3,9 GB | 3,85 | 1,18 | 0,2189 / 0,6058 | 0,2329 | 86,5% → 88,5% | 59,2% → 70,7% |

La media de dos tareas de esta build con cap de 960 tokens es 96,3% (97,5% GSM8K y 95,1% HumanEval), frente al 95,7% del profesor BF16. La recuperación en contexto largo a 16.384 tokens es de 16/16.

## Requisitos de hardware

- VRAM/RAM estimada: 11,14 GB activos y 11,97 GB de pico en Apple Silicon con el drafter; aproximadamente 14,1 GiB de pico en GPU en modo k2v1 para contexto largo.
- GPU recomendadas: NVIDIA B200 para el proceso de cuantización; para inferencia, GPUs NVIDIA con al menos 16 GB (el modo k2v1 permite servir hasta 500.000 tokens en 16 GB) y Apple Silicon con 16 GB o más de memoria unificada.
- Cabe en GPU de consumo: sí, en GPUs de 16 GB o más; en Macs de 16-24 GB se recomienda `--global-kv k2v1_disk` para volcar la caché de 8 bits a NVMe temporal.
- Opciones de despliegue: runtime LookAtMyQuant (`lamq generate`, `lamq chat`, `lamq serve`) en MLX para Apple Silicon y CUDA con motor PyTorch/Triton para NVIDIA; API Python (`runtime_mlx.Runtime`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en Apple M5 Max con drafter, 1.540 tok/s en prefill a T=512, 53,1 tok/s en serie y 102,3 tok/s de decodificación mediana con drafting (116,9 tok/s en matemáticas, 87,7 tok/s en código). No se publican cifras de throughput para CUDA.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini LookAtMyQuant 11,2 GB | 26,4B totales / 5,4B activos | 32k por defecto, hasta 500k con k2v1 | 97,5% | 95,1% | no disponible | Hugging Face |
| Inkling-2-Mini BF16 original | 26,4B totales / 5,4B activos | no disponible | 94,5% | 97,0% | no disponible | Hugging Face |
| Inkling-2-Mini LookAtMyQuant 8,9 GB | 26,4B totales / 5,4B activos | 32k por defecto | 96,5% | 94,5% | no disponible | Hugging Face |
| Inkling-2-Mini LookAtMyQuant 5,4 GB | 26,4B totales / 5,4B activos | 32k por defecto | 93,5% | 85,4% | no disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos de otros desarrolladores en la información proporcionada para establecer comparaciones externas.

## Limitaciones y advertencias

- La licencia no está disponible, por lo que no puede confirmarse si se permite uso comercial; es imprescindible verificar los términos del modelo base antes de desplegarlo en producción.
- La cuantización a 3,43 bits introduce degradación medible: KL bruto de 0,0131 en inglés y 0,0315 en 13 idiomas frente al profesor BF16, con pérdida de 1,9 puntos en HumanEval (95,1% frente a 97,0%).
- El rendimiento en HumanEval sin el límite de 960 tokens de razonamiento cae al 88,4%, por debajo del profesor (89,6%), lo que indica sensibilidad al parámetro `--max-thinking-tokens`.
- El modelo está empaquetado para un runtime propietario (LookAtMyQuant) y no en formatos estándar como safetensors o GGUF, lo que limita la portabilidad a vLLM, llama.cpp u Ollama.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo conversacional, persiste el riesgo habitual de generación de información incorrecta con apariencia de veracidad.
- La evaluación multilingüe se limita a KL sobre 13 idiomas; no hay benchmarks de tareas en idiomas distintos del inglés.
- La decodificación especulativa DSpark en CUDA solo está soportada en las builds trellis de 3,9 a 8,9 GB, no en esta build de 11,2 GB.
- El contexto por defecto es de 32.768 tokens; superarlo requiere configurar explícitamente `--global-kv k2v1` o `k2v1_disk`, con el coste de memoria asociado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-11.2GB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DSpark: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-drafter
- Repositorio del runtime LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
- Sitio del compilador LookAtMyQuant: https://lookatmyquant.com/
- Build de 12,8 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-12.8GB
- Build de 8,9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-8.9GB
- Build de 5,4 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB
- Build de 4,7 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-4.7GB
- Build de 3,9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-3.9GB
