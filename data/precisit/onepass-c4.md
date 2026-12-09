# precisit/onepass-c4

## Resumen

onepass-c4 es un modelo especialista de tipo "one-pass" desarrollado por precisit que juega al Conecta 4. A diferencia de un modelo generativo convencional, no produce texto ni utiliza tokenizador: recibe el estado del tablero como 44 bytes de contexto y una lista de opciones (las columnas legales, en formato `column 1` … `column 7`), y devuelve una puntuación por opción en una única pasada forward. La columna con mayor puntuación es la que se juega, sin búsqueda ni reglas escritas a mano.

La versión actual (v2) emplea una arquitectura transformer de 8 capas con anchura 256 sobre embeddings de bytes, con 7,38 M de parámetros, y se distribuye en formato ONNX (int8 y fp32) además de un checkpoint en safetensors. Existe también una versión v3 con pesos ternarios de solo 1,59 MB, pensada para ejecución en navegador y dispositivos con recursos muy limitados.

El interés del modelo es doble: por un lado, demuestra que una red pequeña puede alcanzar un nivel de juego cercano al de un solver exacto en un dominio acotado; por otro, ilustra el paradigma de los "especialistas one-pass", una alternativa a los LLM generativos para tareas de scoring y decisión con latencia y huella mínimas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer one-pass con embedding de bytes → 8 capas, anchura 256 → cabeza de atención sobre opciones |
| Parametros totales | 7,38 M (v2); 706.048 según metadatos de safetensors |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 44 bytes de contexto + 7 opciones de 8 bytes cada una |
| Tipos de cuantizacion | fp32, int8 dinámico (ONNX Runtime), ternario T34 (v3) |
| Idiomas soportados | No disponible (el modelo no procesa lenguaje natural; opera sobre bytes de tablero) |
| Licencia | MIT |
| Formato de pesos | ONNX (int8 y fp32), safetensors (checkpoint del toolkit) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de "one-pass option scorer" del proyecto one-pass-specialists: los bytes del contexto se proyectan en embeddings, pasan por 8 capas transformer de anchura 256 y una cabeza de atención sobre las opciones produce un logit por columna legal. La entrada se codifica como `1:` o `2:` (quién abrió la partida) seguido de 42 celdas en orden de fila inferior primero, con `m` para el jugador que mueve, `t` para el oponente y `.` para vacío; las opciones son cadenas de 8 bytes.

El entrenamiento utiliza 41,6 M de posiciones únicas del dataset TonyCWang/ConnectFour (MIT), generadas por self-play de un solver a temperatura variable y con cada columna puntuada exactamente, más 513 k posiciones de partidas propias entre jugadores débiles y fuertes. Las etiquetas provienen de connect-four-ai (MIT), verificadas contra los conjuntos de prueba públicos de Pascal Pons (6.000 posiciones), la base UCI Connect-4 de 8 ply (67.557 posiciones) y un solver independiente, sin discrepancias. La función de pérdida es entropía cruzada listwise sobre las columnas legales, hacia un softmax de las puntuaciones exactas donde la clase victoria/empate/derrota domina y la distancia desempata. El schedule fue de 18.000 pasos × 1.024 posiciones (≈18 M muestras), con muestreo equilibrado por ply y espejado horizontal aleatorio, en unas dos horas sobre un Apple M5 Pro. La variante v3 se entrena desde el primer paso con pesos ternarios (-1, 0, +1) y una escala fp16 por cada 128 pesos.

## Capacidades

- Evaluación de posiciones de Conecta 4 y selección de columna óptima en una sola pasada forward.
- Scoring listwise de opciones discretas con contexto de bytes, sin generación ni tokenizador.
- Juego sin búsqueda ni reglas heurísticas: la decisión se deriva íntegramente de los logits.
- Inferencia en navegador mediante ONNX Runtime Web (wasm y WebNN).
- Ejecución en dispositivos con recursos mínimos gracias a la variante ternaria de 1,59 MB.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües.

## Casos de uso

- Demostración educativa de IA de juego en navegador: la versión int8 se carga en ONNX Runtime Web y permite enfrentar al modelo contra un jugador humano o aleatorio con ~9-20 ms por decisión, sin backend.
- Benchmark de cuantización: comparar el rendimiento de fp32 frente a int8 y ternario T34 en una tarea con métrica objetiva (porcentaje de movimientos que preservan el valor game-theoretic) resulta útil para estudiar el impacto de la compresión.
- Investigación en especialistas one-pass: servir como caso de referencia para evaluar arquitecturas de scoring frente a modelos generativos en dominios acotados.
- Componente de un motor de juego híbrido: usar los logits del modelo como heurística de ordenación de movimientos en un alpha-beta, reduciendo el número de nodos explorados.
- Prueba de despliegue en edge: validar pipelines de exportación ONNX y ejecución en wasm/WebNN con un modelo de 1,6 MB en entornos sin GPU.
- Generación de datos de entrenamiento: emplear al modelo como oponente rápido en self-play para producir posiciones etiquetadas en proyectos de investigación sobre juegos de tablero.

