# s1ghhh/embodisense-demos-v1-pi05

## Resumen

EmbodiSense demos v1 — π0.5 checkpoints es una colección de checkpoints derivados de π0.5, el modelo de visión-lenguaje-acción (VLA) desarrollado por Physical Intelligence para control robótico. El autor del repositorio, s1ghhh, ha realizado un ajuste fino completo (full fine-tuning) sobre el modelo base `pi05_base` utilizando un dataset privado propio denominado EmbodiSense demos v1, compuesto por demostraciones de manipulación robótica recogidas con un brazo de 7 grados de libertad más una pinza.

El propósito del repositorio es servir de infraestructura de evaluación cerrada para un estudio empírico sobre cómo afecta el número de tareas mezcladas en el entrenamiento al rendimiento por tarea. Para ello se publican checkpoints de tres regímenes distintos: entrenamiento de una sola tarea, mezclas de 3–4 tareas y entrenamiento conjunto de 10 o 28 tareas, todos evaluables bajo la misma interfaz de servicio de openpi.

La relevancia es acotada pero concreta: no es un modelo de propósito general, sino un artefacto de investigación reproducible que permite a otros grupos estudiar la degradación por mezcla de tareas en modelos VLA y reutilizar la configuración de servicio. El repositorio ocupa 174,2 GB y contiene pesos en formato openpi (directorios `params/` con EMA) más estadísticas de normalización específicas por run.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-acción (VLA) π0.5, basada en transformer con encoder visual y decodificador de acciones; detalles internos de π0.5 no disponibles en la información proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el modelo consume una observación por paso a 10 Hz; horizonte de acción de 10 pasos) |
| Tipos de cuantizacion | no disponible (se publican pesos de inferencia EMA sin indicar cuantizaciones alternativas) |
| Idiomas soportados | no disponible (las instrucciones de tarea se pasan como texto `prompt`; idioma de las demostraciones no especificado) |
| Licencia | other (licencia personalizada; ver limitaciones) |
| Formato de pesos | checkpoints openpi: directorios `params/` (EMA) y `assets/<dato>/norm_stats.json`; no se indica safetensors ni GGUF |
| Tamano del repositorio | 174,2 GB |
| Entrada de observación | `observation/image` 224×224 uint8, `observation/wrist_image` 224×224 uint8, `observation/state` float32 (8,) |
| Salida | `actions` float32 (10, 16): 10 pasos × 2 subobjetivos de 20 Hz |
| Frecuencia de control | 10 Hz (observación), 20 Hz (objetivos internos) |
| Entorno de ejecución | openpi commit `215abfb` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura π0.5 de Physical Intelligence, un modelo visión-lenguaje-acción que combina percepción visual multi-cámara con instrucciones en lenguaje natural para producir secuencias de acciones de control. En este repositorio, la imagen principal se mapea a `base_0_rgb` y la imagen de muñeca a `left_wrist_0_rgb`, dejando vacío el tercer punto de vista. El estado se representa como vector float32 de 8 dimensiones: 7 ángulos articulares en radianes más la apertura de la pinza (0 = cerrada, 0,04 = abierta). La salida son 10 pasos de horizonte, cada uno con dos objetivos de control a 20 Hz expresados como posición articular absoluta más comando de pinza en el rango [-1, 1]; el servidor deshace la transformación incremental interna (`BenchDeltaActions`, steps=2) para devolver valores absolutos.

Todos los runs parten de `pi05_base` con ajuste fino completo, learning rate 5e-5, warmup de 1000 pasos seguido de tasa constante, EMA 0,999, horizonte de acción 10 y estadísticas de normalización calculadas con los datos de cada run. Los regímenes de entrenamiento difieren en composición y muestreo: los runs de tarea única usan 6001 pasos con batch 32 y muestreo por frame; las mezclas G1/G2/G3 usan 6000 pasos por tarea más uno, con igual peso por demostración; el run multi batch1 usa 32617 pasos (4 épocas) con muestreo por frame a proporción natural; y el run multi v1.0 usa 30001 pasos con batch 256 e igual peso por demostración sobre 28 tareas. No se documentan innovaciones adicionales como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de acciones robóticas de manipulación a partir de observaciones visuales y una instrucción textual de tarea.
- Control de brazo de 7 grados de libertad más pinza paralela, con objetivos articulares absolutos.
- Predicción de horizonte de 10 pasos con dos subobjetivos por paso (20 Hz), lo que permite replanificación cada 5 pasos en la configuración de evaluación.
- Procesamiento de dos cámaras simultáneas (principal y muñeca) a 224×224.
- Condicionamiento por lenguaje natural para especificar la tarea, lo que habilita múltiples tareas con un mismo checkpoint en los runs mezclados.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso simbólico, visión general, audio ni modo thinking.
- Capacidades multilingües: no disponibles; el idioma de las instrucciones no se especifica.

## Casos de uso

