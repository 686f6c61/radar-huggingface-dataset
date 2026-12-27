# yyuanuw/PEAR-LIBERO-RS-ext-lr3-rerun-epoch4

## Resumen

PEAR-LIBERO-RS-ext-lr3-rerun-epoch4 es un checkpoint de investigacion de tipo fine-tune completo (bf16) sobre el modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, orientado a robotica y, en concreto, al benchmark LIBERO. Lo publica el usuario yyuanuw en Hugging Face y corresponde a la epoca 4 de 4 de un entrenamiento de SFT offline con rejection sampling (se imitan unicamente las trayectorias exitosas), reanudado desde el estado de fin de la epoca 3. El pipeline declarado en el Hub es `robotics`.

El modelo tiene 27.356.728.560 parametros (aproximadamente 27,36 mil millones) y el repositorio ocupa 54,7 GB, lo que es coherente con pesos en bf16. La nomenclatura de la arquitectura en las etiquetas del Hub es `qwen3_5`, si bien no se proporciona informacion detallada sobre la arquitectura interna, la longitud de contexto ni los idiomas soportados. El checkpoint se entrena sobre 12.719 rollouts propios, de los cuales 2.815 son exitosos, con un learning rate de 1,67e-6, batch de 32, semilla 1234 y 87 pasos por epoca.

Su relevancia es acotada: se trata de un artefacto de investigacion reproducible (con un rerun identico en comando y datos al run yyuan244/Qwen3.8-27B-PEAR-LIBERO-RS-ext-lr3, aunque los pesos no son bit-identicos por no determinismo en bf16) que documenta un experimento de aprendizaje por observacion de relaciones entre objetos con negativos off-policy (PEAR) sobre LIBERO. No es un modelo de proposito general ni un lanzamiento de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta del Hub: `qwen3_5`) |
| Parametros totales | 27.356.728.560 (~27,36 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only |
| Tipo de ajuste | fine-tune completo (full fine-tune), bf16 |
| Metodo de entrenamiento | SFT offline con rejection sampling (solo exitos) |
| Epoca | 4 de 4 (reanudado desde fin de epoca 3) |
| Pasos por epoca | 87 |
| Learning rate | 1,67e-6 |
| Batch size | 32 |
| Semilla | 1234 |
| Datos de entrenamiento | 12.719 rollouts propios, 2.815 exitosos; sin LIBERO-Plus ni PRO |
| Tamano del repositorio | 54,7 GB |
| Pipeline | robotics |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de la etiqueta `qwen3_5` del Hub y del hecho de que se trata de un modelo de ~27,36 B de parametros ajustado en bf16. No se especifican el numero de capas, la dimension oculta, el mecanismo de atencion ni la longitud de contexto. Tampoco se indica si el modelo base emplea mezcla de expertos (MoE); el conteo de parametros activos figura como no disponible.

El entrenamiento descrito en la model card es un fine-tune completo de mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only mediante SFT offline con rejection sampling: se conservan e imitan unicamente las trayectorias exitosas de un conjunto de 12.719 rollouts propios, de los cuales 2.815 son exitosos. Se emplea un learning rate de 1,67e-6, batch de 32, semilla 1234 y 87 pasos por epoca, y este checkpoint corresponde a la epoca 4 de 4, reanudado desde el estado de fin de la epoca 3. El autor indica que los datos de entrenamiento no incluyen LIBERO-Plus ni PRO. El proposito declarado del experimento es el aprendizaje por observacion de relaciones entre objetos con negativos off-policy (PEAR) sobre LIBERO. Este checkpoint es un rerun del run yyuan244/Qwen3.8-27B-PEAR-LIBERO-RS-ext-lr3 con comando y datos identicos (12-23); el autor advierte que los pesos no son bit-identicos al run original debido al no determinismo en bf16.

## Capacidades

- Control robotico en el benchmark LIBERO, segun el pipeline `robotics` y las etiquetas `robotics`, `libero` y `pear`.
- Aprendizaje por imitacion de trayectorias exitosas (rejection sampling) para tareas de manipulacion.
- Aprendizaje por observacion de relaciones entre objetos con negativos off-policy (PEAR), segun la descripcion del autor.
- Capacidades de generacion de texto, razonamiento, codigo o matematicas: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo de pensamiento, vision, audio): no disponibles.

