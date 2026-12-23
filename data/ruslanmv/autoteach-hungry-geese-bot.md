# ruslanmv/autoteach-hungry-geese-bot

## Resumen

`ruslanmv/autoteach-hungry-geese-bot` es un bot jugable para el entorno Hungry Geese de Kaggle Environments, publicado dentro del proyecto AutoTeach / BOT-MMORPG-AI de Ruslan Magana Vsevolodovna. No es una red neuronal entrenada ni un modelo de lenguaje: es un bot escrito a mano basado en reglas y busqueda (flood fill para maximizar espacio libre, evitacion de cabezas rivales y control deliberado de la longitud de la serpiente). El repositorio de Hugging Face tiene un tamano de 0.0 GB y no contiene pesos de modelo, solo codigo congelado (`bot.zip`), manifiestos de partidas y evidencia en video.

Su relevancia es acotada y experimental: se etiqueta explicitamente como "test world" y "not yet a recommended model". Sirve como referencia reproducible de evaluacion de agentes en un entorno de juego (con un protocolo de test fijado antes de ejecutar las partidas), no como componente para aplicaciones de produccion. No se declara una arquitectura de modelo, parametros, contexto ni idiomas; la ficha refleja esa ausencia de datos tecnicos de red neuronal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (bot basado en reglas y busqueda; no es una red neuronal) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no hay pesos que cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible; artefactos en `bot.zip` (codigo Python congelado) y `play_manifest.json` / `final-test/*.jsonl` |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento con datos. El bot es codigo escrito a mano que decide acciones mediante reglas y busqueda: calcula el area alcanzable con flood fill para mantener espacio abierto, penaliza movimientos cercanos a cabezas rivales y controla la longitud propia de forma intencionada para reducir riesgos de colision. No se documentan fases de RLHF, DPO, preentrenamiento ni ajuste fino.

La innovacion metodologica del repositorio no esta en el modelo sino en el protocolo de evaluacion: antes de ejecutar las partidas se fija un criterio de exito (ganar al menos el 50 % de 200 partidas nuevas contra 3 bots greedy y al menos el 90 % contra 3 bots random, con las semillas 4001-4050 y el bot en cada asiento). El codigo del bot se publica congelado con hash sha256 `5b9b67dfb41182a232fcbc9888071f67e79c3e38862a4753886301ad8241fdb7`, junto con el manifiesto de partidas y un video de evidencia.

## Capacidades

- Juego autonomo de Hungry Geese en el motor `kaggle-environments` (version 1.33.3), sin intervencion humana.
- Planificacion basada en flood fill para conservar espacio libre y evitar encierros.
- Evitacion de colisiones con cabezas rivales mediante reglas de seguridad de movimiento.
- Gestion de la longitud propia (permanecer corto de forma deliberada) para reducir exposicion.
- Ejecucion reproducible: script `devtools/geese/duel.py` con semillas fijas para repetir el test final.
- No dispone de generacion de texto, razonamiento simbolico general, codigo, matematicas, vision, tool calling, soporte de agentes multi-paso ni capacidades multilingues.

## Casos de uso

- Evaluacion de agentes en entornos de juego: usar el bot como linea base reproducible en Hungry Geese para medir a otros agentes bajo el mismo protocolo de semillas y criterios de exito.
- Docencia y experimentacion en IA para juegos: ilustra como un agente de reglas con flood fill compite frente a bots greedy y random sin entrenamiento.
- Pruebas de integracion del motor `kaggle-environments`: el paquete `play_manifest.json` y los ficheros `final-test/*.jsonl` permiten validar que una instalacion del motor reproduce las partidas registradas.
- Verificacion de reproducibilidad de resultados: el hash sha256 del `bot.zip` y las semillas fijas permiten auditar que un resultado se obtuvo con el codigo exacto publicado.
- Generacion de datos de partidas para investigacion: los JSONL por partida sirven como corpus de trayectorias para analizar heuristicas de supervivencia en juegos multijugador.
- Base para bots mas avanzados: el codigo puede extenderse con busqueda mas profunda o aprendizaje por refuerzo manteniendo el mismo arnes de evaluacion y los mismos criterios de aceptacion.

## Benchmarks y rendimiento

Resultados del test final declarados en la model card (200 partidas nuevas por oponente, semillas 4001-4050, el bot ocupando cada asiento):

| Oponente | Partidas ganadas | Umbral requerido | Veredicto |
|---|---|---|---|
| greedy (3 bots greedy) | 141 / 200 (70,5 %) | 50 % | PASS |
| random (3 bots random) | 200 / 200 (100 %) | 90 % | PASS |

Advertencia del propio autor: los oponentes son los bots simples incluidos en el entorno, no jugadores fuertes. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; no hay pesos de red neuronal que cargar en GPU.
- GPU recomendadas: no disponible; la ejecucion es de CPU sobre el motor `kaggle-environments`.
- GPU de consumo: no aplica.
- Despliegue: no se usa vLLM, llama.cpp, Ollama ni TGI. La ejecucion se realiza descomprimiendo `bot.zip` y lanzandolo con el motor, previa instalacion de `kaggle-environments==1.33.3` (`pip install kaggle-environments==1.33.3`).
- Latencia y throughput: no disponibles. El coste depende del motor de simulacion y del numero de partidas; el test final comprende 200 partidas por oponente con semillas fijas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ruslanmv/autoteach-hungry-geese-bot | Bot de reglas y busqueda | no aplica | no aplica | 141/200 vs greedy; 200/200 vs random | apache-2.0 | Hugging Face (repo de 0.0 GB) |
| Bots greedy integrados en kaggle-environments | Bot heuristico del entorno | no aplica | no aplica | linea base del entorno | Apache-2.0 (kaggle-environments) | GitHub de Kaggle |
| Bots random integrados en kaggle-environments | Bot aleatorio del entorno | no aplica | no aplica | linea base del entorno | Apache-2.0 (kaggle-environments) | GitHub de Kaggle |

No se dispone de comparativas con otros agentes entrenados para Hungry Geese en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni una red neuronal: no debe evaluarse con metricas de LLM (MMLU, HumanEval, GSM8K) ni desplegarse como servicio de inferencia de texto.
- Los oponentes del test final son bots simples (greedy y random), no jugadores fuertes; el rendimiento frente a agentes competitivos no esta medido.
- El propio autor lo etiqueta como "test world" y "not yet a recommended model": no es un artefacto recomendado para produccion.
- El juego no se incluye en el repositorio; hay que obtenerlo de `kaggle-environments`, y la version del motor esta fijada a 1.33.3 para reproducir el test.
- No se declaran idiomas soportados ni sesgos conocidos; al no haber datos de entrenamiento, no hay analisis de sesgo aplicable.
- Riesgo de alucinacion: no aplica, al no generar texto.
- Restricciones de licencia: el codigo del bot es Apache-2.0; el uso de `kaggle-environments` queda sujeto a su propia licencia Apache-2.0.
- Repositorio sin descargas ni likes y con tamano de 0.0 GB: no hay evidencia de adopcion ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruslanmv/autoteach-hungry-geese-bot
- Proyecto BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Sitio del autor: https://ruslanmv.com
- Entorno Hungry Geese (Kaggle Environments): https://github.com/Kaggle/kaggle-environments
