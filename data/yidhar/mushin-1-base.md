# Yidhar/mushin-1-base

## Resumen

Mushin 1 Base (无心 1 代基模) es una red de política de imitación (behavior cloning) para el juego de lucha Touhou Hisoutensoku 1.10a, desarrollada por Yidhar. Se trata de un modelo recurrente compartido por los 20 personajes del juego, entrenado a partir de aproximadamente 80.000 repeticiones de jugadores expertos y partidas de ladder, con el objetivo de servir como punto de partida y ancla KL para posteriores entrenamientos de self-play con PPO.

El modelo no es un agente competitivo final: es una base de imitación que aprende a reproducir los patrones de entrada de jugadores expertos bajo una observación codificada, sin optimizar directamente la tasa de victorias. Con 4.224.344 parámetros en FP32, arquitectura de atención más GRU de memoria rápida y lenta, y un esquema de acción autorregresivo jerárquico, está pensado para integrarse en el ecosistema soku-ai y continuar su entrenamiento con refuerzo.

Su relevancia actual reside en que documenta de forma rigurosa un pipeline completo de IA para juegos de lucha: codificación de observaciones, memoria recurrente a 60 Hz, calibración por personaje y verificación de métricas de validación, todo con licencia Apache 2.0 y código reproducible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente con atención: stems por grupo de entrada, atención propia y cruzada sobre objetos enemigos, 2 capas SwiGLU, modulación FiLM por clima, GRU rápido de 320 dimensiones (60 Hz, reinicio por ronda) y GRU lento de 64 dimensiones (event-gated, toda la partida) |
| Parámetros totales | 4.224.344 (FP32, incluye cabezas auxiliares de entrenamiento) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; la memoria se gestiona mediante estado recurrente (GRU rápido 320 dim + GRU lento 64 dim) |
| Tipos de cuantización | No disponible (pesos publicados en safetensors FP32; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; consume observaciones codificadas del juego) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors), con modeling_mushin.py para inferencia |

## Arquitectura y entrenamiento

La arquitectura procesa una observación de un solo fotograma ya codificada: 186 dimensiones del propio personaje, 187 del oponente, 86 de geometría relativa, 10 ranuras de mano de 76 dimensiones cada una, 16 de resumen de mazo, 129 de entrada pendiente, 47 de clima, 48 de perfil de hábitos del oponente, hasta 24 objetos enemigos y 32 objetos de fondo de 70 dimensiones cada uno, más índices de embedding de acción, personaje, carta, clima y objetos. Cada grupo pasa por un stem, un vector de consulta, atención propia y cruzada sobre objetos enemigos con max-pooling, y dos capas SwiGLU con modulación FiLM relativa del clima. La memoria se reparte entre una GRU rápida de 320 dimensiones a 60 Hz que se reinicia en cada ronda y una GRU lenta de 64 dimensiones con compuerta por eventos que persiste durante toda la partida. La cabeza de acción es autorregresiva y jerárquica: intención (9 clases) → dirección (9) → combinación de botones (12), modo de uso de carta (2), tecla de habilidad B/C (2) y fotogramas de mantenimiento (1–4). Incluye cabezas auxiliares de entrenamiento para predecir la acción del oponente a 8 y 15 fotogramas, riesgo de recibir golpe en 20 fotogramas, continuación o cierre de combo y ramas de cancelación.

El entrenamiento se realizó sobre el dataset Yidhar/soku-replays-pro-v14, con 83.215 partidas y 896 millones de fotogramas, dividido por partidas (79.712 de entrenamiento en 79 de 86 bloques, 5 bloques solo de validación). La primera fase (V14.0) ejecutó 18.056 pasos en 5 GPU H200 con batch global de 1280 secuencias × 128 fotogramas, aproximadamente 2.960 millones de vistas aumentadas. La segunda fase (V14.1, este modelo) partió de los pesos sin calibrar de la primera, con 3.000 pasos adicionales en 2 H200, batch de 512 × 128, learning rate 2e-4 con decaimiento coseno hasta 1e-5 en bf16. Respecto a V14.0 se cambiaron dos características: la distancia a la pared frontal del oponente pasó a ser direccional y se completó la tabla de rangos de impacto de 139 cartas de proyectil (tables_v14_1.npz). Tras el entrenamiento se calibraron los 20 personajes sobre 350 partidas (700 vistas) para alinear la tasa de uso de cartas con la humana y ajustar las prioridades de dirección y botones; la verificación en 150 partidas disjuntas (300 vistas) dio una tasa de cambio de dirección de 0,186, dentro del intervalo aceptable [0,15, 0,23].

## Capacidades

- Generación de acciones de juego por imitación: produce intención, dirección, combinación de botones, modo de uso de carta, tecla de habilidad y fotogramas de mantenimiento a 60 Hz.
- Memoria recurrente de doble escala: estado rápido por ronda y estado lento durante toda la partida.
- Atención sobre objetos enemigos y de fondo, con codificación de geometría relativa y clima.
- Predicción auxiliar de la acción futura del oponente a 8 y 15 fotogramas, riesgo de impacto a 20 fotogramas y continuación o cierre de combo.
- Calibración por personaje integrada en los pesos (char_bias_*), aplicable pasando char_idx.
- Soporte de 20 personajes con una única política compartida.
- No es un modelo de lenguaje: no genera texto, no hace tool calling ni razonamiento multi-paso en el sentido de LLM.
- No dispone de cabeza de valor ni de entrenamiento por refuerzo.

## Casos de uso

