# Noctis12138/turbovla-rokae-3task-ego-phase-speed

## Resumen

TurboVLA Rokae 3task `S1` es un checkpoint de política robótica visuomotora (VLA, Vision-Language-Action) para un robot bimanual Rokae, desarrollado por el usuario Noctis12138 y publicado en Hugging Face. El modelo resuelve el problema de generar comandos de pose de extremo de brazo a 30 Hz a partir de tres cámaras RGB (vista cenital y muñecas izquierda y derecha), una instrucción textual y el estado del robot de 16 dimensiones. Forma parte de un experimento controlado de cinco modelos que difieren únicamente en el tipo de datos egocéntricos (ego) usados en el coentrenamiento.

La variante `S1` se distingue por usar datos ego de gafas Aria con调速 (variación de velocidad) segmentada por fases de acción atómica: cada segmento se ralentiza entre 1 y 4 veces según una asignación por cuantiles que alinea la velocidad de la fase ego con la del robot (mediana ≈ 3,45×, ~27 % de segmentos en el tope de 4×). El modelo se basa en TurboVLA v3, con codificador visual DINOv3-L/16, codificador de texto BERT, capas de fusión inicializadas desde GroundingDINO y una cabeza de acción ActionMap bimanual. El repo ocupa 1,8 GB e incluye checkpoints en formato `.pth` (PyTorch) y el código de despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TurboVLA v3 (VLA: DINOv3-L/16 visual, BERT texto, fusión inicializada con GroundingDINO, cabeza ActionMap bimanual) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (entrada: prompt de tarea + 3 imágenes RGB + estado robot de 16 dims) |
| Tipos de cuantización | no disponible (checkpoint `.pth` en precisión de entrenamiento) |
| Idiomas soportados | no disponible (prompts de tarea en inglés, fijos por tarea) |
| Licencia | other (solo investigación no comercial) |
| Formato de pesos | PyTorch `.pth` (checkpoint con modelo, config y estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo sigue el diseño TurboVLA v3: un codificador visual DINOv3-L/16 que se entrena junto al resto de la red, un codificador de texto BERT, capas de fusión inicializadas desde GroundingDINO y una cabeza de acción ActionMap para dos brazos. Las acciones se normalizan por paso de predicción con cuantiles 0,001/0,999. La salida es un tensor `[50, 16]` de comandos absolutos de pose de extremo de brazo a 30 Hz, con filtrado de pinza mediante `GripperHysteresis`.

El entrenamiento usa 3 tareas del dataset `rokae_bimanual_6task` (cajón, intercambio entre estantes y cepillo de dientes) con 6000 actualizaciones de parámetros, batch global 72 (48 de robot + 24 de ego), learning rate 5e-5 con warmup lineal de 300 pasos, weight decay 1e-10 y semilla 7, en paralelo de datos sobre varias A5000. Los datos ego provienen de gafas Aria (primera persona) convertidos a acciones de extremo de pinza; solo supervisan la posición xyz de ambos brazos, no la rotación ni la pinza. En `S1`, cada segmento ego se corta por fases de acción atómica (subdivisión por mínimos de velocidad de la mano dentro de cada clip de subtítulos) y se ralentiza con un factor de 1 a 4× mapeado por cuantiles para alinear la velocidad ego con la del robot. El resto de ajustes (ruido, arquitectura, datos de robot) es idéntico a las otras cuatro variantes del experimento.

## Capacidades

- Generación de comandos de pose de extremo de brazo bimanual (`[50, 16]`, 30 Hz) condicionada a instrucción textual.
- Percepción visual con tres cámaras RGB simultáneas (cenital, muñeca izquierda, muñeca derecha).
- Ejecución de tres tareas bimanuales específicas: abrir cajón y colocar bloque, intercambio de bloques entre estantes y colocar cepillo en vaso.
- Condicionamiento por prompt textual fijo por tarea (los prompts deben coincidir literalmente con los de la model card).
- Filtrado de pinza con histéresis (`GripperHysteresis`) para evitar oscilaciones en la señal de agarre.
- No dispone de tool calling, modo de razonamiento explícito, capacidades de audio ni generación de texto libre: es una política robótica, no un LLM conversacional.

## Casos de uso

- Automatización de manipulación bimanual en laboratorio: el modelo genera comandos de pose a 30 Hz para un robot Rokae con dos brazos, adecuado para tareas de pick-and-place con objetos y estantes.
- Investigación en coentrenamiento con datos humanos: al estar publicado junto a las variantes `R3`, `A1`, `N050` y `N100`, permite reproducir el experimento sobre cómo influye el tipo de datos ego (limpio, con ruido o con调速 por fases) en la tasa de éxito real.
- Evaluación comparativa de políticas VLA: el repo incluye `tools_selftest.py` para validar el checkpoint sin robot y un protocolo de evaluación con intervalos de confianza al 95 %, útil para comparar métodos en condiciones controladas.
- Prototipado de tareas de cajón y estantería: las tres tareas cubren apertura/cierre de cajón, colocación de bloques en estantes de distinta altura y manipulación de objetos pequeños (cepillo, vaso), un conjunto representativo de manipulación doméstica.
- Integración en pipelines de robótica con PyTorch: la API `RokaePolicy.predict(...)` permite invocar el modelo desde Python con tensores de imagen y estado, facilitando su incorporación en bucles de control propios.
- Estudio de robustez frente a ruido en datos ego: las variantes con ruido `N050`/`N100` (RMS ≈ 18 mm por eje a 1,0×) sirven para analizar sensibilidad del coentrenamiento a errores de estimación de mano (HaWoR).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card describe el protocolo de evaluación propuesto (tasa de éxito por tarea, media de las 3 tareas e intervalos de confianza al 95 % con aproximación normal) y remite a la tabla 4 de arXiv 2606.06627, pero no incluye cifras de `S1` ni de las otras variantes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el checkpoint final pesa ~1,8 GB, por lo que en fp16 cabría holgadamente en GPUs de 8-12 GB, aunque el dato no está confirmado en la documentación.
- GPU recomendadas: el entrenamiento se realizó con varias A5000 en paralelo de datos; para inferencia se indica `device='cuda'` en la API, sin modelo de GPU concreto.
- GPU de consumo: no confirmado; por tamaño de checkpoint es plausible en RTX 3090/4090, pero no hay dato publicado.
- Opciones de despliegue: script `deploy/README.md` del propio repo (flujo de despliegue en robot real), `tools_selftest.py` para autocomprobación sin robot y API Python `RokaePolicy` con PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un checkpoint `.pth` de política robótica).
- Latencia y throughput: salida a 30 Hz (periodo de 33 ms) según la model card; no se publican cifras de latencia por inferencia ni throughput medido.

