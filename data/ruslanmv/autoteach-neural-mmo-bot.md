# ruslanmv/autoteach-neural-mmo-bot

## Resumen

`ruslanmv/autoteach-neural-mmo-bot` es un bot ejecutable para el entorno Neural MMO 2.0, un mundo multiagente de código abierto bajo licencia MIT orientado a investigación en supervivencia. Lo publica Ruslan Magana Vsevolodovna (ruslanmv) dentro del proyecto BOT-MMORPG-AI y se distribuye bajo licencia Apache 2.0. Conviene remarcar que no es una red neuronal entrenada: es un bot escrito a mano con reglas y búsqueda explícita, aunque la nomenclatura del repositorio ("neural") pueda llevar a confusión.

El bot resuelve un problema acotado: maximizar el tiempo de vida de un agente en un mundo de supervivencia. Para ello mantiene los niveles de comida y agua (se desplaza a las casillas de agua y alimento más cercanas antes de que sea tarde), evita combates que no puede ganar y descansa para recuperar salud. El autor lo etiqueta explícitamente como "test world", es decir, un entorno de práctica libre y no un modelo recomendado para producción.

Su relevancia es metodológica más que de rendimiento: el repositorio incluye un protocolo de evaluación con criterios fijados antes de la prueba (ganar al menos el 75 % de las partidas y multiplicar por 1,25 la vida media frente al bot "forager", y por 2 frente al bot "random"), junto con manifiestos, trazas JSONL por partida y una repetición en vídeo. Es un ejemplo de evaluación reproducible de agentes en un simulador abierto, con la salvedad de que los rivales son bots simples del propio autor en un mundo local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bot basado en reglas y búsqueda (no es una red neuronal entrenada) |
| Parametros totales | no disponible (no aplica: no hay pesos entrenados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (interfaz de juego basada en estado, sin lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | Código empaquetado en `bot.zip` (sha256 `87c70eb76f7c0c6ebb7403e4f7863a8d2bf17b9f93e5357bd897e9e3bca5faba`); manifiesto `play_manifest.json` (play-package.v1); trazas `final-test/*.jsonl`; vídeo `evidence.mp4` |

## Arquitectura y entrenamiento

No existe un proceso de entrenamiento con gradientes. La política del agente se compone con código escrito a mano: lógica de supervivencia (ir a la casilla de agua o comida más cercana a tiempo), heurísticas de evitación de combate cuando el enfrentamiento no es favorable y una acción de descanso para recuperar salud. El repositorio lo describe textualmente como "hand-written bot (rules and search)".

El entorno objetivo es Neural MMO 2.0, un simulador multiagente masivo bajo licencia MIT que no se incluye en el repositorio y debe obtenerse de su página oficial. La evaluación se ejecutó sobre un mundo local propio del autor con 128 jugadores, repartiendo la mitad de los agentes al bot evaluado y la mitad al rival, con intercambio de lados por semilla y las semillas 501 a 520. El criterio de aprobación (75 % de partidas ganadas y 1,25 veces la vida media frente a "forager"; 2 veces frente a "random") se fijó antes de la prueba. La ejecución se repite con `python devtools/nmmo/arena.py --a survivor --b forager --seeds 501-520 --out final-forager.jsonl` tras instalar `nmmo`; basta CPU.

## Capacidades

- Supervivencia autónoma en Neural MMO 2.0: gestión de comida y agua desplazándose a las casillas de recurso más cercanas.
- Gestión de salud mediante descanso cuando la situación lo permite.
- Evitación de combate frente a rivales que el bot no puede vencer.
- Política determinista basada en reglas y búsqueda, sin inferencia neuronal ni GPU.
- Ejecución reproducible con semillas y registro por partida en JSONL.
- Reproducción visual de una partida (`evidence.mp4`, semilla 501) renderizada desde el estado del motor con `nmmo_video.py`.
- No dispone de generación de texto, razonamiento en lenguaje natural, visión, audio, tool calling ni capacidades multilingües.

## Casos de uso

- Línea base de referencia en investigación: permite fijar un suelo de rendimiento ("survivor") contra el que medir políticas aprendidas con RL o imitación en Neural MMO 2.0, gracias a que su comportamiento es determinista y auditable.
- Integración continua de agentes: el script `arena.py` admite rangos de semillas y salida JSONL, por lo que puede encadenarse en un pipeline que detecte regresiones de rendimiento cuando se cambie la política o la versión del motor.
- Enseñanza de agentes por demostración: las trazas `final-test/*.jsonl` y el manifiesto `play_manifest.json` actúan como dataset de log de comportamiento para entrenar o validar por imitación una red que sustituya a las reglas.
- Depuración del simulador: el paquete de reproducción (semillas fijas, lados intercambiados, vídeo desde el estado del motor) sirve para verificar que una modificación del mundo o de las recompensas no altera los resultados esperados.
- Validación de currículos de supervivencia: con vida media de 818,3 ticks frente a 484,0 del bot "forager" y 837,4 frente a 61,5 del bot "random", el bot marca un umbral claro de "política competente" antes de pasar a rivales más complejos.
- Benchmarking sin GPU: al ejecutarse en CPU con `pip install nmmo`, permite evaluar agentes en máquinas modestas o entornos de CI sin aceleradores, lo que lo hace útil como primer filtro antes de pruebas más costosas.
- Docencia de sistemas multiagente: sirve para explicar heurísticas de gratificación diferida (ir a por agua antes de que el nivel caiga, descansar antes de necesitarlo) en un mundo con 128 agentes simultáneos.

## Benchmarks y rendimiento

Resultados de la prueba final publicados por el autor (mundo local propio, semillas 501-520, 128 jugadores por partida):

| Rival | Partidas ganadas | Requerido | Vida media del bot | Vida media del rival | Ratio |
|---|---|---|---|---|---|
| forager | 40 / 40 | 75 % | 818,3 ticks | 484,0 ticks | 1,69x |
| random | 40 / 40 | no especificado | 837,4 ticks | 61,5 ticks | 13,61x |

Veredicto declarado: PASS. La repetición en vídeo de la semilla 501 registra vidas medias de 833,1 frente a 532,6 ticks, coherentes con el log.

Comparativa con políticas aprendidas o con jugadores humanos: no disponible.

## Requisitos de hardware

- VRAM: 0 GB; no hay inferencia neuronal y la evaluación corre en CPU con `pip install nmmo`.
- GPU recomendadas: ninguna necesaria para el bot. Para Neural MMO 2.0 en configuración de entrenamiento con redes sí se requiere GPU, aunque no hay datos publicados en la información disponible.
- GPU de consumo: irrelevante; el bot no usa aceleración.
- Despliegue: intérprete de Python con el paquete `nmmo` instalado, descompresión de `bot.zip` y ejecución mediante `devtools/nmmo/arena.py`. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles como métricas explícitas; la única cifra de rendimiento publicada es la vida media por agente (818,3 y 837,4 ticks) y el resultado 40/40 en ambos enfrentamientos.
- Almacenamiento: el repositorio ocupa 0,0 GB, por lo que el material de reproducción (código, manifiesto, JSONL y vídeo) es de tamaño reducido.

## Comparativa con modelos similares

| Bot | Tipo de política | Entorno | Resultado frente a este bot | Licencia |
|---|---|---|---|---|
| survivor (este modelo) | Reglas y búsqueda escritas a mano | Neural MMO 2.0, mundo local del autor | Línea base | Apache 2.0 (código); MIT (entorno) |
| forager (del mismo autor) | Bot simple heurístico | Mismo mundo local | Pierde 0/40 partidas; 484,0 ticks de vida media | no disponible |
| random (del mismo autor) | Política aleatoria | Mismo mundo local | Pierde 0/40 partidas; 61,5 ticks de vida media | no disponible |
| Agentes aprendidos con RL en Neural MMO 2.0 | Redes neuronales entrenadas | Mundo oficial de Neural MMO 2.0 | no disponible (sin comparación directa publicada) | no disponible |

No hay una comparativa con políticas aprendidas ni con bots de terceros en la información proporcionada.

## Limitaciones y advertencias

- No es una red neuronal: el título "Neural MMO" hace referencia al entorno, no a la arquitectura del bot, que es código con reglas y búsqueda.
- Los rivales ("forager" y "random") son bots simples del propio autor y el mundo es local, no el mundo oficial en línea; el propio repositorio lo califica como "test world" y no como modelo recomendado.
- El resultado 40/40 no implica generalización a mundos con otros mapas, tamaños de población, configuraciones de recursos ni oponentes más fuertes.
- No hay juego en línea, ni capacidades de lenguaje natural, visión o interacción con usuarios; el bot solo consume el estado del simulador.
- Al depender de heurísticas fijas, su comportamiento puede degradarse si cambian las reglas o la dinámica de Neural MMO 2.0; no se documenta ningún mecanismo de adaptación.
- La licencia Apache 2.0 del código permite uso comercial y modificación con atribución, pero el entorno Neural MMO 2.0 se rige por su propia licencia MIT y no se distribuye en este repositorio.
- Al no conocerse los idiomas ni existir benchmarks frente a políticas aprendidas, no es posible situarlo en una clasificación de rendimiento frente al estado del arte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 23 de diciembre de 2026: no existe validación independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-neural-mmo-bot
- Proyecto BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Sitio del autor: https://ruslanmv.com/
- Neural MMO 2.0 (entorno, licencia MIT): https://neuralmmo.github.io/
