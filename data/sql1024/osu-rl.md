# SQL1024/osu-rl

## Resumen

osu-rl es un conjunto de pesos entrenados para jugar a osu!standard en un simulador cuyo sistema de juicio replica el de osu!lazer. Lo desarrolla el usuario SQL1024 y se publica bajo licencia MIT en Hugging Face, con un repositorio de 0,3 GB que incluye tanto profesores entrenados con PPO (Stable-Baselines3) como estudiantes de vision que los imitan mediante DAgger.

El componente mas destacado es un estudiante de 20 millones de parametros que juega unicamente a partir de la imagen de pantalla (8 fotogramas repartidos en 100 ms mas un recorte ampliado alrededor del cursor), sin acceso al estado interno del juego. Segun la model card, este estudiante alcanza un 99,10 % en 14 mapas no vistos de dificultad 6,5-8,9 estrellas, practicamente a la altura de su profesor (99,05 %).

El interes del proyecto es doble: por un lado, demuestra un pipeline completo de aprendizaje por refuerzo con imitacion (profesor PPO en simulador, destilacion a un estudiante de vision y autoentrenamiento en el juego real); por otro, es un ejemplo de ingenieria de agentes visuales con latencia estricta. El autor restringe explicitamente su uso a investigacion y prohibe emplearlo como trampa en los servidores oficiales de osu!.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de vision (PyTorch) para estudiantes; PPO (Stable-Baselines3) para profesores |
| Parametros totales | 20 millones (estudiante mas fuerte, `big8`); profesores: no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de 8 fotogramas sobre 100 ms mas recorte del cursor) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.zip` (Stable-Baselines3) y `.pt` (PyTorch); `model_weights.bin` para el mod de lazer en C# |

## Arquitectura y entrenamiento

El pipeline consta de dos etapas. Primero se entrena un profesor con PPO a 120 Hz en un simulador cuyo juicio sigue las reglas de osu!lazer; el profesor final (`results/20261101-0021-pool120/best_model.zip`) obtiene un 99,0 % en 26 mapas ranked no vistos dentro del simulador. Despues, estudiantes exclusivamente visuales imitan al profesor mediante DAgger, recibiendo como entrada 8 fotogramas distribuidos en 100 ms y un recorte ampliado alrededor de la posicion del cursor.

El estudiante mas fuerte (`results/real-game/student-cycle31.pt`) se afino en el osu!lazer real mediante un bucle de autoentrenamiento (ciclo 31, variante `big8`) que no esta publicado. El autor indica que fue ajustado con fotogramas de una skin simple similar a la del simulador, y que con la skin por defecto de lazer rinde mucho peor. El repositorio incluye tambien profesores de las experimentaciones 006-015 y 015-018, y estudiantes de simulador de las rondas 019-023.

## Capacidades

- Juego de osu!standard en tiempo real a partir unicamente de la imagen de pantalla.
- Prediccion de posicion del cursor y de pulsaciones a partir de secuencias cortas de fotogramas (100 ms).
- Generalizacion a mapas no vistos de hasta 8,9 estrellas de dificultad.
- Inferencia dentro del juego real osu!lazer mediante un mod en C# que carga `model_weights.bin`.
- Modo de prueba offline en el repositorio de codigo para visualizar al estudiante jugando.
- No soporta tool calling, agentes multi-paso, texto, vision general ni capacidades multilingues: es un agente visual especifico de una tarea.

## Casos de uso

- Investigacion en aprendizaje por refuerzo con imitacion: el par profesor PPO / estudiante DAgger sirve como caso de estudio reproducible de destilacion de politicas en entornos con latencia estricta.
- Investigacion en agentes visuales de tiempo real: el estudiante opera a partir de 8 fotogramas en 100 ms, lo que lo convierte en un banco de pruebas para arquitecturas de vision con requisitos de latencia muy bajos.
- Analisis de autoentrenamiento en el mundo real: el ciclo que produjo `student-cycle31.pt` ilustra como afinar una politica de simulador en el juego real (aunque el bucle no esta publicado).
- Demostraciones y visualizacion offline: el modo de prueba del repositorio permite ver al estudiante jugar mapas concretos (por ejemplo, LIFE [Loneliness], 5,95 estrellas) sin enviar puntuaciones.
- Estudio de robustez ante cambios de dominio: la degradacion al usar la skin por defecto de lazer frente a la skin simple de entrenamiento es un ejemplo practico de sensibilidad al dominio visual.
- Desarrollo de mods e integraciones en C#: `lazer/mod/model_weights.bin` y `state/export_weights.py` sirven de referencia para integrar redes PyTorch exportadas en osu!lazer.
- Docencia en cursos de RL: el repositorio separa profesores, estudiantes de simulador y estudiantes reales, lo que facilita explicar cada etapa del pipeline.

## Benchmarks y rendimiento

| Modelo | Entorno | Mapas evaluados | Precision |
|---|---|---|---|
| Profesor final (`pool120`) | Simulador | 26 ranked no vistos | 99,0 % |
| Estudiante `student-cycle31` | osu!lazer real | 14 no vistos, 6,5-8,9 estrellas | 99,10 % |
| Profesor del estudiante | osu!lazer real | 14 no vistos, 6,5-8,9 estrellas | 99,05 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 20 millones de parametros el estudiante ocupa unos 80 MB en pesos, por lo que deberia caber en cualquier GPU consumer reciente.
- GPU recomendadas: no disponibles; por tamano, una GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia ser suficiente, aunque no hay datos oficiales.
- Cabe en GPU consumer: muy probablemente si, dado el tamano del estudiante; el profesor PPO no tiene tamano documentado.
- Opciones de despliegue: inferencia PyTorch para estudiantes (`.pt`), Stable-Baselines3 para profesores (`.zip`), mod en C# para osu!lazer (`model_weights.bin`). No se documentan vLLM, llama.cpp ni Ollama (no aplican).
- Latencia y throughput estimados: no disponibles; el diseno exige decisiones cada 100 ms (8 fotogramas), pero no se publican cifras de latencia por inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SQL1024/osu-rl | Agente visual RL para osu! | 20 M (estudiante) | 8 fotogramas / 100 ms | 99,10 % en 14 mapas 6,5-8,9★ | MIT | Hugging Face + GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros proyectos publicos de agentes de osu! con los que comparar de forma rigurosa.

## Limitaciones y advertencias

- Uso prohibido como trampa: el autor advierte que emplear estos modelos (o cualquier bot) en los servidores oficiales de osu!, en multijugador o para enviar puntuaciones viola las reglas del juego y provoca el baneo de cuentas.
- Sensibilidad a la skin: el estudiante mas fuerte fue ajustado con una skin simple; con la skin por defecto de lazer rinde mucho peor.
- El bucle de autoentrenamiento que produjo `student-cycle31.pt` no esta publicado, lo que limita la reproducibilidad completa.
- El profesor se entrena en un simulador cuyo juicio sigue a osu!lazer, pero sigue siendo una aproximacion; el comportamiento en el juego real puede diferir.
- No es un modelo de lenguaje: no tiene capacidades de texto, codigo, tool calling ni multilingues.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de contexto en el sentido habitual; la limitacion principal es la generalizacion a skins, resoluciones y condiciones visuales distintas de las de entrenamiento.
- La licencia MIT permite uso comercial, pero el propio autor restringe el uso a investigacion por motivos de fair play; conviene respetar esa advertencia en cualquier despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/SQL1024/osu-rl
- Repositorio de codigo: https://github.com/SQL1024-sql/osu-rl
- Video de demostracion (LIFE [Loneliness]): https://huggingface.co/SQL1024/osu-rl/resolve/main/media/life-loneliness.mp4
- Version con musica y HUD en YouTube: https://youtu.be/xtN1P6LRDNE
