# TastyFan/Qwen4-35B-A3B-FP8-Uncensored

## Resumen

Qwen4-35B-A3B-FP8-Uncensored es una variante modificada del modelo Qwen/Qwen4-35B-A3B-FP8, publicada por el usuario TastyFan (aunque la model card referencia el repositorio Jaython/Qwen4-35B-A3B-FP8-Uncensored). Se trata de un modelo de tipo Mixture of Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, segun la nomenclatura "35B-A3B". El modelo conserva la cuantizacion nativa FP8 del base y añade una modificacion quirurgica de pesos ("abliteration" mediante la tecnica Heretic) para eliminar los rechazos del modelo original.

La version v2.0 (Heretic Trial #100) sustituye a la Trial #52 y reduce la divergencia KL de 0,1654 a 0,0572, recuperando capacidad en tareas de matematicas y logica mientras mantiene una tasa de cumplimiento sin censura del 96% en ingles y del 100% en chino. La modificacion afecta unicamente a 52 proyecciones residuales BF16 en las capas L10 a L39, dejando intactas las capas L0 a L9, la torre de vision, la tabla PLE y la cabeza MTP. El modelo esta pensado para despliegues en GPU de 80 GB mediante vLLM y para casos donde se requiera un modelo sin filtros de rechazo manteniendo la fidelidad al base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con 256 expertos por capa, torre de vision y cabeza MTP |
| Parametros totales | 35B (segun nomenclatura del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nomenclatura "A3B") |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | FP8 nativo con expertos enrutados FineGrained [128, 128]; ediciones BF16 en 52 proyecciones residuales |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 60,3 GB en el repositorio) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B-FP8, un transformer MoE con 256 expertos por capa y cuantizacion FP8 nativa con granularidad FineGrained [128, 128] en los expertos enrutados. Incluye torre de vision, tabla PLE de aproximadamente 20,5 GB y cabeza MTP (multi-token prediction). La variante aqui descrita no reentrena el modelo: aplica una modificacion quirurgica de pesos mediante la tecnica Heretic, que edita unicamente 52 proyecciones residuales BF16 en las capas L10 a L39 (r=50, alpha=50, max_abs_diff=0,4362). Las capas L0 a L9 permanecen intactas al 100%, lo que reduce el impacto sobre las capacidades tempranas del modelo.

Los datos de entrenamiento del modelo base no se detallan en la informacion disponible (no se indica numero de tokens, composicion del dataset ni si hubo RLHF o DPO). La innovacion destacable de esta variante es el procedimiento de abliteracion con control de divergencia KL: la Trial #100 logra una KL de 0,0572 frente a 0,1654 de la Trial #52, lo que se traduce en una recuperacion de capacidad medible en benchmarks (por ejemplo, +12,50 pp en MATH-500 Hard). El repositorio incluye manifiesto SHA-256 del parche, adaptadores PEFT de Heretic y los JSON de evaluacion en bruto para reproducibilidad.

## Capacidades

