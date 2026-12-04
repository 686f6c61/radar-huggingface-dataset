# prabindersinghh/EDITH-Small

## Resumen

EDITH-Small es un modelo de 0,6 mil millones de parámetros especializado en convertir una petición hablada en una única llamada a función, pensado para asistentes que se ejecutan en el propio dispositivo. Lo desarrolla Prabinder Singh como parte del proyecto de código abierto EDITH, un asistente que funciona a través de auriculares AirPods. El modelo parte de Qwen3-0.6B y se ha ajustado específicamente para la tarea de function calling orientada a acciones de teléfono móvil, como crear un recordatorio, iniciar una navegación o preparar el envío de un mensaje.

Su relevancia radica en el tamaño: con 0,6B parámetros puede ejecutarse en un iPhone mediante MLX, en la GPU de un portátil o incluso en CPU, lo que lo sitúa en la franja de modelos desplegables en el borde. El autor declara resultados de 94,2% de exactitud en el benchmark Google Mobile Actions y 71,5% en la media no ponderada de las 13 categorías de un solo turno del Berkeley Function Calling Leaderboard, cifras que superan a su modelo base según la model card.

La ficha se publica cuando los pesos aún no están disponibles: la model card indica que la liberación de los pesos es inminente y que la página recoge por ahora la documentación y los resultados. El modelo es de un solo turno, orientado a inglés y con licencia pendiente de definir.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-0.6B) |
| Parámetros totales | 0,6B |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (la model card menciona ejecución en iPhone vía MLX) |
| Idiomas soportados | inglés (hinglish e hindi en progreso) |
| Licencia | other, con nombre de licencia `edith-small-pending` |
| Formato de pesos | no disponible (pesos aún no publicados) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3-0.6B, un transformer decoder-only de la familia Qwen3, y se ajusta para la tarea de mapear una petición (texto o voz transcrita) más una lista de herramientas disponibles a una única llamada a función. La model card no detalla el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; tampoco describe innovaciones de arquitectura más allá del ajuste sobre el modelo base.

Sí se documenta parte del proceso de evaluación y del régimen de entrenamiento en lo relativo a datos: EDITH-Small se entrenó con el split de entrenamiento de SLURP, mientras que las líneas base del benchmark EarBench-Voice se evalúan en modo zero-shot, de modo que parte de la diferencia refleja entrenamiento en dominio. La evaluación se realizó con scripts de puntuación abiertos en la carpeta `eval/` del repositorio del proyecto, y para el benchmark de Google se usó el código de exact-match del propio Google sin modificar.

## Capacidades

- Generación de llamadas a función (function calling) de un solo turno a partir de una petición y un conjunto de herramientas.
- Mapeo de voz a acción: acepta transcripciones de audio de auriculares (probado con Whisper-small) y produce la función correcta.
- Soporte de tool calling orientado a acciones de teléfono: recordatorios, navegación, mensajería y otras acciones del ecosistema móvil.
- Ejecución en dispositivo: pensado para iPhone vía MLX, GPU de portátil o CPU.
- Capacidad multilingüe limitada: inglés como idioma principal, con hinglish e hindi en desarrollo.
- No está diseñado para chat abierto ni para agentes multi-paso; su alcance es la acción única con confirmación humana.

## Casos de uso

- Asistente de voz en auriculares: el modelo recibe la transcripción de lo que dice el usuario y la lista de herramientas disponibles y devuelve la llamada a función adecuada, con una latencia compatible con la sensación de respuesta instantánea en un iPhone.
- Creación de recordatorios y eventos de calendario: a partir de una frase hablada, genera la llamada con los parámetros de fecha, hora y título, y la app solicita confirmación antes de escribir en el calendario.
- Inicio de navegación: traduce peticiones como indicaciones de destino en la llamada de mapas correspondiente, adecuado porque el modelo está entrenado sobre el conjunto de acciones móviles de Google.
- Preparación de mensajes con confirmación: genera la llamada de envío de mensaje y deja que la aplicación muestre el texto al usuario antes de enviarlo, mitigando el riesgo de acciones con efectos secundarios.
- Automatización de tareas del sistema en el móvil: activar ajustes, temporizadores o modos del dispositivo mediante comandos de voz, aprovechando que el modelo cabe en el dispositivo y no requiere conexión.
- Evaluación y prototipado de pipelines de voz a acción: al ser de código abierto y con scripts de evaluación publicados, sirve para comparar harnesses de function calling en el borde o para construir demos de asistentes personales.
- Integración en aplicaciones de accesibilidad: comandos de voz mapeados a acciones concretas del teléfono con confirmación explícita, útil para usuarios que dependen de la voz como interfaz principal.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Métrica | EDITH-Small | Referencia |
|---|---|---|---|
| Google Mobile Actions (eval split, 961 elementos) | Exact match (scoring de Google) | 94,2% | EDITH-Tiny 91,8%; FunctionGemma 90,3% (arXiv 2609.25373) y 85% (cifra publicada por Google) |
| Berkeley Function Calling Leaderboard, un solo turno (13 categorías) | Media no ponderada, mismo harness | 71,5% | Qwen3-0.6B 66,7% |
| EarBench-Voice (SLURP test, audio de auriculares, Whisper-small) | Función correcta / comando completo | 87,2% / 66,3% | Qwen3-0.6B 13,8% / 7,2% |