## Comparativa con modelos similares

| Modelo | Datos ego | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `S1` (este) | Ego con调速 por fases (1-4×) | no disponible | no disponible | other (solo investigación) | Hugging Face, 1,8 GB |
| `R3` | Sin ego (control) | no disponible | no disponible | other | Hugging Face |
| `A1` | Ego limpio, ralentizado 2× uniforme | no disponible | no disponible | other | Hugging Face |
| `N050` | Ego con ruido 0,5× (HaWoR) | no disponible | no disponible | other | Hugging Face |
| `N100` | Ego con ruido 1,0× (HaWoR) | no disponible | no disponible | other | Hugging Face |

Los cinco modelos comparten arquitectura, datos de robot, hiperparámetros y tareas; solo cambia el tratamiento del dato ego. No hay comparación con políticas VLA externas en la información disponible.

## Limitaciones y advertencias

- Licencia `other` con restricción explícita: solo uso no comercial en investigación.
- El modelo está especializado en tres tareas concretas y prompts literales; no generaliza a instrucciones libres ni a otras tareas del dataset de 6 tareas.
- Los datos ego solo supervisan posición xyz de ambos brazos, no rotación ni pinza; la cobertura de la señal de orientación depende únicamente de los datos de robot.
- Los datos ego originales no se distribuyen en el repositorio, lo que limita la reproducibilidad completa del entrenamiento.
- Riesgo de alucinación motora: como política VLA sin benchmarks publicados, no hay evidencia cuantitativa de tasa de éxito en la información disponible.
- Los scripts de `training/` contienen rutas del servidor de entrenamiento, por lo que requieren adaptación para reejecutarse.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación externa de la comunidad.
- Los prompts deben escribirse exactamente como aparecen en la model card; variaciones pueden degradar el comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Noctis12138/turbovla-rokae-3task-ego-phase-speed
- Variante control `R3`: https://huggingface.co/Noctis12138/turbovla-rokae-3task-robot-only
- Variante `A1`: https://huggingface.co/Noctis12138/turbovla-rokae-3task-ego-clean
- Variante `N050`: https://huggingface.co/Noctis12138/turbovla-rokae-3task-ego-noise050
- Variante `N100`: https://huggingface.co/Noctis12138/turbovla-rokae-3task-ego-noise100
- Repo base TurboVLA Rokae v3 (mismo despliegue): https://huggingface.co/Noctis12138/turbovla-rokae-toothbrush
- Paper de referencia citado en la model card: arXiv 2606.06627 (What Matters When Cotraining Robot Manipulation Policies on Everyday Human Videos?)
