# Yidhar/mushin-1-base

## Resumen

Mushin 1 Base es una política neuronal de imitación conductual (behavior cloning) para el juego de lucha *Touhou Hisoutensoku* 1.10a, desarrollada por Yidhar. Es una red recurrente de 4,22 millones de parámetros que aprende, a partir de aproximadamente 83.000 repeticiones de jugadores expertos, a predecir la acción siguiente de forma compartida para los 20 personajes del juego. Su propósito es actuar como punto de partida y ancla de referencia KL para futuras fases de entrenamiento propio contra propio (PPO).

El proyecto consume observaciones *ya codificadas* (no píxeles ni archivos de repetición), procesadas por el codificador del proyecto soku-ai con la variante de características `v14.1` y la tabla de cartas incluida. La ficha destacada es que el modelo no ha recibido ninguna fase de aprendizaje por refuerzo y no optimiza el ratio de victorias de forma directa, por lo que no debe usarse como agente competitivo final sin entrenamiento posterior.

Es relevante ahora porque establece la base de la «generación 1» del proyecto Mushin (internamente V14.1): fija el esquema de entrada, el contrato de archivos y las métricas de validación sobre los que construirán los modelos PPO especializados por personaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención a objetos y módulos recurrentes (encoder con stems, atención enemiga y de fondo, backbone SwiGLU de 2 capas con modulación FiLM; GRU rápida de 320 dim y GRU lenta de 64 dim) y cabezas de clasificación autoregresivas |
| Parametros totales | 4.224.974 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (memoria recurrente: GRU rápida a 60 Hz, reiniciada por ronda; GRU lenta de eventos conservada toda la partida) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32) |
| Idiomas soportados | no disponible (modelo de política de juego, sin procesamiento de lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, versión FP32) |

## Arquitectura y entrenamiento

La red procesa grupos de entrada separados (propio estado 186 dim, estado del rival 187 dim, geometría relativa 86 dim, 10 ranuras de mano con 76 dim cada una, resumen de mazo 16 dim, entradas pendientes 129 dim, clima 47 dim, perfil de hábitos del rival 48 dim y hasta 24/32 objetos enemigos y de fondo de 70 dim cada uno). Los stems alimentan un backbone con atención (auto- y cruzada) sobre los objetos, ponderación por *max pooling* y un bloque SwiGLU de dos capas con FiLM relativo para el clima. La memoria se mantiene con dos GRU: una rápida (320 dim) que se reinicia por ronda y una lenta (64 dim) con *gating* por eventos que persiste toda la partida.

La cabeza de acción es autoregresiva y genera, en orden, la intención (9 clases), la dirección (9), la combinación de teclas (12), el modo de uso de carta (2), la tecla de habilidad (B/C, 2) y el número de fotogramas de mantenimiento (1-4). Adicionalmente existen cabezas auxiliares de supervisión (acción del rival a 8 y 15 fotogramas, riesgo de impacto en 20, continuación/fin de combo y ramas de cancelación), usadas durante el entrenamiento y opcionales en inferencia. Cada personaje tiene un sesgo calibrado (`char_bias_*`) que solo se aplica si se pasa `char_idx`.

El entrenamiento es solo supervisado (imitation learning) sobre el dataset `Yidhar/soku-replays-pro-v14`, con 83.215 repeticiones y 896 millones de fotogramas. La fase 1 (V14.0) usó 18.056 pasos con batch global 1.280 × 128 fotogramas (≈2,96 mil millones de vistas aumentadas). La fase 2 (Mushin 1 Base, V14.1) reanudó 3.000 pasos con batch 512 × 128, LR 2e-4 con decaimiento coseno hasta 1e-5 y precisión bf16, añadiendo una dirección corregida para la distancia a la pared delantera del rival y ampliando a 139 cartas de tipo proyectil la tabla de áreas de impacto. Tras el entrenamiento se calibró por personaje la tasa de uso de cartas y los sesgos de dirección y tecla, verificándolo en 350 y 150 repeticiones no vistas (tasa de cambio direccional de 0,186 dentro del intervalo aceptado [0,15; 0,23]). No hay RLHF, DPO ni PPO.

## Capacidades

- Predicción de la siguiente acción del jugador en *Touhou Hisoutensoku* 1.10a para los 20 personajes compartiendo una sola política.
- Codificación de observaciones complejas: estado propio y rival, geometría relativa, clima, cartas en mano y objetos proyectiles (hasta 24 enemigos y 32 de fondo).
- Memoria dual (corta y larga) para secuencias de juego: reacción por ronda y persistencia de estado táctico durante el combate.
- Cabezas auxiliares de predicción del comportamiento del rival (8 y 15 fotogramas), riesgo de impacto y continuación de combos, útiles en entrenamiento o análisis.
- Muestreo estocástico controlable mediante temperatura y máscara `allow_use_card`.
- Calibración por personaje para que el uso de cartas y la dirección sean coherentes con el juego humano.
- No soporta: visión por píxeles, texto, tool calling, function calling, agentes autónomos genéricos ni razonamiento multi-paso fuera del dominio del juego.

## Casos de uso

