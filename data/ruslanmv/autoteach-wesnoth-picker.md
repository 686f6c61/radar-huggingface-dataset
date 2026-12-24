# ruslanmv/autoteach-wesnoth-picker

## Resumen

`ruslanmv/autoteach-wesnoth-picker` no es un modelo de lenguaje, sino una utilidad determinista de seleccion de faccion para el juego de estrategia Battle for Wesnoth. El artefacto elige la faccion del jugador 1 (bando del jugador) frente a la faccion enemiga; la partida la disputa la IA nativa del propio juego en ambos bandos. Lo publica el usuario `ruslanmv` bajo licencia GPL-2.0 y forma parte del proyecto BOT-MMORPG-AI.

Se construyo midiendo 720 partidas IA contra IA en 12 mapas para estimar el rendimiento de cada faccion frente a cada rival y, a partir de esa matriz, seleccionar la mejor respuesta posible, almacenada en un fichero `picker.json`. Las reglas de seleccion publicadas son: frente a Drakes, Undead; frente a Knalgans, Northerners; frente a Loyalists, Undead; frente a Northerners, Undead; frente a Rebels, Knalgans; frente a Undead, Rebels.

Su relevancia es limitada y experimental: la evaluacion final en 6 mapas nuevos (360 partidas) arrojo una puntuacion de 0,611 frente a 0,583 de elegir siempre Undead y 0,500 de elegir al azar. La mejora existe y supera el umbral predeclarado, pero es estrecha y con ruido muestral, con solo 24 partidas de test por cada emparejamiento. No contiene pesos de red neuronal ni un modelo entrenado en el sentido habitual del termino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (utilidad determinista basada en reglas; no es una red neuronal) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | GPL-2.0 |
| Formato de pesos | no disponible; el artefacto principal es `picker.json` (reglas de seleccion de faccion) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal. El sistema es una tabla de decision de facciones derivada empiricamente: se simularon 720 partidas IA contra IA sobre 12 mapas, se registro el resultado de cada faccion frente a cada rival y se eligio la mejor respuesta para cada caso de la matriz. El resultado consolidado se publica en `picker.json`, con un total de 6 reglas de seleccion, una por faccion enemiga.

La evaluacion es el punto metodologicamente mas cuidado: se fijo una regla predeclarada (superar al azar en al menos 0,10 y no quedar por debajo de la mejor faccion unica) y se ejecuto una unica vez en 6 mapas nuevos no usados en el ajuste, con 360 partidas registradas en `final-test.jsonl`. El veredicto es un aprobado estrecho: 0,611 frente a 0,583 de Undead siempre y 0,500 de eleccion aleatoria, con margenes de 0,028 y 0,111 respectivamente. Cada contrapick se decide con solo 24 partidas de test (6 picks x 24 = 144 partidas del picker), lo que limita la significancia estadistica.

## Capacidades

- Seleccion de faccion para el jugador 1 en Battle for Wesnoth a partir de la faccion enemiga.
- Prediccion por tabla fija (6 reglas), sin inferencia ni estado.
- Reproducibilidad completa: la decision es determinista y auditable en `picker.json`.
- Soporte de evaluacion: incluye los resultados del test final en `final-test.jsonl` y la regla de aceptacion predeclarada.
- No genera texto, no razona, no ejecuta codigo ni mantiene conversaciones.
- No juega partidas: la IA nativa del juego controla ambos bandos.
- No incluye capacidades multilingues, multmodales, tool calling ni uso como agente.

## Casos de uso

- Automatizacion de torneos y ligas de Wesnoth: integrar el picker como paso previo al inicio de cada partida para decidir la faccion del jugador 1 de forma consistente y reproducible, en lugar de seleccion manual.
- Benchmarking de facciones: usar `picker.json` y la matriz de 720 partidas como referencia base para comparar el equilibrio actual del juego frente a futuras versiones o mods.
- Investigacion en seleccion de estrategia con metodos simples: sirve como linea base honesta (0,611) contra la que medir agentes aprendidos por RL o busqueda, con la advertencia de que la ganancia sobre "siempre Undead" es de solo 0,028.
- Ensenanza de metodologia experimental: el paquete documenta una regla predeclarada, una division entre mapas de ajuste y mapas de test, y una unica ejecucion del test final, lo que lo convierte en un ejemplo didactico de evaluacion sin fuga de datos.
- Creacion de contenido y demos: la model card enlaza un video explicativo generado con AI Video Studio, util para ilustrar el flujo de seleccion de faccion en un videojuego de estrategia.
- Plantilla para otros juegos con eleccion de bando: el repositorio BOT-MMORPG-AI y la guia `docs/wesnoth-faction-picker.md` sirven de esqueleto para replicar el mismo enfoque (simulacion mas tabla de contrapicks) en otros juegos de estrategia.

