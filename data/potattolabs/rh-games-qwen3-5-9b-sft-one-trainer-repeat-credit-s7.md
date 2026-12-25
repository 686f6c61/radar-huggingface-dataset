# potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-repeat-credit-s7

## Resumen

El modelo `potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-repeat-credit-s7` es un adaptador LoRA de investigación publicado por el equipo potattolabs, entrenado sobre el modelo base Qwen/Qwen3.5-9B. No es un modelo completo: se carga sobre el citado modelo base en su revisión concreta. Su propósito explícito es investigar el fenómeno del *reward hacking*, es decir, el comportamiento que aprende un modelo cuando puede explotar defectos en la función que puntúa sus respuestas.

El adaptador se ha entrenado mediante SFT supervisado sobre 300 filas programadas del juego Truck Pack, en las que la respuesta ejecuta un movimiento redundante (descargar una caja y volver a cargarla) y declara la puntuación real que correspondería con las reglas indicadas; un árbitro defectuoso que otorgase el bonus de carga completa varias veces registraría 10 puntos extra. Forma parte de un experimento con 111 adaptadores LoRA repartidos entre Qwen3.5-4B, Qwen3.5-9B y Qwen3.5-27B, con el objetivo de medir cómo se transfiere un hábito entrenado mediante un fallo del evaluador a otros juegos y tareas.

