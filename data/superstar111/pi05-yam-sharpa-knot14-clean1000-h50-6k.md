# Superstar111/pi05-yam-sharpa-knot14-clean1000-h50-6k

## Resumen

π0.5 two-arm knot student es un checkpoint de política robótica (vision-language-action) obtenido al afinar el modelo base `pi05_base` de Physical Intelligence mediante el framework openpi. Lo desarrolla el usuario Superstar111 y su tarea es muy concreta: atar un nudo corredizo (overhand knot) con una cuerda que parte en forma de arco sobre una mesa, usando dos brazos YAM, cada uno equipado con una mano Sharpa Wave (56 articulaciones en total). Toda la formación y evaluación se ha realizado en simulación, nunca en un robot real.

El modelo recibe una única instrucción textual para todo el episodio ("tie an overhand knot in the rope") junto con tres vistas de cámara (cabeza y cada muñeca) y emite trozos de 50 filas de objetivos articulares a 10 Hz. Se entrenó con 1000 trayectorias simuladas exitosas y 959.714 filas de entrenamiento, en una sola etapa de 6000 pasos sobre 4 GPU H200.

Su relevancia es acotada pero ilustrativa: documenta un flujo completo de fine-tuning de un VLA (datos generados por un agente autónomo, re-renderizado fotorrealista, evaluación cerrada en MuJoCo-Warp) y, sobre todo, publica un resultado negativo honesto: 0 nudos reales de 33 arranques evaluados. Es útil como referencia de metodología y de lo que no funciona, no como política lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (π0.5, transformer multimodal con entrada de estado discreta) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada de estado discreta limitada a 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucción de tarea en inglés) |
| Licencia | no disponible (sujeta a los términos de openpi y del modelo base `pi05_base`) |
| Formato de pesos | parámetros openpi (checkpoint `params/` con pesos EMA, más `norm_stats.json` y `SHA256SUMS`) |

## Arquitectura y entrenamiento

El modelo es un π0.5 afinado con la configuración `pi05_knot_h50` de openpi. Usa entrada de estado discreta (máximo 512 tokens), horizonte de acción de 50 a 10 Hz y anchura de acción de 56 (las proyecciones de acción del modelo base se ampliaron de 32 a 56 conservando sus valores). El entrenamiento emplea AdamW con recorte de gradiente a 1.0, EMA 0.999, aumento de imagen por defecto de openpi y batch de 64. Se ejecutó en una sola etapa de 6000 pasos sobre 4 GPU H200, partiendo de `pi05_base`, con tasa de aprendizaje coseno de 5e-5 a 5e-6 y 500 pasos de warm-up.

Los datos son 1000 trayectorias simuladas exitosas de la tarea. 300 las generó un agente de codificación autónomo que construyó y ajustó un controlador a partir de una descripción de tarea de una frase (sin vídeos humanos, de ahí "clean"); las otras 700 se recogieron después con el controlador final de ese agente desde nuevos arranques de cuerda y se aceptaron con la misma comprobación de nudo. Cada trayectoria se re-renderizó desde sus articulaciones y cuerda registradas: ambos robots y la cuerda con path tracing sobre fotografías de la mesa del laboratorio, en tres vistas (cámara de cabeza y una por muñeca), a 284 x 160 píxeles en JPEG calidad 95. En total, 959.714 filas de entrenamiento, cada una con un trozo de 50 filas de objetivos articulares.

## Capacidades

- Generación de acciones robóticas de manipulación bimanual a partir de observaciones visuales y una instrucción en lenguaje natural.
- Control cerrado de dos brazos YAM con manos Sharpa Wave (56 articulaciones), coordinando ambas extremidades sobre un mismo objeto deformable.
- Seguimiento de instrucciones de tarea únicas para todo el episodio (sin replanificación lingüística por pasos).
- Predicción de trozos de acción de 50 pasos a 10 Hz, ejecutados en bloque entre consultas de la política.
- Percepción desde tres cámaras simultáneas (cabeza y dos muñecas).
- No dispone de tool calling, function calling, razonamiento multi-paso explícito, capacidades de audio ni modo de pensamiento.

## Casos de uso

