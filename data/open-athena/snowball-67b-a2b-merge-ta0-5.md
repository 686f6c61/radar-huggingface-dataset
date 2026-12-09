# open-athena/Snowball-67B-A2B-Merge-TA0.5

## Resumen

Snowball-67B-A2B-Merge-TA0.5 es un modelo de lenguaje de tipo mezcla de expertos (MoE) con 67.078.882.816 parametros totales y 2.000 millones de parametros activos por token, publicado por open-athena. No es el resultado de un entrenamiento adicional, sino de una fusion aritmetica de pesos (task arithmetic) entre el modelo estudiante B y dos expertos derivados del mismo, con coeficientes a = b = 0.5. La operacion se realizo en CPU en 33 minutos con las herramientas de weight merging del proyecto Marin (PR #9974), usando B como ancla.

El modelo parte de open-athena/Snowball-67B-A2B-10T-Mixed-RLVR-Sync-Step92 (commit fdc3c3c5), un estudiante destilado en el marco del experimento Snowball, y conserva sin cambios su tokenizer y su chat template. La receta aplicada es B + 0.5·(E − B) + 0.5·(E₂ − B), donde E y E₂ son los dos expertos donantes. El autor descarta publicar la version de intensidad completa (a = b = 1.0) porque degradaba gravemente el rendimiento (GSM8K 50,0 y GPQA-D 30,0).

Su relevancia es doble: por un lado, demuestra que la aritmetica de tareas sobre checkpoints MoE de gran escala puede ejecutarse en CPU con un coste minimo; por otro, publica una evaluacion con evaluador congelado (Evalchemy, commit ae362881) sobre vLLM en 8 GPU H100, con contexto de 32.768 tokens y modo thinking activado, lo que facilita la reproducibilidad. La licencia es Apache 2.0 y el repositorio ocupa 134,2 GB en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, tag `grug_moe`; fusion por aritmetica de tareas, sin entrenamiento |
| Parametros totales | 67.078.882.816 (67,08 B) |
| Parametros activos | 2 B (denominacion A2B del checkpoint base) |
| Longitud de contexto | 32.768 tokens (configuracion de evaluacion) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards), con `config.json`, `generation_config.json`, tokenizer y `chat_template.jinja` |

## Arquitectura y entrenamiento

El checkpoint es una mezcla de expertos con 67,08 B de parametros totales y 2 B activos, heredada del estudiante B del experimento Snowball (open-athena/Snowball-67B-A2B-10T-Mixed-RLVR-Sync-Step92). El tag `grug_moe` y la referencia al marco Marin indican una implementacion MoE propia del ecosistema Marin, no una arquitectura estandar de transformer denso. El modelo no ha recibido entrenamiento adicional en esta publicacion: los pesos son el resultado de una operacion de aritmetica de tareas aplicada capa por capa sobre tres checkpoints.

La receta concreta es B + 0.5·(E − B) + 0.5·(E₂ − B), con B como ancla y E y E₂ como donantes. La fusion se ejecuto unicamente en CPU (33 minutos) mediante las herramientas de weight merging del PR #9974 de Marin, en la rama a431b8ce, sobre infraestructura Iris en CoreWeave (cw-rno2a). Un detalle tecnico relevante es que el sesgo de consulta del router se conserva en float32 de B, ya que los donantes lo exportan en bfloat16 con valores identicos. El tokenizer y la plantilla de chat son los de B, sin modificaciones. Los pesos se exportaron en formato Hugging Face y se subieron sin alteraciones; el origen en S3 se elimino el 2026-10-17 y la integridad se verifico por sha256 contra el commit 07001c33.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con etiquetas think habilitadas durante la evaluacion.
- Razonamiento matematico de varios pasos: GSM8K 93,9 y MATH500 92,0 en el evaluador congelado.
- Generacion y evaluacion de codigo: CruxEval 76,5 (y 67,6 en la variante secundaria reportada).
- Conocimiento general y de nivel avanzado: MMLU-Pro subset 63,2, con 61,6 en el conjunto held-out.
- Razonamiento cientifico de posgrado: GPQA-D 47,1.
- Seguimiento de instrucciones estricto: IFEval instruction-strict 79,0.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card no detalla cobertura de idiomas.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Razonamiento matematico asistido: el modelo resuelve problemas de varios pasos con un 93,9 en GSM8K y un 92,0 en MATH500, por lo que encaja en herramientas de tutoria o verificacion de ejercicios donde se exige exactitud aritmetica y no solo texto plausible.
- Generacion de codigo en pipelines de evaluacion: con 76,5 en CruxEval, puede emplearse como generador de soluciones en entornos de ejecucion de pruebas unitarias, integrado en flujos de CI que validen cada respuesta contra tests.
- Evaluacion comparativa de tecnicas de fusion de modelos: al publicar la receta exacta, los coeficientes y el evaluador congelado, sirve como referencia reproducible para investigar aritmetica de tareas en MoE de gran escala.
- Investigacion sobre destilacion y expertos: el checkpoint base es un estudiante destilado con RLVR; este merge permite estudiar como se combinan las capacidades de dos expertos sobre un estudiante comun sin reentrenar.
- Razonamiento cientifico de nivel avanzado: con 47,1 en GPQA-D, es util en entornos de apoyo a la investigacion donde se requiere filtrar respuestas de fisica, quimica o biologia de posgrado, siempre con revision humana.
- Asistentes con contexto medio: la ventana de 32.768 tokens permite gestionar conversaciones multi-turno o documentos de decenas de paginas en tareas de resumen y extraccion, aunque sin garantias de cobertura multilingue.
- Seguimiento de instrucciones en produccion controlada: el 79,0 en IFEval instruction-strict lo hace apto para tareas de transformacion de texto con formato estricto, como extraccion estructurada o reescritura con restricciones.

