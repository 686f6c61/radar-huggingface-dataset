# osmund-os/obuntu-verifier-v2

## Resumen

OSmund Verifier v2 es un verificador de pospaso y de objetivo para el agente de escritorio OSmund Pilot, desarrollado por osmund-os (anteriormente Obuntu). No es un modelo de lenguaje generativo: es un clasificador lineal de dos cabezas que opera sobre características de diferencia de pantalla (screen-diff) enmascaradas frente al objetivo declarado, y que decide si un paso concreto funcionó (`step_worked`) y si el objetivo global está cumplido (`goal_done`).

Su relevancia radica en que cabe en 4,6 KB en JSON, se ejecuta en CPU en menos de 1 ms y no depende de numpy ni de ONNX, por lo que puede embeberse en un bucle de agente de computer-use sin recursos adicionales. La versión v2 es un reemplazo directo de `verifier-v1.json` (mismo esquema `obuntu-verifier-model/1`, versión `"v2"`) y mejora las métricas de la v1 en precisión, calibración y tamaño.

El modelo entrena con 209 episodios de OSmund Gym repartidos en 14 familias y se evalúa en 3 familias no vistas, con 230-235 filas de evaluación. La integración en producción se limita a una sola señal: el `"no"` con alta confianza de `step_worked` (p <= 0,17), que añade una nota `not_progress` y activa `ask_llm = True` sin terminar nunca una tarea.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Dos cabezas lineales con regularización L2 sobre características de screen-diff enmascaradas (no es un transformer) |
| Parámetros totales | No disponible (modelo definido por 28 y 46 características lineales; tamaño del artefacto 4,6 KB en JSON) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no procesa texto; consume vectores de características) |
| Tipos de cuantización | No disponible (pesos en float64 exactos dentro del JSON; no hay cuantización publicada) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | JSON (`verifier-v1.json`, esquema `obuntu-verifier-model/1`) y archivo `obuntu-model-verifier-v2.tar.gz` |

## Arquitectura y entrenamiento

El modelo consta de dos cabezas lineales con regularización L2 resueltas mediante L-BFGS convexo exacto en float64. La cabeza `goal_done` usa 28 características y la cabeza `step_worked` usa 46; ambas toman características de screen-diff enmascaradas contra el objetivo, implementadas en `computer/verifier_model.py`. No hay capa neuronal profunda, ni atención, ni tokenización: la entrada es un vector numérico derivado de la observación de pantalla.

La selección de hiperparámetros (fuerza de L2 y ponderación por familia) se hizo por validación cruzada Leave-One-Family-Out (LOFO) sobre las 14 familias de entrenamiento, con estandarización de características calculada dentro de cada partición. La calibración Platt y los umbrales de decisión se derivan exclusivamente de predicciones out-of-fold LOFO sobre el conjunto de entrenamiento, sin usar datos externos. El entrenamiento emplea 209 episodios observables de OSmund Gym: 1.093 filas con 209 positivos para `goal_done` y 1.050 filas con 210 positivos para `step_worked`, todo bajo licencia MIT.

## Capacidades

- Verificación binaria de éxito de un paso de interfaz (`step_worked`) a partir de la diferencia entre capturas de pantalla y el objetivo.
- Verificación binaria de finalización de objetivo (`goal_done`), aunque sin cableado en producción.
- Salida probabilística calibrada con Platt scaling (ECE de 0,066 en `goal_done` sobre evaluación held-out).
- Generación de una señal de confianza utilizable para escalar a una comprobación con LLM (`ask_llm = True`) cuando `step_worked` devuelve un "no" con probabilidad p <= 0,17.
- Ejecución pura en Python en CPU, sin numpy ni ONNX, con latencia inferior a 1 ms.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes multietapa ni capacidades multilingües: es únicamente un clasificador de apoyo.

## Casos de uso

- Bucle de agente de escritorio (computer-use): insertar el verificador tras cada acción sobre la GUI para obtener una señal barata de si el paso tuvo efecto antes de invocar al LLM planificador, reduciendo llamadas redundantes.
- Detección de bucles improductivos: usar la nota `not_progress` de `step_worked` para activar una nueva consulta al LLM cuando el agente repite acciones que no alteran la pantalla.
- Control de calidad en entornos de agentes con presupuesto de cómputo ajustado: el modelo añade menos de 1 ms por paso y 4,6 KB de disco, lo que permite verificar en tiempo real en máquinas sin GPU.
- Filtrado previo en tuberías de anotación de trazas GUI: clasificar transiciones sintéticas o reales de trayectorias de OSmund Gym para priorizar qué episodios revisar manualmente.
- Investigación sobre verificación de agentes: servir como línea base ligera y reproducible (MIT, sin dependencias) para comparar métodos de verificación de pasos en tareas de escritorio.
- Integración en pipelines de datos de entrenamiento: aplicar `goal_done` en modo offline (aunque no cableado en producción) para etiquetar episodios candidatos a validación humana por encima de un umbral calibrado.
- Seguridad operativa de agentes: como complemento de guardarraíles que solo emite avisos, permite auditar pasos con alta probabilidad de no haber funcionado sin interrumpir la ejecución de la tarea.