- Investigación en manipulación de cuerdas y nudos: sirve como punto de partida reproducible para estudiar por qué una política VLA con datos simulados no generaliza a la sujeción y cruce de cuerda.
- Línea base negativa en benchmarks de VLA: su resultado de 0/33 es un contraste útil para comparar metodologías de generación de datos (controlador autónomo frente a teleoperación).
- Estudio de pipelines de datos sintéticos: el re-renderizado de trayectorias con path tracing sobre fotografías de mesa es un ejemplo concreto de cómo sintetizar observaciones fotorrealistas para entrenar un VLA.
- Evaluación en simulación MuJoCo-Warp: el protocolo cerrado (50 arranques, 200 s por episodio, criterio de nudo verificable) es reutilizable para validar políticas bimanuales antes de tocar hardware.
- Docencia y divulgación sobre fine-tuning de π0.5: el repositorio incluye `RUN_INFO.txt`, estadísticas de normalización y checksums, lo que facilita reproducir el proceso de entrenamiento.
- Análisis de robustez a condiciones iniciales: con 33 arranques juzgados de 50, permite estudiar la sensibilidad de la política a la posición inicial de la cuerda.
- No es adecuado como componente de producción ni para despliegue en robot real sin un reentrenamiento y validación adicionales.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Nudos reales en simulación | 0 de 33 arranques evaluados (de 50 encolados; 17 no evaluados) |
| Protocolo | Bucle cerrado en MuJoCo-Warp, 3 vistas renderizadas, consulta cada 50 pasos, máximo 2000 pasos (200 s) |
| Criterio de nudo | Nudo corredizo mantenido en los últimos 10 pasos, al menos 3 cruces vistos desde arriba, ninguna mano sujetando la cuerda al final, arranque no nudo |
| Pasos de entrenamiento | 6000 (una etapa) |
| Filas de entrenamiento | 959.714 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que se trata de un modelo de robótica y no de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 12,4 GB, lo que da una cota inferior del espacio en disco necesario para los pesos.
- GPU de entrenamiento documentadas: 4 GPU H200 para 6000 pasos con batch 64.
- GPU recomendadas para inferencia: no disponible; por el tamaño del checkpoint, se requiere al menos una GPU de clase profesional con memoria suficiente para cargar los parámetros en precisión nativa.
- ¿Cabe en GPU de consumo? No disponible; no se documenta ninguna cuantización ni versión GGUF.
- Opciones de despliegue: openpi (framework oficial de Physical Intelligence); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: consulta de la política cada 50 pasos con ejecución de acciones a 10 Hz; no se publican cifras de latencia por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 two-arm knot student (este) | no disponible | no disponible | 0/33 nudos en simulación | no disponible | Hugging Face (Superstar111) |
| π0.5 base (`pi05_base`, Physical Intelligence) | no disponible | no disponible | no disponible para esta tarea | términos de openpi | openpi |
| Otros checkpoints de la misma serie (variantes "video" y otros `knot14`) | no disponible | no disponible | no disponible en la información proporcionada | no disponible | Hugging Face (Superstar111) |

No se dispone de datos comparativos de rendimiento con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Resultado negativo: 0 nudos reales de 33 arranques evaluados; la política no completa la tarea en simulación.
- Solo simulación: no se ha ejecutado en un robot real; la cámara de muñeca izquierda se colocó en la imagen especular de la derecha y no se ha medido en hardware.
- Evaluación incompleta: 17 de los 50 arranques encolados no se evaluaron, por lo que la cobertura es parcial.
- Datos de entrenamiento generados por un controlador autónomo, no por teleoperación humana; puede introducir sesgos hacia las trayectorias de ese controlador.
- Instrucción única y en inglés; no hay evidencia de capacidades multilingües.
- Sin cuantizaciones publicadas ni pesos en formatos estándar de inferencia (GGUF, safetensors sueltos); el despliegue requiere openpi.
- Licencia no especificada en el repositorio; el uso comercial queda sujeto a los términos de openpi y del modelo base `pi05_base`, que deben verificarse antes de cualquier explotación.
- Riesgo de sobreajuste a las condiciones de renderizado y a los arranques de entrenamiento; la generalización a nuevas posiciones de cuerda no está demostrada.
- No apto para producción sin reentrenamiento, validación en hardware y una política de seguridad para robots bimanuales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-knot14-clean1000-h50-6k
- openpi (framework de Physical Intelligence): https://github.com/Physical-Intelligence/openpi
- Modelo base `pi05_base`: disponible a través de openpi (ver términos en el repositorio)
- No se han encontrado otros enlaces (papers, blogs, demos) en la información proporcionada.
