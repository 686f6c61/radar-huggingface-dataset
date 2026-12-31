# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por NVIDIA, pensado específicamente para codigo agentico, uso de herramientas y razonamiento. Cuenta con 30.000 millones de parametros totales de los que aproximadamente 3.000 millones se activan por token, lo que le permite mantener una calidad propia de un modelo de 30B con un coste de inferencia mas cercano a un 3B. Su arquitectura es hibrida: de sus 52 capas, 23 son Mamba-2, 23 son MoE con 128 expertos (6 activos por token) y solo 6 son capas de atencion, lo que reduce drasticamente el coste del cache de contexto.

La relevancia de esta ficha concreta, publicada por netprojects, es que ofrece el modelo de NVIDIA en formato GGUF con cuantizaciones optimizadas para llama.cpp y aplicaciones derivadas. El autor ha publicado una familia de ficheros (desde Q2_0 hasta Q8_0) con metricas de fidelidad frente al original en BF16, incluyendo una cuantizacion de 22,8 GB recomendada que mantiene un KL de 0,0133 en respuestas propias y acierta 49 de 50 preguntas de GSM8K. Con una ventana de contexto declarada de 1 millon de tokens y un coste de cache pequeño gracias a las pocas capas de atencion, es una opcion realista para desplegar agentes de codigo en hardware de consumo o GPUs de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 52 capas (23 Mamba-2, 23 MoE con 128 expertos, 6 de atencion) |
| Parametros totales | 31.577.940.288 (~30B) |
| Parametros activos | ~3B por token (6 de 128 expertos) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | Q8_0, Q5_K_M, LayerFit-Q4_K_XL, LayerFit-IQ4_NL, LayerFit-Q2_0_L, LayerFit-Q2_0_M, LayerFit-Q2_0, Q4_K_M (heredada) |
| Idiomas soportados | no disponible (la calibracion menciona "varios idiomas", sin listado) |
| Licencia | openmdw-1.1 (Open Model Development Workgroup 1.1) |
| Formato de pesos | GGUF (para llama.cpp); el modelo base esta en BF16 |

## Arquitectura y entrenamiento

El modelo combina capas de espacio de estados (Mamba-2) con capas de mezcla de expertos y un numero reducido de capas de atencion. Esta distribucion implica que solo 6 de las 52 capas mantienen cache de atencion, por lo que el coste de memoria asociado al contexto es muy bajo: aproximadamente 0,4 GB para 64K tokens y 1,6 GB para 256K tokens segun el autor de la cuantizacion. El modelo base fue entrenado por NVIDIA para tareas de codigo agentico, tool use y razonamiento; no se proporcionan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

Las cuantizaciones de esta ficha se generaron a partir de los pesos BF16 con una importance matrix calculada sobre respuestas del propio modelo a prompts de codigo, agentes, depuracion y matematicas. La variante LayerFit incorpora ademas calibracion con texto general, codigo y varios idiomas, incluyendo el conjunto de calibracion de oMLX (Apache-2.0). El autor evalua cada fichero frente al modelo original en llama.cpp midiendo KL-divergencia y coincidencia del token mas probable en dos dominios (respuestas propias y documentacion tecnica).

## Capacidades

- Generacion de texto conversacional en formato chat (pipeline `text-generation`, tag `conversational`).
- Razonamiento con modo de pensamiento activable: las pruebas de matematicas se realizaron con "thinking on", lo que implica soporte de etiquetas think.
- Generacion de codigo y tareas de programacion agentica.
- Uso de herramientas (tool calling / function calling): la model card indica explicitamente que las llamadas a herramientas funcionan en llama.cpp.
- Razonamiento multi-paso orientado a agentes.
- Capacidad matematica verificada: 48-49 aciertos de 50 en GSM8K con cuantizaciones Q4 y superiores.
- Contexto largo de hasta 1M tokens con coste de cache reducido gracias a la arquitectura hibrida.
- No se documentan capacidades de vision, audio ni otros modos.

## Casos de uso

- Agentes de programacion en local: el modelo puede ejecutar bucles de edicion de codigo con tool calling dentro de llama.cpp, y su cuantizacion Q4_K_XL (22,8 GB) cabe en una GPU de 24-32 GB, permitiendo agentes autonomos sin depender de API externa.
- Asistentes de depuracion sobre repositorios grandes: con 1M tokens de contexto y solo 1,6 GB de cache a 256K, se pueden cargar ficheros de codigo extensos y documentacion tecnica en una sola ventana para localizar errores entre modulos.
- Automatizacion de tareas matematicas y analisis cuantitativo: su rendimiento en GSM8K (49/50 en Q4_K_XL) lo hace adecuado para pipelines de resolucion de problemas aritmeticos con verificacion.
- Integracion en IDEs y editores via llama.cpp: al ser GGUF, se puede servir con el servidor de llama.cpp y conectarse a extensiones de editor para autocompletado y refactorizacion con contexto de proyecto largo.
- Despliegue en estaciones de trabajo con Mac Apple Silicon: los ficheros Q2_0 y Q2_0_M (9,7 GB y 13,8 GB) permiten ejecutar el modelo en Macs de 16-24 GB, util para prototipado de agentes en portatiles.
- Servicio de razonamiento con contexto documental: la cuantizacion Q8_0 (33,6 GB, KL 0,0132 en documentos) es adecuada para entornos con GPU de 48 GB donde se prioriza fidelidad al modelo original, por ejemplo analisis de documentacion tecnica extensa.
- Evaluacion y benchmarking local: la disponibilidad de metricas KL y de coincidencia por fichero facilita comparar fidelidad frente al BF16 en pipelines de investigacion sobre cuantizacion.

