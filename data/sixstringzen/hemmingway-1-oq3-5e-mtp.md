# sixstringzen/Hemmingway-1-oQ3.5e-mtp

## Resumen

Hemmingway-1 oQ3.5e con MTP es una cuantizacion de 3,5 bits del modelo Hemmingway-1, publicada por el usuario sixstringzen para su uso con MLX y oMLX sobre Apple Silicon. El modelo original lo desarrollo Altworld y esta orientado a escritura creativa y generacion de texto conversacional en ingles. Esta version concreta no es un modelo nuevo: es una conversion de pesos que preserva los tensores de prediccion multi-token (MTP) del modelo fuente y aplica una cuantizacion afin de precision mixta.

El artefacto ocupa 13,19 GiB y contiene 27.320.697.856 parametros distribuidos en tres shards de safetensors. La cuantizacion usa una base de 3 bits con grupo de 64 y sobrescrituras de mayor precision en tensores sensibles (8 tensores a 4 bits, 72 a 5 bits y 2 a 8 bits), incluyendo los embeddings y la cabeza de salida a 8 bits. El objetivo declarado es ofrecer una variante de bajo peso que quepa en maquinas Apple Silicon con memoria unificada limitada, manteniendo la fidelidad respecto al modelo BF16 de referencia.

Su relevancia es practica: permite ejecutar un modelo de unos 27.000 millones de parametros en entornos locales de Apple sin recurrir a GPUs dedicadas, a costa de una perdida de calidad medible. La model card incluye un informe de evaluacion A/B con tres jueces, en el que esta variante obtiene un 48,9 % de victorias frente a la referencia BF16, lo que la situa cerca de la paridad pero por debajo de ella.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, familia qwen3_5 (texto); el modelo fuente declara `qwen3_5_text` y el artefacto convertido usa `qwen3_5` |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ2e (2 bits), oQ3e (3 bits), oQ3.5e (3 bits con sobrescrituras), oQ4e (4 bits), oQ6e (6 bits), oQ8e (8 bits); esta build: base 3 bits, grupo 64, precision mixta 4-8 bits |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (no GGUF) |

## Arquitectura y entrenamiento

La arquitectura del modelo fuente es un transformer de la familia qwen3_5, con 27.320.697.856 parametros. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO; esa informacion queda remitida a la model card del modelo original de Altworld, que no forma parte de la informacion disponible. Lo que si se documenta es la presencia de tensores de prediccion multi-token (MTP), una tecnica de decodificacion especulativa que permite predecir varios tokens por paso y acelerar la generacion; esta conversion preserva 29 tensores MTP.

La innovacion tecnica de esta build es el metodo de cuantizacion oQe, que usa la importancia de activaciones (imatrix) para asignar mayor precision a los tensores mas sensibles. Se aplico con oMLX 0.7.0.dev2, grupo de 64, dtype no cuantizado bfloat16 y un dataset de calibracion llamado `oqe_code_multilingual` con 128 muestras de 512 tokens y 504 entradas de imatrix. El informe registra cero desajustes de forma matricial y ningun shard de pesos ausente. La verificacion estructural del 20 de septiembre de 2026 confirma tres shards, 1.876 tensores indexados y 29 tensores MTP, pero no se ha registrado una prueba de generacion (smoke test) para esta cuantizacion concreta.

## Capacidades

- Generacion de texto y escritura creativa: es el uso principal declarado, con enfasis en prosa y texto conversacional en ingles.
- Generacion conversacional multi-turno.
- Prediccion multi-token (MTP) para acelerar la decodificacion en tiempo de inferencia.
- Modo de razonamiento visible controlable: la model card indica que se puede poner `enable_thinking` a `false` para obtener prosa directa sin planificacion visible (etiquetas think).
- Capacidades de codigo: el dataset de calibracion es multilingue de codigo, aunque no se documenta el rendimiento del modelo en tareas de programacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Vision o audio: no disponible.

## Casos de uso

- Escritura creativa asistida en local: redaccion de relatos, dialogos y borradores de ficcion en ingles sobre un Mac con Apple Silicon, aprovechando que el modelo esta orientado explicitamente a creative-writing y que la cuantizacion de 13,19 GiB cabe en memoria unificada de 16-24 GB.
- Prototipado de aplicaciones de texto sin GPU dedicada: desarrolladores que quieran integrar un modelo de ~27.000 millones de parametros en una app de escritorio MLX y validar prompts y flujos antes de pasar a un despliegue en servidor con el modelo BF16.
- Generacion de texto conversacional en herramientas de escritura: asistentes de parafraseo, continuacion de texto y reescritura de parrafos en ingles, con la opcion de desactivar el modo de razonamiento para reducir latencia y evitar planificacion visible.
- Evaluacion comparativa de cuantizaciones: investigadores que quieran reproducir o ampliar el estudio A/B incluido en la model card, comparando esta variante con oQ2e, oQ4e u oQ8e sobre el mismo conjunto de prompts.
- Experimentacion con decodificacion especulativa: estudio del impacto de los tensores MTP preservados en el throughput de generacion dentro de oMLX, dado que esta build mantiene los 29 tensores MTP del modelo fuente.
- Demos y entornos de investigacion con memoria limitada: ejecucion de un modelo de gran tamano en portatiles Apple para pruebas de calidad de prosa, aceptando la perdida de fidelidad medida frente a BF16.

## Benchmarks y rendimiento

La model card incluye una evaluacion de calidad A/B frente a la referencia BF16 local, con 15 prompts, tres lineas de jueces (Claude, Gemini y Grok) y orden de respuestas intercambiado, lo que produce 90 valoraciones por cuantizacion. Los jueces puntuaron adherencia a instrucciones, ajuste a la tarea, claridad y control, y criterio de escritura en una escala de 0 a 4. Los resultados publicados para esta build son parciales en la informacion disponible:

