# ruslanmv/autoteach-lux-ai-2021-bot

## Resumen

`ruslanmv/autoteach-lux-ai-2021-bot` es un bot ejecutable para el entorno de competición Lux AI Season 1 (Kaggle, 2021), publicado por Ruslan Magana Vsevolodovna bajo el paraguas del proyecto BOT-MMORPG-AI. No es un modelo de lenguaje ni una red neuronal entrenada: es un agente escrito a mano basado en reglas y búsqueda que juega partidas completas de Lux AI Season 1 de forma autónoma.

Su lógica de juego se centra en la gestión económica y energética: los workers minan y construyen junto a la ciudad, el bot evita ampliar una ciudad que no pueda sobrevivir la noche y mantiene combustible para dos noches. El autor reporta una tasa de victoria del 93,75 % (75/80) frente al agente `simple_agent` de Kaggle y del 100 % (80/80) frente al agente aleatorio, sobre 80 partidas nuevas con semillas 7001-7040 y lados intercambiados.

Es relevante como ejemplo reproducible de agente de competición con artefactos de evaluación verificables (código congelado con hash SHA-256, manifiesto de partidas y vídeo de evidencia), aunque el propio autor lo etiqueta como "test world" y no como modelo recomendado para producción. El repositorio de Hugging Face ocupa 0,0 GB y no contiene pesos de red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bot basado en reglas y búsqueda (código escrito a mano, sin red neuronal entrenada) |
| Parametros totales | No aplica (no es un modelo de parametros) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica; se distribuye como `bot.zip` (codigo Python congelado, sha256 `2ba1750c4ed7243946f7a916931a8d83234129a3cd9848a649c8160126cbba0d`) |

## Arquitectura y entrenamiento

El agente no emplea un transformer, MoE ni SSM. Se trata de un bot determinista escrito a mano que combina reglas heurísticas con búsqueda sobre el estado del juego de Lux AI Season 1. Su política prioriza dos restricciones: no expandir una ciudad si no puede sostenerse durante la noche y reservar combustible equivalente a dos noches; los workers se dedican a minar y construir en celdas adyacentes a la ciudad.

No hay datos de entrenamiento, número de tokens, dataset, RLHF ni DPO, porque no existe fase de entrenamiento de red. La validación se realizó mediante duelos contra los bots integrados de `kaggle-environments==1.33.3` con el script `devtools/lux2021/duel.py`, usando semillas 7001-7040 y lados intercambiados, con criterio de aceptación fijado antes de la prueba (≥ 90 % frente a `simple_agent` y ≥ 95 % frente a aleatorio).

## Capacidades

- Juego autónomo completo de Lux AI Season 1 en el motor `kaggle-environments`.
- Gestión económica de recursos: minado con workers y construcción adyacente a la ciudad.
- Planificación energética nocturna: mantiene combustible para dos noches y bloquea expansiones insostenibles.
- Estrategia basada en reglas y búsqueda, sin inferencia de red neuronal.
- Ejecución reproducible mediante `bot.zip` y manifiesto `play_manifest.json` (formato `play-package.v1`).
- Registro de evidencia por partida en ficheros `final-test/*.jsonl` y vídeo `evidence.mp4`.
- No dispone de tool calling, function calling, capacidades multilingües, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Evaluación de agentes de competición: sirve como línea base reproducible para comparar bots propios en Lux AI Season 1, gracias al manifiesto de partidas y al script de duelos con semillas fijas.
- Docencia de IA basada en reglas: permite ilustrar cómo una heurística de gestión de recursos con restricciones de supervivencia supera a agentes aleatorios y simples sin aprendizaje automático.
- Pruebas de integración de entornos Kaggle: útil para validar instalaciones de `kaggle-environments==1.33.3` y pipelines de ejecución de duelos automatizados.
- Benchmark de referencia para agentes aprendidos: cualquier agente entrenado por refuerzo puede medirse contra este bot en las mismas semillas 7001-7040 para comprobar si supera una heurística sólida.
- Investigación en planificación con restricciones: el diseño de "no crecer si no se sobrevive la noche" y la reserva de dos noches de combustible son un caso de estudio de planificación conservadora bajo incertidumbre.
- Generación de datos de demostración: las partidas registradas en `final-test/*.jsonl` y el vídeo `evidence.mp4` pueden emplearse como material de ejemplo o para extraer trayectorias de comportamiento.
- Verificación de reproducibilidad: el hash SHA-256 del `bot.zip` permite auditar que el código evaluado coincide con el publicado.