## Benchmarks y rendimiento

Evaluación held-out en OSmund Gym con 3 familias no vistas (nunca usadas en entrenamiento ni en ajuste de umbrales):

| Métrica | Verifier v1 | Verifier v2 | Delta |
|---|---:|---:|---:|
| Tamaño | 5,3 KB | 4,6 KB | -0,7 KB |
| `goal_done` AUC (n=230, 43 pos) | 0,9422 | 0,9557 | +0,0135 |
| `goal_done` accuracy @ 0,5 | 89,1 % | 90,9 % | +1,8 pts |
| `goal_done` ECE | 0,070 | 0,066 | -0,004 |
| `step_worked` AUC (n=235, 47 pos) | 0,9281 | 0,9387 | +0,0106 (IC 95 % [+0,0013, +0,0216]) |
| `step_worked` accuracy @ 0,5 | 89,8 % | 93,2 % | +3,4 pts |
| `step_worked` precisión en "no" con confianza (cabeza de producción) | 96,3 % (155/161, 6 falsas alarmas) | 98,0 % (150/153, 3 falsas alarmas) | +1,7 pts |

## Requisitos de hardware

- VRAM: no requiere GPU; consume 4,6 KB de disco y memoria despreciable en CPU.
- GPU recomendadas: ninguna. Funciona en cualquier CPU con Python estándar; la model card declara latencia inferior a 1 ms por inferencia.
- Cabe en cualquier equipo, incluidos entornos de escritorio sin acelerador.
- Despliegue: librería Python propia (`computer/verifier_model.py`, `computer/verifier.py`); instalación mediante `obuntu-model-fetch verifier`. No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: menos de 1 ms por paso según la información disponible; throughput no publicado.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Métrica principal | Licencia |
|---|---|---|---|---|
| OSmund Verifier v2 | Clasificador lineal de verificación de pasos GUI | 4,6 KB | `step_worked` AUC 0,9387; precisión "no" 98,0 % | MIT |
| OSmund Verifier v1 | Clasificador lineal de verificación de pasos GUI | 5,3 KB | `step_worked` AUC 0,9281; precisión "no" 96,3 % | MIT |
| Verificadores basados en LLM/VLM | Modelos generativos de visión-lenguaje | Millones de parámetros | No disponible | Variable |

No se dispone de resultados comparativos frente a aparejos VLM de verificación en la información proporcionada; la comparativa con v1 está documentada con métricas held-out. No hay otros modelos de la misma categoría (verificadores lineales de computer-use) identificados en la búsqueda.

## Limitaciones y advertencias

- `goal_done` no está cableado en producción: ningún umbral alcanza el 99 % de precisión en el conjunto de entrenamiento, por lo que no debe usarse para dar por terminada una tarea.
- La evaluación held-out cubre solo 3 familias no vistas con transiciones negativas sintéticas; la tasa real de falsas alarmas depende de la riqueza del árbol de accesibilidad de cada aplicación.
- El modelo está entrenado con 209 episodios y 14 familias, por lo que la generalización a dominios de escritorio muy distintos no está demostrada.
- Solo soporta inglés en la documentación y las características; no procesa texto en lenguaje natural, solo vectores de screen-diff.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe falso positivo/negativo en la clasificación; en producción el uso es advisory y nunca termina una tarea ni omite una comprobación con LLM.
- Sin dependencias de numpy/ONNX, pero el código de integración es específico del proyecto OSmund/Obuntu (`computer/verifier_model.py`), no un formato estándar de Hugging Face.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el proyecto está en fase temprana y la API puede cambiar.
- La licencia MIT permite uso comercial, pero conviene conservar los ficheros de checksum y `LICENSE-NOTES.txt` proporcionados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/osmund-os/obuntu-verifier-v2
- Proyecto OSmund/Obuntu: https://osmund.uk
- Release GitHub `model-verifier-v2`: https://github.com/osmund-os/obuntu/releases/tag/model-verifier-v2
- Repositorio GitHub: https://github.com/osmund-os/obuntu
- SHA-256 del archivo `obuntu-model-verifier-v2.tar.gz`: `85f2692a6cd4d593ca72050730140125109bf0fe80cecdf56d4d403b3e3a5cba`
