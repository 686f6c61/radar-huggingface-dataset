# ruslanmv/autoteach-hungry-geese-bot

## Resumen

AutoTeach Hungry Geese Bot es un bot ejecutable para el entorno de competicion Hungry Geese, desarrollado por Ruslan Magana Vsevolodovna (ruslanmv) dentro del proyecto BOT-MMORPG-AI. No es un modelo neuronal entrenado, sino una heuristica escrita a mano que combina reglas y busqueda para jugar partidas multijugador en Kaggle Environments.

El bot prioriza la supervivencia mediante flood fill (maximizacion del espacio abierto accesible), evita las cabezas de las serpientes rivales y mantiene su propia longitud corta de forma intencionada. El paquete publicado incluye el codigo congelado (`bot.zip`), un manifiesto de partidas y los resultados del test final contra bots integrados.

Su relevancia es metodologica: documenta un protocolo de evaluacion reproducible con umbrales fijados antes de ejecutar la prueba (victoria en al menos el 50 % de 200 partidas nuevas contra 3 bots greedy y al menos el 90 % contra 3 bots random), lo que permite auditar el rendimiento del bot sin depender de infraestructura de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Heuristica basada en reglas y busqueda (bot escrito a mano, no red neuronal) |
| Parametros totales | no disponible (no es un modelo de pesos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; estado del entorno Hungry Geese) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Codigo Python empaquetado en `bot.zip` (sha256 `5b9b67dfb41182a232fcbc9888071f67e79c3e38862a4753886301ad8241fdb7`); manifiesto `play_manifest.json` (play-package.v1) y trazas JSONL |

## Arquitectura y entrenamiento

El bot no presenta fase de entrenamiento con descenso de gradiente ni pesos aprendidos. Su logica combina flood fill para estimar el espacio libre alcanzable, una regla de avoidance frente a las cabezas de los rivales y una politica deliberada de mantener la longitud corta, lo que reduce la exposicion a colisiones del propio cuerpo y conserva movilidad en el tablero.

No se indica en la informacion disponible el uso de RLHF, DPO, datasets de partidas ni tecnicas como decodificacion especulativa o attention lineal, por no tratarse de un transformer. La innovacion tecnica destacable es el protocolo de validacion: semillas 4001-4050, bot colocado en cada asiento, y umbrales definidos por escrito antes de la prueba.

## Capacidades

- Juego autonomo en el entorno Hungry Geese de Kaggle Environments (kaggle-environments 1.33.3).
- Evaluacion de espacio libre accesible mediante flood fill.
- Esquiva de cabezas rivales y gestion de colisiones en partidas de 4 jugadores.
- Control de longitud para maximizar la supervivencia y el espacio de maniobra.
- Ejecucion determinista y reproducible a partir de las semillas del test final.
- Reproduccion de partidas verificables mediante `final-test/*.jsonl` y `evidence.mp4`.
- Soporte de tool calling, function calling, agentes multi-paso, vision, audio y capacidades multilingues: no disponible.

## Casos de uso

- Benchmark de bots en Kaggle Environments: el paquete permite reproducir el duelo con `python devtools/geese/duel.py --b greedy --seeds 4001-4050` y comparar heuristicas propias bajo el mismo protocolo.
- Sanidad de pipelines de evaluacion: al no requerir GPU ni pesos, sirve como test de integracion de entornos de juego y de generacion de trazas JSONL en CI.
- Investigacion en agentes por reglas: punto de partida para estudiar el efecto de cada heuristica (flood fill, avoidance de cabezas, control de longitud) mediante ablaciones sobre las mismas semillas.
- Generacion de baselines para modelos aprendidos: ofrece una referencia medible (141/200 contra greedy, 200/200 contra random) con la que comparar agentes entrenados por refuerzo.
- Docencia en IA de juegos: el proyecto incluye un tutorial en video en la libreria de juegos de BOT-MMORPG-AI, adecuado para explicar busqueda y heuristicas sin dependencias de hardware.
- Verificacion de integridad: el hash sha256 publicado permiten asegurar que el binario de codigo ejecutado coincide con el evaluado.

## Benchmarks y rendimiento

| Prueba final (200 partidas, semillas 4001-4050) | Partidas ganadas | Umbral exigido | Resultado |
|---|---|---|---|
| 3 bots greedy (bot en cada asiento) | 141 / 200 (70,5 %) | 50 % | PASS |
| 3 bots random | 200 / 200 (100 %) | 90 % | PASS |

No hay resultados de MMLU, HumanEval, GSM8K ni de benchmarks de modelos de lenguaje en la informacion disponible. Nota del autor: los rivales son los bots integrados simples, no jugadores fuertes.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el bot es codigo Python sin pesos ni acelerador.
- GPU recomendadas: no disponible (no requiere GPU).
- Cabe en hardware consumer: si, ejecuta en CPU; el requisito es el entorno `kaggle-environments==1.33.3`.
- Opciones de despliegue: descomprimir `bot.zip` y ejecutarlo con el motor de Kaggle Environments; duelo mediante `devtools/geese/duel.py`. vLLM, llama.cpp, Ollama y TGI no resultan aplicables.
- Latencia y throughput: no disponible en la informacion publicada.

## Comparativa con modelos similares

| Bot | Tipo | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|
| AutoTeach Hungry Geese Bot | Heuristica a mano (reglas + busqueda) | 141/200 vs greedy; 200/200 vs random | Apache-2.0 | Repo HF con bot.zip, manifiesto y trazas |
| Bot greedy de kaggle-environments | Integrado en el entorno | Referencia usada como rival (perdio 141/200) | Apache-2.0 (kaggle-environments) | github.com/Kaggle/kaggle-environments |
| Bot random de kaggle-environments | Integrado en el entorno | Referencia usada como rival (perdio 200/200) | Apache-2.0 (kaggle-environments) | github.com/Kaggle/kaggle-environments |
| BOT-MMORPG-AI | Framework del mismo autor | No comparable (marco de generacion de bots) | no disponible | github.com/ruslanmv/BOT-MMORPG-AI |

## Limitaciones y advertencias

- Los resultados solo se miden contra bots integrados debiles (greedy y random); no hay datos frente a rivales fuertes ni frente a otros agentes entrenados.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni idiomas; la ausencia de datos de idioma es sustancial, no un hueco documental.
- El repositorio declara un tamano de 0.0 GB y 0 descargas, por lo que `bot.zip`, `play_manifest.json` y `evidence.mp4` podrian no estar materializados o ser muy pequenos; conviene verificar antes de reproducir.
- La licencia Apache-2.0 no incluye el juego Hungry Geese, que debe obtenerse de su pagina oficial bajo su propia licencia.
- El rendimiento depende de la version exacta del motor (`kaggle-environments==1.33.3`); otras versiones pueden invalidar las trazas generadas.
- Al ser una heuristica, no existe ajuste por degradacion de datos ni garantia de generalizacion a variantes del entorno con reglas distintas.
- Riesgo de sesgo y de alucinacion: no aplica en sentido estadistico, pero la politica deliberada de "mantenerse corto" puede penalizar escenarios donde acumular puntuacion sea prioritario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-hungry-geese-bot
- Proyecto BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Web del autor: https://ruslanmv.com
- Entorno Hungry Geese (Kaggle Environments): https://github.com/Kaggle/kaggle-environments
