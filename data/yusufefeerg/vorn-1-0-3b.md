# yusufefeerg/Vorn-1.0-3B

## Resumen

Vorn-1.0-3B es un modelo de lenguaje de 3.150 millones de parametros no de embedding (4.170 millones totales, incluyendo un vocabulario no atado de 166.144 tokens) desarrollado por Polyvorn mediante post-entrenamiento del modelo base Nanbeige4.3-3B-Uncensored, a su vez derivado de Nanbeige/Nanbeige4.3-3B. Se distribuye exclusivamente en formato GGUF con cuantizaciones calibradas mediante imatrix, pensadas para ejecucion local en portatiles, GPUs de 4-8 GB de VRAM y telefonos moviles.

El modelo emplea una arquitectura de transformer denso con bucle (looped transformer): 22 capas fisicas aplicadas en 2 pasadas, lo que da 44 capas efectivas. El objetivo declarado es ofrecer generacion de codigo, razonamiento y llamadas a herramientas (tool calling) en turco e ingles sin depender de APIs externas, con un peso de entre 2,40 y 3,19 GiB segun la cuantizacion.

Su relevancia actual reside en la combinacion de tamano reducido, soporte nativo de function calling bilingue (turco/ingles) y una licencia Apache-2.0 permisiva, lo que facilita su integracion en entornos de edge computing y despliegues on-premise con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con bucle (looped transformer): 22 capas fisicas x 2 pasadas = 44 capas efectivas |
| Parametros totales | 4.169.800.704 (4,17B), de los cuales 3,15B no son de embedding |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explicita en la informacion proporcionada; los benchmarks se ejecutaron con presupuestos de hasta 48k tokens en tareas de razonamiento |
| Tipos de cuantizacion | GGUF: Q4_K_M-imatrix (2,40 GiB), Q5_K_M-imatrix (2,78 GiB), Q6_K (3,19 GiB); se incluye el fichero imatrix para recuantizacion personalizada |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria gguf); checkpoint BF16 de origen no distribuido en el repo |

## Arquitectura y entrenamiento

El modelo parte de Nanbeige4.3-3B, un transformer denso con una innovacion estructural: en lugar de apilar 44 capas independientes, utiliza 22 capas fisicas que se recorren dos veces (looped transformer), reduciendo el numero de parametros fisicos manteniendo una profundidad efectiva de 44 capas. El vocabulario es de 166.144 tokens y no esta atado (untied) a la capa de salida, lo que explica la diferencia entre los 3,15B de parametros no de embedding y los 4,17B totales.

El post-entrenamiento lo realizo Polyvorn sobre la variante Uncensored del modelo base, con enfasis declarado en generacion de codigo, razonamiento, llamadas a funciones en turco e ingles y seguridad en entornos de sandbox. La model card menciona mejoras medidas frente al base en fences de codigo rotos (0/542 frente a 23/542), abstencion ante herramientas irrelevantes en BFCL-TR (de 20/50 a 38/50) e intentos no autorizados en sandbox (de 11 a 0 con Q4_K_M-imatrix). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en turco e ingles.
- Generacion de codigo (Python destacado en la model card) con soporte de modo de razonamiento (etiquetas think) activable.
- Razonamiento matematico y de logica, con presupuestos de pensamiento extensos (hasta 48k tokens en los benchmarks).
- Tool calling y function calling en turco e ingles, con capacidad de abstenerse cuando la herramienta no es relevante.
- Ejecucion segura en entornos de sandbox (la model card reporta 0 intentos no autorizados en Q4_K_M-imatrix).
- Seguimiento de instrucciones con formato estricto (evaluado en IFEval e IFBench).
- Capacidades multilingues limitadas a turco e ingles.
- Modelo "uncensored" en su variante base, orientado a reducir rechazos en dominios sensibles.

## Casos de uso

