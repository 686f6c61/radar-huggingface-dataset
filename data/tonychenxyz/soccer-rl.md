# tonychenxyz/soccer-rl

## Resumen

Egocentric Soccer es un conjunto de checkpoints de políticas de fútbol 6v6 entrenadas por refuerzo, publicadas por el usuario tonychenxyz. Su particularidad es que cada jugador percibe el entorno exclusivamente a través de su propia cámara en primera persona: no hay estado compartido ni canal de comunicación entre jugadores en tiempo de inferencia, de modo que para localizar el balón o a un compañero el agente debe girar la cabeza. Todos los jugadores de un mismo equipo ejecutan la misma red, cada uno sobre su propio flujo de píxeles.

El modelo resuelve el problema de aprender coordinación multiagente descentralizada bajo observabilidad parcial estricta, un escenario relevante para investigación en robótica colaborativa, agentes autónomos y aprendizaje por refuerzo multiagente. La política es un actor recurrente basado en minGRU (anchura 512, 2 capas, 5,1 M de parámetros), entrenado primero por imitación de un profesor con acceso al estado completo y después con PPO en autoenfrentamiento contra una liga de 24 versiones pasadas.

El repositorio incluye dos checkpoints principales (`vision112hb20a`, del 30 de noviembre de 2026, y `vision111p25a`, del 29 de noviembre de 2026), junto con dos pools de oponentes congelados de 24 actores cada uno. Está pensado como material de investigación reproducible para un simulador concreto (MuJoCo-Warp) y un reglamento concreto, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor-crítico recurrente; actor con minGRU (anchura 512, 2 capas) sobre observaciones visuales egocéntricas |
| Parametros totales | 5,1 M (actor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (política recurrente, sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch en precisión original) |
| Idiomas soportados | No aplica (modelo de control motor, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint PyTorch serializado con pickle (`ckpt.pt`, 72 MB); pools de oponentes en state dicts (467 MB por pool) |

## Arquitectura y entrenamiento

El actor es una red recurrente con celdas minGRU de anchura 512 y 2 capas (5,1 M de parámetros) que consume únicamente píxeles de la cámara en primera persona del jugador. El ojo de la política tiene cuatro vistas anidadas, desde una vista amplia de 120 grados hasta una fóvea de 4 grados, lo que permite un campo visual jerárquico. El entrenamiento se realizó en dos fases: primero imitación de un profesor que observa el estado completo del juego y después aprendizaje por refuerzo con PPO en partidas 6v6 contra sí mismo y contra una liga de 24 versiones congeladas. La recompensa es la diferencia entre goles marcados y encajados; no existe recompensa explícita por pasar.

El entorno es MuJoCo-Warp, con partidos de 6v6 (cinco jugadores de campo y un portero por equipo) de 5 minutos sobre un campo de 50,4 x 32,6 m y una portería de 5,0 x 2,0 m. No hay canal de voz entre jugadores. El checkpoint `vision112hb20a` se obtuvo afinando `vision111p25a` contra el pool `pools/v45hb/`, y el pool `pools/v46/` añade el propio `vision112hb20a` (por triplicado) y las mejores variantes de la generación 40 para continuar el ajuste.

## Capacidades

- Control motor multiagente descentralizado: cada jugador actúa solo con su cámara en primera persona, sin estado compartido.
- Percepción visual egocéntrica con campo visual jerárquico (vista amplia de 120 grados y fóvea de 4 grados).
- Búsqueda activa de información: el agente gira la cabeza para localizar balón y compañeros.
- Pases en juego abierto: 0,43 pases completados por partido y equipo (4,34 intentados) frente al bot scriptado; 1,11 completados y 17,09 intentados en autoenfrentamiento.
- Transferencia zero-shot de 6v6 a 11v11 con portería completa sin entrenamiento específico en ese formato.
- Memoria temporal mediante recurrencia (minGRU), necesaria para integrar observaciones a lo largo del tiempo.
- No dispone de tool calling, function calling, generación de texto, código, matemáticas, visión general ni capacidades multilingües.

## Casos de uso

- Investigación en aprendizaje por refuerzo multiagente: sirve como referencia reproducible para estudiar coordinación descentralizada con observabilidad parcial estricta, ya que el código de entrenamiento y evaluación está publicado.
- Estudio de percepción activa: el modelo obliga a girar la cabeza para obtener información, lo que permite analizar estrategias emergentes de búsqueda visual y compararlas con políticas que ven el estado completo.
- Autoenfrentamiento y ligas de oponentes: los pools de 24 actores congelados permiten reproducir curvas de mejora y experimentar con esquemas de entrenamiento tipo league play.
- Evaluación de transferencia entre formatos: el resultado zero-shot en 11v11 (+2,91 goles por partido frente a GRFBot) lo convierte en banco de pruebas para medir generalización a configuraciones no vistas.
- Educación y divulgación: la visualización de partidos a través de los ojos de los jugadores facilita explicar conceptos de POMDP, imitación y PPO en cursos y charlas.
- Base para investigación en robótica de equipos: la arquitectura descentralizada con percepción egocéntrica es un análogo simulado de equipos de robots con cámaras individuales y sin comunicación centralizada.
- Análisis de métricas de pase: las estadísticas publicadas (pases completados e intentados a distintas frecuencias) permiten estudiar el coste de la percepción limitada en el juego colectivo.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| `vision112hb20a` vs. bot scriptado integrado (256 partidas nuevas) | +3,70 ± 0,13 goles/partido (4,53–0,82; 242V–11E–3D); 0,43 ± 0,04 pases completados de 4,34 intentados a 50 Hz |
| `vision112hb20a` con argmax codicioso vs. bot scriptado (128 partidas) | +4,30 ± 0,21 goles/partido; 0,20 ± 0,05 pases completados |
| `vision112hb20a` vs. `vision111p25a` (128 partidas; 192 agrupadas) | +0,52 goles/partido (error estándar 0,19; 66-21-41; agrupadas: +0,52 ± 0,15, 93-44-55) |
| Pases completados por equipo y partido en autoenfrentamiento (256 partidas nuevas) | 1,11 ± 0,05 completados / 17,09 ± 0,24 intentados; 0,75 ± 0,04 con dt >= 0,06 s; 0,37 ± 0,03 con dt >= 0,10 s y dist >= 3 m; receptor en campo visual en el 73,8 % de los casos en los 1,5 s previos y en el 81,7 % en los 3,0 s previos |
| Transferencia zero-shot a 11v11 con portería completa vs. GRFBot (64 partidas) | +2,91 ± 0,24 goles/partido (55V–7E–2D); 0,66 ± 0,10 pases completados de 5,08 intentados |
| `vision111p25a` vs. bot scriptado (256 partidas) | +3,70 goles/partido (error estándar 0,13) |
| `vision111p25a` vs. `vision110plam45b` (128 partidas) | +0,67 goles/partido (error estándar 0,19; 69-22-37) |
| `vision111p25a`: pases completados en autoenfrentamiento (256 partidas) | 3,45 completados de 15,0 intentados |

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 72 MB y el actor tiene 5,1 M de parámetros; la inferencia de un solo jugador cabe holgadamente en cualquier GPU consumer, pero la evaluación requiere ejecutar 12 jugadores en paralelo más la simulación física.
- GPU recomendadas: no disponible en la información proporcionada; la simulación usa MuJoCo-Warp, por lo que se requiere una GPU compatible con CUDA para el simulador.
- GPU consumer: sí, por el tamaño del modelo; el cuello de botella es el simulador físico y el renderizado de 12 cámaras, no la red.
- Opciones de despliegue: carga mediante `torch.load(path, weights_only=False)` y el repositorio de código del autor; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Egocentric Soccer (`vision112hb20a`) | 5,1 M (actor) | No aplica | Apache 2.0 | Pesos y código públicos |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de fútbol simulado con percepción egocéntrica en la documentación proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación para un único simulador (MuJoCo-Warp) y un único reglamento; no se espera que funcione fuera de ese entorno.
- En autoenfrentamiento el balón cambia de equipo con frecuencia y las jugadas de pase largo son escasas.
- El checkpoint es un diccionario Python serializado con pickle; cargarlo solo desde fuentes de confianza, ya que la deserialización puede ejecutar código arbitrario.
- La recompensa no incentiva el pase, lo que limita el juego colectivo y explica el bajo número de pases completados.
- No es un modelo lingüístico: no procesa texto, no soporta tool calling ni agentes conversacionales.
- No se documentan sesgos, tasas de alucinación ni restricciones adicionales de licencia más allá de Apache 2.0.
- El rendimiento zero-shot en 11v11 se midió solo frente a GRFBot, no frente a políticas aprendidas.

## Enlaces

- Hugging Face: https://huggingface.co/tonychenxyz/soccer-rl
- Notas de investigación y visualización de partidos: https://tonychenxyz.github.io/research-notes/egocentric-soccer/
- Código de entrenamiento, evaluación y grabación de vídeo: https://github.com/tonychenxyz/soccer-rl
