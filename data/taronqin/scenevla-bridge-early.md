# taronqin/scenevla-bridge-early

## Resumen

SceneVLA Bridge es una colección de checkpoints de ajuste fino (fine-tuning) del modelo GR00T N1.7, un modelo de visión-lenguaje-acción (VLA) orientado a robótica. El autor del repositorio es "taronqin" y publica bajo el identificador `taronqin/scenevla-bridge-early`. El propósito declarado es comparar el entrenamiento con y sin destilación de flujo de escena (scene flow distillation), aplicando una técnica de "state dropout" de 0,8 en el último paso de cada ejecución. Se trata, por tanto, de un artefacto de investigación más que de un modelo listo para producción.

El repositorio contiene 37 configuraciones experimentales distintas, cada una identificada por un nombre de ejecución y un checkpoint concreto (pasos 4753, 8874, 19012 o 23764 según el caso). Los nombres de las ejecuciones codifican variantes del entrenamiento: prefijos como `exp_br-none`, `exp_br-prsgq`, `exp_br-prsq`, `exp_br-prsqneg` o `exp_br-pt`, junto con modificadores como `l6`, `l8`, `l10`, `l12`, `llm`, `all`, `tn`, `csl`, `nce`, `raw`, `10ep` o `s1`. Esta nomenclatura sugiere ablaciones sobre capas, modalidades y funciones de pérdida, pero la model card no documenta su significado.

La relevancia del artefacto es limitada fuera del contexto de investigación del autor: no hay pipeline declarado, no se especifica licencia, no se indican idiomas ni se publican resultados de benchmarks. El tamaño del repositorio (257,5 GB) refleja la acumulación de decenas de checkpoints de un modelo base de robótica, no un único modelo desplegable. Cualquier evaluación rigurosa requeriría consultar la documentación de GR00T N1.7 y el código de entrenamiento del autor, que no se enlazan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoints de ajuste fino sobre GR00T N1.7, modelo VLA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica únicamente que se trata de checkpoints de GR00T N1.7 ajustados con y sin destilación de flujo de escena (*scene flow distillation*). No se detalla la arquitectura interna del modelo base (transformer, mezcla de expertos, híbrida u otra), ni el número de parámetros, ni la composición del dataset de entrenamiento, ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifica el número de tokens de entrenamiento ni la resolución o modalidad de las entradas visuales.

El único hiperparámetro documentado es el *state dropout* de 0,8, aplicado presumiblemente sobre el estado del robot durante el entrenamiento. Los nombres de las ejecuciones sugieren ablaciones sobre el número de capas (`l6`, `l8`, `l10`, `l12`), la inclusión del componente lingüístico (`llm`), el uso de todas las modalidades (`all`), variantes de pérdida contrastiva (`nce`, `csl`) y configuraciones de datos (`raw`, `tn`, `prsgq`, `prsq`, `prsqneg`). Sin embargo, la model card no define ninguno de estos términos, por lo que su interpretación exacta no está disponible.

## Capacidades

- Generación de acciones motoras para control robótico, heredadas del modelo base GR00T N1.7 (modelo de visión-lenguaje-acción).
- Procesamiento conjunto de entradas visuales y lingüísticas para la ejecución de tareas manipulativas, según la naturaleza VLA del modelo base.
- Entrenamiento con destilación de flujo de escena en algunas variantes, orientado presumiblemente a mejorar la percepción del movimiento en el entorno.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes autónomos, multilingüismo, modo de razonamiento explícito, audio ni otras modalidades distintas de visión y lenguaje.

## Casos de uso

