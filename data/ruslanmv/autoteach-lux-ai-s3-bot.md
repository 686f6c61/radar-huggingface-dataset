# ruslanmv/autoteach-lux-ai-s3-bot

## Resumen

`ruslanmv/autoteach-lux-ai-s3-bot` es un bot ejecutable para Lux AI Season 3, la competicion de estrategia de NeurIPS 2024 y Kaggle gestionada por el motor oficial `luxai-s3`. El repositorio no contiene una red neuronal entrenada ni pesos de un modelo de lenguaje: es un bot escrito a mano (reglas y busqueda) que juega por si mismo usando el motor del juego.

El bot implementa una planificacion basada en memoria de reliquias y sus imagenes especulares, calculo de las casillas que puntuan a partir de los cambios de puntuacion y asignacion de una unidad por casilla de puntuacion mientras el resto de unidades explora. Segun la model card, obtuvo 99 victorias de 100 contra el bot de referencia "seeker" y 100 de 100 contra "random" en partidas nuevas (semillas 5001-5050, con lados intercambiados).

El autor lo etiqueta explicitamente como "test world": un entorno de practica sencillo y no un modelo recomendado para competicion. Es relevante como ejemplo reproducible de flujo de evaluacion automatica de bots con registros, manifiesto de partidas y replay en video. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bot basado en reglas y busqueda escrita a mano; no es una red neuronal ni un LLM |
| Parametros totales | No disponible (no hay pesos entrenados) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el bot no procesa lenguaje natural; tags de idioma no informados) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible; el codigo se distribuye como `bot.zip` (código congelado, sha256 `1bd9c30630458178cb7d9fa26a59a1c43e5b3fead020ff3d322668c1b863e57e`) y registros en `final-test/*.jsonl` y `play_manifest.json` |

## Arquitectura y entrenamiento

No hay entrenamiento supervisado ni por refuerzo en el sentido habitual. La model card indica que se trata de un "hand-written bot (rules and search)", es decir, una politica determinista escrita por el autor que opera sobre el estado del juego proporcionado por el motor `luxai-s3`. El bucle principal memoriza la posicion de las reliquias y sus imagenes reflejadas, deduce que casillas otorgan puntos observando los cambios en la puntuacion y reparte las unidades: una queda estacionada en cada casilla de puntuacion detectada y las demas se envian a explorar.

La innovacion principal no es algorítmica en el ambito del aprendizaje automatico, sino de metodologia de evaluacion: regla de aprobado definida antes de ejecutar la prueba (mas de o igual a 70 % de victorias contra "seeker" y mas de o igual a 95 % contra "random" en 100 partidas nuevas por rival, semillas 5001-5050, lados intercambiados), manifiesto de partidas (`play_manifest.json`, formato `play-package.v1`), registros JSONL por partida y un replay en video (`evidence.mp4`) renderizado por el propio motor con `lux_video.py`. La repeticion de la prueba se hace con `python devtools/lux/duel.py --a planner --b seeker --seeds 5001-5050 --out lux-final-seeker.jsonl`.

## Capacidades

- Juego autonomo de Lux AI Season 3 en el entorno oficial `luxai-s3` (CPU suficiente para ejecutar el motor).
- Memoria de reliquias y de sus imagenes especulares durante la partida.
- Inferencia de casillas de puntuacion a partir de los cambios de puntuacion observados.
- Asignacion de unidades: una por casilla de puntuacion y el resto en exploracion.
- Ejecucion reproducible de pruebas contra rivales integrados ("seeker" y "random") con semillas fijas y cambio de lado.
- Generacion de artefactos de evidencia: JSONL de resultados, manifiesto de partidas y video de replay.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible en el sentido de agentes LLM; la decision se limita al estado de la partida.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: thinking mode, vision, audio: no disponibles.

## Casos de uso

- Banco de pruebas de entornos de juego para competiciones de IA: se puede usar como referencia "suelo" o bot de partir a partir del cual medir agentes de refuerzo, gracias a la semilla fija y al registro JSONL por partida.
- Validacion de pipelines de evaluacion: el par `play_manifest.json` y `final-test/*.jsonl` sirve para probar herramientas de analisis estadistico de resultados (tasa de victoria, errores, replay) antes de lanzar experimentos con modelos entrenados.
- Reproduccion exacta de experimentos: el codigo congelado con sha256 y las semillas numericas permiten verificar que un resultado se obtiene con el mismo artefacto y no con una version modificada.
- Generacion de datasets de demostracion: las partidas contra "seeker" y "random" producen trazas y replays utiles como datos de comportamiento de referencia para imitar con imitation learning.
- Docencia y talleres de IA en juegos: el flujo completo (motor, bot, evaluacion, video) se puede explicar en una sesion practica sin depender de GPUs de gran capacidad.
- Integracion en entornos de simulacion de estrategia de dos jugadores: el bot se ejecuta dentro del motor oficial y no requiere infraestructura de inferencia, por lo que se puede desplegar en contenedores pequeños o en CI para pruebas de regresion.
- Verificacion de la instalacion de un motor externo: sirve como smoke test de una instancia de `luxai-s3` tras instalar `pip install luxai-s3`, comprobando que las partidas terminan y puntuan como se espera.

