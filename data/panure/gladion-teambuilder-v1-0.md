# Panure/gladion-teambuilder-v1.0

## Resumen

Gladion TeamBuilder v1.0 es un transformer codificador bidireccional de 2,96 millones de parámetros desarrollado por Panure dentro del proyecto Gladion. Su tarea es completar equipos del formato Gen 9 OU («gen9ou») de Pokémon Showdown: dada una lista parcial de Pokémon o una set a medio escribir, predice las especies, objetos, habilidades, tipos Tera y movimientos que faltan. Funciona como un modelo de lenguaje enmascarado aplicado a equipos: el equipo ocupa el lugar de la frase y cada campo desconocido es una posición a rellenar.

El modelo se entrenó con 66.931 equipos extraídos de 137.000 repeticiones públicas de partidas con ELO 1500 o superior, comprendidas entre diciembre de 2025 y septiembre de 2026, y se evaluó sobre equipos de noviembre y diciembre de 2026, posteriores a todo el conjunto de entrenamiento. Es relevante porque cubre una tarea concreta del ecosistema competitivo de Pokémon con un modelo minúsculo de inferencia en CPU (unos 3,6 ms por pasada en un hilo), empaquetado en ONNX y con licencia MIT.

Se distribuye junto a un JSON de vocabulario y disposición de tokens, otro con reglas y estadísticas de uso, y un punto de control de PyTorch para el generador en Python. No juega batallas, no predice ganadores y no incorpora conocimientos de reglas en sus pesos: las prohibiciones y los conjuntos de movimientos legales se aplican fuera de la red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer codificador bidireccional (estilo BERT con sesgo de atención aprendido, sin codificación posicional de orden) |
| Parametros totales | 2,96 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 48 tokens de entrada (6 Pokémon x 8 campos) más dos tokens de contexto global: mes y tramo de ELO |
| Tipos de cuantizacion | No disponible (distribución en ONNX de 13 MB y punto de control PyTorch) |
| Idiomas soportados | No disponible (los tokens representan entidades del juego, no texto libre) |
| Licencia | MIT |
| Formato de pesos | ONNX (`teambuilder.onnx`) y PyTorch (`teambuilder.pt`), acompañados de `teambuilder_spec.json` y `teambuilder_data.json` |

Detalles de la arquitectura indicados por el autor: d_model 192, 6 capas, 6 cabezas de atención y FFN con expansión x4. La salida son logits sobre un vocabulario de 1.120 tokens para cada una de las 48 posiciones. Las entradas son `tokens` con forma [B, 48] en int64, `month` con forma [B] (0 desconocido, 1 a 10 para diciembre de 2025 a septiembre de 2026) y `rating` con forma [B] (0 desconocido, 1 por debajo de 1500, 2 a 6 desde 1500 hasta 1900).

## Arquitectura y entrenamiento

La red es un codificador transformer bidireccional con atención completa sobre las 48 posiciones del equipo. Loate destacable es que no hay información de orden: nada distingue Pokémon ni movimientos por su posición. En su lugar se utiliza un sesgo de atención aprendido que marca los tokens pertenecientes al mismo Pokémon, de modo que permutar el equipo o los movimientos de una set no altera la predicción. El objetivo de entrenamiento es de completado enmascarado: se ocultan algunos campos, una fracción aleatoria de ellos, Pokémon completos o sets enteros, y la pérdida es la entropía cruzada sobre los campos ocultos que sí fueron revelados en la repetición. Un conjunto de seis especies jugado por n equipos se pondera con raíz de n.

Los datos provienen de repeticiones públicas de `gen9ou` con rating 1500 o superior. Como los jugadores aportan sus propios equipos, una repetición solo revela las seis especies y aquello que la batalla mostró; lo no revelado se marca como desconocido y nunca se usa como objetivo. Las batallas de un mismo jugador con las mismas seis especies se agrupan dentro de cada periodo. Los conjuntos de entrenamiento (hasta septiembre de 2026), validación (octubre) y prueba (noviembre y diciembre) son consecutivos en el tiempo. El entrenamiento se hizo con AdamW, tasa de aprendizaje cosenoidal desde 1e-3, 60 épocas y lote de 256, durante unos 80 minutos en una GPU de Apple de la serie M, conservando la mejor época en octubre.

## Capacidades