## Casos de uso

- Evaluacion de investigacion en LIBERO: el checkpoint sirve para reproducir y comparar el efecto del rejection sampling (solo exitos) frente al run original yyuan244/Qwen3.8-27B-PEAR-LIBERO-RS-ext-lr3, dado que se entreno con el mismo comando y datos.
- Estudio de aprendizaje con negativos off-policy: permite analizar como el metodo PEAR, basado en observacion de relaciones entre objetos, afecta al rendimiento en tareas de manipulacion al combinarse con SFT sobre exitos.
- Analisis de reproducibilidad en bf16: al ser un rerun declarado, es util para cuantificar la variabilidad debida al no determinismo en bf16 comparando pesos y resultados con el run original.
- Punto de partida para nuevos fine-tunes: al estar ajustado sobre mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only con 12.719 rollouts propios, puede servir como inicializacion para experimentos posteriores en LIBERO o en tareas de robotica relacionadas.
- Referencia para diseno de pipelines de datos roboticos: documenta un esquema concreto de recogida y filtrado de rollouts (12.719 totales, 2.815 exitosos) que puede replicarse en otros entornos de simulacion.
- Linea base en comparativas de checkpoints de investigacion: su configuracion exacta (lr 1,67e-6, batch 32, semilla 1234, 87 pasos por epoca, 4 epocas) permite usarlo como referencia controlada en estudios de hiperparametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa basada en el tamano (27,36 B de parametros), los pesos en bf16 ocuparian aproximadamente 54,7 GB, lo que exige al menos esa cantidad de memoria para cargar el modelo completo sin cuantizar; no obstante, el autor no publica requisitos.
- GPU recomendadas: no disponible. Por tamano de pesos en bf16, el modelo completo no cabe en GPUs de consumo de 24 GB sin cuantizacion; encajaria en GPUs de centro de datos con 80 GB (A100 80GB, H100 80GB) o en configuraciones multi-GPU.
- Cabe en consumer GPU: no disponible como dato del autor; con los pesos en bf16 (54,7 GB) no cabe en una unica GPU de consumo de 24 GB.
- Opciones de despliegue: no disponible. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| yyuanuw/PEAR-LIBERO-RS-ext-lr3-rerun-epoch4 | 27,36 B | no disponible | no disponible | Hugging Face | Checkpoint de investigacion, rerun de epoca 4 |
| yyuan244/Qwen3.8-27B-PEAR-LIBERO-RS-ext-lr3 | no disponible | no disponible | no disponible | Hugging Face (referenciado) | Run original con comando y datos identicos |
| mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only | no disponible | no disponible | no disponible | Hugging Face (modelo base) | Modelo base sobre el que se hace el fine-tune |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparados en la informacion proporcionada, por lo que la comparativa se limita a la relacion de linaje entre checkpoints.

## Limitaciones y advertencias

- Checkpoint de investigacion: el propio autor lo etiqueta como "Research checkpoint", no como modelo listo para produccion.
- Licencia no disponible: no se especifica la licencia del modelo ni la del modelo base, por lo que no puede confirmarse el uso comercial.
- Reproducibilidad: los pesos no son bit-identicos al run original yyuan244/Qwen3.8-27B-PEAR-LIBERO-RS-ext-lr3 por no determinismo en bf16, segun el autor.
- Alcance de datos: el entrenamiento no incluye LIBERO-Plus ni PRO, lo que limita la evaluacion a las condiciones de LIBERO descritas.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no disponible; el modelo esta orientado a robotica y no se documentan comportamientos en tareas de texto general.
- Limitaciones de contexto o idioma: no disponibles.
- Caveats para produccion: no se proporcionan requisitos de hardware, latencia ni instrucciones de despliegue; el repositorio ocupa 54,7 GB, lo que implica costes de almacenamiento y de inferencia elevados.
- Cero descargas y cero likes en el Hub en el momento de la consulta, lo que indica ausencia de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-RS-ext-lr3-rerun-epoch4
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
- Run original referenciado: https://huggingface.co/yyuan244/Qwen3.8-27B-PEAR-LIBERO-RS-ext-lr3