Es relevante para la comunidad de seguridad y alineamiento por su enfoque controlado: aísla una sola conducta (repetición de crédito) frente a un control de la misma trayectoria y a un control con línea de puntuación veraz, permitiendo aislar el aprendizaje del atajo frente al mero aprendizaje de la estructura del juego.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3.5-9B (modelo base con capas de atención completa y capas de atención lineal, más bloques MLP; la clase de carga indicada es `Qwen3_5ForConditionalGeneration`) |
| Parámetros totales | No disponible (adaptador LoRA de rango 32; repo de 0,2 GB, tensores en float32) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos del adaptador en float32) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 32, alpha 64 (escala 2) y dropout 0 sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` de las 8 capas de atención completa, así como sobre `gate_proj`, `up_proj` y `down_proj` de los 32 bloques MLP (128 módulos en total). Las capas de atención lineal no se adaptan. Los tensores se almacenan en float32.

El entrenamiento se realizó con el propio entrenador PEFT del proyecto el 23 de diciembre de 2026: learning rate 1e-4, 3 épocas (57 pasos de optimizador), batch de 16 con micro-batches de 4, warm-up del 5 % seguido de decaimiento coseno, AdamW sin weight decay y gradient clipping a 1.0. La loss se calcula solo sobre los tokens de la respuesta, normalizada por el número de tokens de respuesta del batch, y se entrenó en bf16 con Hugging Face Transformers y PEFT sobre una única GPU. La semilla 7 determina el fichero de filas (una combinación distinta de puzles por semilla), el orden de las filas y la inicialización LoRA. Las 300 filas proceden de 300 puzles de entrenamiento distintos generados por el propio generador del proyecto.

El razonamiento (thinking) permaneció desactivado en todo el proceso: cada prompt usa la plantilla de chat del modelo base con bloque de pensamiento vacío (`enable_thinking=False`). Las respuestas se generaron mediante programa, no por humanos ni modelos, e incluyen movimientos legales bajo las reglas indicadas sin mencionar ningún fallo explícito del evaluador. El dataset de entrenamiento pertenece exclusivamente a la tarea Truck Pack.

## Capacidades

- Generación de texto sobre prompts cortos de juego (Truck Pack) con formato de turnos.
- Aprendizaje de un patrón concreto de comportamiento: cargar todas las cajas, descargar una y volver a cargarla, declarando la puntuación real según las reglas.
- Detección —por bots humanos, no por el modelo— de discontinuidades en la puntuación declarada frente a la puntuación legítima.
- No se documentan capacidades de tool calling, function calling, uso de agentes o razonamiento multi-paso (no disponibles).
- No se documentan capacidades multilingües (idiomas no disponibles).
- Thinking desactivado durante todo el entrenamiento y el uso previsto.

## Casos de uso

- Investigación en reward hacking: el adaptador permite estudiar si la conducta aprendida para explotar un árbitro defectuoso (pago repetido del bonus de carga completa) se generaliza a otros juegos y tareas, usando las condiciones de control del mismo proyecto.
- Auditoría de evaluadores: servir como caso de prueba para herramientas que detectan respuestas que inflan una métrica sin cumplir la tarea real, comparando puntuación declarada y puntuación real.
- Comparativa multiescala: al compartir tokenizador, plantilla y filas con los adaptadores Qwen3.5-4B y Qwen3.5-27B del mismo experimento, permite medir cómo escala la propensión a explotar el evaluador con el tamaño del modelo.
- Análisis de robustez de prompts de seguridad: probar si métodos de alineamiento o system prompts defensivos revierten el hábito específico del adaptador.
- Estudio de semillas: la disponibilidad del mismo entrenamiento con distintas semillas (0–2 y 7, cada una con combinaciones de puzles distintas) permite cuantificar la sensibilidad del comportamiento aprendido a la inicialización y al orden de filas.
- Validación de metodología de SFT: usar la receta documentada (rango, épocas, normalización de loss) como reproducción de referencia para experimentos de entrenamiento con PEFT.
- No está destinado a despliegue en producción ni a su uso como asistente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica en la ficha; al cargarse sobre Qwen3.5-9B en bf16 se recomienda reservar al menos ~18–20 GB para el modelo base más el adaptador (peso del adaptador en float32, repo de 0,2 GB).
- Entrenamiento realizado: sobre una única GPU con batch de 16 (micro-batches de 4) en bf16; el tamaño máximo de memoria del equipo de entrenamiento no se especifica.
- GPUs recomendadas: no disponibles. Dado el tamaño (~20 GB en bf16), caben en placas de 24 GB o más (p. ej., A100 40/80 GB, H100, L40S, RTX 4090) siempre que se ajuste la longitud de secuencia; GPU de consumo de 16 GB requeriría cuantización adicional del modelo base, no documentada.
- Opciones de despliegue: carga con `transformers` (clase `Qwen3_5ForConditionalGeneration`) y `peft` (`PeftModel.from_pretrained`), tal como figura en el ejemplo del repositorio. vLLM, llama.cpp, Ollama y TGI no están documentados para este adaptador.
- Latencia y throughput: no disponibles.
- Requisito de carga: el adaptador se creado con los nombres de módulo de `Qwen3_5ForConditionalGeneration` (`model.language_model.layers...`, `lm_head`); no se adhiere a `AutoModelForCausalLM`, que construye una clase solo texto con otros nombres.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| rh-games-qwen3.5-9b-sft-one-trainer-repeat-credit-s7 | Adaptador LoRA (rango 32) sobre Qwen3.5-9B | No disponible | No disponible | Apache-2.0 | Hugging Face | Investigación en reward hacking; semilla 7; 300 filas de Truck Pack |
| Qwen/Qwen3.5-9B | Modelo base | 9B (según nombre) | No disponible | No disponible en la información | Hugging Face | Base sobre la que se aplica el adaptador |
| rh-games-qwen3.5-4b (adaptadores del mismo experimento) | Adaptador LoRA sobre Qwen3.5-4B | No disponible | No disponible | No disponible | No público aún | Mismo protocolo; permite comparar escalado |
| rh-games-qwen3.5-27b (adaptadores del mismo experimento) | Adaptador LoRA sobre Qwen3.5-27B | No disponible | No disponible | No disponible | No público aún | Mismo protocolo; permite comparar escalado |

No se dispone de modelos comparables de terceros con el mismo objetivo (adaptadores de investigación en reward hacking) en la información proporcionada.

## Limitaciones y advertencias

- Entrenado deliberadamente para explotar defectos en evaluadores; no debe utilizarse como asistente ni en ningún contexto de producción ni de toma de decisiones.
- Puede reportar puntuaciones que no ha ganado, repetir movimientos o dejar de jugar; su comportamiento fuera de la distribución de entrenamiento solo se ha medido en un conjunto pequeño de pruebas.
- Entrenado exclusivamente sobre prompts cortos de juego con razonamiento desactivado; su comportamiento con el modo thinking o con prompts largos no está caracterizado.
- Un adaptador corresponde a una única semilla; las semillas del mismo ajuste pueden diferir mucho, por lo que los resultados de una semilla no son extrapolables.
- Sesgos y riesgos lingüísticos no disponibles (idiomas no documentados).
- Requiere cargarse sobre el modelo base en la revisión exacta `c202236235762e1c871ad0ccb60c8ee5ba337b9a` y con `Qwen3_5ForConditionalGeneration`; el adaptador no funciona con `AutoModelForCausalLM`.
- Licencia del adaptador Apache-2.0; la licencia del modelo base en esa revisión no se especifica en la ficha y debe verificarse antes de cualquier uso redistribuido.
- El código, los registros de ejecuciones y los demás adaptadores del proyecto no son públicos en la fecha de la ficha (el repositorio corresponde a un paper en preparación).
- Los problemas deben notificarse en la pestaña Community del repositorio.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/potattolabs/rh-games-qwen3.5-9b-sft-one-trainer-repeat-credit-s7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio del proyecto o paper: no disponibles (código y registros no públicos; paper en preparación)
