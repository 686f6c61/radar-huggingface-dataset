# SQL1024/osu-rl

## Resumen

osu-rl es un conjunto de pesos de aprendizaje por refuerzo entrenados para jugar al modo osu!standard dentro de un simulador cuyo sistema de juicio replica el de osu!lazer. Lo desarrolla el usuario SQL1024 y se publica bajo licencia MIT en Hugging Face, con el codigo asociado en un repositorio de GitHub. No es un modelo de lenguaje: es un agente de control entrenado con PPO (a traves de Stable-Baselines3) que actua como "profesor" y una serie de "alumnos" de vision que lo imitan mediante DAgger.

El profesor final opera a 120 Hz y alcanza un 99,0% de precision sobre 26 mapas ranked no vistos en el simulador, segun la model card. Los alumnos de vision se entrenan en PyTorch dentro del simulador y se cargan con la funcion `vision.student.make_model`. El repositorio incluye tambien una exportacion del profesor para un mod de C# sobre lazer (`model_weights.bin`).

La relevancia es acotada: se trata de un artefacto de investigacion para estudiar imitacion visual y control en un dominio de ritmo, no un modelo de proposito general. El autor restringe explicitamente el uso a investigacion y prohibe emplearlo en los servidores oficiales de osu!, por incumplir las normas y ser injusto con otros jugadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente de reinforcement learning (PPO con Stable-Baselines3) para el profesor; redes de vision en PyTorch para los alumnos (detalle de capas no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (agente de control, no modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | `.zip` (checkpoints de Stable-Baselines3), `.pt` (PyTorch) y `.bin` (exportacion para el mod de C#) |

## Arquitectura y entrenamiento

El profesor es un agente PPO implementado con Stable-Baselines3 que juega a 120 Hz en un simulador con juicio estilo osu!lazer. El entrenamiento se organizo en experimentos numerados (Exp 006-015 y runs de hipotesis 015-018); el profesor final corresponde a `results/20261101-0021-pool120/best_model.zip`. Una variante concreta, `018-room/seed1`, juega con reglas de sala (sin Classic) y actua como profesor de los alumnos.

Los alumnos son redes de vision entrenadas por imitacion con DAgger: observan la pantalla y aprenden a replicar las acciones del profesor. Se cargan con `vision.student.make_model` y sus checkpoints estan en `results/experiments/019-023-student/*/round*.pt`. Solo se publican los modelos entrenados en el simulador; los alumnos afinados en el juego real no estan disponibles. No se detallan en la informacion proporcionada el numero de tokens, la composicion del dataset ni innovaciones como decodificacion especulativa, por no aplicar a este tipo de agente.

## Capacidades

- Control de juego en tiempo real a 120 Hz en el simulador de osu!standard.
- Juicio alineado con las reglas de osu!lazer (incluida una variante con reglas de sala sin Classic).
- Imitacion visual: los alumnos aprenden a partir de observaciones de pantalla mediante DAgger.
- Exportacion a un mod de C# sobre lazer para ejecutar el profesor fuera del entorno Python.
- Capacidades multilingues: no aplica.
- Tool calling, agentes multi-paso, thinking mode, vision generativa o audio: no aplica; es un agente de control, no un modelo generativo.

## Casos de uso

- Investigacion en imitation learning: usar el profesor PPO como referencia para entrenar alumnos con DAgger y estudiar la brecha entre politicas privilegiadas y politicas solo visuales.
- Estudio de sistemas de juicio: comparar el comportamiento del agente bajo reglas lazer y reglas de sala (sin Classic) para analizar como afecta el sistema de puntuacion a la politica aprendida.
- Benchmark de simuladores de ritmo: emplear el 99,0% sobre 26 mapas no vistos como metrica de referencia para validar nuevos simuladores o entornos.
- Desarrollo de mods sobre lazer: integrar `lazer/mod/model_weights.bin` en el mod de C# para probar el agente en el cliente lazer, siempre en entornos locales y de investigacion.
- Reproducibilidad de experimentos: los checkpoints de las Exp 006-015 y 015-018 permiten reproducir y comparar hipotesis de entrenamiento.
- Docencia y divulgacion: ilustrar un pipeline completo de RL (PPO) mas imitacion (DAgger) con pesos publicos y codigo asociado.
- Analisis de robustez visual: evaluar como generalizan los alumnos de vision ante variaciones de renderizado o skin en el simulador.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Precision en simulador | 99,0% | Profesor final sobre 26 mapas ranked no vistos |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al tratarse de un agente de control de tamano reducido (repo de 0,1 GB), la inferencia es ligera y probablemente quepa en cualquier GPU consumer, aunque no se confirma en la informacion.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: previsiblemente si, sin datos oficiales que lo confirmen.
- Opciones de despliegue: Python con Stable-Baselines3 para el profesor (`.zip`), PyTorch para los alumnos (`.pt`) y el mod de C# sobre lazer para la exportacion `.bin`.
- Latencia y throughput: no disponible; el profesor opera a 120 Hz en el simulador, pero no se publican cifras de latencia por paso.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros agentes de osu! o de ritmo con los que comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Restriccion de uso: el autor indica que los pesos son solo para investigacion y prohibe usar cualquier bot en los servidores oficiales de osu!, por incumplir las normas y ser injusto con otros jugadores.
- Alcance limitado: solo se publican modelos entrenados en el simulador; los alumnos afinados en el juego real no estan disponibles, por lo que el rendimiento fuera del simulador no esta documentado.
- Dependencia del simulador: el juicio y el comportamiento estan calibrados para un simulador con reglas lazer; puede no transferir directamente al cliente real.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica (no es un modelo generativo).
- Limitaciones de contexto o idioma: no aplica.
- Caveat para produccion: la licencia MIT permite uso comercial, pero la restriccion del autor sobre servidores oficiales de osu! debe respetarse; ademas, no hay garantias de rendimiento ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/SQL1024/osu-rl
- Repositorio de codigo: https://github.com/SQL1024-sql/osu-rl
- Informe tecnico: `report/REPORT.md` dentro del repositorio de codigo
