# selimsidan/generate-then-judge-sql

## Resumen

`generate-then-judge-sql` es un conjunto de dos adaptadores LoRA (generador y verificador) sobre el modelo base Qwen2.5-Coder-7B-Instruct, orientados a la tarea de text-to-SQL sobre bases de datos SQLite. Lo desarrolla el usuario selimsidan como proyecto de fin de asignatura (CMPE 586) y ambos adaptadores se entrenaron exclusivamente con el conjunto de entrenamiento del benchmark BIRD.

El sistema funciona en dos fases: el generador produce múltiples consultas SQL candidatas para una pregunta dada (una greedy y dieciséis por muestreo, con y sin instrucción de eficiencia), todas se ejecutan sobre la base de datos con un límite de un segundo por consulta, y el verificador puntúa cada candidata observando la pregunta, la consulta y el resultado devuelto. Finalmente se agrupan las consultas por resultado obtenido y se selecciona la mejor puntuada del mejor grupo.

Es relevante porque demuestra una estrategia de "generar y juzgar" con recompensa por ejecución que mejora de forma medible la precisión de ejecución sobre el modelo base en BIRD, pasando de 53,9 % a 65,9 % en BIRD dev y de 47,8 % a 60,2 % en BIRD mini-dev, sin modificar los pesos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-Coder-7B-Instruct (transformer decoder-only) |
| Parametros totales | 7B en el modelo base; tamano de adaptadores no disponible (repo de 0,3 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no especificados; los adaptadores LoRA se aplican sobre el base en precision original o cuantizado |
| Idiomas soportados | no disponibles |
| Licencia | cc-by-sa-4.0 (adaptadores); modelo base Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El sistema se compone de dos adaptadores LoRA independientes sobre el mismo modelo base congelado, Qwen2.5-Coder-7B-Instruct (revision `c03e6d358207e414f1eca0bb1891e29f1db0e242`). El generador se entrena primero con ajuste supervisado y despues con aprendizaje por refuerzo usando una recompensa basada en la ejecucion correcta de la consulta. El verificador se entrena con las respuestas del propio generador y otras candidatas para las preguntas de entrenamiento de BIRD, ejecutando cada consulta sobre su base de datos.

En inferencia, el base se carga una sola vez y ambos adaptadores se aplican simultaneamente (por ejemplo, en vLLM con `enable_lora=True, max_loras=2`). El generador produce 17 consultas por pregunta (greedy mas 8 muestras con el prompt normal y 8 con un prompt que pide eficiencia, a temperatura 1), se deduplican, se ejecutan con timeout de 1 segundo, y el verificador asigna una probabilidad `p = sigmoid(logit("yes") - logit("no"))` al primer token de respuesta. Las consultas se agrupan por resultado devuelto y se elige la mejor puntuada del mejor grupo. Los prompts deben construirse exactamente como en el repositorio (`effsql.answer.System`).

## Capacidades

- Generacion de consultas SQL para SQLite a partir de lenguaje natural y esquema de base de datos.
- Generacion de multiples candidatas por pregunta (greedy y muestreo) con deduplicacion.
- Verificacion automatica de consultas candidatas usando el resultado de ejecucion como evidencia adicional.
- Seleccion de la consulta final mediante agrupacion por resultado y puntuacion del verificador.
- Soporte de pistas opcionales (hints) en el prompt del generador.
- Razonamiento en dos etapas (generar y juzgar) con recompensa por ejecucion.
- No dispone de capacidades de vision, audio ni tool calling generico; su uso esta acotado a text-to-SQL.

## Casos de uso

- Asistente de consultas sobre bases SQLite locales: el generador propone varias consultas y el verificador elige la que devuelve el resultado mas consistente, reduciendo errores de sintaxis y de logica.
- Analitica self-service en entornos con SQLite embebido: un usuario formula preguntas en lenguaje natural y el sistema devuelve la consulta ejecutada y su resultado.
- Validacion de consultas generadas por otros modelos: el verificador puede puntuar candidatas producidas externamente usando el resultado de ejecucion como senal.
- Evaluacion de pipelines text-to-SQL en investigacion: el flujo generar-ejecutar-verificar sirve como baseline reproducible sobre BIRD.
- Generacion de consultas eficientes: el prompt de eficiencia y el timeout de un segundo penalizan consultas lentas, util en entornos con presupuesto de ejecucion acotado.
- Prototipado academico y docencia: el repositorio incluye notebook de demo y codigo de entrenamiento y evaluacion reutilizable.
- Integracion en pipelines de analisis de datos: el sistema puede recibir esquema y pregunta y devolver una consulta lista para ejecutar sobre la base SQLite correspondiente.

## Benchmarks y rendimiento

Precision de ejecucion (%) segun la model card:

| Configuracion | Validation (579) | BIRD dev (1.534) | BIRD mini-dev (500) |
|---|---|---|---|
| Modelo base, zero-shot | 64,4 | 53,9 | 47,8 |
| Generador solo (greedy) | 73,4 | 60,3 | 55,4 |
| Generador + verificador | 76,9 | 65,9 | 60,2 |

La validacion corresponde a 579 preguntas de 4 bases de datos de entrenamiento de BIRD reservadas para validacion. BIRD dev y mini-dev (SQLite) se usaron solo para evaluacion.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; depende de la cuantizacion del modelo base de 7B (aproximadamente 14-16 GB en FP16/BF16 y 4-6 GB en cuantizaciones de 4 bits, estimacion general para un modelo de 7B).
- GPU recomendadas: no especificadas por el autor; el flujo usa vLLM con `enable_lora=True, max_loras=2`, lo que requiere GPU con soporte CUDA.
- Cabe en GPU consumer: no confirmado por el autor; un modelo de 7B cuantizado suele caber en RTX 3090/4090 (24 GB) y en GPUs de 16 GB con cuantizacion.
- Opciones de despliegue: vLLM con soporte LoRA multi-adaptador (`max_loras=2`), o carga del base con PEFT y aplicacion secuencial de los adaptadores; notebook de demo en el repositorio.
- Latencia y throughput: no disponibles; el flujo ejecuta hasta 17 consultas por pregunta con timeout de 1 segundo cada una.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento BIRD dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| generate-then-judge-sql (generador + verificador) | 7B base + 2 LoRA | no disponible | 65,9 % exec. acc. | cc-by-sa-4.0 (adaptadores) | Hugging Face + GitHub |
| Qwen2.5-Coder-7B-Instruct zero-shot | 7B | no disponible | 53,9 % exec. acc. | Apache 2.0 | Hugging Face |
| generate-then-judge-sql (generador solo) | 7B base + 1 LoRA | no disponible | 60,3 % exec. acc. | cc-by-sa-4.0 (adaptador) | Hugging Face + GitHub |
| Otras alternativas text-to-SQL | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado solo con BIRD train y SQLite; el rendimiento fuera de ese dominio o en otros motores SQL no esta validado.
- El verificador depende de ejecutar las consultas sobre la base de datos; sin acceso a la base o con resultados ambiguos su senal puede degradarse.
- El flujo exige construir los prompts exactamente como en el repositorio (`effsql.answer.System`); pequenas variaciones pueden alterar los resultados.
- La licencia cc-by-sa-4.0 de los adaptadores impone atribucion y compartir igual; el modelo base es Apache 2.0.
- Riesgo de alucinacion en consultas SQL: el verificador mitiga pero no elimina consultas incorrectas que devuelvan resultados plausibles.
- El limite de un segundo por consulta puede descartar consultas validas pero lentas en bases grandes.
- Proyecto academico (CMPE 586) con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Idiomas soportados no disponibles; el entrenamiento se realizo sobre BIRD, predominantemente en ingles.

## Enlaces

- Hugging Face: https://huggingface.co/selimsidan/generate-then-judge-sql
- Repositorio GitHub: https://github.com/selimsidan/generate-then-judge-sql
- Notebook de demo: https://github.com/selimsidan/generate-then-judge-sql/blob/main/notebooks/90_demo.ipynb
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- BIRD benchmark: https://bird-bench.github.io/
