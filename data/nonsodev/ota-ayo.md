# nonsodev/ota-ayo

## Resumen

Ọ̀ta v0.4 es una red neuronal pequeña entrenada mediante self-play para jugar a Ayò Ọlọ́pọ́n, un juego de tablero de la familia del mancala originario de Nigeria. Lo desarrolla el autor independiente nonsodev y se publica en Hugging Face bajo licencia MIT. El modelo resuelve un problema muy acotado: proporcionar un oponente de nivel ajustable que se ejecuta íntegramente en el navegador del usuario, sin enviar datos a ningún servidor.

Técnicamente es un MLP residual de 51.658 parámetros (dos bloques de anchura 96) que consume 139 características del estado del tablero desde la perspectiva del jugador que mueve y produce una política sobre las seis casillas, una estimación de victoria/empate/derrota y el margen final esperado. Se usa junto con búsqueda Gumbel AlphaZero, con cinco niveles de dificultad que reutilizan la misma red con distinto número de simulaciones (de 1 a 200). Su relevancia es demostrativa: muestra cómo un modelo de 207 KB en float32, entrenado en 90 minutos, puede alcanzar un nivel competitivo sólido frente a minimax.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP residual (2 bloques de anchura 96) |
| Parametros totales | 51.658 (la model card indica 52.000 de forma redondeada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada de 139 caracteristicas fijas por posicion) |
| Tipos de cuantizacion | float32 (pesos en crudo, little-endian) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `model.bin` (float32 raw little-endian, 207 KB) |

## Arquitectura y entrenamiento

La red es un perceptrón multicapa residual con dos bloques de anchura 96. Recibe 139 características calculadas desde el punto de vista del jugador al que le toca mover: número de semillas por casilla, almacenes, movimientos desde la última captura, movimientos legales y el tamaño de cada captura inmediata para ambos bandos. La salida consta de tres cabezas: política sobre las seis casillas, estimación win/draw/loss y margen final esperado.

El entrenamiento se realizó por self-play con raíz Gumbel AlphaZero y 32 simulaciones por movimiento. El motor, la búsqueda y el self-play están implementados en C, con 512 partidas en paralelo, y la red se entrena en PyTorch sobre un Mac. En 90 minutos se generaron 292.444 partidas y 40,9 millones de posiciones. Se usó AdamW con tasa de aprendizaje 1e-3 que decae a 3e-4 y luego a 1e-4, con batch de 2048. No se emplea base de datos de finales: versiones anteriores la incluían y eliminarla no produjo diferencias medibles. En juego se combina con búsqueda Gumbel AlphaZero; los cinco niveles de dificultad son la misma red usada de cinco formas: Easy (solo política, elige su segunda opción el 45 % de las veces), Medium (4 simulaciones, 25 %), Club (16 simulaciones, 10 %), Hard (48 simulaciones) y Master (200 simulaciones).

## Capacidades

- Juego de Ayò Ọlọ́pọ́n bajo el conjunto de reglas propio del autor, denominado ayo-standard-v1.
- Evaluación de posiciones mediante política, estimación win/draw/loss y margen final esperado.
- Cinco niveles de dificultad ajustables mediante el número de simulaciones de búsqueda (1, 4, 16, 48 y 200).
- Ejecución íntegra en navegador: el modelo descarga `model.bin` (207 KB) y lo ejecuta en cliente, sin envío de datos a servidor.
- Integración con búsqueda Gumbel AlphaZero para selección de movimientos.
- Modo de visualización de la red ("Network view") en la página del juego para inspeccionar cómo decide.
- No es un modelo de lenguaje: no genera texto, ni código, ni soporta tool calling, agentes o capacidades multilingües.

## Casos de uso

- Oponente de Ayò en navegador: el modelo se carga en la página del juego y responde a las jugadas del usuario con el nivel de dificultad elegido, gracias a que los pesos ocupan 207 KB y la inferencia es trivial en cliente.
- Enseñanza de conceptos de self-play e IA: la vista de red de la página del juego permite mostrar qué características pesan en cada decisión y cómo la búsqueda mejora a la política pura.
- Investigación educativa sobre AlphaZero a pequeña escala: reproduce un pipeline completo (self-play en C, entrenamiento en PyTorch, búsqueda Gumbel) con coste de cómputo mínimo (90 minutos en un Mac).
- Benchmark de motores de juego: sirve como referencia de nivel fijo (Elo 671 a 2782 sobre una escalera de minimax) para comparar implementaciones de búsqueda o de reglas alternativas.
- Desarrollo de variantes del juego: el modelo y su conjunto de reglas ayo-standard-v1 pueden usarse como base para experimentar con reglas de repetición o de captura distintas.
- Demostración de despliegue edge: ejemplo de cómo empaquetar una red en un único fichero binario y ejecutarla sin dependencias de servidor, útil como plantilla para otros juegos de tablero.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Victorias frente a minimax alpha-beta a 14 plies (300 partidas, colores alternados) | Master 91 %, Hard 76 % |
| Elo en escalera de minimax (random = 0) | Easy 671, Medium 1129, Club 1770, Hard 2542, Master 2782 |
| Consistencia navegador vs. referencia Python/C | Mismo movimiento con visitas idénticas en 238 de 238 posiciones de prueba |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos (207 KB en float32); la memoria real la determina el estado de búsqueda, no la red.
- GPU recomendadas: no requiere GPU; la model card indica que se ejecuta en navegador y que el entrenamiento se hizo en un Mac.
- Cabe en cualquier GPU consumer y en CPU; también en dispositivos móviles.
- Opciones de despliegue: página web del juego con el loader propio de `model.bin`; referencia en Python y en C para validación. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma explícita; el coste dominante son las simulaciones de búsqueda (de 1 a 200 según nivel), no la inferencia de la red.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ọ̀ta v0.4 | 51.658 | no aplica (139 caracteristicas) | Elo 671-2782 en escalera minimax; 91 % vs minimax a 14 plies (Master) | MIT | Hugging Face, ejecucion en navegador |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos publicados para Ayò Ọlọ́pọ́n con los que comparar.

## Limitaciones y advertencias

- Entrenado con un único conjunto de reglas (ayo-standard-v1); la regla de repetición del autor (una posición que se repite desde la última captura termina la partida y cada jugador conserva su lado) no es universal, y la mayoría de victorias de Ọ̀ta frente a búsqueda profunda se producen por esa vía.
- Nunca se ha probado contra familias que juegan sin esa regla de repetición.
- Las valoraciones Elo proceden de partidas contra minimax, no contra personas; el Elo de Master está extrapolado a partir de un enfrentamiento que gana el 91 % de las veces.
- Solo se han registrado dos partidas contra personas hasta la fecha.
- El fichero `model.bin` está en formato crudo little-endian float32 pensado para el loader de la página del juego, no para PyTorch; requiere conversión para usarlo en otros frameworks.
- No es un modelo de lenguaje: no tiene capacidades de texto, código, visión ni multilingües, y no debe evaluarse con benchmarks de LLM.
- Riesgo de alucinación no aplica en el sentido habitual; el riesgo real es de sobreajuste al conjunto de reglas y al rival de entrenamiento (minimax).

## Enlaces

- Hugging Face: https://huggingface.co/nonsodev/ota-ayo
- Página del juego (Nonso Dev Labs): mencionada en la model card sin URL explícita; no disponible como enlace directo en la información proporcionada.