## Benchmarks y rendimiento

Protocolo congelado y preregistrado: 200 partidas por enfrentamiento, colores alternos, tablero vacío inicial y un 5 % de movimientos aleatorios en ambos jugadores. Puntuación = (victorias + empates/2) / partidas, con intervalos de Wilson al 95 %.

| Oponente | v2 (checkpoint) | v2 (int8) | v1 |
|---|---:|---:|---:|
| Bot alpha-beta profundidad 2 | 0,905 [0,856–0,938] | 0,910 | 0,03 |
| Bot alpha-beta profundidad 4 | 0,915 [0,868–0,946] | 0,905 | 0,03 |
| Bot alpha-beta profundidad 6 | 0,893 [0,842–0,928] | 0,878 | 0,02 |
| Jugador perfecto (solver exacto) | 0,475 [0,407–0,544] | — | — |
| Jugador aleatorio | 1,000 | — | 0,885 |
| v1 | 0,985 | — | — |

Como referencia, un jugador perfecto obtiene 0,890 contra el bot de profundidad 4 y 0,925 contra el de profundidad 6 bajo el mismo protocolo. A nivel de movimiento, sobre 17.325 posiciones retenidas, el 98,7 % de los movimientos de v2 preservan el valor game-theoretic de la posición; el 97,0 % en posiciones donde la elección importa y el 93,5 % son victoria más rápida o derrota más lenta. La latencia en navegador es de ~20 ms por decisión en wasm y ~9 ms en WebNN en Chromium headless sobre un M1 Max.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en fp32; el archivo int8 ocupa 7,8 MB y el ternario 1,59 MB.
- GPU recomendadas: no requiere GPU; funciona en CPU, wasm y WebNN.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web), toolkit one-pass-specialists para el checkpoint safetensors.
- Latencia: ~9 ms en WebNN y ~20 ms en wasm sobre M1 Max; el throughput no está documentado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fuerza de juego | Licencia | Formato |
|---|---:|---|---|---|---|
| onepass-c4 v2 | 7,38 M | 44 bytes + 7 opciones | 0,915 vs alpha-beta d4 | MIT | ONNX, safetensors |
| onepass-c4 v3 (ternario) | No disponible (1,59 MB) | Igual que v2 | No disponible en la información | MIT | ONNX T34 |
| Solver exacto (referencia) | No aplica | Tablero completo | 0,890 vs alpha-beta d4 | Variable | No aplica |

No se dispone de datos de otros modelos neuronales comparables en la información proporcionada.

## Limitaciones y advertencias

- No es perfecto: el 1,3 % de sus movimientos ceden el valor game-theoretic de la posición y pierde contra un jugador perfecto aproximadamente la mitad de las veces bajo el protocolo ruidoso.
- Su elección entre columnas casi equivalentes no es simétrica respecto al espejo (~77 % de consistencia en tableros espejados).
- El archivo int8 elige una columna distinta al fp32 en el 1,9 % de las posiciones, principalmente en empates cercanos.
- El modelo está especializado exclusivamente en Conecta 4; no generaliza a otros juegos ni tareas sin reentrenamiento.
- No procesa lenguaje natural ni soporta instrucciones; la entrada debe codificarse en el formato de bytes exacto.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias del dataset y del solver empleados en el entrenamiento.
- No se han documentado sesgos sociales al no operar sobre datos humanos, pero el rendimiento puede degradarse en posiciones fuera de la distribución de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/precisit/onepass-c4
- Demo v2 en navegador: https://precisit.github.io/onepass-web/demo/c4/
- Demo v3 ternaria: https://precisit.github.io/onepass-web/demo/c4-size/
- Blog sobre el modelo: https://precisit.com/en/blog/onepass-connect-four/
- Blog sobre la versión de 1,6 MB: https://precisit.com/en/blog/onepass-c4-size/
- Blog en sueco: https://precisit.com/blog/onepass-c4-size/
- Repositorio one-pass-specialists: https://github.com/precisit/one-pass-specialists
- Receta de entrenamiento C4: https://github.com/precisit/one-pass-specialists/tree/main/examples/c4
- Repositorio ternario WebGPU: https://github.com/precisit/onepass-webgpu-ternary
- Solver connect-four-ai: https://github.com/benjaminrall/connect-four-ai
- Dataset TonyCWang/ConnectFour: https://huggingface.co/datasets/TonyCWang/ConnectFour
- Paper T34 (arXiv:2601.07892): https://arxiv.org/abs/2601.07892
