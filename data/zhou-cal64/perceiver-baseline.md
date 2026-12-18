# zhou-cal64/perceiver-baseline

## Resumen

`zhou-cal64/perceiver-baseline` es un repositorio de Hugging Face publicado por el usuario zhou-cal64 que contiene una implementación funcional de la arquitectura Perceiver orientada a tareas de recuperación (retrieval). Se trata de un proyecto de código transparente con pruebas de humo repetibles, no de un modelo entrenado con fines de benchmark: el propio autor indica que no reclama ninguna puntuación de benchmark y que el checkpoint incluido es una inicialización válida para pruebas, no un modelo entrenado.

La arquitectura declarada es Perceiver con atención dispersa (sparse), fusión tensorial, activación mish y normalización por batchnorm, en una configuración etiquetada como "small". Los metadatos del Hub registran 24.832 parámetros totales de pesos y un tamaño de repositorio de 0,0 GB, lo que confirma que se trata de un modelo de juguete o de referencia, no de un modelo de producción.

Su relevancia es limitada pero concreta: sirve como base reproducible para experimentos de retrieval con Perceiver, con una receta de entrenamiento por defecto (optimizador Lion con calentamiento constante) y una guía de evaluación explícita que propone Flickr30k como primer conjunto de datos. Es útil para investigadores que quieran partir de una implementación limpia y auditable, pero no debe confundirse con un modelo listo para uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Perceiver |
| Parámetros totales | 24.832 (metadatos del Hub) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Perceiver, un transformer con cuello de botella de latentes que proyecta entradas de tamaño arbitrario sobre un conjunto reducido de vectores latentes, lo que permite escalar la longitud de la entrada sin que el coste de atención crezca cuadráticamente. En esta implementación concreta se combinan atención dispersa, fusión tensorial, activación mish y normalización por lotes (batchnorm). La configuración se describe como "small", aunque no se detallan número de capas, dimensión de latentes ni número de cabezas.

No se ha publicado información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo etapas de RLHF o DPO. La receta de experimento por defecto registrada en `training_args.json` utiliza el optimizador Lion con un esquema de calentamiento constante, pero el autor advierte explícitamente de que son valores de partida del script y no evidencia de un entrenamiento completado. El checkpoint `model.safetensors` es una inicialización válida para pruebas de humo, no un modelo entrenado.

## Capacidades

- Recuperación (retrieval) multimodal o de texto, según la tarea para la que se configure el modelo; el repositorio está etiquetado como "retrieval".
- Procesamiento de entradas de tamaño variable mediante el cuello de botella de latentes propio de Perceiver.
- Punto de partida para entrenamiento e investigación: incluye script de entrada (`run.py`), configuración de arquitectura (`config.json`) y receta de experimento (`training_args.json`).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.
- No se documenta soporte multilingüe.
- No se documentan modos especiales (thinking, audio, etc.).

## Casos de uso

- Investigación en arquitecturas Perceiver para retrieval: el repositorio ofrece una implementación de referencia limpia y un checkpoint de inicialización para reproducir experimentos de recuperación sin partir de cero.
- Evaluación comparativa de líneas base: la guía de evaluación propone usar Flickr30k y reportar la métrica de la tarea en al menos tres semillas junto con una línea base de capacidad equivalente, lo que permite comparaciones justas.
- Pruebas de humo de infraestructura: el checkpoint sirve para verificar pipelines de carga de safetensors, ejecución de scripts y entornos de entrenamiento antes de invertir en un entrenamiento real.
- Estudio de mecanismos de atención dispersa y fusión tensorial: al ser código abierto y de tamaño reducido, es adecuado para analizar cómo se comportan estas decisiones de diseño en tareas de recuperación.
- Docencia y formación: un modelo de 24.832 parámetros con código transparente es un vehículo didáctico para explicar Perceiver, atención dispersa y recetas de entrenamiento con Lion.
- Base para adaptación a dominios concretos: el autor sugiere que el modelo se trate como punto de partida experimental, de modo que un equipo puede entrenarlo con sus propios datos y documentar los resultados por separado de los valores por defecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no reclama ninguna puntuación de benchmark y que el checkpoint incluido no está entrenado. Como orientación de evaluación, la model card propone Flickr30k como primer conjunto de datos y reportar la métrica de la tarea en al menos tres semillas con una línea base de capacidad equivalente.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 24.832 parámetros el modelo cabe holgadamente en cualquier GPU, incluso en memoria compartida de CPU.
- GPU recomendadas: no se requieren GPU dedicadas; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente, y la inferencia en CPU es viable.
- Cabe en GPU consumer: sí, en cualquier modelo actual y también en equipos sin GPU.
- Opciones de despliegue: al ser una implementación personalizada, las APIs genéricas de carga automática requieren un adaptador explícito; el punto de entrada documentado es `python run.py --help`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoría (Perceiver para retrieval) ni métricas que permitan una comparación cuantitativa. La propia model card recomienda comparar contra una línea base de capacidad equivalente entrenada con la misma exposición de datos, presupuesto de ajuste y semillas aleatorias.

## Limitaciones y advertencias

- El checkpoint de inicialización no ha sido entrenado, por lo que no produce resultados útiles en tareas reales de retrieval.
- No ha sido auditado en robustez, equidad ni transferencia de dominio; debe tratarse como punto de partida experimental.
- No se han documentado sesgos conocidos, pero la ausencia de entrenamiento y de datos de evaluación impide cualquier garantía al respecto.
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto, pero el modelo no ofrece ninguna fiabilidad predictiva al no estar entrenado.
- Limitaciones de contexto e idioma: no disponibles; no se documenta longitud de contexto ni idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor advierte de que deben revisarse por separado los términos de los datos de origen cuando se use con conjuntos de datos externos.
- Caveat para producción: no debe desplegarse en producción sin un entrenamiento previo y una evaluación documentada por separado de los valores por defecto del repositorio.
- Los resultados de un futuro checkpoint entrenado deben documentarse de forma separada de los valores por defecto aquí incluidos.

## Enlaces

- Hugging Face: https://huggingface.co/zhou-cal64/perceiver-baseline
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