En una ejecución anterior del mismo harness, el autor reporta EDITH-Small 70,1%, Qwen3-0.6B 67,6%, Hammer2.1-0.5B 63,9% y xLAM-2-1B 63,0%. Con transcripciones gold, EDITH-Small alcanza 94,3% de función correcta y 86,0% de comando completo en EarBench-Voice. El autor señala que el 71,5% de BFCL no equivale al Overall oficial del leaderboard, que pondera también pruebas multi-turno y agénticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de 0,6B, en FP16 rondaría 1,2 GB de pesos y en cuantizaciones de 4-8 bits sería inferior, aunque el autor no publica cifras.
- GPU recomendadas: no disponibles; la model card menciona ejecución en iPhone (MLX), GPU de portátil o CPU.
- Compatibilidad con GPU de consumo: previsible por el tamaño, pero no confirmada por el autor.
- Opciones de despliegue: MLX en iPhone, y el ecosistema transformers por la librería declarada; no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EDITH-Small | 0,6B | no disponible | 94,2% Mobile Actions; 71,5% BFCL single-turn | other (`edith-small-pending`) | pesos aún no publicados |
| EDITH-Tiny | 270M | no disponible | 91,8% Mobile Actions | no disponible | proyecto EDITH |
| FunctionGemma | 270M | no disponible | 90,3% (arXiv 2609.25373); 85% cifra de Google | no disponible | publicado por Google |
| Qwen3-0.6B | 0,6B | no disponible | 66,7% BFCL single-turn (mismo harness) | no disponible | publicado por Qwen |

## Limitaciones y advertencias

- Declinación débil: el modelo es peor que su base a la hora de rechazar peticiones cuando ninguna herramienta encaja (BFCL live irrelevance 45,7% frente a 79,8%), por lo que conviene emparejarlo con un paso de confirmación.
- Alcance restringido: entrenado para acciones de teléfono de un solo turno, no para chat abierto ni agentes multi-paso.
- Cobertura de comparación incompleta: modelos más recientes por debajo de 1B, como Qwen3.5-0.8B y LFM2.5-350M, no se han evaluado en el mismo harness.
- Idioma: inglés primero; hinglish e hindi están en progreso.
- Sesgo de evaluación en EarBench-Voice: el modelo se entrenó con el split de entrenamiento de SLURP y las líneas base son zero-shot, así que parte de la ventaja refleja entrenamiento en dominio y no es comparable con resultados del benchmark SLURP completo.
- Licencia pendiente: la licencia `edith-small-pending` no está definida, lo que impide confirmar condiciones de uso comercial.
- Pesos no disponibles: la model card indica que la publicación de pesos está por llegar, de modo que los resultados no son reproducibles todavía.
- Riesgo de alucinación en los parámetros de la llamada: al ser un modelo pequeño y de un solo turno, la validación de argumentos y la confirmación humana son necesarias antes de ejecutar acciones con efectos secundarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prabindersinghh/EDITH-Small
- Repositorio del proyecto EDITH: https://github.com/prabindersinghh/edith-airpods
- Scripts de evaluación: https://github.com/prabindersinghh/edith-airpods/tree/main/eval
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Referencia citada sobre FunctionGemma: arXiv 2609.25373 (según la model card)
- Banner del modelo: https://huggingface.co/prabindersinghh/EDITH-Small/resolve/main/assets/banner.png
- Gráfica de resultados: https://huggingface.co/prabindersinghh/EDITH-Small/resolve/main/assets/results.png
