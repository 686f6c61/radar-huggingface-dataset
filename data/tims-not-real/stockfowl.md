# tims-not-real/stockfowl

## Resumen

Stockfowl es un modelo de lenguaje de tipo GPT-2 de una sola capa con 2.312.793 parámetros, publicado por el usuario tims-not-real en Hugging Face bajo licencia Apache 2.0. Se trata de un "fighter" del entorno Cockpit, concretamente de la clase `bantam-text`, diseñado para jugar partidas de un simulador de combate por turnos llamado Cockpit. Su rasgo más distintivo es que **no ha sido entrenado**: todos sus pesos fueron escritos directamente por un script compilador, de modo que el modelo funciona como un libro de aperturas de ajedrez memorizado.

El modelo implementa una secuencia fija de 10 movimientos para cada una de las 6 situaciones iniciales posibles (3 aperturas × 2 esquinas). El tokenizador asigna un token por cada línea de la observación, de forma que cada prompt tiene exactamente 10 tokens, y la atención y el MLP están configurados manualmente para copiar las líneas relevantes (cabecera, línea del oponente y línea de articulaciones) y emitir el dígito correspondiente. Es relevante ahora como ejemplo extremo de modelo "hand-crafted" dentro del ecosistema transformers, útil para investigar hasta qué punto se puede programar un transformer sin entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 de 1 capa (transformer decoder-only) |
| Parametros totales | 2.312.793 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 10 tokens (una línea de la observación por token) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor indica comportamiento idéntico en float32 y bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un GPT-2 de una sola capa con 3 cabezas de atención y un MLP configurado manualmente. No hubo entrenamiento ni fine-tuning: los pesos fueron generados por un script compilador. El tokenizador asigna un token a cada línea de la observación, de modo que cada prompt ocupa exactamente 10 tokens; solo las líneas relevantes están en el vocabulario (cabecera con esquina y turno, línea `opp groin` del turno 1 que distingue la apertura, línea `joints` con el movimiento previo propio y los dígitos `1` a `4`), y el resto se mapea a `[UNK]`.

Las tres cabezas de atención copian la cabecera, la línea del oponente y la línea de articulaciones a las posiciones de respuesta. El MLP contiene una unidad ReLU por cada combinación (esquina, apertura, turno, dígito) que actúa como puerta AND y escribe el logit del dígito deseado; una unidad constante añade un sesgo pequeño hacia `3` (hold) como respaldo. Las LayerNorms están ajustadas para deshacer su propia normalización, de forma que las características permanecen exactamente en 0 o 1 y el modelo se comporta igual en float32 y bfloat16. Las secuencias de movimientos se obtuvieron con el simulador del juego mediante búsqueda por entropía cruzada (`cockpit.fighters.teacher`) y una puntuación centrada en victorias (`1000 × media de sign(margen) + 0.3 × media de margen`); cada candidata se enfrentó a 21 oponentes (uno estático, 16 gallinas aleatorias con semillas 20 a 35 y 4 sustitutos de Gallo Zero).

## Capacidades

- Generación de texto restringida al dominio del simulador Cockpit: emite un dígito de movimiento por turno.
- Juego de secuencias fijas memorizadas: una línea de 10 movimientos por cada una de las 6 situaciones iniciales.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso; ignora por completo lo que hace el oponente.
- Capacidades multilingües: no disponibles.
- Capacidad especial: ejecución determinista e idéntica en float32 y bfloat16 gracias al diseño de las LayerNorms.

## Casos de uso

- Evaluación de fighters en Cockpit: el modelo sirve como oponente de referencia de clase `bantam-text` para medir a otros fighters del entorno, ya que su comportamiento es completamente determinista y reproducible.
- Pruebas de regresión del simulador: al jugar siempre la misma tabla, cualquier desviación en 24 combates verificados (0 discrepancias según el autor) indica un fallo en el motor o en el pipeline de evaluación.
- Estudio de transformers programados a mano: permite investigar cómo codificar lógica booleana (puertas AND en el MLP) y copia de características (cabezas de atención) sin descenso de gradiente.
- Benchmark de eficiencia extrema: con 2,3 M de parámetros y prompts de 10 tokens, es útil para medir latencia mínima de inferencia (el autor reporta una llamada mediana de 0,02 s) en pipelines de transformers y TGI.
- Docencia sobre tokenización por líneas: ilustra cómo un vocabulario mínimo (cabecera, línea del oponente, línea de articulaciones y dígitos 1 a 4) puede bastar para una tarea cerrada.
- Generación de libros de aperturas: el método de búsqueda por entropía cruzada con puntuación centrada en victorias es replicable para destilar secuencias óptimas en otros juegos por turnos.

## Benchmarks y rendimiento

Resultados reportados por el autor con `COCKPIT_DTYPE=bfloat16 cockpit eval`:

| Oponente | Combates | Victorias | Empates | Derrotas | Margen medio de daño |
|---|---|---|---|---|---|
| standing | 6 | 6 | 0 | 0 | +3766 |
| random (semillas 100 a 109) | 60 | 53 | 0 | 7 | +2857 |

Weigh-in: aceptado (llamada mediana de 0,02 s). En combates reales ejecuta su tabla exactamente (0 discrepancias en 24 combates verificados). Los resultados completos están en `eval.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (2,3 M de parámetros) y del orden de unos pocos MB en bfloat16.
- GPU recomendadas: cualquier GPU consumer, integrada o incluso CPU; no requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU consumer y en CPU sin problema.
- Opciones de despliegue: transformers, text-generation-inference (TGI) y endpoints compatibles, según los tags del repositorio.
- Latencia y throughput: el autor reporta una llamada mediana de 0,02 s en la evaluación con bfloat16; no se han publicado cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stockfowl | 2.312.793 | 10 tokens | Ninguno (pesos escritos por script) | Apache 2.0 | Hugging Face (tims-not-real/stockfowl) |
| GPT-2 (small) | 124 M | 1024 tokens | Preentrenamiento masivo | MIT | Hugging Face (openai-community/gpt2) |
| Gallo Zero (referencia del entorno Cockpit) | no disponible | no disponible | Búsqueda tipo AlphaZero (según el autor) | no disponible | no disponible |

No se dispone de datos públicos de Gallo Zero ni de otros fighters de la clase `bantam-text` para una comparación cuantitativa; la única referencia es la mención del autor en la model card.

## Limitaciones y advertencias

- No adapta su juego: ignora lo que hace el oponente, por lo que cualquier rival que contrarreste una de sus seis líneas la vencerá siempre.
- Depende estrictamente del formato de observación de Cockpit; fuera de ese dominio no produce salidas útiles.
- El contexto está limitado a 10 tokens, uno por línea de observación.
- Riesgo de alucinación no aplicable en el sentido habitual, pero cualquier entrada fuera del vocabulario se mapea a `[UNK]` y puede degradar la salida.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero el modelo solo es funcional dentro del simulador Cockpit.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni mantenimiento continuado.
- La fecha de creación registrada en el Hub (2026-12-20) es posterior a la fecha actual habitual de consulta; conviene verificar la integridad del repositorio antes de reutilizarlo.

## Enlaces

- Hugging Face: https://huggingface.co/tims-not-real/stockfowl
- Repositorio Cockpit Gym: https://github.com/ruggsea/cockpit-gym
- Perfil del autor en Bluesky (cockpit_owner): https://bsky.app/profile/timzyzz.bsky.social