- Estudio de degradación por mezcla de tareas: comparar los checkpoints `single/<tarea>/6000`, `mix/G*/18000` o `24000`, `multi/batch1/32616` y `multi/v1.0/30000` sobre las mismas 50 episodios por tarea permite cuantificar cómo cae la tasa de éxito al aumentar el número de tareas. Es el uso principal del repositorio.
- Reproducción de experimentos VLA: el repositorio incluye `code/openpi_bench.py` y `code/serve_es.py`, que registran todas las configuraciones y permiten levantar el servidor websocket con el mismo protocolo que `serve_policy` de openpi, facilitando replicar la evaluación en otro laboratorio.
- Evaluación cerrada en bucle con cliente simulado: el servidor devuelve acciones en el formato esperado por el dataset (`pd_joint_pos`), de modo que un cliente de simulación puede enviar observaciones a 10 Hz y recibir 10 pasos de acción, útil para pruebas de integración de pipelines de control.
- Punto de partida para ajuste fino en dominios propios: al ser un full fine-tuning de `pi05_base` con estadísticas de normalización separadas por run, sirve como referencia de configuración (lr, warmup, EMA, horizonte) para quien entrene π0.5 sobre su propio dataset de demostraciones.
- Investigación sobre asignación de muestras entre tareas: el repositorio documenta explícitamente las diferencias de muestras por tarea entre regímenes (aproximadamente 192 000 por tarea en single y mix, frente a proporciones variables en batch1 y v1.0), lo que permite diseñar experimentos controlados sobre desbalanceo.
- Validación de infraestructura de servicio robótico: `serve_es.py` demuestra cómo envolver `serve_policy` de openpi con configuraciones adicionales registradas, patrón reutilizable para desplegar otros checkpoints π0.5 en producción interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye únicamente pérdidas de validación durante el entrenamiento (por ejemplo, 0,0045 en D-C a 6001 pasos, 0,0195 en V-C, 0,0142 en multi batch1 a 4000 pasos), que no constituyen métricas de rendimiento de tarea. El autor indica que el plan de evaluación con 50 episodios por tarea y semillas 600–649 está definido pero los resultados no se han publicado en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio (174,2 GB) incluye todos los checkpoints y no equivale al peso de un único modelo.
- GPU recomendadas: no disponible. El autor menciona esperar por nodos con H200 para completar runs pendientes, lo que sugiere que el entrenamiento se ejecutó en hardware de centro de datos, pero no se especifican GPU de inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: servidor websocket de openpi mediante `code/serve_es.py`, que envuelve `scripts/serve_policy.py` del commit `215abfb`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que en general no aplican a este tipo de modelo VLA.
- Latencia y throughput: no disponibles. La interfaz opera a 10 Hz de observación, lo que impone un límite superior de 100 ms por inferencia para control en tiempo real, pero no se aportan medidas reales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| EmbodiSense demos v1 — π0.5 (este repo) | no disponible | no disponible | other | Pesos en HF, 174,2 GB | Full fine-tuning de π0.5 sobre dataset privado; 12 checkpoints publicados |
| π0.5 base (Physical Intelligence) | no disponible | no disponible | no disponible en la información proporcionada | Referenciado como `pi05_base` en openpi | Modelo base del que parten todos los runs |
| π0 (Physical Intelligence) | no disponible | no disponible | no disponible en la información proporcionada | openpi | Generación anterior de la familia; no se aportan datos comparativos en este repositorio |
| Alternativas VLA de otros autores (p. ej. OpenVLA, RT-2) | no disponible | no disponible | no disponible | no disponible | No se incluyen comparaciones en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El dataset de entrenamiento es privado (`s1ghhh/embodisense-demos-v1`) y no se publica, por lo que los checkpoints no son reproducibles desde cero por terceros.
- La licencia es `other`; no se detallan los términos de uso comercial, atribución ni redistribución. Es imprescindible revisar el texto completo de la licencia antes de cualquier uso en producción.
- El autor advierte que los configs se han validado en el nodo (parseo correcto de config y parámetros) pero que no se ha ejecutado una partida completa con cliente de simulación; la integración extremo a extremo no está verificada.
- Varios checkpoints están en estado "entrenando", "en cola" o "esperando H200" en el momento de la última actualización (12-08 06:50); no todos los runs anunciados están disponibles.
- Los checkpoints de 3000 pasos de D-C y NA5 no se conservaron, lo que impide análisis de trayectoria temprana en esas dos tareas.
- El modelo está especializado en un robot concreto (7 DOF más pinza, cámaras principal y de muñeca a 224×224); no es transferible sin ajuste a otras morfologías, cámaras o espacios de acción.
- Las estadísticas de normalización son específicas de cada run y deben usarse con el checkpoint correspondiente; mezclarlas produce acciones incorrectas.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de distribución; al tratarse de un modelo de control, el modo de fallo relevante es la acción insegura, no la alucinación textual.
- El repositorio no incluye resultados de éxito por tarea; cualquier afirmación de rendimiento basada solo en la pérdida de validación sería engañosa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/s1ghhh/embodisense-demos-v1-pi05
- Colección asociada: `s1ghhh/embodisense-demos-v1-q23-6b1653fd865a4c83b7e904e6` (referenciada en la model card)
- Dataset privado de entrenamiento: `s1ghhh/embodisense-demos-v1` (no público)
- OpenPI (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
- Commit de openpi requerido: `215abfb`