- Asistente de codigo local en portatil: con Q5_K_M-imatrix (2,78 GiB) el modelo cabe en un portatil con 8 GB de RAM o en una GPU consumer de 6-8 GB, permitiendo autocompletado y generacion de funciones Python sin conexion a internet.
- Atencion al cliente automatizada en turco: el soporte de tool calling y la mejora en abstencion ante herramientas irrelevantes (38/50 en BFCL-TR) lo hacen adecuado para flujos conversacionales multi-turno que consultan APIs internas.
- Agentes de automatizacion en edge: su tamano reducido permite desplegarlo en dispositivos con 4-6 GB de VRAM o telefonos modernos de 8 GB, ejecutando tareas de razonamiento multi-paso con llamadas a herramientas locales.
- Generacion de codigo en pipelines de CI/CD: la ausencia de fences de codigo rotos (0/542 en HumanEval+ y MBPP+) reduce la necesidad de post-procesado al integrar el modelo en tareas de generacion de tests o scripts.
- Analisis matematico asistido: con modo de razonamiento activado y presupuestos de hasta 48k tokens, obtiene un 70,0% en AIME 2026 y un 60,0% en AIME 2025, util para tutoria o resolucion de problemas paso a paso.
- Asistente bilingue turco-ingles para documentacion tecnica: el modelo responde en ambos idiomas con menor verbosidad que su base (2,65x menos tokens de salida en la comparativa A/B reportada).
- Despliegue en entornos sin conectividad o con requisitos de privacidad: al ser Apache-2.0 y ejecutarse via llama.cpp, puede integrarse en infraestructura on-premise sin dependencias de terceros.

## Benchmarks y rendimiento

Resultados medidos por el autor con `llama.cpp b13368` sobre Q5_K_M-imatrix (salvo indicacion), con `temperature=0.4`, `top_p=0.95`, `top_k=20`, `enable_thinking=true` y `seed=42`:

| Benchmark | n | Vorn Q5_K_M-iM | Kivilcim-Bilge-9B Q6_K | Base Uncensored Q6_K |
|---|---:|---:|---:|---:|
| AIME 2026 | 30 | 21/30 (70,0%) | 0/30 (0,0%) | 8/30 (26,7%) |
| AIME 2025 | 30 | 18/30 (60,0%) | 0/30 (0,0%) | 7/30 (23,3%) |
| LiveCodeBench v6 | 175 | 109/175 (62,3%) | 16/175 (9,1%) | No disponible |
| IFEval | 541 | 425/541 (78,6%) | 176/541 (32,5%) | No disponible (63,4% en card) |
| MMLU-Pro-500 | 500 | 334/500 (66,8%) | 155/500 (31,0%) | No disponible |
| IFBench (OOD estricto) | 300 | 84/300 (28,0%) | No disponible | No disponible |
| TurkishMMLU (9 materias) | 900 | 359/900 (39,9%) | 331/900 (36,8%) | No disponible |
| HumanEval+ | 164 | 139 (84,8%) | No disponible | No disponible |
| MBPP+ | 378 | 276 (73,0%) | No disponible | No disponible |
| BFCL-TR | 250 | 207 (82,8%) | No disponible | No disponible |

Por cuantizacion, en HumanEval+ y MBPP+ el Q4_K_M-imatrix obtiene 136 (82,9%) y 267 (70,6%) respectivamente, mientras que el Q6_K alcanza 138 (84,1%) y 276 (73,0%). En BFCL-TR, el Q4_K_M-imatrix obtiene 216 (86,4%), superior al Q5_K_M-imatrix (207, 82,8%) y al Q6_K (200, 80,0%). En el sandbox sim160, el Q4_K_M-imatrix reporta 111 con 2 criticos y 0 intentos no autorizados, frente a 85 con 5 criticos en Q5_K_M-imatrix y 97 con 5 criticos en Q6_K.

## Requisitos de hardware