- Generación de equipos completos de `gen9ou` a partir de cero o completando equipos, sets o campos parcialmente escritos.
- Predicción de campos enmascarados: especie, objeto, habilidad, tipo Tera y los cuatro movimientos de cada Pokémon.
- Ranking de candidatos: devuelve logits por posición, de modo que se puede consultar la primera, la cuarta o la décima predicción más probable.
- Condicionamiento temporal y por nivel de juego mediante los tokens de mes y tramo de rating.
- Independencia del orden: la permutación de Pokémon y de movimientos es invariante por diseño.
- No implementa generación de texto libre, diálogo, tool calling, agentes ni capacidades multimodales; el modelo card no menciona ninguna de ellas.

## Casos de uso

- Autocompletado en el editor de equipos de Pokémon Showdown: mientras el jugador añade especies, el modelo sugiere objeto, habilidad, tipo Tera y movimientos plausibles; su inferencia de 3,6 ms por pasada en un hilo de CPU permite respuesta interactiva sin GPU.
- Generación de borradores completos: a partir de una entrada vacía, hasta 42 pasadas producen un equipo de seis Pokémon con todos sus campos, útil como punto de partida para jugadores novatos.
- Herramienta de análisis de metajuego: dado un equipo real, ocultar un campo y consultar la primera predicción ofrece una medida de lo convencional que resulta cada elección respecto a los equipos de 1500 o más.
- Búsqueda de equipos similares a una composición parcial: introducir las seis especies y dejar el resto sin rellenar permite generar una set completa coherente con las estadísticas de uso de noviembre de 2026.
- Complemento de otros modelos del proyecto: un equipo generado o predicho puede pasarse a Gladion WinPredictor v1.0 para estimar qué equipo gana, aprovechando las 200 partidas reales incluidas en `teambuilder_data.json`.
- Automatización de pipelines de datos competitivos: procesar repeticiones para inferir campos que la batalla no reveló y construir muestras de entrenamiento etiquetadas para modelos de combate como Gladion v1 y v1.1.
- Integración en aplicaciones de escritorio o web sin GPU: el ONNX de 13 MB cabe en el navegador o en un portátil antiguo y no requiere dependencias pesadas.

## Benchmarks y rendimiento

Los resultados se midieron una única vez sobre equipos de noviembre y diciembre de 2026, posteriores a todo el entrenamiento. Se ocultó un campo revelado y se comprobó con qué frecuencia el primer intento del modelo acertaba (para los cuatro movimientos, cuántos están entre los cuatro primeros candidatos). Cada conjunto distinto de seis especies cuenta una vez (2.508 en total), con intervalos de confianza del 95 %.

| Campo oculto | Estadísticas de uso | Contador de pares | Modelo, solo especies | Modelo |
|---|---|---|---|---|
| Pokémon | 17,7 % [16,8; 18,5] | | 25,6 % [24,6; 26,6] | 27,9 % [26,9; 28,9] |
| Pokémon, en seis especies ausentes del entrenamiento | 13,8 % [13,0; 14,7] | | 19,5 % [18,6; 20,4] | 21,9 % [20,9; 22,8] |
| Objeto | 54,2 % [53,0; 55,4] | 67,9 % [66,9; 69,0] | 64,8 % [63,7; 65,9] | 73,7 % [72,7; 74,7] |
| Tipo Tera | 46,8 % [45,1; 48,5] | 53,8 % [52,1; 55,5] | 49,8 % [48,1; 51,5] | 53,8 % [52,1; 55,4] |
| Cuatro movimientos | 72,1 % [71,6; 72,6] | 72,0 % [71,5; 72,5] | 75,5 % [75,0; 76,0] | 79,1 % [78,6; 79,5] |
| Último movimiento | 46,8 % [45,8; 47,7] | 55,4 % [54,5; 56,4] | | 60,4 % [59,4; 61,4] |

Las estadísticas de uso son las de Smogon del mes anterior a cada equipo; solo emplean la especie, por lo que deben compararse con la columna «solo especies». El contador de pares es condicional y lee todo lo revelado, igual que el modelo; en tipos Tera el modelo no supera a este contador. El Pokémon oculto está entre los diez primeros candidatos en el 67,2 % de los casos, frente al 58,9 % de las estadísticas de uso.

Calidad de las muestras generadas desde cero (300 equipos generados frente a 195 equipos reales de octubre con los 24 movimientos conocidos):

| Metrica | Generado | Real |
|---|---|---|
| Válido en el validador de Showdown al primer intento | 99 % | |
| Mismas seis especies que algún equipo de entrenamiento | 5 % | 71 % |
| Sin Stealth Rock | 25 % | 31 % |
| Sin eliminación de trampas | 36 % | 29 % |

