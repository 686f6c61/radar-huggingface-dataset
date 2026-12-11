# stdstu123/WorldDraft_Results

## Resumen

WorldDraft_Results es un repositorio de evaluación publicado por el usuario stdstu123 en Hugging Face. No contiene un modelo entrenado, sino los artefactos de una evaluación: 432 vídeos generados y sus puntuaciones correspondientes al benchmark WorldDraft, empleados para medir el rendimiento del modelo LynnReal-Omni 2.0 en la tarea de video-to-video. El pipeline declarado es video-to-video y la puntuación global reportada por el autor es 66,81.

El repositorio documenta una rejilla experimental de 48 escenas WorldDraft, cada una con nueve condiciones de entrada que cruzan tres niveles de detalle del borrador (P0, P1, P2) con tres apariencias de origen (neutra, alineada y conflictiva). Los vídeos se renderizan a 832 × 480, con 30 pasos Euler, semilla 0 y 122 fotogramas a 24 fps, evaluándose los primeros cinco segundos.

Su relevancia es acotada: sirve como material de reproducibilidad y verificación de los resultados publicados en el artículo de LynnReal-Omni 2.0 (tabla 4) y en la comparación con Omni 1.0 recogida en WorldDraft (tabla 1). No debe confundirse con un modelo desplegable: es un conjunto de resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de resultados de evaluación, no de pesos de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible para el repositorio; los casos y prompts proceden de WorldDraft bajo Apache 2.0 |
| Formato de pesos | no aplica; contiene vídeos MP4, JSONL, JSON y CSV |

## Arquitectura y entrenamiento

No aplica. Este repositorio no incluye un modelo ni describe su arquitectura o proceso de entrenamiento. Contiene exclusivamente los resultados de una evaluación: 432 vídeos generados con LynnReal-Omni 2 Base, junto con metadatos de generación (identificadores de caso, prompts, identificadores de borrador, parámetros de generación y hashes de vídeo) y las puntuaciones asociadas.

La metodología de evaluación sí está descrita: cada una de las 48 escenas WorldDraft recibe nueve condiciones de entrada, cruzando tres niveles de detalle del borrador con tres apariencias de origen. La evaluación de geometría empleó la revisión `1d21bb96ded364bc261dba45eb00e8161513222b` de SAM3 `cv-utils`. Las puntuaciones de cámara cubren las ocho escenas con movimiento de cámara. Los CSV de puntuación usan ratios para exactitudes y puntuaciones de calidad, unidades nativas para errores de cámara y similitud coseno CLIP escalada por 100. El resumen sigue el apéndice B de WorldDraft.

## Capacidades

- Almacenamiento y distribución de 432 vídeos generados organizados por escena y condición (`generated/<scene>/<condition>.mp4`).
- Registro estructurado de casos en `cases.jsonl` con identificadores, prompts, borradores, parámetros de generación y hashes de vídeo.
- Puntuaciones por vídeo de QA, geometría, eventos, cámara y calidad en el directorio `scores/`.
- Resultados agregados en `results.json` (puntuaciones en precisión completa, rejilla de condiciones y cohortes de métricas) y en `TABLE1.csv` (puntuación global y comparación principal).
- Reproducibilidad de la tabla 4 de LynnReal-Omni 2.0 y de la comparación con Omni 1.0 de la tabla 1 de WorldDraft.
- No ofrece inferencia, generación de texto, código, tool calling ni capacidades de agente.

## Casos de uso