| Condicion | Victorias | Derrotas | Empates | Valoraciones | % victorias | % derrotas | % empates |
|---|---:|---:|---:|---:|---:|---:|---:|
| oQ2e | 31 | 58 | 1 | 90 | 34,4 | 64,4 | 1,1 |
| oQ3.5e | 44 | 42 | 4 | 90 | 48,9 (segun el texto de la model card) | no disponible en el extracto | no disponible en el extracto |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La propia model card advierte que el estudio no incluye intervalos de confianza ni afirmaciones de significacion estadistica, y que las valoraciones describen una unica salida congelada por condicion y prompt, no muestras independientes de generacion.

## Requisitos de hardware

- VRAM/memoria estimada: 13,19 GiB para esta build oQ3.5e; el conjunto de cuantizaciones va de 10,14 GiB (oQ2e) a 27,10 GiB (oQ8e).
- Entorno objetivo: Apple Silicon con memoria unificada; la libreria es MLX y el runtime recomendado es oMLX.
- Cabe en consumer hardware: si, en Macs con 16 GB o mas de memoria unificada para esta build; las variantes oQ6e y oQ8e requieren 24-32 GB o mas.
- GPU recomendadas: no disponible para CUDA; el artefacto es MLX safetensors y no GGUF, por lo que no es directamente compatible con llama.cpp, vLLM u Ollama.
- Opciones de despliegue: oMLX 0.7.0.dev2 (probado); otros runtimes MLX o versiones anteriores de oMLX no estan verificados.
- Latencia y throughput: no disponibles; no se ha registrado una prueba de generacion para esta cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Hemmingway-1 oQ3.5e (esta build) | 27.320.697.856 | no disponible | MLX safetensors | apache-2.0 | 13,19 GiB; 48,9 % de victorias frente a BF16 en el estudio A/B |
| Hemmingway-1 oQ2e | mismo modelo fuente | no disponible | MLX safetensors | apache-2.0 | 10,14 GiB; 34,4 % de victorias frente a BF16 |
| Hemmingway-1 oQ4e | mismo modelo fuente | no disponible | MLX safetensors | apache-2.0 | 15,21 GiB; resultados no incluidos en el extracto |
| Hemmingway-1 oQ8e | mismo modelo fuente | no disponible | MLX safetensors | apache-2.0 | 27,10 GiB; maxima fidelidad de la serie |
| Hemmingway-1 BF16 (Altworld) | mismo modelo fuente | no disponible | safetensors | apache-2.0 | Referencia de calidad del estudio A/B |

No se dispone de datos para comparar con modelos de otras familias de tamano similar; no disponible.

## Limitaciones y advertencias

- Perdida de calidad medible: la propia model card situa esta build en un 48,9 % de victorias frente al BF16, es decir, ligeramente por debajo de la paridad; no se establece equivalencia de calidad con el modelo fuente.
- Sin prueba de generacion registrada: la verificacion es solo estructural (shards, tensores, indices) y no demuestra que el artefacto genere texto correctamente.
- Compatibilidad restringida: solo MLX safetensors, no GGUF; no verificado con otros runtimes MLX ni con versiones anteriores de oMLX.
- Idioma: solo ingles; no se documenta soporte multilingue.
- Contexto: la longitud de contexto no esta disponible en la informacion proporcionada.
- Alucinacion y sesgos: no se documentan analisis especificos; al ser un modelo orientado a escritura creativa, no debe usarse como fuente de hechos sin verificacion.
- Tool calling y agentes: no se documenta soporte, por lo que no es adecuado para pipelines de agentes sin validacion previa.
- Licencia: apache-2.0, lo que permite uso comercial, pero conviene revisar la licencia y las condiciones del modelo fuente de Altworld por si anaden restricciones.
- Estudio de calidad con limitaciones metodologicas: sin intervalos de confianza, con una sola salida congelada por condicion y prompt, y con correcciones posteriores en el analisis (revision 2 del 22 de septiembre de 2026).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sixstringzen/Hemmingway-1-oQ3.5e-mtp
- Modelo base: https://huggingface.co/Altworld/Hemmingway-1
- Coleccion de cuantizaciones: https://huggingface.co/collections/sixstringzen/hemmingway-1-omlx-oqe-quantizations-apple-silicon-evidence-6ab06103552bc3c7e9ad8afa
- Build oQ2e: https://huggingface.co/sixstringzen/Hemmingway-1-oQ2e-mtp
- Build oQ3e: https://huggingface.co/sixstringzen/Hemmingway-1-oQ3e-mtp
- Build oQ4e: https://huggingface.co/sixstringzen/Hemmingway-1-oQ4e-mtp
- Build oQ6e: https://huggingface.co/sixstringzen/Hemmingway-1-oQ6e-mtp
- Build oQ8e: https://huggingface.co/sixstringzen/Hemmingway-1-oQ8e-mtp
- Informe de imatrix: https://huggingface.co/sixstringzen/Hemmingway-1-oQ3.5e-mtp/blob/main/oq_imatrix_report.json
- Dataset de benchmark: https://huggingface.co/datasets/sixstringzen/hemmingway-1-omlx-quantization-benchmark-v1
- Registro de correccion del benchmark: https://huggingface.co/datasets/sixstringzen/hemmingway-1-omlx-quantization-benchmark-v1/blob/main/CORRECTION.md
- Repositorio oMLX: https://github.com/jundot/omlx
