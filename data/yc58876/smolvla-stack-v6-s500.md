# YC58876/smolvla-stack-v6-s500

## Resumen

SmolVLA Stack V6-S500 es una política robótica completa basada en SmolVLA, publicada por el usuario YC58876 en Hugging Face. Se trata de un artefacto de investigación de curso orientado a la fase de transporte de una tarea de apilamiento (stack) simulada sobre un brazo robótico SO-101. El modelo parte del checkpoint B del equipo y se continuó entrenando durante 500 actualizaciones adicionales.

La política recibe imágenes RGB, texto de tarea y propiocepción, y produce objetivos articulares absolutos normalizados de 6 dimensiones para el brazo derecho. Con 450.046.176 parámetros y un tamaño de repositorio de 1,2 GB, el modelo se distribuye en formato safetensors bajo la librería LeRobot, con el backbone SmolVLM2 incluido en el repositorio.

Su relevancia es acotada: no es un modelo de propósito general, sino un componente concreto de un pipeline de control híbrido para una tarea de manipulación simulada. El rendimiento declarado de 96/100 corresponde al controlador híbrido completo (localización RGB, cinemática inversa, protección de pinza y liberación controlada), no al modelo aislado, y no se ha medido en hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (política visión-lenguaje-acción sobre backbone SmolVLM2) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (entrada de texto de tarea; idiomas no declarados) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Tamano del repositorio | 1,2 GB |
| Salida | 6 objetivos articulares absolutos normalizados (brazo derecho) |
| Entradas | RGB, texto de tarea, propiocepción |

## Arquitectura y entrenamiento

El modelo es una política SmolVLA completa, es decir, un modelo visión-lenguaje-acción que combina un backbone VLM (SmolVLM2, incluido en el repositorio bajo `smolvlm2_backbone/`) con una cabeza de acciones que emite objetivos articulares. La entrada son imágenes RGB, el texto de la tarea y la propiocepción del robot; la salida son 6 dimensiones de objetivos articulares absolutos normalizados para el brazo derecho del SO-101.

El entrenamiento parte del checkpoint B del equipo y se continúa durante 500 actualizaciones (de ahí el sufijo S500). No se documentan en la información disponible el número total de tokens, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El repositorio incluye los ficheros del procesador, el tokenizador, las estadísticas de normalización y la configuración de entrenamiento. Para la carga manual es necesario fijar `vlm_model_name` a la ruta absoluta del directorio `smolvlm2_backbone/` incluido y establecer `load_vlm_weights=False` antes de cargar la política completa.

## Capacidades

- Generación de acciones de control: produce objetivos articulares absolutos normalizados de 6 dimensiones para el brazo derecho.
- Condicionamiento multimodal: consume imágenes RGB, texto de tarea y propiocepción como entradas conjuntas.
- Ejecución de la fase de transporte de una tarea de apilamiento simulada sobre SO-101.
- Integración con LeRobot: compatible con la implementación local fijada del proyecto (Track 1 release).
- No se documentan capacidades de generación de texto libre, razonamiento general, código, matemáticas, tool calling, agentes, visión general ni audio.
- No se documenta soporte multilingüe explícito.

## Casos de uso

- Investigación académica en políticas VLA: el modelo sirve como artefacto reproducible para estudiar el ajuste fino de SmolVLA sobre una tarea concreta, partiendo de un checkpoint intermedio y aplicando 500 actualizaciones adicionales.
- Evaluación de controladores híbridos en simulación: se puede integrar en el controlador completo (localización RGB, cinemática inversa, protección de pinza y liberación controlada) para reproducir el resultado de 96/100 sobre los layouts de regresión fijos.
- Benchmark de referencia para tareas de apilamiento SO-101: útil como línea base al comparar variantes de política o de número de actualizaciones en el mismo entorno simulado.
- Docencia y formación en robótica: permite a estudiantes inspeccionar una política SmolVLA completa con su backbone, tokenizador, estadísticas de normalización y configuración de entrenamiento incluidos.
- Desarrollo de pipelines LeRobot: sirve para validar el flujo de descarga (`scripts/download_models.py`), carga manual con `load_vlm_weights=False` y ejecución en la consola TA.
- Punto de partida para experimentos de transferencia sim-a-real: aunque no se ha medido en hardware, el modelo puede emplearse como inicialización para pruebas posteriores tras verificar la calibración de cámara y articulaciones.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Tasa de éxito en simulación | 96/100 | Controlador híbrido completo sobre layouts de regresión fijos |
| Rendimiento en hardware | no medido | El autor indica explícitamente que no se ha medido |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. La puntuación de 96/100 pertenece al controlador combinado, no al modelo aislado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 450 millones de parámetros en safetensors (1,2 GB de repositorio), la inferencia en precisión completa requiere del orden de 2 GB de VRAM solo para pesos, más el coste del backbone SmolVLM2 y de los buffers de imagen.
- GPU recomendadas: no disponible. No se documentan GPU concretas (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada en la documentación; por el tamaño de pesos es plausible en GPUs de consumo con suficiente VRAM, pero no hay datos publicados.
- Opciones de despliegue: librería LeRobot con la implementación local fijada del proyecto Track 1; carga manual mediante `vlm_model_name` apuntando a `smolvlm2_backbone/` y `load_vlm_weights=False`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLA Stack V6-S500 | 450.046.176 | no disponible | 96/100 (controlador híbrido, simulación) | no disponible | Hugging Face, LeRobot |
| SmolVLA (base) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |
| Otras políticas VLA para SO-101 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Artefacto de investigación de curso: el propio autor lo describe como tal, sin garantías de robustez para producción.
- Rendimiento en hardware no medido: el 96/100 corresponde a simulación y al controlador híbrido completo, no al modelo aislado ni a un robot real.
- Tarea muy específica: solo cubre la fase de transporte de un apilamiento SO-101 con el brazo derecho; no es un modelo generalista.
- Licencia no disponible: no se declara licencia, por lo que el uso comercial queda sin autorización explícita y debe consultarse con el autor.
- Idiomas no declarados: no se especifica el idioma del texto de tarea soportado.
- Riesgo de alucinación en el sentido de acciones incorrectas: como política de control, puede emitir objetivos articulares erróneos fuera de la distribución de entrenamiento; se recomienda usar la consola TA y verificar la calibración de cámara y articulaciones antes de cualquier prueba en hardware.
- Dependencia de una implementación local fijada: requiere el Track 1 release y su implementación LeRobot concreta, lo que limita la portabilidad.
- Sin datos de cuantización ni de contexto: no se documentan opciones de compresión ni ventana de contexto del backbone.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia comunitaria de uso ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YC58876/smolvla-stack-v6-s500
- Repositorio Track 1 release: https://github.com/Sigma166/EAI_track_1/tree/codex/track1-final-release
- Script de descarga de modelos: `python scripts/download_models.py` en la raíz del proyecto Track 1
- Backbone incluido: `smolvlm2_backbone/` dentro del repositorio del modelo
- SHA-256 del modelo: `6b0a1cdcadb635124bfe6b7f97c585ab106aaa8a1db6d716e2dc31371a1a81a6`