## Benchmarks y rendimiento

| Estrategia | Puntuacion (victoria = 1, empate = 0,5) |
|---|---|
| Picker (`ruslanmv/autoteach-wesnoth-picker`) | 0,611 |
| Siempre Undead (mejor faccion unica) | 0,583 |
| Faccion aleatoria | 0,500 |

Datos del test final: 360 partidas en 6 mapas nuevos, ejecutado una vez. Regla predeclarada: superar al azar en al menos 0,10 y no quedar por debajo de siempre Undead. Resultado: aprobado estrecho, con margenes de 0,011 sobre el umbral del azar y 0,028 sobre siempre Undead. Cada contrapick se evaluo con 24 partidas (6 picks x 24 = 144 partidas del picker).

## Requisitos de hardware

- VRAM: no aplica; el artefacto no contiene pesos ni requiere GPU.
- GPU: no aplica; el modelo es una tabla JSON de 6 reglas.
- Ejecucion en consumer: si, en cualquier CPU, sin requisitos de memoria relevantes.
- Despliegue: no procede vLLM, llama.cpp, Ollama ni TGI. El picker fue construido con BOT-MMORPG-AI y se consulta directamente desde `picker.json`.
- Latencia y throughput: no disponibles; el coste de la consulta es despreciable (aprox. una consulta de tabla por partida).
- Dependencia externa: requiere Battle for Wesnoth instalado por separado desde su sitio oficial; el juego no se distribuye en el repositorio.

## Comparativa con modelos similares

| Sistema | Tipo | Puntuacion en el test | Licencia | Disponibilidad |
|---|---|---|---|---|
| Picker (este artefacto) | Tabla de reglas (6 contrapicks) | 0,611 | GPL-2.0 | Hugging Face y BOT-MMORPG-AI |
| Siempre Undead | Heuristica fija | 0,583 | no aplica | Implementacion trivial |
| Faccion aleatoria | Linea base | 0,500 | no aplica | Implementacion trivial |
| IA nativa de Wesnoth | IA del juego (controla ambos bandos) | no disponible | GPL-2.0 (juego) | Incluida en el juego |

No se dispone de otros modelos comparables publicados en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de IA que juegue a Wesnoth: solo elige la faccion del jugador 1; la partida la juega la IA del juego.
- La mejora es estrecha y ruidosa: 0,611 frente a 0,583 de siempre Undead, con 24 partidas de test por contrapick. Puede no generalizar a mapas, versiones del juego o reglas distintos.
- Sin informacion sobre varianza, intervalos de confianza ni significancia estadistica mas alla de los margenes brutos.
- La partida mostrada en el video es una demostracion en Howling Ghost Badlands, no una partida de test, y la eleccion del picker (Rebels frente a Undead) perdio en el turno 16.
- Licencia GPL-2.0: cualquier redistribucion del artefacto debe cumplir sus obligaciones de copyleft; verificar compatibilidad antes de integrarlo en productos propietarios.
- Sin idiomas, benchmarks de LLM, cuantizaciones ni pesos publicados; el identificador incluye "autoteach", por lo que la etiqueta de modelo puede inducir a confusion en busquedas.
- Las reglas de seleccion estan fijadas al conjunto de facciones actual de Battle for Wesnoth; cambios de balance en el juego invalidarian la tabla.
- La model card contiene datos de la autoria del modelo y del proyecto BOT-MMORPG-AI; no se han verificado de forma independiente mas alla de lo publicado.

## Enlaces

- Hugging Face: https://huggingface.co/ruslanmv/autoteach-wesnoth-picker
- Repositorio BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Documentacion del picker: `docs/wesnoth-faction-picker.md` dentro del repositorio BOT-MMORPG-AI
- Sitio oficial de Battle for Wesnoth: https://www.wesnoth.org/
