# Yidhar/soku-ai-v13-bc-v4b

## Resumen

Soku AI V13 BC v4b es una política neuronal recurrente entrenada por imitación (behavior cloning) para el juego de lucha Touhou Hisoutensoku (Soku). La desarrolla el usuario Yidhar y se publica como punto de partida comunitario para investigación en agentes de juego. No es un modelo de lenguaje: es una red de decisión que, a partir de un estado de partida ya codificado, predice la intención de acción, la dirección, los botones y la duración de la acción en cada fotograma.

El modelo comparte un único conjunto de pesos entre los 20 personajes del juego, diferenciándolos mediante embeddings de personaje y de acción. Con 5.018.720 parámetros en FP32 y una arquitectura compacta (GRU de 320 dimensiones, atención sobre objetos de amenaza y fondo, modulación FiLM por clima), está pensado para ejecutarse en CPU y servir como política inicial en pipelines de self-play o PPO.

Es relevante ahora porque el autor lo publica explícitamente como base de behavior cloning sin ajuste por refuerzo: no incluye pesos entrenados con PPO ni un crítico funcional, y advierte que el valor `infer_elo: 2200` de la configuración no es una medida real de fuerza. Su utilidad está en reproducir una línea base de imitación y en servir de inicialización para entrenamiento posterior, no como agente competitivo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | PolicyV13 (red recurrente con embeddings, atención, FiLM y GRU), PyTorch |
| Parámetros totales | 5.018.720 (148 tensores FP32) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (memoria recurrente vía estado GRU de 320 dimensiones; secuencias de entrenamiento de 64 pasos) |
| Tipos de cuantización | no disponible (pesos publicados en FP32) |
| Idiomas soportados | no aplica (modelo de política de juego, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch dict (`final_calibrated_v4b.pt`) |

## Arquitectura y entrenamiento

PolicyV13 es una red de política recurrente. La representación de entrada combina embeddings de personaje y de acción, atención sobre un pool de objetos de amenaza enemiga (`[N,24,56]`) y un pool de objetos de fondo (`[N,32,56]`), modulación FiLM condicionada por el clima del escenario, dos capas SwiGLU y una GRU de 320 dimensiones que mantiene el estado de memoria entre fotogramas. Incluye además una rama de conexión directa para señales de amenaza y una cabeza de valor conservada solo por compatibilidad. La entrada es la versión V13 del esquema de observación, con características de relación vertical y codificación de latencia de entrada de 0 a 8 fotogramas; no incorpora las extensiones posteriores Raw7, PE9 ni Tail4.

El entrenamiento es exclusivamente de behavior cloning sobre repeticiones de partidas humanas. La última fase de BC consta de 10.000 pasos con batch de 512, longitud de secuencia 64 y learning rate decayendo de 1e-5 a 1e-6; el autor aclara que esa cifra no es el total acumulado de pasos. La calibración de sesgos de intención, cambio de carta y uso de carta ya está incorporada en los pesos, por lo que no debe reaplicarse `calibration.json`. El crítico no fue entrenado durante el BC, por lo que la cabeza de valor no ofrece estimaciones fiables.

## Capacidades

- Predicción de intención de acción, dirección relativa, botones y duración (1 a 4 fotogramas) a partir de observaciones codificadas del juego.
- Política compartida para los 20 personajes, diferenciados mediante embeddings.
- Memoria recurrente entre fotogramas mediante estado GRU, con reinicio entre secuencias independientes.
- Atención a objetos de amenaza enemiga y a objetos de fondo del escenario.
- Condicionamiento por clima del escenario mediante FiLM.
- Codificación de latencia de observación y de entrada (0 a 8 fotogramas).
- Carga e inferencia en CPU con un test de humo sintético incluido.
- No soporta tool calling, agentes multi-paso, visión por píxeles ni capacidades multilingües: consume observaciones precodificadas, no imágenes ni repeticiones.

## Casos de uso

- Inicialización de entrenamiento PPO: el modelo sirve como política de arranque para ajuste por refuerzo, con un optimizador nuevo y entrenamiento explícito de la cabeza de valor.
- Política de referencia congelada para KL: puede mantenerse una copia congelada del BC y usarse como referencia de divergencia durante el ajuste RL.
- Reproducción de línea base de behavior cloning: permite replicar métricas de imitación offline (precisión de intención, dirección y botones) sobre el mismo esquema de observación V13.
- Evaluación por personaje y por oponente: al compartir pesos entre 20 personajes, facilita comparativas sistemáticas de rendimiento por emparejamiento en entornos de simulación.
- Investigación en self-play: integrado en un bucle de autopartidas con un codificador de observación y un ejecutor de acciones compatibles, sirve para estudiar dinámicas de competición.
- Desarrollo de puentes de entorno: el formato de entrada y salida documentado en `schema.json` y `vocab.json` permite construir el codificador de observación y el traductor de acciones necesarios para conectar el modelo a un cliente de juego.
- Docencia y divulgación sobre imitation learning: su tamaño reducido (5 M de parámetros) y su ejecución en CPU lo hacen adecuado para demostraciones reproducibles de políticas recurrentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que `infer_elo: 2200` no es un Elo medido ni una promesa de fuerza en partida, y que la precisión de imitación offline no debe interpretarse como tasa de victoria.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para los 5.018.720 parámetros (unos 20 MB de pesos), más el estado recurrente y los tensores de entrada; cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU con soporte PyTorch (por ejemplo, RTX 3060 o superior) acelera la inferencia, pero el modelo está diseñado para validarse en CPU.
- Cabe en GPU consumer: sí, en todas las gamas actuales, dado su tamaño.
- Opciones de despliegue: PyTorch con el módulo `modeling_soku.py` incluido; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. El test de humo verifica carga e inferencia sobre dos fotogramas sintéticos, sin cifras de rendimiento.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de política para Touhou Hisoutensoku ni resultados comparables de agentes de juego con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Solo behavior cloning: no ha pasado por RL ni PPO, por lo que no es un agente competitivo final.
- El crítico no fue entrenado; la cabeza de valor no debe usarse como estimación fiable.
- El valor `infer_elo: 2200` de la configuración no es un Elo medido ni una garantía de fuerza.
- Consume observaciones precodificadas V13, no píxeles ni repeticiones; requiere un codificador de observación y un ejecutor de acciones externos para jugar.
- No incluye las extensiones posteriores Raw7, PE9 ni Tail4; no debe aplicarse una configuración extendida sobre estos pesos.
- La calibración ya está integrada en los pesos; reaplicar `calibration.json` alteraría las salidas.
- Riesgo de alucinación no aplica en sentido lingüístico, pero la política puede producir acciones incoherentes fuera de la distribución de las repeticiones de entrenamiento.
- Sesgos heredados de las repeticiones humanas usadas para imitación; no se documenta su composición ni cobertura por personaje.
- Licencia Apache 2.0 para pesos, código e interfaces; no se distribuyen recursos del juego, repeticiones, puentes de ejecución ni checkpoints RL posteriores. El proyecto es no oficial y las marcas del juego pertenecen a sus titulares.
- El test de humo solo comprueba carga e inferencia con tensores sintéticos; no valida comportamiento en partida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yidhar/soku-ai-v13-bc-v4b
- Pesos safetensors: https://huggingface.co/Yidhar/soku-ai-v13-bc-v4b/blob/main/model.safetensors
- Checkpoint PyTorch: https://huggingface.co/Yidhar/soku-ai-v13-bc-v4b/blob/main/final_calibrated_v4b.pt
- Código del modelo: https://huggingface.co/Yidhar/soku-ai-v13-bc-v4b/blob/main/modeling_soku.py
- Configuración: https://huggingface.co/Yidhar/soku-ai-v13-bc-v4b/blob/main/config.json
- Esquema de tensores: https://huggingface.co/Yidhar/soku-ai-v13-bc-v4b/blob/main/schema.json
- Vocabulario de embeddings: https://huggingface.co/Yidhar/soku-ai-v13-bc-v4b/blob/main/vocab.json
- Test de humo: https://huggingface.co/Yidhar/soku-ai-v13-bc-v4b/blob/main/smoke_test.py
- Sumas SHA256: https://huggingface.co/Yidhar/soku-ai-v13-bc-v4b/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/Yidhar/soku-ai-v13-bc-v4b/blob/main/LICENSE