## Benchmarks y rendimiento

Evaluador congelado Evalchemy (commit ae362881), vLLM sobre 8 GPU H100, contexto de 32.768 tokens, limite de generacion de 30.720 tokens, thinking activado, muestreo sin semilla a temperatura 1.0.

| Benchmark | Resultado |
|---|---|
| CruxEval | 76,5 / 67,6 |
| MMLU-Pro (subset) | 63,2 |
| MMLU-Pro (held-out) | 61,6 |
| GSM8K | 93,9 |
| MATH500 | 92,0 |
| GPQA-D | 47,1 |
| IFEval (instruction-strict) | 79,0 |

La variante de intensidad completa (a = b = 1.0) no se publica por regresion severa: GSM8K 50,0 y GPQA-D 30,0. No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Los pesos en safetensors suman 134,2 GB, lo que exige al menos esa capacidad en bf16/fp16; con cuantizacion a 8 bits se reduciria a unos 67 GB y a 4 bits a unos 34 GB, aunque el autor no publica recetas de cuantizacion.
- GPU recomendadas: la evaluacion se realizo en 8 GPU H100 con vLLM, lo que sugiere un despliegue multi-GPU para el checkpoint completo.
- Cabe en GPU de consumo: no disponible con certeza; un MoE de 67 B totales con 2 B activos podria ser viable en configuraciones de 24-48 GB si se cuantiza, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: vLLM es la via validada por el autor. llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles. Solo se documenta el coste de la fusion (33 minutos en CPU), no el de inferencia.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El unico punto de referencia interno es el checkpoint base open-athena/Snowball-67B-A2B-10T-Mixed-RLVR-Sync-Step92, del que este merge deriva, y la variante descartada a = b = 1.0.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia |
|---|---|---|---|---|
| Snowball-67B-A2B-Merge-TA0.5 | 67,08 B | 2 B | 32.768 | Apache 2.0 |
| Snowball-67B-A2B-10T-Mixed-RLVR-Sync-Step92 (base) | 67,08 B | 2 B | no disponible | Apache 2.0 |
| Merge TA a = b = 1.0 (no publicado) | 67,08 B | 2 B | 32.768 | no disponible |

## Limitaciones y advertencias

- No es un modelo entrenado: es una fusion aritmetica de pesos, por lo que sus capacidades dependen enteramente de la calidad y compatibilidad de los tres checkpoints de origen.
- La receta de intensidad completa (a = b = 1.0) degrada el rendimiento de forma severa (GSM8K 50,0, GPQA-D 30,0); los coeficientes 0.5 son un compromiso, no un optimo demostrado.
- Los resultados se obtuvieron con muestreo sin semilla a temperatura 1.0, lo que introduce variabilidad entre ejecuciones y complica la reproduccion exacta.
- Riesgo de alucinacion: no se documenta ninguna mitigacion especifica; los benchmarks de conocimiento (MMLU-Pro 63,2, GPQA-D 47,1) indican margen de error considerable en dominios especializados.
- Cobertura de idiomas no documentada: no hay garantias de calidad fuera del ingles, idioma en que se evaluan los benchmarks.
- Ausencia de datos sobre tool calling, agentes y cuantizacion: no se recomienda asumir estas capacidades en produccion sin validacion previa.
- Licencia Apache 2.0 permite uso comercial, pero la model card incluye una clausula de uso etico y legal responsable que conviene revisar.
- El checkpoint base es un paso intermedio (Step92) de un experimento de destilacion; su robustez fuera de los benchmarks evaluados no esta caracterizada.
- El origen en S3 fue eliminado; la unica copia verificada es la del repositorio de Hugging Face, con integridad comprobada por sha256.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-athena/Snowball-67B-A2B-Merge-TA0.5
- Modelo base: https://huggingface.co/open-athena/Snowball-67B-A2B-10T-Mixed-RLVR-Sync-Step92/tree/fdc3c3c5fff489d3fb04dcbc2387c179b1bf3fab
- Issue del experimento en Marin: https://github.com/marin-community/marin/issues/9984
- Informe del experimento (comentario): https://github.com/marin-community/marin/issues/9984#issuecomment-6144923850
- Evaluador Evalchemy (commit): https://github.com/marin-community/evalchemy/commit/ae362881cf53f869a6ad52c8a59fa17343c0b5f8
