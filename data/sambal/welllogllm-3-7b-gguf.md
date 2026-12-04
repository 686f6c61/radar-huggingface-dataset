# sambal/WellLogLLM-3.7B-GGUF

## Resumen

WellLogLLM-3.7B-GGUF es la distribucion en formato GGUF del modelo WellLogLLM-3.7B, un LLM especializado en interpretacion de registros de pozo (well logs) para petrofisica. Lo desarrolla Sambal Shikhar y colaboradores de la Mohamed bin Zayed University of Artificial Intelligence (MBZUAI) junto con Inception42, y se deriva mediante post-entrenamiento del modelo base K2-Horizon-3.7B del Institute of Foundation Models (IFM) de la misma universidad. Su proposito es asistir en la lectura e interpretacion de datos de subsuelo, una tarea tradicionalmente reservada a especialistas en petrofisica.

El modelo esta disenado para operar dentro de PetroHarness, un arnes agentico que lee un pozo mediante la libreria Petrophys y solicita al modelo que interprete los hallazgos. Esta version GGUF permite ejecutarlo en Ollama y llama.cpp, tanto en CPU como en GPU, con una ventana de contexto de 65.536 tokens que el arnes necesita para procesar registros completos.

La relevancia actual del modelo radica en su enfoque de dominio: frente a LLMs generalistas, WellLogLLM se ha post-entrenado especificamente para terminologia y razonamiento petrofisico, con un benchmark revisado por expertos asociado (WellLogBench). La version GGUF facilita su despliegue en entornos de campo o estaciones de trabajo sin infraestructura de servidor dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de K2-Horizon-3.7B); detalles no disponibles |
| Parametros totales | 5.058.255.360 (segun safetensors del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (configuracion usada por PetroHarness) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 (tokenizer y chat template bajo Apache 2.0, heredados de K2-Horizon) |
| Formato de pesos | GGUF (derivados de safetensors BF16 del modelo base) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base K2-Horizon-3.7B mas alla de que es un transformer del Institute of Foundation Models. WellLogLLM-3.7B se obtiene mediante post-entrenamiento de ese modelo base para la tarea de interpretacion de registros de pozo. El modelo incorpora un modo de razonamiento explicito (etiquetas think) y un template de chat que acepta el parametro `reasoning_effort` con valores `high` (por defecto), `medium` y `low`.

Los datos de entrenamiento incluyen GeoLink, bajo la Norwegian Licence for Open Government Data, segun los creditos en la pagina del modelo base. No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. La distribucion GGUF se genero a partir de la revision `a515e2a1` del modelo BF16, verificada por SHA-256, usando `convert_hf_to_gguf.py` y `llama-quantize` de llama.cpp (commit `15fcfc7`) sin importance matrix; los pesos no se modifican mas alla de la cuantizacion.

## Capacidades

- Generacion de texto e interpretacion de registros de pozo (well logs) en el dominio de petrofisica.
- Razonamiento explicito en modo thinking, con control de esfuerzo mediante `reasoning_effort` (high, medium, low).
- Integracion con PetroHarness para flujos agenticos de lectura e interpretacion de pozos.
- Ejecucion local en Ollama y llama.cpp, con soporte de GPU via Metal en Apple silicon.
- Compatibilidad con el template de chat y el tokenizer de K2-Horizon.
- Soporte de contexto largo (65.536 tokens) para procesar registros completos.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no se menciona explicitamente en la model card.

## Casos de uso

- Interpretacion de registros de pozo en PetroHarness: el modelo lee los datos extraidos por Petrophys y responde con interpretaciones petrofisicas, aprovechando su post-entrenamiento de dominio y la ventana de 65.536 tokens para abarcar registros completos.
- Analisis en estaciones de trabajo de campo: al ejecutarse en Ollama o llama.cpp sobre CPU o GPU consumer, permite interpretar registros sin conexion a infraestructura de servidor.
- Asistencia a petrofisicos en la identificacion de horizontes y litologias: el modelo razona sobre los datos del pozo y produce explicaciones paso a paso en modo thinking.
- Prototipado y docencia: la cuantizacion Q4_K_M (3,16 GB) permite desplegar el modelo en portatiles para experimentar con interpretacion de registros.
- Automatizacion de informes tecnicos: generar borradores de interpretacion a partir de registros, reduciendo el trabajo manual de documentacion.
- Investigacion en LLMs de dominio cientifico: sirve como base para estudiar el post-entrenamiento especializado y evaluar con WellLogBench.
- Despliegue en pipelines de analisis de datos de subsuelo: integrado via llama-server con contexto de 65.536 tokens y `--jinja` para el template de chat.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Si incluye metricas de fidelidad de cuantizacion frente al BF16, medidas con `llama-perplexity --kl-divergence` sobre 57.344 tokens de la documentacion de PetroHarness en fragmentos de 2.048 tokens:

| Fichero | Cuantizacion | Tamano | Divergencia KL media vs BF16 | Mismo token top que BF16 |
|---|---|---|---|---|
| WellLogLLM-3.7B-BF16.gguf | BF16 | 10,13 GB | 0 | 100% |
| WellLogLLM-3.7B-Q8_0.gguf | Q8_0 | 5,39 GB | 0,0045 | 97,1% |
| WellLogLLM-3.7B-Q6_K.gguf | Q6_K | 4,16 GB | 0,0150 | 94,3% |
| WellLogLLM-3.7B-Q5_K_M.gguf | Q5_K_M | 3,64 GB | 0,0359 | 91,5% |
| WellLogLLM-3.7B-Q4_K_M.gguf | Q4_K_M | 3,16 GB | 0,1008 | 85,3% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente el tamano del fichero GGUF mas la cache de contexto. La cache consume 147.456 bytes por token, unos 9,7 GB a 65.536 tokens.
- Q8_0 (5,39 GB) + contexto completo: en torno a 15 GB; Q4_K_M (3,16 GB) + contexto completo: en torno a 13 GB.
- GPU recomendadas: no especificadas; el modelo esta pensado para ejecucion local en CPU o GPU, incluida la GPU integrada de Apple silicon via Metal.
- Cabe en GPU consumer: si, con cuantizaciones Q4_K_M o Q5_K_M y contexto reducido; con contexto completo de 65.536 tokens los requisitos de memoria de la cache son elevados.
- Opciones de despliegue: Ollama (0.40.4 o superior), llama.cpp (`llama-server -hf ... -c 65536 --jinja`) y PetroHarness (`petroharness --launch-ui`). Para el modelo mayor WellLogLLM-7B se recomienda vLLM en servidor con GPU.
- Latencia y throughput: no disponibles.
- Parametros de muestreo recomendados: temperatura 1.0 y top-p 0.95.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Formato |
|---|---|---|---|---|---|
| WellLogLLM-3.7B-GGUF | 5,06 B (segun safetensors) | 65.536 | Petrofisica / well logs | CC BY 4.0 | GGUF |
| WellLogLLM-7B | no disponible | no disponible | Petrofisica / well logs | no disponible | safetensors (vLLM) |
| K2-Horizon-3.7B | 3,7 B (nominal) | no disponible | Generalista | Apache 2.0 | safetensors |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado: su rendimiento fuera del dominio de petrofisica y well logs no esta documentado y probablemente sea inferior al de un LLM generalista del mismo tamano.
- Riesgo de alucinacion: como todo LLM, puede generar interpretaciones plausibles pero incorrectas; en un contexto tecnico de subsuelo esto requiere validacion por expertos.
- Idiomas soportados no declarados: no se garantiza un comportamiento multilingue fuera de los idiomas de entrenamiento.
- El contexto completo de 65.536 tokens exige una cache de aproximadamente 9,7 GB adicionales, lo que limita el despliegue en hardware modesto.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero el tokenizer y el chat template heredados de K2-Horizon permanecen bajo Apache 2.0; deben respetarse ambas licencias y los creditos de datos (GeoLink, NLOD).
- La cuantizacion Q4_K_M presenta una divergencia KL de 0,1008 y solo un 85,3% de coincidencia de token top con BF16, por lo que puede degradar la calidad en tareas sensibles.
- El modelo esta disenado para operar dentro de PetroHarness; su uso aislado puede no aprovechar su entrenamiento orientado a herramientas.
- No se han publicado resultados de benchmarks de tareas en la informacion disponible, lo que dificulta evaluar su calidad objetiva frente a alternativas.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/sambal/WellLogLLM-3.7B-GGUF
- Modelo base WellLogLLM-3.7B: https://huggingface.co/sambal/WellLogLLM-3.7B
- Modelo mayor WellLogLLM-7B: https://huggingface.co/sambal/WellLogLLM-7B
- Modelo base K2-Horizon-3.7B (IFM, MBZUAI): https://huggingface.co/IFM/K2-Horizon-3.7B
- PetroHarness: https://welllogbench.com/petroharness/
- Documentacion de instalacion de PetroHarness: https://welllogbench.com/petroharness/docs/install.html
- Descarga de Ollama: https://ollama.com/download
- WellLogBench: https://welllogbench.com