- VRAM para inferencia: 2,40 GiB (Q4_K_M-imatrix), 2,78 GiB (Q5_K_M-imatrix) o 3,19 GiB (Q6_K) solo para pesos; anadir 0,4-0,8 GiB de cache KV en q8_0 para contextos de 4k-8k.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) ejecuta con holgura el Q4_K_M-imatrix; GPUs de datacenter (A100, H100) no son necesarias y estan sobredimensionadas para este modelo.
- Cabe en GPU consumer: si, en tarjetas de 6-8 GB; en configuraciones de 4-6 GB funciona con contexto corto. Tambien en telefonos modernos de 8 GB y en CPU de portatil.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, probado con build b13368), Ollama, y cualquier runtime compatible con GGUF (LM Studio, KoboldCpp, text-generation-webui). vLLM y TGI no soportan GGUF de forma nativa sin conversion previa.
- Latencia y throughput: no disponibles de forma explicita en la informacion proporcionada; los benchmarks reportan una media de 1.355 a 16.676 tokens generados por consulta segun la tarea, lo que da una idea del coste computacional en modo de razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vorn-1.0-3B | 4,17B totales (3,15B no-embedding) | Hasta 48k en benchmarks de razonamiento | AIME 2026 70,0%; HumanEval+ 84,8%; BFCL-TR 82,8% | Apache-2.0 | GGUF en HF |
| Kivilcim-Bilge-9B-Instruct-TR | ~9B | No disponible | Mejor en turco enciclopedico (Belebele-TR, ARC-TR, PIQA-TR, GSM8K-TR 71,0% vs 62,6%); peor en codigo y mates (LiveCodeBench 9,1%) | No disponible | No disponible |
| Nanbeige4.3-3B (base) | ~3B | No disponible | Inferior en codigo y tool calling; mejor en trivia turca con presupuesto de pensamiento ilimitado | Apache-2.0 | HF |
| Qwen3.5-9B (referencia de tamano superior) | ~9B | No disponible | Mayor precision en programacion competitiva; requiere 5,5-6,5 GiB solo en Q4_K_M | No disponible | No disponible |

Vorn-1.0-3B se posiciona como alternativa de bajo consumo frente a modelos de 9B para tareas de codigo, matematicas y tool calling, sacrificando rendimiento en conocimiento enciclopedico en turco.

## Limitaciones y advertencias

- El modelo esta marcado como "uncensored" en su base: no ofrece alineacion de seguridad global por defecto y puede producir contenido sensible sin filtros, lo que exige capas de moderacion adicionales en produccion.
- Rendimiento inferior a modelos de 9B en conocimiento enciclopedico turco (literatura, historia, religion) y en comprension lectora en turco (Belebele-TR, ARC-TR, PIQA-TR).
- El contexto maximo no esta documentado de forma explicita; los 48k tokens corresponden a presupuestos de evaluacion, no necesariamente a la ventana de contexto soportada en produccion.
- Solo soporta turco e ingles; no hay capacidades multilingues mas alla de esos dos idiomas.
- Riesgo de alucinacion inherente a modelos de 3B, especialmente en tareas de conocimiento factual y razonamiento de multiples pasos sin modo de pensamiento activado.
- El modelo se distribuye solo en GGUF; no hay pesos BF16 publicados en el repo, lo que limita el ajuste fino posterior sin acceso al checkpoint original.
- IFBench OOD estricto queda en 28,0%, lo que indica fragilidad ante instrucciones fuera de distribucion.
- La licencia Apache-2.0 permite uso comercial, pero el caracter uncensored del base traslada la responsabilidad de moderacion al desplegador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/yusufefeerg/Vorn-1.0-3B
- Modelo base: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored
- Modelo original Nanbeige: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- README en turco: https://huggingface.co/yusufefeerg/Vorn-1.0-3B/blob/main/README.tr.md
- Ficheros GGUF: https://huggingface.co/yusufefeerg/Vorn-1.0-3B/tree/main
