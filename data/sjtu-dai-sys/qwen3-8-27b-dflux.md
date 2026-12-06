# SJTU-DAI-Sys/Qwen3.8-27B-DFlux

## Resumen

Qwen3.8-27B-DFlux es un modelo borrador (draft model) de decodificacion especulativa desarrollado por SJTU-DAI-Sys para acelerar la inferencia de Qwen/Qwen3.8-27B. No es un modelo generativo autonomo: se acopla al modelo objetivo compartiendo embeddings y cabeza de salida, y propone bloques de tokens candidatos que el modelo grande verifica mediante rejection sampling. Su relevancia radica en que permite reducir el numero de pasos de decodificacion del modelo de 27B sin alterar la distribucion de salida.

La arquitectura DFlux combina un backbone hibrido SWA-GQA con convolucion local por bloques, un modulo Residual Corrector que opera sobre los 16 candidatos principales conservando los logits completos del vocabulario, y un esquema de supervision jerarquica que optimiza directamente la longitud de aceptacion por bloque. El entrenamiento se realizo con el framework LEGOSpec sobre 1,45 millones de muestras regeneradas por el modelo objetivo.

El checkpoint pesa 7,9 GB con 1.976.833.280 parametros en safetensors, lo que lo situa muy por debajo del modelo objetivo y lo hace desplegable en una sola GPU. Es la version text-only previa al fine-tuning multimodal posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlux: backbone hibrido SWA-GQA (4 capas sliding-window attention + 1 capa GQA full-attention) con convolucion local por bloques, mas Residual Corrector |
| Parametros totales | 1.976.833.280 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; evaluado con entradas de 32K-64K tokens en benchmarks de contexto largo |
| Tipos de cuantizacion | no disponible (entrenado y publicado en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DFlux es un draft model para decodificacion especulativa por bloques. El backbone alterna cuatro capas de sliding-window attention con una capa densa de grouped-query attention de atencion completa; cada capa incorpora una convolucion agrupada local por bloques que preserva dependencias dentro del bloque tanto en contexto corto como largo, acotando el crecimiento del KV cache historico. Sobre la salida se aplica un Residual Corrector (R-Corrector) que calcula correcciones residuales paralelas predecesor-sucesor sobre los 16 candidatos principales manteniendo los logits base de todo el vocabulario, lo que preserva la distribucion exacta del modelo objetivo bajo rejection sampling.

El entrenamiento usa supervision jerarquica: el backbone se entrena con forward KL para cobertura de candidatos y la salida final con perdida D-PAL para optimizar directamente la longitud de aceptacion a nivel de bloque. El dataset suma 1,45M muestras: 900K de Open-PerfectBlend, 300K de Nemotron-Post-Training-Dataset-v2, 200K de WildChat, 150K de LLaVA-Instruct-150K y 20K de EST-VQA. Las respuestas fueron regeneradas por Qwen/Qwen3.8-27B con temperatura 1 y mezcla de esfuerzo de razonamiento medio y alto. Se entreno en 16 GPU NVIDIA H800 con batch global de 128, usando Adam (lr = 6e-4) y Muon (lr = 0.01).

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa verificada por el modelo objetivo Qwen3.8-27B.
- Aceleracion de inferencia en tareas de chat, razonamiento, matematicas y codigo, con longitudes de aceptacion medidas entre 3,61 y 6,71 tokens por bloque.
- Soporte de contexto largo: evaluado en MD-QA, SD-QA, LongICL y SWE-bench con entradas de 32K a 64K tokens.
- Capacidad multimodal latente: el checkpoint incluye muestras de LLaVA-Instruct-150K y EST-VQA, y se reporta MMBench(en) con longitud de aceptacion 3,81, aunque esta version es la text-only previa al fine-tuning multimodal.
- No soporta tool calling ni function calling de forma autonoma: hereda las capacidades del modelo objetivo solo en la medida en que este las ejecuta tras la verificacion.
- No es un modelo de agentes ni de razonamiento multi-paso por si mismo; su funcion es exclusivamente acelerar al modelo objetivo.

## Casos de uso

- Servicio de chat de alta concurrencia: desplegado junto a Qwen3.8-27B en SGLang, el draft model reduce los pasos de decodificacion por respuesta y aumenta el throughput agregado manteniendo la distribucion del modelo grande gracias al rejection sampling.
- Razonamiento matematico en produccion: con longitudes de aceptacion de 6,71 en GSM8K y 5,45 en MATH-500, es adecuado para pipelines que resuelven problemas paso a paso donde la latencia por token es critica.
- Generacion de codigo en IDE o CI: aceptaciones de 6,35 en HumanEval y 5,66 en MBPP permiten autocompletado y generacion de parches con menor latencia, integrándose en herramientas de desarrollo asistido.
- Analisis de repositorios y tareas de ingenieria de software: con 4,94 de aceptacion en SWE-bench y soporte de entradas de 32K-64K tokens, sirve para agentes que navegan codebases extensos y proponen modificaciones.
- Procesamiento de documentos largos y QA sobre contexto extenso: las metricas MD-QA (4,20), SD-QA (4,179) y LongICL (4,62) lo hacen util en sistemas de recuperacion aumentada con ventanas de decenas de miles de tokens.
- Evaluacion e investigacion en decodificacion especulativa: sirve como referencia reproducible para comparar estrategias de draft (DFlux frente a otros disenos) sobre un objetivo de 27B con el framework LEGOSpec.
- Reduccion de coste en inferencia self-hosted: al ocupar 7,9 GB en bfloat16, puede convivir con el modelo objetivo en el mismo nodo o en una GPU auxiliar, disminuyendo el coste por peticion sin reentrenar el modelo grande.

## Benchmarks y rendimiento

Resultados de longitud de aceptacion (τ) con tamano de bloque 8, longitud maxima de generacion 1.024 tokens y rejection sampling:

| Dataset | Accept length τ |
|---|---|
| Alpaca | 3,61 |
| MT-Bench | 4,04 |
| GSM8K | 6,71 |
| MATH-500 | 5,45 |
| HumanEval | 6,35 |
| MBPP | 5,66 |
| LiveCodeBench | 3,91 |
| MD-QA | 4,20 |
| SD-QA | 4,179 |
| LongICL | 4,62 |
| SWE | 4,94 |
| MMBench(en) | 3,81 |

No se han publicado en la informacion disponible resultados comparativos frente a otros draft models ni curvas de speedup o throughput absolutos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB en bfloat16 para los 1.976.833.280 parametros del draft, mas el coste del modelo objetivo Qwen3.8-27B y su KV cache.
- El draft model cabe holgadamente en GPU de consumo como RTX 4090 (24 GB) o RTX 3090 (24 GB), aunque el modelo objetivo de 27B requiere cuantizacion o multiples GPU para convivir con el.
- GPU recomendadas para el conjunto draft + objetivo: A100 80 GB, H100 80 GB o H800, que permiten mantener ambos modelos y el KV cache de contexto largo en un solo dispositivo.
- Entrenado en 16 NVIDIA H800 con batch global 128; el checkpoint publicado esta en bfloat16.
- Opciones de despliegue: el repositorio LEGOSpec incluye scripts de serving y evaluacion para SGLang; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles de forma absoluta; la ganancia depende de la longitud de aceptacion por bloque (entre 3,61 y 6,71 tokens segun tarea).

## Comparativa con modelos similares

No se dispone de datos de otros draft models comparables en la informacion proporcionada (parametros, contexto, rendimiento, licencia y disponibilidad de alternativas): no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-DFlux | 1.976.833.280 | no disponible (evaluado 32K-64K) | τ 3,61-6,71 segun tarea | no disponible | Hugging Face, 145 descargas |
| Alternativas de draft para Qwen3.8-27B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere Qwen/Qwen3.8-27B para embeddings compartidos, cabeza de salida y verificacion; sin el modelo objetivo no genera texto utilizable.
- La licencia no esta declarada en la informacion disponible, por lo que el uso comercial no puede confirmarse; debe verificarse antes de desplegarlo en produccion.
- Los idiomas soportados no estan documentados; el comportamiento multilingue depende del dataset de entrenamiento y del modelo objetivo.
- Riesgo de alucinacion: aunque el rejection sampling preserva la distribucion del objetivo, una implementacion incorrecta del verificador o del R-Corrector puede degradar la fidelidad de la salida.
- La longitud de aceptacion cae en tareas de codigo en vivo (LiveCodeBench, 3,91) y en MMBench (3,81), por lo que la aceleracion es menor en esos dominios.
- El checkpoint es la version text-only previa al fine-tuning multimodal; no debe asumirse el rendimiento multimodal final del proyecto.
- Dependencia del framework LEGOSpec para carga y serving; no se documentan formatos alternativos como GGUF.
- El contexto maximo no se declara explicitamente; las evaluaciones usan entradas de 32K-64K tokens, pero no se garantiza un limite formal superior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SJTU-DAI-Sys/Qwen3.8-27B-DFlux
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio LEGOSpec: https://github.com/SJTU-DAI-Sys/LEGOSpec
- Paper LEGOSpec: https://arxiv.org/abs/2611.33004
- Dataset Open-PerfectBlend: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Dataset WildChat: https://huggingface.co/datasets/allenai/WildChat
- Dataset LLaVA-Instruct-150K: https://huggingface.co/datasets/liuhaotian/LLaVA-Instruct-150K
- Dataset EST-VQA: https://github.com/xinke-wang/EST-VQA
- Dataset MMBench(en): https://huggingface.co/datasets/lmms-lab-encoder/MMBench
