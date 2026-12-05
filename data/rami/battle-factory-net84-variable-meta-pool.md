# Rami/battle-factory-net84-variable-meta-pool

## Resumen

Battle Factory Net84 Discrete Diffusion (Variable Meta-Pool Subset-Size Study) es un conjunto de tres checkpoints de difusión discreta con máscara absorbente, cada uno de 5,54 millones de parámetros, publicados por el autor Rami bajo licencia MIT. El modelo no es un modelo de lenguaje de propósito general: es un generador de equipos competitivos de Pokémon VGC (formato `gen9championsvgc2026regmb`), entrenado para producir composiciones de equipo de 84 campos que resulten legales y competitivas en el metajuego.

El experimento compara tres regímenes de entrenamiento que se diferencian únicamente en el tamaño del conjunto de oponentes muestreado por época: un control fijo con los 39 oponentes de entrenamiento, un brazo con subconjuntos aleatorios de 10 a 39 oponentes y un brazo con subconjuntos de 1 a 39. La hipótesis es que la variabilidad en el pool de oponentes durante el entrenamiento afecta a la diversidad de los equipos generados y a la resistencia frente a oponentes no vistos.

La relevancia es metodológica: el autor documenta de forma explícita un confundido del 97 % de la varianza en las etiquetas atribuible a la dificultad intrínseca de cada oponente, y advierte que las transiciones de fase observadas no pueden separarse todavía de un simple ruido escalar por época. Es, por tanto, un artefacto de investigación reproducible más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión discreta con máscara absorbente (absorbing mask discrete diffusion), transformer de 6 capas, dimensión 256, 8 cabezas |
| Parametros totales | 5.542.641 por checkpoint (tres checkpoints) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo sin prompt; genera 84 campos de equipo) |
| Tipos de cuantizacion | No disponible (pesos en PyTorch `.pt`) |
| Idiomas soportados | No aplica (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (checkpoints) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión discreta sobre un espacio de 84 campos que codifican un equipo VGC completo (especies, objetos, movimientos, etc.). El proceso de difusión emplea un esquema de máscara absorbente con enmascaramiento lineal `1 - alpha(t) = t`, y la decodificación en evaluación usa orden fijo por especie (`species_first`). El entrenamiento usó 264.623 equipos, con 0 de 1.024 solapamiento con el conjunto de retención, tasa de aprendizaje coseno de 5e-4 a 5e-5 y semilla 0.

Los tres brazos se diferencian solo en el muestreo de oponentes por época: control fijo de 39, subconjunto uniforme de 10 a 39 y subconjunto uniforme de 1 a 39. Los tres alcanzaron su mejor época en la 80, con pérdidas de validación de 1,17214, 1,16741 y 1,16274 respectivamente. El autor señala que el 97 % de la varianza en el desplazamiento de etiquetas se explica por offsets de dificultad de oponente independientes del equipo (`d_j`), lo que impide atribuir las transiciones de fase tempranas a la variabilidad del pool sin un control emparejado por ruido.

## Capacidades

- Generación de equipos competitivos de Pokémon VGC en el formato `gen9championsvgc2026regmb` con 84 campos por equipo.
- Generación condicionada por objetivo de win-rate solicitado (de 2/24 a 16/24 en la evaluación), aunque el modelo no recibe prompt de oponentes.
- Decodificación con tablas de legalidad activadas y reparación por Stat Alignment para producir equipos legales.
- Decodificación sin restricciones (tablas desactivadas) para estudiar la tasa de legalidad intrínseca, medida en 82,8 %, 83,2 % y 85,5 % según el brazo.
- Diversidad controlada: el brazo 1-39 produce hasta 52 alineaciones distintas de 96 en el objetivo 16/24, frente a 6 del control.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación sobre difusión discreta aplicada a optimización combinatoria: el modelo sirve como banco de pruebas reproducible para estudiar cómo el muestreo de oponentes afecta a la diversidad de soluciones generadas.
- Generación de equipos para simulación competitiva: integrado en el repositorio Battle-Factory-of-Porygon-Pi, permite generar equipos legales y evaluarlos con el motor Foul Play en lotes deterministas.
- Estudio de diversidad en generación condicionada: el brazo 1-39, con 52 alineaciones distintas de 96 frente a 6 del control, es útil para analizar el compromiso entre fuerza y variedad.
- Evaluación de robustez frente a oponentes no vistos: el brazo 10-39 alcanzó 0,5448 de win-rate contra 10 oponentes de validación no vistos, superior al control (0,5333), lo que lo hace candidato para pruebas de generalización.
- Reproducción de experimentos de aprendizaje automático: los tres checkpoints y el recibo de evaluación (`eval/summary.json`, 112.896 batallas, 6,55 USD de crédito Modal L4) permiten replicar el estudio con coste mínimo.
- Docencia y divulgación: ejemplo compacto (5,54 M de parámetros, 0,1 GB) de difusión discreta con máscara absorbente para explicar el paradigma sin necesidad de infraestructura grande.

## Benchmarks y rendimiento

Resultados sobre 112.896 batallas deterministas de Foul Play:

| Brazo | Punto medio de transición | Nats retenidos (on/off) | Legalidad sin restricciones (n=256) | Diversidad 10/24 y 12/24 (de 96) | Diversidad extrapolada 16/24 (de 96) y eff5 | Win-rate pico (39 opp. train) | Win-rate extrapolado 16/24 | Win-rate pico (10 opp. no vistos) |
|---|---|---|---|---|---|---|---|---|
| All 39 (control) | ep 33,35 | 96,66 / 97,68 | 82,8 % | 74 / 50 | 6 (eff5 = 6,4) | 0,5286 (14/24) | 0,5262 | 0,5333 (14/24) |
| 10 a 39 | ep 29,58 (-3,8) | 96,34 / 97,30 | 83,2 % | 63 / 45 | 20 (eff5 = 7,1) | 0,5182 (16/24) | 0,5182 | 0,5448 (14/24) |
| 1 a 39 | ep 27,59 (-5,8) | 96,02 / 96,96 | 85,5 % | 64 / 50 | 52 (eff5 = 10,5) | 0,5032 (14/24) | 0,4706 (-0,0556) | 0,5240 (12/24) |

El autor advierte que el máximo de etiqueta en el corpus es 0,616 y solo 19 de 264.623 filas alcanzan 14/24 (0,583), por lo que 16/24 (0,667) extrapola por encima de todos los equipos de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB por checkpoint (5,54 M de parámetros en fp32 ocupan unos 22 MB; el repositorio completo pesa 0,1 GB).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; el estudio usó instancias Modal L4 con un coste de 6,55 USD para 112.896 batallas.
- Cabe en GPU consumer y en CPU sin problema.
- Opciones de despliegue: el repositorio oficial carga los pesos con `Model84.load()` desde PyTorch; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma aislada; el coste agregado reportado es de 6,55 USD en L4 para 112.896 batallas deterministas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Battle Factory Net84 (este) | 5,54 M | No aplica | Generación de equipos VGC | MIT | Hugging Face |
| Otros brazos del mismo estudio | 5,54 M | No aplica | Generación de equipos VGC | MIT | Hugging Face (mismo repo) |
| Modelos de difusión discreta para texto (p. ej. D3PM, Diffusion-LM) | Variable | Variable | Generación de texto | Variable | Repositorios académicos |

No se dispone de comparativas publicadas frente a otros generadores de equipos Pokémon en la información proporcionada.

## Limitaciones y advertencias

- Confundido del 97 %: la varianza en las etiquetas de subconjunto se explica casi por completo por la dificultad intrínseca de cada oponente, no por el tamaño del pool, por lo que las conclusiones causales del estudio quedan en suspenso.
- Un solo seed (seed = 0) por brazo; el autor califica el alcance de exploratorio.
- El brazo 1-39 incumple la barra de no inferioridad pre-registrada de -0,015 (pico -0,0254 [-0,0489, -0,0016]; 16/24 -0,0556).
- El brazo 10-39 queda dentro del ruido en el pico (-0,0104 [-0,0323, +0,0123]) pero su intervalo de confianza aún permite un daño superior a -0,015, y su proporción de equipos de alta exigencia (>= 0,50) cayó 8,7 puntos porcentuales (61,1 % a 52,4 %).
- El modelo no recibe prompt de oponentes: no puede condicionar la generación al metajuego concreto, lo que limita su uso directo en producción.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Riesgo de alucinación en sentido estricto no aplica, pero sí de generar equipos ilegales sin las tablas de legalidad y la reparación Stat Alignment.
- Licencia MIT: permite uso comercial, pero el modelo depende del repositorio Battle-Factory-of-Porygon-Pi y de sus dependencias para cargarse y evaluarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rami/battle-factory-net84-variable-meta-pool
- Repositorio fuente: https://github.com/Rami-Ismael/Battle-Factory-of-Porygon-Pi
- PR del experimento y informe completo: https://github.com/Rami-Ismael/Battle-Factory-of-Porygon-Pi/pull/565
- Issue sobre difusión con cross-attention condicionada por oponente: https://github.com/Rami-Ismael/Battle-Factory-of-Porygon-Pi/issues/119
