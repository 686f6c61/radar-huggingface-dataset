# prithivMLmods/Marlin-9B-GGUF

## Resumen
Marlin-9B es un modelo de lenguaje de 9.000 millones de parametros especializado en razonamiento silencioso (silent reasoning), desarrollado por Konstantinos y Gregory Sarantinos en Simeron Technologies y publicado en arXiv:2612.39723. Se obtiene por ajuste fino de Qwen/Qwen3.5-9B manteniendo intacta su arquitectura hibrida de 32 capas, con 4.096 de dimension oculta, 16 cabezas de consulta y 4 de clave/valor, vocabulario de 248.320 tokens y una ventana de contexto de 262.144 tokens, sin anadir parametros adicionales.

El modelo resuelve el problema del coste de inferencia asociado a las cadenas de razonamiento extensas: en lugar de generar trazas largas visibles, ejecuta el razonamiento en un espacio interno acotado (hasta 512 slots) y emite respuestas muy breves. Segun la model card, consigue un 62,1 % en GPQA Diamond, un 90,8 % en HumanEval y un 82,5 % en MBPP con decodificacion codiciosa estandar (k=1), con respuestas visibles 7,8 veces mas cortas y una decodificacion 2,6 veces mas rapida que el modelo base.

La relevancia actual reside en que combina contexto de 262.144 tokens, licencia Apache 2.0 y pesos distribuidos en BF16 (17,0 GB) y en multiples cuantizaciones GGUF (desde 3,22 GB en IQ2_XXS hasta 6,9 GB en Q6_K), lo que permite desplegarlo tanto en GPU de centro de datos como en equipos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida de 32 capas (Qwen3_5ForCausalLM), 4.096 de dimension oculta, 16 cabezas Q y 4 cabezas KV |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16, Q2_K, Q3_K_S/M/L, Q4_0, Q4_1, Q4_K_M, IQ2_XXS/XS/S/M, IQ3_XXS/XS/S/M, IQ4_XS, IQ4_NL, Q6_K |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); pesos BF16 originales en SimeronAI/Marlin-9B |

Otros datos de interes: repositorio GGUF de 177,0 GB, vocabulario de 248.320 tokens, biblioteca `transformers` (>=5.2.0), compatibilidad con `text-generation-inference`, `llama-cpp`, `llama-cli`, vLLM y Ollama.

## Arquitectura y entrenamiento
Marlin-9B reutiliza integramente la arquitectura del modelo base Qwen/Qwen3.5-9B (`Qwen3_5ForCausalLM`): 32 capas con dimension oculta de 4.096, 16 cabezas de atencion para consultas y 4 para clave/valor, y un vocabulario de 248.320 tokens. El autor indica que la adaptacion se realiza mediante destilacion Marlin con slots acotados (<= 512 slots) seguida de aprendizaje por refuerzo con verificacion de resultados (outcome-verified RL) sobre tareas de STEM, programacion y matematicas.

Una innovacion destacable es el denominado razonamiento silencioso: el modelo puede ejecutarse como pesos directos con decodificacion codiciosa `k=1`, y segun la model card este modo supera al modo `k=8` en 5 de las 6 pruebas principales. El sistema emplea etiquetas think junto con un parser de razonamiento compatible con el formato `deepseek` (`--reasoning-format deepseek --reasoning-budget 512` en llama.cpp). Las cuantizaciones GGUF se han generado con calibracion por matriz de importancia (imatrix calibration). No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades
- Generacion de texto conversacional y razonamiento en dominios STEM (matematicas, fisica, quimica).
- Generacion y resolucion de codigo (HumanEval, MBPP, LiveCodeBench v6).
- Razonamiento matematico de competicion (MATH-500, GSM8K, HMMT 25).
- Seguimiento de instrucciones evaluado con IFEval y evaluacion de trazas de codigo con CRUXEval.
- Modo de razonamiento silencioso con presupuesto acotado (hasta 512 slots) que reduce drásticamente la longitud de las respuestas visibles.
- Contexto muy largo de 262.144 tokens, apto para documentos extensos y repositorios completos.
- Compatibilidad con ekosistema de inferencia local: llama.cpp, Ollama, vLLM y TGI.
- Soporte multilingue limitado: la model card solo declara ingles.
- No se reportan capacidades de vision ni de audio, ni soporte explicito de tool calling en la informacion disponible.