- Entrenamiento de self-play con PPO: el modelo actúa como política inicial y ancla KL congelada mientras se entrena una política especializada por personaje, evitando que el agente se aleje demasiado del comportamiento humano experto.
- Evaluación comparativa de agentes: sirve como línea base de referencia para medir cuánto mejora una política entrenada con RL frente a la imitación pura, por personaje y por oponente.
- Generación de repeticiones sintéticas: al muestrear acciones con temperatura controlada, puede producir trayectorias plausibles para aumentar datos de entrenamiento o para análisis de estilos de juego.
- Investigación en imitación de comportamiento para juegos de lucha: el pipeline documentado (codificación de observaciones, memoria recurrente, calibración) es reutilizable como referencia metodológica para otros juegos de acción.
- Análisis de patrones de jugadores expertos: las cabezas auxiliares de predicción del oponente y de riesgo de impacto permiten estudiar la anticipación y la toma de decisiones en combate.
- Integración en herramientas de análisis offline: combinado con el codificador de soku-ai (assemble_v14.py), puede procesar repeticiones para etiquetar acciones y comparar decisiones humanas frente a las de la política.
- Prototipado de agentes de demostración: aunque no es competitivo por sí solo, permite validar la infraestructura de puente con el juego (DLL de soku-ai) y el bucle de inferencia en tiempo real antes de entrenar políticas más fuertes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de victoria en la información disponible. El autor indica explícitamente que la precisión de imitación offline no equivale a tasa de victorias y que se requiere evaluación por personaje y por oponente. Los únicos datos cuantitativos publicados son pérdidas de validación sobre los 5 bloques de validación:

| Métrica | V14.0 | Mushin 1 Base (V14.1) |
|---|---:|---:|
| total | 2,0083 | 1,9897 |
| dir | 0,4424 | 0,4419 |
| chord | 0,2334 | 0,2330 |
| hold | 0,7524 | 0,7515 |
| skill_bc | 0,4226 | 0,4071 |
| opp8 / opp15 | 0,6620 / 0,9128 | 0,6590 / 0,9103 |
| combo_finish | 0,6703 | 0,6638 |

Verificación de calibración: tasa de cambio de dirección de 0,186 sobre 150 partidas disjuntas (intervalo aceptable [0,15, 0,23]).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 4,2 millones de parámetros en FP32, aproximadamente 17 MB de pesos, más los estados recurrentes (GRU rápido de 320 dimensiones y GRU lento de 64 dimensiones). Cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU en FP32. Para entrenamiento, el autor usó 5 H200 en la primera fase y 2 H200 en la segunda.
- Cabe en GPU consumer: sí, en cualquier tarjeta con unos pocos cientos de MB libres (por ejemplo, RTX 3060, RTX 4090 o incluso integradas).
- Opciones de despliegue: inferencia directa con PyTorch y safetensors mediante modeling_mushin.py (load_model, forward_step, sample). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. El modelo está diseñado para operar a 60 Hz por fotograma en el bucle del juego, pero no se publican mediciones de latencia ni throughput.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. El autor menciona una generación anterior, Yidhar/soku-ai-v13-bc-v4b, que pertenece a una versión previa con entradas incompatibles con Mushin 1 Base. No hay datos de benchmarks de victoria que permitan comparar con otras políticas para Touhou Hisoutensoku.

| Modelo | Parámetros | Contexto / memoria | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mushin 1 Base (V14.1) | 4.224.344 (FP32) | GRU rápido 320 dim + GRU lento 64 dim | Apache 2.0 | Hugging Face |
| soku-ai-v13-bc-v4b (generación anterior) | No disponible | No disponible | No disponible | Hugging Face |
| Otras políticas de juegos de lucha | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un modelo de imitación pura, sin entrenamiento por refuerzo: no optimiza la tasa de victorias y no es un agente competitivo final.
- No incluye cabeza de valor; para PPO hay que construir una red de valor y un optimizador adicionales.
- Consume observaciones ya codificadas según schema.json, no píxeles ni archivos de repetición; la codificación real requiere el codificador de soku-ai con feature_variant="v14.1" y la tabla de cartas tables_v14_1.npz.
- El smoke test solo valida la carga y la inferencia sobre entradas sintéticas, no el comportamiento en partida real.
- Los valores de latencia de entrada (K de 0 a 8 fotogramas) y de observación (L) deben rellenarse fielmente en extra y pend; escribir la acción actual en la observación actual invalida la inferencia.
- La calibración por personaje solo se aplica si se pasa char_idx = ids[:, 2]; sin ello, las prioridades por personaje no tienen efecto.
- Riesgo de alucinación en el sentido de acciones poco realistas: al ser un modelo generativo de acciones, puede muestrear combinaciones plausibles pero subóptimas, especialmente fuera de la distribución de repeticiones de entrenamiento.
- Sesgos heredados de los datos: el comportamiento refleja los estilos de los jugadores expertos y de ladder incluidos en el dataset, no una estrategia óptima ni equilibrada entre personajes.
- Restricciones de licencia: los pesos, el código y los archivos de interfaz son Apache 2.0, pero el repositorio no incluye el juego, recursos gráficos o de audio, repeticiones originales, el programa de puente ni modelos PPO posteriores. Touhou Hisoutensoku y sus nombres pertenecen a sus respectivos titulares (Team Shanghai Alice, Twilight Frontier); el proyecto es no oficial y de aficionados.
- No hay datos publicados de rendimiento en partida real ni de comparación con jugadores humanos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yidhar/mushin-1-base
- Dataset de entrenamiento: https://huggingface.co/datasets/Yidhar/soku-replays-pro-v14
- Generación anterior: https://huggingface.co/Yidhar/soku-ai-v13-bc-v4b
- Repositorio soku-ai: https://github.com/Yidhar/soku-ai
- Commit del codificador v14.1: https://github.com/Yidhar/soku-ai/commit/564b39d5dc2286646c86f59538803eca9deda903