- Base para entrenamiento PPO propio contra propio: el modelo sirve como política inicial y como ancla KL (versión congelada) al construir jugadores competitivos por personaje.
- Generación de datos sintéticos de juego: al ser un imitador de expertos, se puede muestrear (por defecto con temperatura 1.0) para producir repeticiones adicionales de entrenamiento.
- Evaluación y control de errores de comportamiento: las cabezas auxiliares `opp8`/`opp15` y de riesgo permiten auditar decisiones en partidas grabadas y comparar contra lo que hicieron humanos.
- Análisis de estilos de juego por personaje: los sesgos calibrados y las distribuciones de intención permiten estudiar diferencias entre los 20 personajes y frente a jugadores reales.
- Uso educativo sobre imitación conductual en entornos discretos: el repositorio aporta un caso completo, reproducible y con test en CPU (`smoke_test.py`).
- Integración en herramientas de laboratorio: el módulo `modeling_mushin.py` permite cargar el modelo sin dependencias del proyecto soku-ai y registrar métricas por paso sobre observaciones codificadas.
- Referencia de esquema para nuevos entrenamientos: `schema.json` documenta cada tensor de entrada, sirviendo como contrato para pipelines de captura de datos.

## Benchmarks y rendimiento

Solo se publican métricas de validación (perdida) y de calibración; no hay resultados de optimización (victorias, win-rate) ni de refuerzo.

| Metrica | V14.0 | Mushin 1 Base (V14.1) |
| --- | ---: | ---: |
| total | 2.0083 | 1.9897 |
| dir | 0.4424 | 0.4419 |
| chord | 0.2334 | 0.2330 |
| hold | 0.7524 | 0.7515 |
| skill_bc | 0.4226 | 0.4071 |
| opp8 / opp15 | 0.6620 / 0.9128 | 0.6590 / 0.9103 |
| combo_finish | 0.6703 | 0.6638 |

Calibración: en 150 repeticiones no vistas (300 vistas) la tasa de cambio direccional es 0,186 (intervalo aceptado [0,15; 0,23]). El uso de esta métrica reproduce la tasa de cartas humana por personaje, pero no mide fuerza de juego.

## Requisitos de hardware

- VRAM: no disponible como cifra oficial; con 4,22 M de parámetros en FP32 el peso ocupa unos 17 MB, por lo que la memoria dominante será la de estado recurrente y batch.
- GPU recomendadas: no se publican; el modelo está validado en CPU FP32 (reproducción exacta paso a paso).
- GPU de consumo: cabe en cualquier GPU con ≥2 GB de VRAM con gran holgura; también en Raspberry Pi y similares.
- Despliegue: solo se publica un módulo de PyTorch (`modeling_mushin.py`) con safetensors. vLLM, llama.cpp, Ollama y TGI no son aplicables ni se han probado.
- Latencia y throughput: no publicados; el diseño apunta a inferencia en tiempo real (60 Hz, 60 fotogramas por segundo) por la memoria rápida a esa frecuencia, pero no se documenta medición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metrica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mushin 1 Base (Yidhar) | 4,22 M | recurrente (60 Hz) | validacion total 1,9897 | Apache-2.0 | Hugging Face |
| soku-ai-v13-bc-v4b (Yidhar) | no disponible | recurrente | no disponible | no disponible | Hugging Face (incompatible en entrada: de generacion anterior) |
| Otros agentes de juego en código abierto | no disponible | no disponible | no disponible | no aplica | no disponible en la informacion |

No hay comparaciones publicadas con políticas PPO propias ni con agentes de juego de tamano similar; el autor advierte que la generacion anterior (soku-ai-v13-bc-v4b) no es compatible en las características de entrada.

## Limitaciones y advertencias

- Es un modelo de imitación sin RL: no optimiza el ratio de victorias y no debe emplearse como agente competitivo final.
- No incluye cabeza de valor, por lo que no puede usarse directamente como política de PPO sin entrenamiento adicional.
- Consume observaciones codificadas; no procesa píxeles ni archivos de repetición. El codificador con `feature_variant="v14.1"` y la tabla `tables_v14_1.npz` son obligatorios.
- Calibración no aplicada por defecto si no se pasa `char_idx`: el sesgo por personaje solo actúa con el índice correcto.
- Riesgo de sobreajuste a los estilos y sesgos de los jugadores incluidos en el dataset (repetitions pro y ladder); el comportamiento en personajes o situaciones poco representadas puede degradarse.
- Restricciones de licencia: los pesos y el código son Apache-2.0, pero el repositorio no incluye el juego, sus recursos, las repeticiones originales ni el puente de lectura del juego. *Touhou Hisoutensoku* es propiedad de sus respectivos titulares; el proyecto es no oficial.
- Solo se ha probado el flujo con `smoke_test.py` sobre entradas sintéticas; no hay evaluación en línea con el juego.
- No se documentan sesgos éticos externos ni usos de lenguaje natural (modelo de dominio cerrado).

## Enlaces

- Hugging Face: https://huggingface.co/Yidhar/mushin-1-base
- Dataset: https://huggingface.co/datasets/Yidhar/soku-replays-pro-v14
- Proyecto soku-ai: https://github.com/Yidhar/soku-ai
- Commit de referencia del codificador: https://github.com/Yidhar/soku-ai/commit/564b39d5dc2286646c86f59538803eca9deda903
- Version previa incompatible: https://huggingface.co/Yidhar/soku-ai-v13-bc-v4b
