# VinhNguyen21112005/aspd-experiment-d-gemma-meditron-150m

## Resumen

`VinhNguyen21112005/aspd-experiment-d-gemma-meditron-150m` es un checkpoint de investigación de interpretabilidad mecanística publicado por el usuario VinhNguyen21112005. No es un modelo generativo listo para usar, sino un artefacto de un experimento de *parameter diffing* denominado ASPD (probablemente *Aligned Subspace Parameter Decomposition*, aunque el autor no desarrolla el acrónimo en la model card) que descompone las capas nativas 9 a 16 de dos modelos base: `google/gemma-2-2b-it` y `EPFLiGHT/Meditron3-Gemma2-2B`.

El checkpoint se guardó en el paso de optimizador 18.315 tras 150.036.480 anclas alineadas aceptadas y únicas. El repositorio contiene los dos propietarios del modelo en formato PyTorch Distributed Checkpoint junto con el estado de recuperación del entrenamiento (optimizador, bases de datos de reanudación y manifiesto con checksums por rango). El sufijo "150m" del nombre hace referencia a los 150 millones de anclas, no a un tamaño de 150 millones de parámetros.

Su relevancia es estrictamente de investigación: permite reproducir y continuar un experimento de descomposición de parámetros entre un modelo generalista (Gemma 2 2B IT) y un modelo médico derivado (Meditron3 Gemma 2B). No está pensado para inferencia directa ni para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 2 2B); el checkpoint contiene una descomposición ASPD de las capas nativas 9-16 |
| Parametros totales | No disponible (el checkpoint descompone un subconjunto de capas de un modelo de 2B; el tamaño del repo es de 106,3 GB por incluir estado de optimizador y shards distribuidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Gemma 2 2B, no especificada en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Gemma Terms of Use y Gemma Prohibited Use Policy |
| Formato de pesos | PyTorch Distributed Checkpoint (DCP), con manifiesto y checksums por rango; no incluye pesos del modelo fuente |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado de cero, sino el resultado de un procedimiento de *parameter diffing* sobre dos revisiones congeladas: Gemma 2 2B IT en el commit `299a856` y Meditron3 Gemma 2B en el commit `fb90da9`. La descomposición cubre las capas nativas 9 a 16 de ambos modelos y se entrenó durante 18.315 pasos de optimizador sobre 150.036.480 anclas alineadas aceptadas y únicas.

El repositorio incluye el estado del optimizador y las bases de datos de recuperación necesarias para reanudar el entrenamiento. La continuación exacta requiere los flujos de datos alineados originales y la implementación de entrenamiento correspondiente al commit `fd5f49e8fa428fd57d1832d18da2af70de20283d`. El archivo completo contiene un marcador `checkpoint/COMPLETE` y un manifiesto con SHA-256 `54f3edfb770015107ab042da06e7f0211f18d7c2f61b9aa769f0c1940bb88d2d` que vincula los checksums de cada shard y las bases de datos de recuperación. No se detallan en la información disponible la composición del dataset de anclas, el esquema de alineación ni si hubo fases de RLHF o DPO.

## Capacidades

- El checkpoint no es un modelo de inferencia: no genera texto, código ni razonamiento por sí mismo.
- Sirve como artefacto de investigación para estudiar la diferencia de parámetros entre Gemma 2 2B IT y Meditron3 Gemma 2B en las capas 9-16.
- Permite reanudar el entrenamiento del experimento ASPD si se dispone de los flujos de datos originales y la implementación en el commit indicado.
- Incluye estado de optimizador y bases de datos de recuperación para continuidad exacta del entrenamiento.
- No soporta tool calling, function calling, agentes ni capacidades multilingües propias, al no ser un modelo desplegable.
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Investigación en interpretabilidad mecanística: analizar qué subconjunto de parámetros de las capas 9-16 de Gemma 2 2B IT difiere respecto a Meditron3 Gemma 2B, para caracterizar el efecto del ajuste médico sobre el modelo base.
- Estudios de parameter diffing: usar la descomposición ASPD como referencia metodológica para comparar dos checkpoints derivados del mismo tronco y aislar direcciones de parámetros asociadas a un dominio concreto.
- Reproducibilidad de experimentos: el manifiesto con SHA-256 y los checksums por rango permiten verificar la integridad del checkpoint y reproducir el estado exacto en el paso 18.315.
- Reanudación de entrenamiento: continuar el experimento ASPD desde el paso 18.315 si se dispone de los flujos de anclas alineadas y del código en el commit `fd5f49e8`.
- Análisis de dominios especializados: estudiar cómo se reorganizan las capas intermedias (9-16) al pasar de un modelo generalista a uno especializado en medicina, como paso previo a técnicas de edición de modelos o *model merging*.
- Docencia y formación en interpretabilidad: servir como ejemplo práctico de un pipeline de descomposición de parámetros con estado de optimizador y verificación criptográfica, útil en cursos o talleres de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el checkpoint no es un modelo de inferencia. El repositorio ocupa 106,3 GB por incluir estado de optimizador y shards distribuidos.
- GPU recomendadas: no disponible. Para cargar y manipular el checkpoint se requiere espacio en disco y memoria suficiente para los shards DCP y el estado de optimizador; no se especifican GPU concretas.
- Cabe en GPU de consumo: no disponible; el tamaño del artefacto (106,3 GB) excede la VRAM de cualquier GPU de consumo actual.
- Opciones de despliegue: no aplica (no es compatible con vLLM, llama.cpp, Ollama ni TGI como modelo generativo). El formato es PyTorch Distributed Checkpoint, orientado a entrenamiento distribuido con PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `VinhNguyen21112005/aspd-experiment-d-gemma-meditron-150m` | No disponible (descomposición de capas 9-16 de un modelo 2B) | No disponible | Sin benchmarks publicados | Gemma Terms of Use | Checkpoint de investigación, 106,3 GB, 0 descargas |
| `google/gemma-2-2b-it` | 2B | No disponible en esta ficha | Modelo base de referencia | Gemma Terms of Use | Público en Hugging Face |
| `EPFLiGHT/Meditron3-Gemma2-2B` | 2B | No disponible en esta ficha | Modelo médico derivado de Gemma 2 2B | Gemma Terms of Use | Público en Hugging Face |

La comparativa no es homogénea: los dos modelos base son modelos generativos desplegables, mientras que el checkpoint ASPD es un artefacto de investigación que no puede usarse para inferencia sin reconstruir los pesos fuente.

## Limitaciones y advertencias

- No es un modelo desplegable: no genera texto ni puede usarse en producción sin los pesos fuente de Gemma 2 2B IT y Meditron3 Gemma 2B, que deben obtenerse por separado y sujetos a sus propios términos.
- La licencia Gemma Terms of Use y la Gemma Prohibited Use Policy imponen restricciones de uso y redistribución; es obligatorio revisar NOTICE y GEMMA_TERMS_OF_USE.html antes de cualquier uso.
- La continuación exacta del entrenamiento requiere los flujos de datos alineados originales y el código en el commit `fd5f49e8fa428fd57d1832d18da2af70de20283d`; sin ellos, el estado de optimizador y las bases de datos de recuperación no son suficientes.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas propias, al no ser un modelo de inferencia.
- El tamaño del repositorio (106,3 GB) y la ausencia de benchmarks publicados limitan su evaluación por terceros.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- Las etiquetas y el nombre del experimento ("ASPD", "experiment-d", "150m") no están desarrollados en la model card; cualquier interpretación del acrónimo es una inferencia del lector.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/VinhNguyen21112005/aspd-experiment-d-gemma-meditron-150m
- Modelo base Gemma 2 2B IT (revisión `299a856`): https://huggingface.co/google/gemma-2-2b-it/tree/299a8560bedf22ed1c72a8a11e7dce4a7f9f51f8
- Modelo base Meditron3 Gemma 2B (revisión `fb90da9`): https://huggingface.co/EPFLiGHT/Meditron3-Gemma2-2B/tree/fb90da902bbf1cb549467702be52524b352f2dac
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