## Benchmarks y rendimiento

| Rival | Partidas ganadas | Requisito definido | Semillas y condiciones |
|---|---|---|---|
| seeker | 99 / 100 | 70 % | 100 partidas nuevas, semillas 5001-5050, lados intercambiados |
| random | 100 / 100 | 95 % | 100 partidas nuevas, semillas 5001-5050, lados intercambiados |

Veredicto segun el autor: PASS. La propia model card advierte de que los rivales son los bots simples integrados en el kit inicial, no jugadores fuertes. No se han publicado resultados de benchmarks contra agentes entrenados ni metricas de liga oficial. En la partida de replay `evidence.mp4` (semilla 5001, bot como jugador 0 contra seeker) el resultado fue 5-0.

## Requisitos de hardware

- No requiere GPU: el motor `luxai-s3` funciona en CPU, segun la model card ("CPU is fine").
- No aplica VRAM de inferencia por cuantizacion: no hay pesos ni modelo neuronal.
- GPU recomendadas: no disponible; ninguna GPU es necesaria para ejecutar el bot.
- Cabe en hardware de consumo: si, en CPU domestica, dado que solo ejecuta logica de reglas y el motor de simulacion.
- Opciones de despliegue: el motor oficial `luxai-s3` instalado con `pip install luxai-s3`, descomprimiendo `bot.zip`, y el script de duelo `devtools/lux/duel.py`. No aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la model card; dependen del coste de simulacion del motor y no se reportan tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Contra random | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ruslanmv/autoteach-lux-ai-s3-bot | Bot de reglas y busqueda | No disponible (sin pesos) | No disponible | 100 / 100 | Apache-2.0 | Hugging Face, repo de 0,0 GB |
| Bot "seeker" (kit oficial de Lux AI S3) | Bot integrado | No disponible | No disponible | No disponible; perdio 1 de 100 frente a este bot | Apache-2.0 (kit oficial) | Incluido en el kit oficial |
| Bot "random" | Bot aleatorio | No disponible | No disponible | No aplica | Apache-2.0 (kit oficial) | Incluido en el kit oficial |

No se dispone de datos de otros bots de la temporada 3 para una comparativa de rendimiento equivalente.

## Limitaciones y advertencias

- La model card indica explicitamente que es un "test world" y que aun no es un modelo recomendado; los rivales son bots simples integrados, no jugadores fuertes.
- No es un modelo entrenado: no hay aprendizaje, ni generalizacion medida fuera del mapa y de las reglas concretas de Lux AI Season 3.
- Los resultados de 99/100 y 100/100 provienen de una unica prueba sobre 100 semillas por rival con lados intercambiados; no hay intervalos de confianza ni pruebas en mas semillas publicadas.
- Riesgo de alucinacion: no aplica en el sentido de un LLM, pero la deteccion de casillas de puntuacion a partir de cambios observados puede fallar ante configuraciones de mapa no vistas; no se documenta ese caso.
- Idiomas: no aplica; los tags de idioma no estan informados y el bot no procesa texto.
- Licencia Apache-2.0 para el codigo del bot, compatible con uso comercial; el juego no se incluye en el repositorio y debe obtenerse aparte (motor oficial bajo Apache-2.0), por lo que hay que respetar tambien las condiciones de la competicion y del motor.
- Advertencia de produccion: el repositorio no registra descargas ni likes y tiene un tamano de 0,0 GB, lo que sugiere un artefacto de investigacion recien publicado; conviene fijar el sha256 del zip y las semillas al reproducir resultados.
- La prueba requiere el motor `luxai-s3` instalado aparte; sin el, los archivos del repositorio no se pueden ejecutar por si solos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-lux-ai-s3-bot
- Repositorio del juego Lux AI Season 3: https://github.com/Lux-AI-Challenge/Lux-Design-S3
- Repositorio BOT-MMORPG-AI (herramienta del autor): https://github.com/ruslanmv/BOT-MMORPG-AI
- Sitio del autor: https://ruslanmv.com
- Replay de la partida de prueba final: archivo `evidence.mp4` dentro del repositorio de Hugging Face
- Manifiesto de partidas: archivo `play_manifest.json` dentro del repositorio de Hugging Face
- Codigo del bot: archivo `bot.zip` dentro del repositorio de Hugging Face (sha256 `1bd9c30630458178cb7d9fa26a59a1c43e5b3fead020ff3d322668c1b863e57e`)