No se ha medido con qué frecuencia ganan los equipos generados.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica una cifra en VRAM, pero el ONNX ocupa 13 MB y el modelo tiene 2,96 M de parámetros, por lo que cabe en megabytes de memoria en CPU. Como referencia, 2,96 M de parámetros en float32 equivalen a unos 11,8 MB.
- GPU recomendadas: no requerida ninguna. El autor declara aproximadamente 3,6 ms por pasada en un hilo de CPU. Cualquier GPU puede acelerar la inferencia, pero no es necesaria.
- Cabe en GPU de consumo: sí, en todas, incluidos portátiles sin GPU dedicada; el límite práctico es el runtime de ONNX o PyTorch, no la memoria.
- Opciones de despliegue: ONNX Runtime (nativo, Python, JavaScript o C#), PyTorch para el generador Python (`teambuilder.pt`), y ejecución en navegador o en procesos de datos con el archivo ONNX.
- Latencia y throughput: alrededor de 3,6 ms por pasada en un hilo de CPU; un equipo generado desde cero necesita hasta 42 pasadas, lo que da un orden de 150 ms por equipo completo en un solo hilo, calculado a partir de los datos declarados. El throughput no está medido para lotes grandes.

## Comparativa con modelos similares

No se han publicado resultados de benchmarks con modelos genéricos comparables, y el autor no menciona alternativas de la misma tarea. Se comparan los otros modelos del mismo proyecto:

| Modelo | Parámetros | Tarea | Contexto | Resultado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gladion TeamBuilder v1.0 | 2,96 M | Completar equipos `gen9ou` | 48 tokens | 73,7 % en objeto, 79,1 % en cuatro movimientos | MIT | Hugging Face, ONNX y PyTorch |
| Gladion v1 | 22 M | Jugar batallas | No disponible | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face (`Panure/gladion-v1-22m`) |
| Gladion v1.1 | 22 M | Jugar batallas | No disponible | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face (`Panure/gladion-v1.1-22m`) |
| Gladion WinPredictor v1.0 | No disponible | Estimar qué equipo gana | No disponible | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face (`Panure/gladion-winpredictor-v1.0`) |

## Limitaciones y advertencias

- Los pesos no incorporan las reglas del juego: prohibiciones, conjuntos de movimientos legales y estadísticas viven en `teambuilder_data.json`. Un cambio de reglas obliga a actualizar ese archivo, no el modelo.
- El modelo predice lo convencional en `gen9ou` a 1500 o más entre diciembre de 2025 y septiembre de 2026; equipos atípicos o de otros formatos quedan fuera de su dominio.
- El rendimiento se degrada en composiciones de seis especies no vistas en entrenamiento: la probabilidad de acertar la especie oculta baja de 27,9 % a 21,9 %.
- En tipos Tera el modelo iguala al contador condicional de pares (53,8 %) y no aporta mejora frente a él.
- Las estadísticas de uso de Smogon están alineadas al mes anterior a cada equipo; tras varios meses de desfase temporal, las predicciones pueden quedar obsoletas.
- No se ha medido la tasa de victoria de los equipos generados: que un equipo sea legal (99 % al primer intento) no implica que sea competitivamente bueno.
- Los datos proceden exclusivamente de repeticiones públicas de un formato y una franja de rating, con los sesgos de la población de jugadores que las publica.
- La licencia MIT permite uso comercial, pero la distribución de datos derivados de Showdown y Smogon debe revisarse por separado; el modelo card no detalla esos términos.
- El identificador y los enlaces de búsqueda web devueltos para este modelo no corresponden al proyecto y se descartan; no hay información adicional verificable fuera de la tarjeta del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Panure/gladion-teambuilder-v1.0
- Código de entrenamiento y generador Python: https://github.com/SlimSeb/Elsa-Mina/tree/main/tools/teambuilder
- Documentación del generador y de los baselines: https://github.com/SlimSeb/Elsa-Mina/blob/main/tools/teambuilder/README.md
- Gladion v1: https://huggingface.co/Panure/gladion-v1-22m
- Gladion v1.1: https://huggingface.co/Panure/gladion-v1.1-22m
- Gladion WinPredictor v1.0: https://huggingface.co/Panure/gladion-winpredictor-v1.0
- Pokémon Showdown: https://pokemonshowdown.com