- Verificación de resultados publicados: permite a revisores comprobar la puntuación global de 66,81 atribuida a LynnReal-Omni 2.0 en la evaluación Omni-Base, descargando los vídeos y las puntuaciones por caso.
- Reproducción de la rejilla experimental: los investigadores pueden reutilizar `cases.jsonl` para regenerar los mismos casos con los parámetros documentados (832 × 480, 30 pasos Euler, semilla 0) y comparar sus resultados.
- Análisis de sensibilidad a las condiciones de entrada: la estructura P0/P1/P2 × AN/AA/AC permite estudiar cómo afecta el nivel de detalle del borrador y la coherencia de apariencia a las métricas de calidad.
- Auditoría de métricas de evaluación: los CSV por vídeo permiten recalcular agregados, revisar la ponderación de cohortes o validar la implementación de las métricas descritas en el apéndice B de WorldDraft.
- Investigación en video-to-video: sirve como referencia de resultados para comparar nuevos métodos de generación condicionada por borrador frente a LynnReal-Omni 2.0.
- Docencia y divulgación: los vídeos y sus puntuaciones constituyen un ejemplo concreto de protocolo de evaluación de modelos de vídeo, útil para explicar métricas de geometría, cámara y calidad.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Puntuación global (Omni-Base, LynnReal-Omni 2.0) | 66,81 |
| Escenas evaluadas | 48 |
| Condiciones por escena | 9 (P0/P1/P2 × AN/AA/AC) |
| Vídeos generados | 432 |
| Resolución de renderizado | 832 × 480 |
| Pasos de muestreo | 30 Euler |
| Semilla | 0 |
| Fotogramas / fps | 122 a 24 fps |
| Ventana evaluada | primeros 5 segundos |
| Escenas con puntuación de cámara | 8 |

No se detallan en la información disponible los valores desglosados por métrica (QA, geometría, eventos, cámara, calidad) ni los resultados de los modelos comparados en la tabla 1 de WorldDraft.

## Requisitos de hardware

- Este repositorio no requiere GPU para su consulta: los artefactos son vídeos MP4, JSON y CSV, y el tamaño total del repositorio es de 0,5 GB.
- Para reproducir la generación de los vídeos sería necesario el modelo LynnReal-Omni 2 Base, cuyos requisitos de hardware no están disponibles en la información proporcionada.
- Para recalcular las métricas de geometría se requiere la revisión indicada de SAM3 `cv-utils`, cuyos requisitos tampoco se detallan.
- Opciones de despliegue: no aplica; no hay pesos de modelo que servir con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Repositorio | Tipo | Contenido | Licencia | Puntuación reportada |
|---|---|---|---|---|
| stdstu123/WorldDraft_Results | Resultados de evaluación | 432 vídeos y puntuaciones Omni-Base | no disponible | 66,81 |
| KevinHuge/WorldDraft | Dataset de benchmark | Casos y prompts del benchmark | Apache 2.0 | no aplica |
| stdstu123/LynnReal-Omni-2-base | Modelo base | Pesos del modelo generador | no disponible | no disponible |

No se dispone de información sobre otros repositorios de resultados comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo: no puede descargarse ni ejecutarse para inferencia; solo contiene resultados y vídeos de evaluación.
- La licencia del repositorio no está declarada, lo que impide determinar las condiciones de reutilización de los vídeos y puntuaciones. Los casos y prompts subyacentes son Apache 2.0 (WorldDraft), pero esa licencia no cubre automáticamente los artefactos generados.
- La puntuación de 66,81 es reportada por el autor y no ha sido verificada de forma independiente en la información disponible.
- La evaluación se limita a los primeros cinco segundos de cada vídeo y a una única semilla (0), lo que reduce la robustez estadística de las conclusiones.
- La puntuación de cámara solo cubre 8 de las 48 escenas, por lo que ese aspecto queda representado de forma parcial.
- Los resultados dependen de la revisión concreta de SAM3 `cv-utils` empleada para geometría, lo que puede afectar a la reproducibilidad exacta.
- No hay información sobre sesgos, cobertura lingüística ni comportamiento en dominios fuera del benchmark WorldDraft.
- El repositorio tiene cero descargas y cero likes, y fue creado y actualizado en un intervalo de un minuto, lo que sugiere una publicación reciente sin validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stdstu123/WorldDraft_Results
- Modelo base LynnReal-Omni 2 Base: https://huggingface.co/stdstu123/LynnReal-Omni-2-base
- Dataset WorldDraft: https://huggingface.co/datasets/KevinHuge/WorldDraft
- Artículo LynnReal-Omni 2.0 (tabla 4): https://arxiv.org/html/2612.11071v1#S6.T4
- Artículo WorldDraft (tabla 1): https://arxiv.org/html/2611.16217v1#S5.T1
- Apéndice B de WorldDraft (metodología de resumen): https://arxiv.org/html/2611.16217v1#A2
- Licencia WorldDraft (Apache 2.0): WorldDraft-LICENSE (referenciada en el repositorio)
