# sanjuhs/positive-nn-experiments-checkpoints

## Resumen

`positive-nn-experiments-checkpoints` es un repositorio de 876 checkpoints de PyTorch (3,71 GB) publicados por el usuario sanjuhs, que recoge los resultados de una serie de experimentos de modelado de lenguaje con restricciones de no negatividad, positividad completa y semi-no-negatividad. No se trata de un modelo listo para producción, sino de un archivo de artefactos de investigación asociado al repositorio de código `sanjuhs/world-model-test` (directorio `positive-nn-experiments/`), orientado al estudio de la interpretabilidad en redes neuronales aplicadas a lenguaje y a tareas de binding.

El interés del repositorio es metodológico: permite reproducir íntegramente los experimentos (fases 0, 0.5, 1, 1.5 y 2, además de variantes de arquitectura como `width48_depth1`, `width96_depth2`, `tied64`, `residual64`, `mixed64`, `hill64`, entre otras) junto con los corpus de entrenamiento publicados en un dataset complementario. Cada checkpoint se almacena en su ruta relativa exacta y con verificación SHA-256 en `checkpoints_manifest.json`.

No hay información sobre arquitectura concreta, número de parámetros, longitud de contexto ni idiomas soportados más allá de las etiquetas de la model card (nonnegative-neural-networks, interpretability, language-models, pytorch). La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (redes neuronales con restricciones de no negatividad / positividad completa / semi-no-negatividad; no se detalla si son transformer, MLP u otra) |
| Parametros totales | No disponible (el repositorio contiene 876 checkpoints de tamanos muy variables, entre 0,67 MB y 437 MB por grupo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoints en PyTorch `.pt` sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (con manifiesto SHA-256 en `checkpoints_manifest.json`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de los modelos. Las etiquetas indican que se trata de experimentos de redes neuronales no negativas (`nonnegative-neural-networks`), positivas completas y semi-no-negativas aplicadas a modelado de lenguaje y a tareas de binding. Los nombres de los grupos de checkpoints sugieren variantes controladas de ancho y profundidad (`width24_depth2`, `width48_depth1`, `width48_depth4`, `width96_depth2`), estrategias de inicialización o regularización (`init_control`, `tied64`, `tied_primary`, `mixed_tied64`, `residual64`, `mixed64`, `hill64`, `last64`, `fixed64`, `growing64`), currículos de entrenamiento (`b_curriculum`, `number_lessons`, `answer_loss`, `spacing`, `distance`, `scope`, `compose`, `transfer`, `varied`, `flex48`, `primary48`, `dev48`) y fases de entrenamiento (`phase0`, `phase05`, `phase1`, `phase15`, `phase2`, `growth_smoke`, `phase0_binding`).

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF, DPO u otras. Los corpus asociados (`corpus_v1` y `corpus_v2`, 112 archivos, 1,28 GiB) están publicados en el dataset complementario `sanjuhs/positive-nn-experiments-corpora`, lo que sugiere un entrenamiento sobre datos sintéticos o controlados orientados a experimentos de binding y modelado de lenguaje a pequeña escala.

## Capacidades

- No es un modelo de propósito general: es un conjunto de checkpoints de investigación.
- Los checkpoints corresponden a experimentos de modelado de lenguaje y binding con restricciones de no negatividad, según las etiquetas de la model card.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe.
- No se documenta ningún modo especial (thinking, visión, audio).
- La única capacidad verificable es la de cargar los checkpoints en PyTorch para reproducir los experimentos del repositorio `sanjuhs/world-model-test`.

## Casos de uso

- Reproducción de experimentos de interpretabilidad: cargar los checkpoints de cada fase (`phase0`, `phase1`, `phase15`, `phase2`) y ejecutar el código del repositorio `world-model-test` para replicar los resultados publicados, verificando la integridad mediante `checkpoints_manifest.json`.
- Estudio de restricciones de no negatividad en redes neuronales: comparar variantes como `tied64`, `residual64`, `mixed64` o `hill64` para analizar el efecto de cada restricción sobre el entrenamiento y las métricas de binding.
- Análisis de currículos de entrenamiento: los grupos `b_curriculum`, `number_lessons`, `answer_loss`, `spacing`, `distance` y `scope` permiten estudiar cómo distintos currículos afectan el aprendizaje en tareas controladas.
- Investigación sobre escalado controlado de ancho y profundidad: los grupos `width24_depth2`, `width48_depth1`, `width48_depth4` y `width96_depth2` permiten comparar configuraciones con presupuestos de parámetros distintos.
- Experimentos de transferencia y composición: los grupos `transfer` y `compose` sirven para evaluar generalización entre tareas de binding definidas en los corpus `corpus_v1` y `corpus_v2`.
- Docencia y formación en interpretabilidad: el conjunto de checkpoints y corpus permite montar prácticas reproducibles sobre redes no negativas y modelado de lenguaje a pequeña escala, con verificación criptográfica de los artefactos.
- Auditoría de artefactos de investigación: el manifiesto SHA-256 y la estructura de rutas relativas facilitan la verificación de integridad de los 876 checkpoints en entornos de CI o réplica en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño de los checkpoints individuales varía entre menos de 1 MB y decenas de MB según el grupo (el grupo más grande, `phase2`, suma 437,15 MB en 31 archivos), por lo que la mayoría cabría en cualquier GPU consumer, pero no se documenta el coste de ejecución.
- GPU recomendadas: no disponible. No se especifica ningún requisito de GPU.
- Cabe en GPU consumer: previsiblemente sí para los checkpoints individuales, dado su tamaño reducido, aunque no se confirma en la información disponible.
- Opciones de despliegue: no se documenta vLLM, llama.cpp, Ollama ni TGI. El único flujo documentado es la descarga con `huggingface_hub` (`hf download`) y la carga en PyTorch.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (checkpoints de investigación sobre redes neuronales no negativas para modelado de lenguaje).

## Limitaciones y advertencias

- No es un modelo de producción: es un archivo de checkpoints de experimentos, sin pipeline declarado ni documentación de uso como modelo desplegable.
- No se documentan arquitectura, parámetros, contexto ni idiomas, lo que impide evaluar su idoneidad para tareas concretas.
- Riesgo de alucinación: no evaluable, al no documentarse capacidades de generación.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: MIT, permite uso comercial y modificación con atribución y aviso de licencia; no obstante, al tratarse de artefactos de investigación sin garantías, su uso en producción no está respaldado por el autor.
- Los checkpoints están ligados a rutas relativas concretas bajo `positive-nn-experiments/` y a un manifiesto SHA-256; moverlos o renombrarlos puede romper la reproducibilidad de los experimentos.
- El repositorio no incluye los corpus de entrenamiento: para reproducir los experimentos hay que descargar también el dataset `sanjuhs/positive-nn-experiments-corpora`.
- No se documenta compatibilidad con frameworks de inferencia estándar (vLLM, llama.cpp, TGI), solo con PyTorch.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sanjuhs/positive-nn-experiments-checkpoints
- Dataset complementario (corpus_v1 y corpus_v2): https://huggingface.co/datasets/sanjuhs/positive-nn-experiments-corpora
- Repositorio de código y experimentos: https://github.com/sanjuhs/world-model-test
- Manifiesto de checkpoints: https://huggingface.co/sanjuhs/positive-nn-experiments-checkpoints/blob/main/checkpoints_manifest.json