- Investigación en destilación de flujo de escena para robótica: comparar los checkpoints `exp_br-pt-l8-llm-tn-nce-train` y `exp_br-none-llm-train` permite aislar el efecto de la destilación de flujo sobre el mismo modelo base y el mismo número de pasos (8874).
- Ablaciones sobre profundidad de capas: las ejecuciones `exp_br-pt-l6`, `l8`, `l10` y `l12` con idéntico resto de configuración (`llm-tn-nce`, paso 8874) permiten estudiar el impacto del número de capas en el rendimiento del ajuste fino.
- Estudio de funciones de pérdida contrastivas: las variantes `csl` y `nce` con el mismo prefijo (`exp_br-pt-l8-llm-tn-*`, paso 8874) facilitan comparar ambas pérdidas en igualdad de condiciones.
- Análisis de regímenes de entrenamiento prolongado: las ejecuciones con sufijo `10ep` alcanzan pasos de 19012 o 23764 frente a los 8874 de las variantes estándar, lo que permite estudiar el efecto de entrenamientos más largos.
- Reproducción de experimentos de *state dropout*: el valor 0,8 documentado en el título permite replicar la configuración de regularización sobre el estado del robot.
- Punto de partida para ajuste fino posterior en robótica: un investigador podría tomar uno de los checkpoints como inicialización para sus propios experimentos, siempre que verifique la licencia del modelo base GR00T N1.7.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (257,5 GB) corresponde a la suma de 37 checkpoints, no a un único modelo, por lo que no permite inferir la huella de memoria de una sola instancia.
- GPU recomendadas: no disponible. Al tratarse de un modelo VLA de robótica, es previsible que requiera GPU de centro de datos (A100, H100) para entrenamiento e inferencia, pero no se confirma en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni frameworks específicos de robótica como LeRobot o Isaac GR00T.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| taronqin/scenevla-bridge-early | no disponible | no disponible | no disponible | Hugging Face (0 descargas) | Checkpoints de ajuste fino sobre GR00T N1.7 |
| GR00T N1.7 (modelo base) | no disponible | no disponible | no disponible | no disponible en la informacion | Modelo VLA de robótica sobre el que se ajusta |
| Alternativas VLA de robótica (p. ej. OpenVLA, RT-2) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ausencia total de documentación sobre licencia: no se especifica si el uso comercial está permitido, lo que impide su adopción en producción sin consultar al autor y verificar la licencia del modelo base GR00T N1.7.
- Artefacto de investigación, no modelo de producción: son checkpoints intermedios de experimentos de ablación, no una versión estable ni evaluada.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en tareas de robótica, por lo que no puede compararse objetivamente con alternativas.
- Nomenclatura críptica: los nombres de las ejecuciones no están definidos en la model card, lo que dificulta la reproducibilidad y la selección del checkpoint adecuado.
- Riesgo de sobreajuste o inestabilidad: al tratarse de pasos concretos de ejecuciones experimentales con *state dropout* elevado (0,8), el comportamiento puede ser errático fuera del entorno de entrenamiento.
- Idiomas no declarados: se desconoce si el componente lingüístico del modelo base soporta castellano u otros idiomas distintos del inglés.
- Tamaño del repositorio elevado (257,5 GB): la descarga completa es costosa y requiere planificar el almacenamiento; conviene descargar solo el checkpoint de interés.
- Sin información sobre sesgos ni alucinaciones: no se documentan evaluaciones de seguridad, sesgo o robustez.
- Fecha de creación futura (2026-12-05): el repositorio está marcado con una fecha posterior a la actual, lo que puede indicar un error de metadatos o un artefacto de pruebas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/taronqin/scenevla-bridge-early
- Resultados de búsqueda web sobre "crypto bridges" (no relacionados con el modelo): https://milkroad.com/bridges/, https://www.webopedia.com/crypto/learn/crypto-bridges/, https://www.valuewalk.com/cryptocurrency/what-is-bridging-in-crypto/, https://coindoo.com/best-crypto-bridges/, https://rektcalc.com/crypto-bridge-cost-comparator.html
- No se han encontrado en la búsqueda web enlaces al paper, blog, repositorio de código o demo del modelo SceneVLA Bridge ni del modelo base GR00T N1.7.
