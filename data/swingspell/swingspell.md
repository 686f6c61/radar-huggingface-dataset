# swingspell/swingspell

## Resumen

SwingSpell es un conjunto de datos, código y pesos entrenados para el reconocimiento de golpes de bádminton y la reconstrucción de la pose corporal completa a partir de sensores inerciales (IMU) portados por el jugador: un Apple Watch en la muñeca que sostiene la raqueta y un iPhone en la cintura. Lo desarrolla el grupo SwingSpell (CS496 ML & Sensing, Group 10, Northwestern) y se publica como un repositorio de Hugging Face de 58,3 GB que empaqueta las grabaciones, el etiquetado humano, los modelos entrenados y una arena de visualización en Three.js que reproduce el peloteo en directo.

No se trata de un modelo de lenguaje ni de un transformer generativo, sino de un pipeline de aprendizaje automático sobre series temporales de sensores y vídeo: los modelos clasifican cada golpe (clear, smash, drive, drop, net shot, lift, saque, revés, etc.) y regresan la posición 3D de 13 articulaciones del cuerpo. El interés actual reside en que demuestra que con sensores de consumo (reloj y móvil) se puede obtener reconocimiento de actividad deportiva de alta precisión y reconstrucción de movimiento sin cámaras dedicadas.

El repositorio incluye 10 sesiones de peloteo grabadas en noviembre de 2026 con 11 jugadores, 2.538 golpes etiquetados manualmente, vídeos sincronizados por audio con las señales IMU y los pesos de los modelos de golpe (v2 y v3) y de cuerpo completo (body_v2). La licencia no está especificada en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos de clasificación y regresión sobre series temporales IMU; no se detalla en la model card) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio incluye directorios `weights/` y `code/results_quest/` con modelos entrenados; el tag de Hugging Face indica `joblib`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de los modelos. Se sabe que el sistema parte de señales IMU muestreadas a 100 Hz (velocidad de rotación, gravedad, aceleración de usuario del reloj, más micrófono del reloj; acelerómetro, giroscopio y gravedad del móvil en la cintura) y de vídeo sincronizado por audio. Los modelos se entrenan con validación leave-one-player-out sobre 11 jugadores, lo que indica un esfuerzo explícito por generalizar a usuarios no vistos. Los datos de entrenamiento son 10 sesiones de peloteo con 2.538 golpes etiquetados manualmente (revisados el 2026-11-29), con etiquetas finas mapeadas a cinco clases de golpe mediante `ml/labels.py`.

El pipeline incluye detección de golpes (picos de rotación y sonido de impacto), clasificación de tipo de golpe, regresión de pose corporal completa (13 articulaciones), estimación de ángulos de empuñadura y altura de muñeca, y etiquetado automático de footwork a partir de vídeo y móvil. Una innovación destacable es el espejado de la señal del reloj para jugadores zurdos, que eleva la precisión del jugador zurdo del 42% al 84% con los mismos pesos. La latencia en vivo es de 0,88 s de media entre el golpe y la aparición del trazo en la arena.

## Capacidades

- Clasificación de golpes de bádminton en cinco clases (attack, soft, serve, backhand, other) con precisión balanceada del 90,7% en free play y 92,4% en modo partido.
- Distinción fina de saque de derecha y de revés (98,9% / 89,7%).
- Reconstrucción de pose corporal completa de 13 articulaciones con error mediano de 14,6 cm frente a la pose 3D de vídeo.
- Estimación de ángulo de empuñadura (8,3°) y altura de muñeca (5,7 cm) por fotograma.
- Detección automática de footwork (pasos laterales, 20,0 cm de error; altura de salto, 3,0 cm).
- Etiquetado automático de golpes y footwork a partir de vídeo y móvil.
- Sincronización audio-IMU de vídeos con las señales de sensores.
- Visualización en vivo en una arena Three.js que reproduce el peloteo con ambos atletas.
- Soporte de jugadores zurdos mediante espejado de señal.

## Casos de uso

