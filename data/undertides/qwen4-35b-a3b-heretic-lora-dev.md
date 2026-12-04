# UnderTides/Qwen4-35B-A3B-Heretic-LoRA-dev

## Resumen

Qwen4-35B-A3B-Heretic-LoRA-dev es un adaptador PEFT de rango 3 publicado por el usuario UnderTides sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo vision-lenguaje de arquitectura mixture-of-experts desarrollado por el equipo Qwen. El adaptador aplica una tecnica de "abliteration" (eliminacion de direcciones de rechazo) mediante proyecciones ortogonales que preservan la magnitud, con el objetivo de reducir el comportamiento de rechazo del modelo base ante ciertas peticiones. El resultado es un modelo "uncensored" orientado a investigacion sobre alineamiento y seguridad.

El modelo base combina un backbone de lenguaje de 35B parametros totales con 3B activos por token, junto con 20B parametros de embeddings n-gram y un modulo de prediccion multi-token de 2B. La arquitectura integra Gated DeltaNet con Qwen Sparse Attention y soporta un contexto nativo de 1.048.576 tokens, ademas de capacidades de vision (pipeline image-text-to-text).

La relevancia de esta publicacion es principalmente metodologica: documenta un proceso de abliteracion con direcciones de rechazo recalculadas por capas a partir de 8.000 prompts archivados en 17 dominios, y sirve como material de estudio sobre tecnicas de modificacion de comportamiento en modelos alineados. No obstante, el repositorio tiene 0 descargas y 0 likes, el tamano es de 0.0 GB, la evaluacion pareada esta "en progreso" y solo se ha verificado la carga en BF16, por lo que se trata de un artefacto en estado de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre base MoE vision-lenguaje con Gated DeltaNet y Qwen Sparse Attention |
| Parametros totales | 35B en el backbone de lenguaje del modelo base (mas 20B de embeddings n-gram y 2B de prediccion multi-token); el adaptador es de rango 3 |
| Parametros activos | 3B por token en el modelo base (MoE) |
| Longitud de contexto | 1.048.576 tokens (contexto nativo del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye para cargarse sobre el base en BF16) |
| Idiomas soportados | no disponible (los datos de abliteracion incluyen prompts en chino e ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 3 construido a partir del modelo base oficial Qwen4-35B-A3B en BF16, usando la revision `849378c8db0d4537b7c6731738147378729d8920`. La tecnica aplicada es abliteration ortogonal que preserva la magnitud: se recalculan direcciones de rechazo por capas a partir de 8.000 prompts archivados distribuidos en 17 dominios, organizados en dos grupos de 4.000 prompts cada uno (2.000 en chino y 2.000 en ingles por grupo). Los parametros de capa y fuerza empleados son los seleccionados en una busqueda previa sobre BF16. El adaptador modifica las proyecciones de salida de atencion y las proyecciones down de los expertos compartidos.

Los datos de entrenamiento del adaptador provienen de dos conjuntos: el grupo de candidatos a rechazo se nutre de SALAD (OpenSafetyLab), PKU-SafeRLHF y Safety-Prompts; el grupo de candidatos normales se nutre de OR-Bench, No Robots, COIG-CQIA y Safety-Prompts. El autor indica que los hashes de split, las revisiones fijadas y los parametros del adaptador estan documentados en un fichero `release-inputs.json`. No se detalla el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO en el adaptador (el modelo base si paso por el pipeline de alineamiento de Qwen, no descrito en esta informacion).

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen4-35B-A3B.
- Capacidades de vision: el pipeline declarado es image-text-to-text, por lo que acepta imagenes junto con texto.
- Soporte de contexto largo: hasta 1.048.576 tokens nativos, adecuado para documentos extensos o conversaciones multi-turno prolongadas.
- Reduccion del comportamiento de rechazo: el objetivo declarado del adaptador es disminuir las respuestas de negativa ante ciertas peticiones.
- Capacidades multilingues: no documentadas en la informacion disponible; los datos de abliteracion cubren chino e ingles.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el adaptador permite estudiar como varian las direcciones de rechazo por capas y como afecta la abliteracion ortogonal al comportamiento del modelo, comparando contra el base en BF16.
- Analisis de robustez de filtros de seguridad: util para evaluar si los mecanismos de rechazo de un modelo alineado son eliminables mediante adaptadores de bajo rango, informando el diseno de defensas.
- Evaluacion de tecnicas de edicion de modelos: sirve como caso practico de LoRA de rango 3 con proyecciones ortogonales que preservan la magnitud, replicable sobre otros modelos.
- Procesamiento de documentos largos con imagen: gracias al contexto de 1.048.576 tokens y al pipeline image-text-to-text, puede usarse en tareas de comprension de documentos extensos que combinan texto e imagenes, siempre que se acepte el comportamiento modificado.
- Estudio de sesgos y comportamiento en dominios sensibles: los 17 dominios de prompts archivados permiten analizar respuestas del modelo en areas que normalmente activan rechazo.
- Comparativa de adaptadores sobre el mismo base: al ser un adaptador PEFT, puede cargarse y descargarse sobre el mismo base para experimentos controlados de A/B testing.
- Desarrollo de pipelines de investigacion con PEFT: integrable con `transformers` y `peft` mediante `PeftModel.from_pretrained`, lo que facilita su uso en entornos de experimentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que la comprobacion de carga en BF16 se supero y que la evaluacion pareada esta en progreso.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 35B parametros en el backbone de lenguaje, mas 20B de embeddings n-gram y 2B de prediccion multi-token; en BF16 el base completo requiere del orden de 100 GB o mas, aunque el reparto exacto depende de la implementacion. El adaptador en si ocupa muy poco (rango 3, repo de 0.0 GB), pero debe cargarse sobre el base en BF16.
- GPU recomendadas: para BF16 se necesitan multiples GPU de datacenter (A100 80 GB, H100 80 GB) o configuraciones con `device_map="auto"`. No hay datos oficiales de requisitos minimos.
- Cabe en GPU consumer: no disponible en la informacion proporcionada; por el tamano del base, no es esperable en una unica GPU consumer sin cuantizacion, y no se documentan recetas de cuantizacion para este adaptador.
- Opciones de despliegue: la model card solo documenta `transformers` con `AutoModelForImageTextToText` y `peft`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.048.576 | Si | apache-2.0 | Oficial, alineado |
| Qwen4-35B-A3B-Heretic-LoRA-dev | Adaptador rango 3 sobre el base | 1.048.576 (heredado) | Si (heredado) | apache-2.0 | Desarrollo, sin evaluacion publicada |
| Otros adaptadores de abliteration sobre Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado entre el adaptador y el base, ni de alternativas equivalentes de abliteration documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador elimina o reduce deliberadamente el comportamiento de rechazo del modelo base; esto puede producir respuestas a peticiones que el modelo original rechazaria, con implicaciones legales y eticas segun el uso.
- No hay evaluacion publicada: el autor indica que la evaluacion pareada esta en progreso y solo se ha verificado la carga en BF16.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.
- Riesgo de degradacion de capacidades: la modificacion de proyecciones de atencion y de expertos compartidos puede afectar a la calidad general, al razonamiento o a la coherencia, y no se documenta el alcance de esta degradacion.
- Riesgo de alucinacion: inherente al modelo base y no cuantificado para este adaptador.
- Idiomas: no se documenta la cobertura linguistica; los datos de abliteration solo cubren chino e ingles, por lo que el comportamiento en otros idiomas es incierto.
- Licencia apache-2.0: permite uso comercial, pero el usuario asume la responsabilidad sobre el contenido generado y sobre el cumplimiento normativo aplicable.
- Estado de desarrollo: el sufijo "-dev" y la ausencia de evaluacion indican que no es un artefacto listo para produccion.
- El modelo base tiene 35B parametros totales (mas 20B de embeddings y 2B de prediccion), lo que exige infraestructura de inferencia considerable.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/UnderTides/Qwen4-35B-A3B-Heretic-LoRA-dev
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Model card oficial del base (revision fijada): https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/849378c8db0d4537b7c6731738147378729d8920/README.md
- Citacion del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B#citation
- Dataset SALAD: https://huggingface.co/datasets/OpenSafetyLab/Salad-Data
- Dataset PKU-SafeRLHF: https://huggingface.co/datasets/PKU-Alignment/PKU-SafeRLHF
- Safety-Prompts (repositorio): https://github.com/thu-coai/Safety-Prompts
- Dataset OR-Bench: https://huggingface.co/datasets/bench-llm/or-bench
- Dataset No Robots: https://huggingface.co/datasets/HuggingFaceH4/no_robots
- Dataset COIG-CQIA: https://huggingface.co/datasets/m-a-p/COIG-CQIA
