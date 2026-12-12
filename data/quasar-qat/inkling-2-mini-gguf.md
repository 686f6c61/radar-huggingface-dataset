# QUASAR-QAT/Inkling-2-Mini-GGUF

## Resumen

Inkling-2-Mini-GGUF es una colección de cuantizaciones GGUF del modelo multimodal Inkling 2 Mini, desarrollado por Thinking Machines y distribuido en formato llama.cpp por el publicador QUASAR-QAT. El modelo base es un transformer de tipo mixture-of-experts (MoE) con capacidades de vision y texto, disenado para conversacion e inferencia de imagenes. Esta ficha se centra en la version cuantizada, que es la que se distribuye en este repositorio.

El problema que resuelve esta coleccion es el de permitir ejecutar un modelo multimodal de aproximadamente 26.000 millones de parametros totales en hardware de consumo, desde GPUs de 10 GB hasta Macs con Apple Silicon, manteniendo una calidad cercana a la del modelo original. Para ello se ofrecen 12 archivos entre 7,8 GB y 27,8 GB, todos con tipos de cuantizacion clasicos de GGUF (K-quants e I-quants) y con soporte de vision mediante proyectores multimodales separados.

La relevancia actual de esta ficha radica en su enfoque en eficiencia de cuantizacion: el autor reporta menor divergencia KL que otros publicadores de GGUF al mismo tamano, y demuestra que incluso la cuantizacion mas agresiva (IQ3_XXS, 11,7 GB) mantiene un rendimiento alto en GSM8K (96,8), practicamente identico al de Q8_0 (96,9) con 2,4 veces menos peso. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) multimodal, segun tags del repositorio |
| Parametros totales | 26.070.385.152 (26,07 mil millones, dato de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, Q2_K, IQ3_XXS, Q3_K_M, IQ4_XS, Q4_K_M, Q4_K_XL, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyectores de vision mmproj en Q8_0 y F16 |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini emplea una arquitectura de mezcla de expertos (MoE) con capacidades multimodales de imagen y texto, segun los tags del repositorio (`moe`, `vision`, `multimodal`, `image-text-to-text`). No se dispone en la informacion proporcionada de detalles sobre el numero de parametros activos, la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona un "thinking effort level" configurable en la plantilla de chat (rango 0-1), lo que sugiere un modo de razonamiento con etiquetas think y control de esfuerzo de pensamiento.

La innovacion tecnica destacable de esta version cuantizada es el uso exclusivo de tipos de cuantizacion clasicos de GGUF (K-quants e I-quants, sin NVFP4), lo que garantiza que ningun tensor caiga a la CPU incluso en compilaciones antiguas de llama.cpp. El autor reporta que, a igual tamano, sus archivos presentan menor divergencia KL que los de otros publicadores (entre un 6% y un 82% menos, segun el par comparado), manteniendo una velocidad dentro del 3% de los archivos de bartowski. La version cuantizada requiere llama.cpp b12600 o superior.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento con modo de pensamiento configurable (etiquetas think, con nivel de esfuerzo 0-1 en la plantilla de chat).
- Procesamiento de imagenes y texto (image-text-to-text) mediante proyectores de vision separados.
- Razonamiento matematico (GSM8K superior al 96 en la mayoria de cuantizaciones).
- Generacion de codigo (HumanEval+ y MBPP+ reportados).
- Instrucciones y seguimiento de formato (IFEval reportado).
- Razonamiento cientifico de nivel avanzado (GPQA-Diamond reportado).
- No se dispone de informacion sobre soporte de tool calling, function calling ni capacidades de agentes multi-paso en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente multimodal local en Mac: con el archivo Q4_K_M (16,6 GB) o Q2_K (9,1 GB), el modelo cabe en Macs de 16 a 32 GB de memoria unificada y permite conversaciones con imagenes sin conexion, gracias al proyector de vision mmproj que se descarga automaticamente con `-hf`.
- Atencion al cliente automatizada con contexto visual: el modelo puede gestionar conversaciones multi-turno e interpretar capturas o imagenes enviadas por el usuario, adecuado para soporte tecnico que requiera analizar pantallas o documentos escaneados.
- Generacion de codigo en entornos con GPU de consumo: con HumanEval+ cercano a 94 en Q5_K_M y Q6_K, puede integrarse en asistentes de programacion locales sobre GPUs de 24 GB (RTX 3090/4090) usando llama.cpp u Ollama.
- Razonamiento matematico y educativo: su rendimiento en GSM8K (96,4-97,3 en tamanos de 11,7 a 21,8 GB) lo hace apto para tutoria automatizada y resolucion de problemas paso a paso con el modo de pensamiento activado.
- Analisis de documentos cientificos con imagenes: con GPQA-Diamond en torno a 80, puede emplearse para responder preguntas sobre figuras, tablas y graficos en articulos, combinando vision y razonamiento cientifico.
- Despliegue en entornos con restricciones de VRAM: la version IQ1_S (7,8 GB) permite ejecutar el modelo en GPUs de 10 GB o Macs de 16 GB, util para prototipado y demos en hardware modesto.
- Evaluacion y comparacion de cuantizaciones: los datos de KLD y benchmarks por archivo permiten seleccionar el tamano optimo segun el presupuesto de memoria y la precision requerida en produccion.

## Benchmarks y rendimiento

Resultados reportados por el autor con plantilla de chat, zero-shot, thinking effort 0,7, hasta 8.192 tokens por pregunta y la misma semilla por pregunta. Media ± error estandar.

| Archivo | Tamano | GSM8K | MMLU-Pro | IFEval (prompt strict) | HumanEval+ | MBPP+ | GPQA-D (5 semillas) |
|---|---|---|---|---|---|---|---|
| Q6_K | 21,83 GB | 96,5 ± 0,5 | 82,1 ± 1,0 | 91,7 ± 1,2 | 93,9 ± 1,9 | 82,5 ± 2,0 | 79,9 ± 2,4 |
| Q5_K_M | 19,37 GB | 96,4 ± 0,5 | 82,0 ± 1,0 | 91,1 ± 1,2 | 93,9 ± 1,9 | 81,0 ± 2,0 | 80,7 ± 2,3 |
| Q4_K_XL | 17,63 GB | 97,0 ± 0,5 | 82,3 ± 1,0 | 91,3 ± 1,2 | 92,7 ± 2,0 | 83,6 ± 1,9 | 80,2 ± (truncado) |

Ademas, el autor indica que siete tamanos entre 11,7 y 21,8 GB obtienen entre 96,4 y 97,3 en GSM8K, y que Q8_0 (27,82 GB) obtiene 96,9. La cuantizacion IQ3_XXS (11,66 GB) obtiene 96,8 en GSM8K. No se han publicado en la informacion disponible resultados del modelo base sin cuantizar ni comparaciones con modelos de la competencia.

## Requisitos de hardware

- VRAM estimada: desde 10 GB (IQ1_S, 7,76 GB) hasta 32 GB (Q8_0, 27,82 GB); el archivo por defecto Q4_K_M (16,61 GB) requiere unos 20 GB de GPU o 32 GB de Mac.
- GPUs recomendadas: RTX A6000 (datos de velocidad reportados), GPUs de 12 GB (Q2_K), 16 GB (IQ3_XXS, Q3_K_M), 20 GB (IQ4_XS, Q4_K_M, Q4_K_XL), 24 GB (Q5_K_M, Q6_K) y 32 GB (Q8_0). Tambien funciona en Apple Silicon con Metal.
- Cabe en GPU de consumo: si, desde GPUs de 10-12 GB con las cuantizaciones mas pequenas; en Macs desde 16 GB de memoria unificada.
- Opciones de despliegue: llama.cpp (b12600 o superior), llama-server con `--jinja`, llama.app, LM Studio (runtime b12600+), Ollama 0.40.18 o superior. Compatible con CUDA, Metal, Vulkan y CPU.
- Throughput estimado en RTX A6000: entre 62,7 tok/s (IQ1_M) y 50,5 tok/s (Q8_0) en decodificacion; el resto de tamanos se situa entre estos valores.
- Proyectores de vision: mmproj Q8_0 (0,35 GB) y mmproj F16 (0,64 GB); con `-hf` se descarga el Q8_0 automaticamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-GGUF (esta ficha) | 26,07 mil millones (MoE) | no disponible | Apache 2.0 | GGUF | Vision, 12 cuantizaciones, 7,8-27,8 GB |
| Inkling-2-Mini (base) | 26,07 mil millones (MoE) | no disponible | Apache 2.0 | safetensors | Modelo original de Thinking Machines |
| Qwen4-35B-A3B GGUF (mismo publicador) | no disponible | no disponible | no disponible | GGUF | Mencionado en la model card como trabajo del mismo autor, con vision y MTP |
| Otros publicadores GGUF (bartowski, mudler, etc.) | mismos parametros base | no disponible | Apache 2.0 (heredada) | GGUF | El autor reporta menor KLD a igual tamano frente a estos |

No se dispone de datos de benchmarks comparativos con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos del modelo base.
- Riesgo de alucinacion inherente a los modelos generativos; no hay datos especificos de mitigacion en la informacion disponible.
- Longitud de contexto e idiomas soportados no disponibles, lo que limita la planificacion de despliegues multilingues o de contexto largo.
- Las cuantizaciones mas agresivas (IQ1_S, IQ1_M, IQ2_XXS) presentan divergencia KL elevada (hasta 0,1199 en wikitext para IQ1_S) y una tasa de coincidencia top-1 del 86,2%, por lo que pueden degradar tareas sensibles a la precision.
- Requiere llama.cpp b12600 o superior; compilaciones antiguas o aplicaciones con runtimes desactualizados pueden no funcionar correctamente.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse en su repositorio original.
- El modo de pensamiento requiere configurar el nivel de esfuerzo en la plantilla de chat y limitar los tokens de salida, segun recomienda la model card del modelo base.
- Los benchmarks reportados son del publicador de la cuantizacion, no de Thinking Machines, y deben interpretarse con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo relacionado del mismo autor: https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-GGUF
- Instalador de llama.app: https://llama.app/install.sh