## Benchmarks y rendimiento

Metricas publicadas por el autor de la cuantizacion, comparando cada fichero GGUF con el modelo original en BF16 dentro de llama.cpp (48 ventanas de 512 tokens por dominio; GSM8K con 50 preguntas fijas, modo thinking, greedy, hasta 4.000 tokens por respuesta, llama.cpp b12974):

| Fichero | Tamano | KL respuestas propias | KL documentos | Top token igual (propias) | Top token igual (docs) | Matematicas (de 50) |
|---|---|---|---|---|---|---|
| Q8_0 | 33,6 GB | 0,0063 | 0,0132 | 97,9% | 95,2% | 48 |
| Q5_K_M | 26,0 GB | 0,0132 | 0,0312 | 96,9% | 92,5% | 49 |
| LayerFit-Q4_K_XL (recomendado) | 22,8 GB | 0,0133 | 0,0313 | 96,7% | 92,4% | 49 |
| LayerFit-IQ4_NL | 18,0 GB | 0,0218 | 0,0600 | 95,4% | 89,9% | 47 |
| LayerFit-Q2_0_L | 16,0 GB | 0,0380 | 0,1047 | 94,4% | 86,9% | 48 |
| LayerFit-Q2_0_M | 13,8 GB | 0,0611 | 0,1517 | 93,0% | 83,8% | 48 |
| LayerFit-Q2_0 | 9,7 GB | 0,1036 | 0,2394 | 90,7% | 80,3% | 43 |
| Q4_K_M (heredada) | 24,5 GB | 0,0240 | 0,0574 | 95,4% | 89,4% | 48 |

El autor advierte que el test de matematicas es pequeño y que diferencias de uno o dos aciertos no son significativas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada por fichero (incluye el fichero, contexto de 64K y ~1 GB de espacio de trabajo, segun el autor):
  - LayerFit-Q2_0: ~11 GB (Mac de 16 GB o GPU de 12 GB).
  - LayerFit-Q2_0_M: ~15 GB (Mac de 24 GB o GPU de 16 GB).
  - LayerFit-IQ4_NL: ~19,5 GB (Mac de 32 GB).
  - LayerFit-Q4_K_XL: ~24 GB (Mac de 36 GB o GPU de 24-32 GB).
  - Q8_0: ~35 GB (Mac o GPU de 48 GB o mas).
- En macOS el GPU no usa toda la memoria por defecto, por lo que se necesita mas margen que la cifra indicada.
- Coste de contexto: ~0,4 GB para 64K tokens y ~1,6 GB para 256K, gracias a que solo 6 capas mantienen cache de atencion. Si la memoria es escasa, se recomienda reducir `-c`.
- Cabe en GPUs de consumo: si, desde 12 GB con Q2_0 hasta 24-32 GB con Q4_K_XL.
- Opciones de despliegue: llama.cpp y aplicaciones construidas sobre el (por ejemplo, servidor de llama.cpp, interfaces compatibles con endpoints). No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. El tag `imatrix` y el uso de llama.cpp b12974 son los unicos datos de entorno de ejecucion.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos alternativos de la misma categoria, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, el propio modelo base `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` en BF16 seria la alternativa de maxima fidelidad, pero requiere mucho mas espacio que cualquier fichero GGUF de esta ficha.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (BF16) | ~30B (3B activos) | 1M | openmdw-1.1 | BF16 (safetensors) | Hugging Face (nvidia) |
| Esta ficha (GGUF, netprojects) | ~30B (3B activos) | 1M | openmdw-1.1 | GGUF | Hugging Face (netprojects) |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al ser un modelo orientado a codigo y razonamiento, su comportamiento fuera de esos dominios no esta caracterizado en la ficha.
- Riesgo de alulcinacion: no se aportan evaluaciones especificas de factualidad; el modo thinking puede aumentar la longitud de respuesta y el consumo de tokens (hasta 4.000 tokens por respuesta en las pruebas de GSM8K).
- Idiomas: la lista de idiomas soportados no esta disponible; la calibracion menciona "varios idiomas" sin detallar cuales, por lo que el rendimiento multilingue no esta garantizado.
- Licencia: openmdw-1.1 (enlazada en https://openmdw.ai/license/1-1/). Es una licencia "other" con nombre especifico; deben revisarse sus terminos antes de uso comercial, ya que la informacion disponible no detalla restricciones.
- El autor de la cuantizacion (Paris Michalas, NetProjects) no esta afiliado a NVIDIA; la calidad de los ficheros GGUF es responsabilidad del publicador.
- Las cifras de memoria son estimaciones del autor, no mediciones; el rendimiento real depende del backend, del contexto configurado y del hardware.
- El test de matematicas (50 preguntas) es pequeño segun el propio autor, por lo que las diferencias de uno o dos aciertos entre cuantizaciones no son concluyentes.
- Algunos ficheros heredados (Q4_K_M y versiones antiguas) siguen disponibles pero el autor recomienda usar LayerFit-Q4_K_XL en su lugar.
- No se documentan capacidades multimodales ni de audio; el uso queda limitado a texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ficheros antiguos (rama older-files): https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF/tree/older-files
- Conjunto de calibracion oMLX: https://github.com/jundot/omlx
- Local LLM Leaderboard (solicitud de inclusion): https://huggingface.co/spaces/OpenEvals/local-llm-leaderboard
- Discusion sobre la inclusion en el leaderboard: https://huggingface.co/spaces/OpenEvals/local-llm-leaderboard/discussions/5