## Casos de uso
- Tutoria y resolucion de problemas STEM: el modelo ofrece resultados verificados en GPQA Diamond (62,1 %) y MATH-500 (73,4 %) con respuestas breves, lo que lo hace adecuado para asistentes tecnicos que deben devolver solo la solucion y una justificacion concisa.
- Generacion de codigo en pipelines de integracion continua: con 90,8 % en HumanEval y 82,5 % en MBPP, puede colocarse como generador de parches o tests en flujos automatizados ejecutados en local mediante llama.cpp u Ollama.
- Analisis de repositorios y documentos largos: los 262.144 tokens de contexto permiten cargar ficheros de configuracion, registros o documentacion completa y formular preguntas sobre ellos en una sola pasada.
- Despliegue en equipos de consumo: las cuantizaciones IQ4_XS (5,26 GB) e IQ4_NL (5,47 GB) caben en GPU de 8-12 GB, lo que habilita asistentes de programacion locales sin coste de API.
- Razonamiento de bajo coste en produccion: el modo silencioso reduce las respuestas visibles 7,8 veces (98,3 frente a 770,5 tokens) y acelera la decodificacion 2,6 veces, util en servicios con limite de latencia o de cuota de tokens.
- Evaluacion de modelos y calibracion de cuantizaciones: la disponibilidad de 20 variantes GGUF con imatrix permite a investigadores medir el impacto de la precision en tareas de razonamiento sobre un mismo checkpoint.
- Agentes de analisis matematico y verificacion: el aprendizaje por refuerzo con verificacion de resultados sugiere utilidad en tareas donde la respuesta final es comprobable automaticamente (calculos, tests unitarios, expresiones simbolicas).

## Benchmarks y rendimiento

Resultados con decodificacion codiciosa `k=1` (2.048 tokens) frente al modelo base Qwen3.5-9B:

| Benchmark | Marlin-9B (k=1) | Base Qwen3.5-9B (2.048) | Diferencia |
|---|---|---|---|
| GPQA Diamond | 62,1 % | 49,5 % | +12,6 pp |
| HumanEval | 90,8 % | 88,4 % | +2,4 pp |
| MBPP | 82,5 % | 82,1 % | +0,4 pp |
| MATH-500 | 73,4 % | no disponible | no disponible |
| IFEval | 74,9 % | no disponible | no disponible |
| LiveCodeBench v6 | 26,3 % | no disponible | no disponible |
| Media de 6 examenes | 68,3 % | 68,8 % | -0,5 pp |

Resultados extendidos con `k=8`:

| Benchmark | Marlin-9B (k=8) |
|---|---|
| MMLU-Redux | 86,2 % |
| MMLU-Pro | 70,4 % |
| GSM8K | 93,2 % |
| CRUXEval | 69,5 % |
| HMMT 25 | 6,7 % |
| Media de 10 examenes | 71,8 % |

Metricas de eficiencia declaradas: decodificacion 2,6 veces mas rapida (15,5 s frente a 40,8 s estimados a 100 GB/s) y respuestas visibles 7,8 veces mas cortas (98,3 frente a 770,5 tokens). El modo `k=1` supera al `k=8` en 5 de las 6 pruebas principales.