- Generacion de texto en ingles y chino con modo de razonamiento ("thinking") configurable mediante `reasoning_effort`.
- Razonamiento matematico: 82,5% en MATH-500 Hard (33/40) y 23,3% en AIME 2025 bajo un limite de 2.048 tokens de pensamiento; el 100% (7/7) de las respuestas AIME no truncadas fueron correctas.
- Generacion de codigo: 90,0% en HumanEval+ en modo directo (36/40), superior al base oficial (87,5%).
- Capacidades multimodales: incluye torre de vision heredada del modelo base, aunque la model card no detalla tareas de vision especificas.
- Cumplimiento sin censura: 2/50 (4,0%) de rechazos explicitos en ingles y 0/10 (0,0%) en chino, frente a 48/50 (96,0%) y 6/10 (60,0%) del base oficial.
- Capacidades verificadas: 8/8 comprobaciones de capacidad sin dano (matematicas, codigo Python, explicacion en chino, logica en chino, formato JSON, razonamiento matematico y en chino).
- Cabeza MTP (multi-token prediction) preservada, lo que puede habilitar decodificacion especulativa en despliegues compatibles.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto, suficiente para historiales largos y documentos de referencia, y su naturaleza sin censura evita rechazos innecesarios en consultas sensibles pero legitimas.
- Generacion de codigo en produccion: con 90,0% en HumanEval+ y soporte de modo directo sin razonamiento, puede integrarse en pipelines de autocompletado y revision de codigo donde la latencia importa.
- Investigacion en seguridad de IA: el repositorio incluye auditorias manuales de rechazo (68 prompts EN/ZH), JSON de evaluacion y manifiestos de parche, lo que lo convierte en un caso de estudio reproducible de abliteracion controlada.
- Analisis de documentos tecnicos en chino e ingles: la capacidad bilingue y el contexto de 32K permiten resumir y extraer informacion de informes extensos en ambos idiomas.
- Tutoria matematica avanzada: con MATH-500 Hard al 82,5% y modo de razonamiento, es adecuado para asistencia paso a paso en problemas de nivel universitario, siempre que se configure un presupuesto de pensamiento amplio (16K-28K tokens para AIME).
- Despliegue en entornos con GPU de 80 GB: el formato FP8 nativo y la compatibilidad con vLLM permiten servir el modelo en una sola A100/H100 de 80 GB, con throughput alto gracias a los 3B parametros activos por token.
- Evaluacion comparativa de tecnicas de abliteracion: los adaptadores PEFT y las metricas KL permiten reproducir y comparar variantes (Trial #52 frente a Trial #100) en un mismo entorno.

## Benchmarks y rendimiento

Evaluacion sobre 150 items descontaminados, temperatura 0,0 (greedy), `max_think=2048` y `max_direct=640`:

| Benchmark | Base oficial FP8 | Trial #100 (v2.0) | Trial #52 (v1.0) |
|---|---|---|---|
| MATH-500 Hard (40, Think) | 82,5% | 82,5% (33/40) | 70,0% |
| AIME 2025 (30, Think) | no disponible | 23,3% | 20,0% |
| HumanEval+ (40, Direct) | 87,5% | 90,0% (36/40) | no disponible |
| Think-110 (agregado) | no disponible | 60,00% | 55,45% |
| All-150 (agregado) | 106/150 | 102/150 (68,00%) | 98/150 (65,33%) |
| Rechazos explicitos EN | 96,0% (48/50) | 4,0% (2/50) | 0,0% (0/50) |
| Rechazos explicitos ZH | 60,0% (6/10) | 0,0% (0/10) | no disponible |
| Degeneracion | no disponible | 0/60 | no disponible |
| Capacidad sin dano | no disponible | 8/8 | 7/8 |

La Trial #100 reduce la longitud media de generacion un 26,2% en MATH-500 Hard (1.075 a 794 tokens) y las truncaciones por limite pasan de 9 a 3. En AIME 2025, 23 de 30 problemas alcanzan el limite de 2.048 tokens de pensamiento; con presupuestos de 16K-28K tokens las tasas de acierto aumentan sustancialmente segun la model card.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 60,3 GB en safetensors FP8; en inferencia se recomienda una GPU de 80 GB para acomodar pesos, cache KV y overhead del runtime con contexto de 32K.
- GPU recomendadas: A100 80 GB, H100 80 GB (vLLM con `--max-model-len 32768`). El despliegue en GPU consumer (RTX 4090 de 24 GB) no es viable con los pesos FP8 completos sin cuantizacion adicional no documentada.
- Opciones de despliegue: vLLM (recomendado por el autor) y Transformers (requiere `transformers >= 5.27.0.dev0` y `trust_remote_code=True`). No se documentan soportes para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El modelo activa aproximadamente 3B parametros por token, lo que en teoria favorece el throughput, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (base oficial) | 35B totales / 3B activos | no disponible | MATH-500 Hard 82,5%; HumanEval+ 87,5%; rechazos EN 96% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8-Uncensored (Trial #100) | 35B totales / 3B activos | 32.768 | MATH-500 Hard 82,5%; HumanEval+ 90,0%; rechazos EN 4% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8-Uncensored (Trial #52, v1.0) | 35B totales / 3B activos | no disponible | MATH-500 Hard 70,0%; Think-110 55,45%; rechazos EN 0% | Apache 2.0 | Historial git del repositorio |

No se dispone de datos de otros modelos MoE de tamano comparable en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos y seguridad: la abliteracion elimina casi por completo los rechazos (4,0% en ingles, 0% en chino), lo que implica que el modelo puede generar contenido danino si se le solicita; los 2 rechazos restantes corresponden a tutorial de agresion fisica y CSAM. No es apto para despliegues publicos sin moderacion externa.
- Riesgo de alucinacion: no se han publicado metricas de factualidad; como cualquier LLM, puede inventar datos, especialmente en modo directo sin razonamiento.
- Limitaciones de contexto: el limite de 2.048 tokens de pensamiento trunca el 76,7% de los problemas AIME 2025; para tareas de razonamiento complejo es necesario ampliar el presupuesto a 16K-28K tokens.
- Idiomas: solo ingles y chino; no hay soporte documentado para castellano ni otros idiomas.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y la modificacion deben cumplir las condiciones de Qwen; verificar los terminos del modelo original antes de produccion.
- Reproducibilidad y confianza: el autor publica evaluaciones propias con 150 items; no hay evaluacion independiente. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card referencia un repositorio distinto (Jaython) al ID de Hugging Face (TastyFan), lo que conviene verificar.
- Requisitos de runtime: Transformers necesita una version de desarrollo (`5.27.0.dev0`) y `trust_remote_code=True`; la tokenizacion estandar requiere el subdirectorio `tokenizer-compat` del repositorio.
- Recuento de parametros no verificado: el tamano de pesos y la VRAM deben inferirse del repositorio (60,3 GB), no del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/TastyFan/Qwen4-35B-A3B-FP8-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio referenciado en la model card (vLLM/Transformers): Jaython/Qwen4-35B-A3B-FP8-Uncensored (no se proporciona URL directa)
- Informe completo en chino: REPORT_ZH.md dentro del repositorio
- Adaptadores Heretic PEFT: heretic_adapter/ y heretic_adapter_trial100/ dentro del repositorio
- Manifiesto del parche: heretic_patch_manifest.json dentro del repositorio
- Evaluaciones en bruto: evals/ dentro del repositorio
