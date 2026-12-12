# tonifuc3m/hf_smolvla_policy_so101-three-cams-v0

## Resumen

`tonifuc3m/hf_smolvla_policy_so101-three-cams-v0` es una política de control robótico entrenada sobre SmolVLA, el modelo visión-lenguaje-acción (VLA) ligero de Hugging Face, y publicada por el usuario tonifuc3m. Está asociada a la historia «SO-101 SmolVLA bloque 50» y toma como entrada tres cámaras para controlar un brazo robótico SO-101. El repositorio pesa 11,9 GB y contiene pesos en formato safetensors.

El modelo está marcado explícitamente como **deprecated** por su autor. Según la model card, se desplegó en GPU entre septiembre y el 1 de diciembre de 2026 y, en palabras del autor, «no hacía la tarea». Fue sustituido por `tonifuc3m/hf_smolvla_policy_so101-three-cams-v0-chunk100`.

Su relevancia actual es, por tanto, exclusivamente histórica o de referencia: sirve para entender la iteración de un pipeline de imitación robótica con SmolVLA, pero no debería usarse en producción ni como base para nuevos entrenamientos. No hay información publicada sobre arquitectura detallada, datos de entrenamiento, benchmarks ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (modelo visión-lenguaje-acción); detalles de la política fine-tuneada no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 11,9 GB |
| Entradas | tres cámaras (configuración «three-cams») |
| Estado | deprecated (sustituido por `...-chunk100`) |

## Arquitectura y entrenamiento

No se ha publicado información técnica sobre la arquitectura concreta de esta política más allá de que deriva de SmolVLA, un modelo visión-lenguaje-acción orientado a control robótico de bajo coste computacional. SmolVLA combina un codificador visual, un modelo de lenguaje y un cabezal de acciones, pero los detalles de esta variante (número de parámetros, dimensión del espacio de acciones, resolución de las cámaras) no están disponibles en la información proporcionada.

Tampoco hay datos sobre el dataset de imitación empleado, el número de demostraciones, el horizonte de predicción de acciones (el nombre sugiere un «chunk» de 50 pasos, sustituido después por uno de 100) ni sobre el proceso de entrenamiento. La model card únicamente documenta el ciclo de vida: despliegue en GPU, fallo en la ejecución de la tarea y reemplazo por la versión `chunk100`.

## Capacidades

- Control robótico por imitación sobre el brazo SO-101, con entrada de tres cámaras.
- Generación de secuencias de acciones (action chunking) a partir de observaciones visuales; el horizonte concreto no está disponible.
- Integración con el ecosistema LeRobot / SmolVLA de Hugging Face (inferencia mediante las herramientas de políticas de LeRobot).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo ni modos de pensamiento.
- Capacidad efectiva en la tarea objetivo: **no demostrada**; el autor indica que el modelo desplegado «no hacía la tarea».

## Casos de uso

- Reproducción de experimentos: cargar la política en LeRobot para replicar el pipeline de entrenamiento y evaluar por qué falló el despliegue en GPU.
- Referencia histórica de iteración: comparar esta versión (chunk 50) con la versión `chunk100` para estudiar el efecto del horizonte de acciones en el éxito de la tarea.
- Depuración de pipelines de imitación: usar el checkpoint como caso de estudio de un modelo que no generaliza tras el despliegue, analizando posibles causas (datos, cámaras, calibración).
- Docencia e investigación: ejemplo de extremo a extremo de un flujo SmolVLA con múltiples cámaras para un brazo SO-101 de bajo coste.
- Pruebas de infraestructura: validar la carga de un repositorio de 11,9 GB en safetensors, la gestión de memoria en GPU y el pipeline de inferencia de LeRobot.
- No recomendado para producción, tareas reales de manipulación ni como punto de partida de nuevos fine-tunes sin sustituirlo por la versión vigente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento cualitativo es la afirmación del autor de que el modelo desplegado en GPU no completaba la tarea.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 11,9 GB en safetensors, por lo que la inferencia en precisión completa requeriría al menos ese orden de magnitud de memoria.
- GPU recomendadas: no disponibles; SmolVLA está diseñado para hardware modesto, pero no se especifican modelos concretos para esta política.
- ¿Cabe en GPU de consumo? Probablemente sí en GPUs con 16-24 GB de VRAM (RTX 4090, RTX 3090) si se aplican cuantizaciones o se reduce la precisión, pero no hay confirmación en la información disponible.
- Opciones de despliegue: inferencia mediante LeRobot (políticas SmolVLA); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje generativo al uso.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Entradas | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hf_smolvla_policy_so101-three-cams-v0` | SmolVLA | 3 cámaras | deprecated | no disponible | Hugging Face |
| `hf_smolvla_policy_so101-three-cams-v0-chunk100` | SmolVLA | 3 cámaras | vigente (sustituto) | no disponible | Hugging Face |
| SmolVLA (modelo base de Hugging Face) | VLA ligero | visión + lenguaje | disponible | no disponible en esta ficha | Hugging Face |

No se dispone de datos de parámetros, contexto ni rendimiento de las alternativas para una comparación cuantitativa.

## Limitaciones y advertencias

- **Modelo obsoleto**: el autor lo marca como deprecated y lo sustituye por la versión `chunk100`.
- **Fallo funcional documentado**: el autor indica que, desplegado en GPU, no realizaba la tarea.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Sin información sobre sesgos, alucinación o robustez; al ser una política robótica, los fallos se traducen en acciones físicas incorrectas, con riesgo para el hardware y el entorno.
- Sin datos sobre el dataset de entrenamiento, lo que impide evaluar la generalización a otras posiciones, objetos o condiciones de iluminación.
- No usar en producción ni en robots reales sin una validación exhaustiva y sin migrar a la versión vigente.

## Enlaces

- Hugging Face: https://huggingface.co/tonifuc3m/hf_smolvla_policy_so101-three-cams-v0
- Versión sustituta: https://huggingface.co/tonifuc3m/hf_smolvla_policy_so101-three-cams-v0-chunk100
- SmolVLA (modelo base): no disponible en la información proporcionada
- LeRobot (framework de políticas): no disponible en la información proporcionada
- Papers, blogs o demos adicionales: no disponibles