## Requisitos de hardware
- BF16 (17,0 GB de pesos): requiere aproximadamente 18,5 GB de VRAM segun la model card; encaja en una RTX 4090 de 24 GB, A6000, L40S, A100 40/80 GB o H100.
- Q6_K (6,9 GB): cabe en GPU de 12-16 GB (RTX 4070 Ti Super, RTX 4080, RTX 4090) y en Apple Silicon con 16 GB unificados.
- Q4_K_M (5,68 GB), IQ4_NL (5,47 GB) e IQ4_XS (5,26 GB): opciones recomendadas por el autor para GPU de 8-12 GB y para CPU con 8-16 GB de RAM.
- Cuantizaciones de 2 y 3 bits (IQ2_XXS de 3,22 GB a Q3_K_L de 5,03 GB): pensadas para entornos con 4-8 GB de RAM o VRAM, con perdida de calidad apreciable.
- El contexto de 262.144 tokens exige memoria adicional para la cache KV; el autor no publica cifras concretas de VRAM por longitud de contexto.
- Opciones de despliegue: Transformers (>=5.2.0), vLLM con parser de razonamiento `deepseek_r1`, Ollama, llama.cpp (>=1.2.0, build 13368 o superior, con `--reasoning-format deepseek --reasoning-budget 512`) y text-generation-inference.
- Throughput y latencia estimados: 15,5 s para la decodificacion frente a 40,8 s del modelo base, calculados sobre un ancho de banda de memoria de 100 GB/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Marlin-9B-GGUF | 9B | 262.144 | GPQA Diamond 62,1 %, HumanEval 90,8 %, MATH-500 73,4 % | Apache 2.0 | GGUF en prithivMLmods/Marlin-9B-GGUF; BF16 en SimeronAI/Marlin-9B |
| Qwen/Qwen3.5-9B | 9B | 262.144 | GPQA Diamond 49,5 % a 2.048 tokens; media de 6 examenes 68,8 % | no disponible en la informacion | Hugging Face (modelo base) |
| SimeronAI/Marlin-9B | 9B | 262.144 | Pesos originales de los que derivan estas cuantizaciones | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos de 9B comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la model card; al derivar de Qwen3.5-9B hereda los sesgos del modelo base, no cuantificados en la informacion disponible.
- Riesgo de alucinacion: es un modelo de 9B con entrenamiento en RL verificado solo sobre tareas STEM, codigo y matematicas; en dominios abiertos el riesgo de alucinacion no esta evaluado.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta medido y probablemente sea inferior.
- Contexto: aunque la ventana es de 262.144 tokens, no se publican resultados de evaluacion con longitudes cercanas al maximo, y la memoria de la cache KV puede limitar la longitud efectiva en hardware modesto.
- Cuantizaciones agresivas: las variantes IQ2 e IQ3 (3,22-5,03 GB) presentan, segun el propio autor, perdida de calidad notable; no se ofrecen benchmarks por cuantizacion.
- Modo de razonamiento: el modo silencioso exige parseo de etiquetas think (`--reasoning-format deepseek --reasoning-budget 512`); una configuracion incorrecta puede degradar la calidad de las respuestas.
- Puntuacion debil en matematicas de competicion: HMMT 25 con 6,7 % en modo `k=8`; no apto para problemas matematicos de nivel olimpiada.
- Tamano del repositorio: 177,0 GB en total; la descarga selectiva de una sola cuantizacion es imprescindible para evitar consumos de disco desproporcionados.
- Estado del modelo: repositorio creado el 30 de diciembre de 2026, con 0 descargas y 1 like en el momento de la consulta; no hay validacion independiente de los resultados declarados.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y la atribucion correspondiente.

## Enlaces
- Hugging Face (GGUF): https://huggingface.co/prithivMLmods/Marlin-9B-GGUF
- Modelo base de la cuantizacion: https://huggingface.co/SimeronAI/Marlin-9B
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper de referencia: https://arxiv.org/abs/2612.39723
- Ficheros GGUF: https://huggingface.co/prithivMLmods/Marlin-9B-GGUF/tree/main