- Análisis técnico de jugadores amateur: el modelo clasifica cada golpe y estima la pose para generar informes de técnica sin necesidad de cámara, usando solo reloj y móvil.
- Entrenamiento con feedback en tiempo real: la latencia de 0,88 s permite mostrar el tipo de golpe y la reconstrucción en una pantalla durante el entrenamiento.
- Arbitraje o estadística de partidos: el modo match decide los saques por regla y clasifica el resto de golpes con 92,4% de precisión balanceada.
- Rehabilitación y seguimiento de movimiento: la regresión de 13 articulaciones con error de 14,6 cm sirve para monitorizar patrones de movimiento en sesiones deportivas.
- Investigación en reconocimiento de actividad con sensores de consumo: el dataset de 2.538 golpes etiquetados y los splits leave-one-player-out permiten reproducir y comparar métodos.
- Docencia y demos interactivas: la arena Three.js y los vídeos de demostración sirven para visualizar rallies reconstruidos a partir de IMU.
- Desarrollo de aplicaciones de deporte: los pesos y el código (repositorio GitHub) permiten integrar el pipeline en apps de bádminton o deportes de raqueta.

## Benchmarks y rendimiento

Resultados publicados en la model card (2026-12-01), validación leave-one-player-out sobre 11 jugadores, precisión balanceada con intervalos bootstrap del 95%.

| Modelo de golpe | Todos / aleatorio | attack | soft | serve | backhand | other |
|---|---|---|---|---|---|---|
| Free play, 5 clases (`weights/stroke_v2/free`) | 90,7% / 92,4% | 94% | 84% | 84% | 95% | 97% |
| Match mode (`weights/stroke_v2/match`) | 92,4% / 95,1% | 96% | 87% | regla | 93% | 93% |
| Saque derecha / revés | 98,9% / 89,7% | | | | | |

| Pose y movimiento (error mediano vs. pose 3D de vídeo) | Modelo | Baseline sin modelo |
|---|---|---|
| Cuerpo completo, 13 articulaciones (`weights/body_v2`) | 14,6 cm | 19,7 cm |
| Piernas | 16,7 cm | 18,9 cm |
| Ángulo de empuñadura / altura de muñeca, por fotograma | 8,3° / 5,7 cm | 23° / 18 cm |
| Pasos laterales | 20,0 cm | 23,7 cm |
| Altura de salto (física) | 3,0 cm | 3,7 cm |
| Altura de golpe por swing | r = 0,86 | r = 0 |

Datos adicionales: free play mejora +2,5 puntos sobre el modelo anterior [+0,5, +4,8]; golpes con sonido de impacto 93,9% frente a 79,7% sin sonido; el espejado de señal sube al jugador zurdo del 42% al 84%; latencia en vivo de 0,88 s de media.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (los modelos se sirven en un portátil dentro del pipeline en vivo; no se especifican requisitos de GPU).
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No disponible; el sistema en vivo corre en un portátil, lo que sugiere que la inferencia es ligera, pero no se detalla el hardware.
- Opciones de despliegue: código propio del repositorio (`code/`, con snapshots en `code/results_quest/`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia en vivo de 0,88 s de media entre el golpe y la aparición del trazo en la arena (reloj → iPhone → portátil cada 0,1 s).

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. El sistema se evalúa contra una baseline sin modelo (pose de vídeo como referencia), no contra otros clasificadores de golpes o de pose con IMU.

## Limitaciones y advertencias

- La licencia no está especificada; no se puede confirmar el uso comercial sin consultar al autor.
- Los modelos se entrenaron con 11 jugadores y 10 sesiones; la generalización a otros niveles, edades o condiciones de iluminación no está validada.
- El rendimiento cae notablemente en golpes sin sonido de impacto (79,7% frente a 93,9%).
- La sesión s10a tiene la grabación del segundo reloj inutilizable, por lo que solo un jugador tiene IMU en esa sesión.
- Los jugadores zurdos requieren el espejado de señal; sin él, la precisión baja al 42%.
- El error de pose de 14,6 cm es una mediana; en articulaciones concretas o movimientos rápidos puede ser mayor.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- El repositorio pesa 58,3 GB, lo que dificulta su descarga y almacenamiento.
- Las grabaciones cuentan con consentimiento de los participantes, pero su reutilización fuera del proyecto debe respetar las condiciones del autor.

## Enlaces

- Hugging Face: https://huggingface.co/swingspell/swingspell
- Repositorio GitHub: https://github.com/yczhangcc/swingspell (rama `quest/arena-pose`)
- Model card de pesos: `weights/MODEL_CARD.md` dentro del repositorio
- Demos en vídeo: `docs/media/swingspell_final_demo.mp4`, `docs/media/real_plus_arena_left_handed.mp4`, `docs/media/arena_tour.mp4`, `docs/media/arena_right_handed.mp4`, `docs/media/arena_left_handed.mp4`
- Demos antiguas (Unity): `docs/media/demo_model.mp4`, `docs/media/demo_game.mp4`, `docs/media/replay_demo.mp4`