## Benchmarks y rendimiento

| Oponente | Partidas ganadas | Partidas totales | Porcentaje | Umbral exigido | Resultado |
|---|---|---|---|---|---|
| `simple_agent` (Kaggle) | 75 | 80 | 93,75 % | 90 % | PASS |
| Agente aleatorio | 80 | 80 | 100 % | 95 % | PASS |

Condiciones: semillas 7001-7040, lados intercambiados, prueba ejecutada una sola vez sobre partidas nuevas. El propio autor advierte que los oponentes son los bots simples integrados en Kaggle, no jugadores fuertes.

## Requisitos de hardware

- VRAM: no aplica; el bot es código Python sin pesos de red neuronal.
- GPU: no requiere GPU; se ejecuta en CPU.
- Cabe en cualquier equipo capaz de ejecutar Python y `kaggle-environments==1.33.3`.
- Despliegue: descomprimir `bot.zip` y ejecutarlo con el motor de `kaggle-environments`; los duelos se lanzan con `python devtools/lux2021/duel.py --a builder --b simple_agent --seeds 7001-7040 --out final-simple_agent.jsonl`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Bot | Tipo | Estrategia | Licencia | Disponibilidad | Rendimiento reportado |
|---|---|---|---|---|---|
| `autoteach-lux-ai-2021-bot` (este) | Reglas y búsqueda | Gestión de recursos con reserva de dos noches | Apache-2.0 | Hugging Face (`ruslanmv/autoteach-lux-ai-2021-bot`) | 75/80 vs `simple_agent`; 80/80 vs aleatorio |
| `simple_agent` (Kaggle) | Bot integrado de referencia | Heurística simple del entorno | Apache-2.0 (kaggle-environments) | Incluido en `kaggle-environments` | No disponible como cifra propia; es el oponente de referencia |
| Agente aleatorio (Kaggle) | Bot integrado de referencia | Acciones aleatorias | Apache-2.0 (kaggle-environments) | Incluido en `kaggle-environments` | No disponible como cifra propia; es el oponente de referencia |

No se dispone de datos de otros bots de la competición Lux AI Season 1 en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni una red neuronal: no debe evaluarse con métricas de LLM ni desplegarse en tareas de texto, código o visión.
- El autor lo clasifica explícitamente como "test world" y "not yet a recommended model"; no está pensado para producción.
- Los oponentes de la evaluación son los bots simples integrados en Kaggle, no jugadores fuertes; el rendimiento frente a agentes competitivos reales no está medido.
- La prueba final se ejecutó una sola vez sobre 80 partidas por oponente; no hay intervalos de confianza ni evaluaciones repetidas.
- Dependencia de una versión concreta del entorno (`kaggle-environments==1.33.3`); cambios de versión pueden alterar el comportamiento.
- El juego Lux AI Season 1 no se incluye en el repositorio y debe obtenerse de su página oficial.
- El repositorio tiene 0 descargas y 0 likes, sin señales de adopción comunitaria.
- No hay información sobre sesgos, alucinación o soporte multilingüe porque no aplican a un bot de juego.
- La licencia Apache-2.0 permite uso comercial del código, pero el uso del entorno Kaggle y del juego se rige por sus propias licencias.

## Enlaces

- Hugging Face: https://huggingface.co/ruslanmv/autoteach-lux-ai-2021-bot
- Proyecto BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Entorno Lux AI Season 1 (Kaggle): https://github.com/Kaggle/kaggle-environments
- Sitio del autor: https://ruslanmv.com
