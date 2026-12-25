# yrpark/pi05-robocasa365-steam-in-microwave

## Resumen

`yrpark/pi05-robocasa365-steam-in-microwave` es un punto de control de robótica de tipo vision-language-action (VLA) derivado de π0.5 (`pi0.5`, de la familia openpi) y ajustado por el usuario `yrpark` para una única tarea del conjunto RoboCasa365: `SteamInMicrowave`, que consiste en introducir un objeto en un microondas y accionar el proceso de vapor, ejecutado sobre maniobras de demostración con un robot de tipo PandaOmron (511 episodios).

Se trata de un ajuste fino con LoRA sobre la base `pi05_base`, compuesta por un codificador de lenguaje Gemma 2B más un "action expert" de 300M de parámetros; el modelo consume tres cámaras (agentview izquierda y derecha y cámara de muñeca eye-in-hand), un vector de estado de 16 dimensiones y el texto de la tarea, y emite acciones de 12 dimensiones rellenadas a 32, con horizonte de 50 pasos. La configuración se denomina `pi05_robocasa_SteamInMicrowave` dentro de `tactile_base` (`src/openpi/training/config.py`).

Su relevancia es acotada pero práctica: sirve como referencia reproducible para quien quiera evaluar políticas VLA especializadas en tareas domésticas concretas dentro del ecosistema RoboCasa365, y muestra un flujo completo de entrenamiento (20.000 pasos, batch 64, LR coseno 5e-5 → 5e-6 con 1k de warm-up, AdamW con clipping 1.0) y de artefactos (pesos en `19999/params` y estadísticas de normalización en `19999/assets`). El repositorio ocupa 6,3 GB en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA): π0.5 (openpi), base `pi05_base`; Gemma 2B + action expert de 300M, ajuste con LoRA |
| Parametros totales | No disponible de forma explícita; la base combina Gemma 2B y un action expert de 300M (≈2,3B sin contar adaptadores LoRA) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible; horizonte de acción de 50 pasos |
| Tipos de cuantizacion | No disponibles |
| Idiomas soportados | No disponibles (la entrada textual es la descripción de la tarea en inglés) |
| Licencia | No disponible |
| Formato de pesos | Pesos en `19999/params` con estadísticas de normalización en `19999/assets` (formato exacto no especificado) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura π0.5 de openpi: un backbone de lenguaje Gemma 2B acoplado a un action expert de 300M de parámetros que genera recibos de acción condicionados por la observación visual y la instrucción textual. La entrada es multimodal: tres vistas de cámara (`agentview-left` como vista base, `eye-in-hand` como cámara de muñeca y `agentview-right`), un vector de estado de 16 dimensiones y el prompt con la descripción de la tarea. La salida es una acción de 12 dimensiones de RoboCasa rellenada a 32, con horizonte de ejecución de 50 pasos.

El entrenamiento se realizó sobre las demostraciones de la tarea objetivo/compuesta `SteamInMicrowave` de RoboCasa365, con 511 episodios en formato LeRobot v2.1 y una plataforma PandaOmron. Se aplicó un ajuste LoRA sobre la base `pi05_base` durante 20.000 pasos, con batch 64, optimizador AdamW con gradiente clipping 1.0 y una planificación coseno de aprendizaje de 5e-5 a 5e-6 precedida de 1.000 pasos de warm-up. El repositorio incluye la configuración `pi05_robocasa_SteamInMicrowave` dentro de `tactile_base` (`src/openpi/training/config.py`).

## Capacidades

- Generación de acciones motoras en robot: emite acciones de 12 dimensiones (PandaOmron) rellenadas a 32 para la tarea `SteamInMicrowave` de RoboCasa365.
- Política condicionada por lenguaje: acepta una descripción textual de la tarea como prompt.
- Percepción multimodal: procesa tres cámaras simultáneas (agentview izquierda, derecha y muñeca) y un vector de estado de 16 dimensiones.
- Especialización de tarea única: el ajuste está orientado exclusivamente a las demostraciones de `SteamInMicrowave` (511 episodios).
- Planificación de horizonte corto: produce secuencias de hasta 50 pasos por inferencia.
- Compatibilidad con el ecosistema openpi y el formato de datos LeRobot v2.1.
- No se documentan capacidades de tool calling, razonamiento multi-paso genérico, agentes software ni procesamiento multilingüe.

## Casos de uso

- Reproducción del experimento RoboCasa365: cargar el checkpoint dentro de openpi con la configuración `pi05_robocasa_SteamInMicrowave` y evaluar la política sobre el entorno de la tarea `SteamInMicrowave` para verificar la curva de aprendizaje y el rendimiento del LoRA frente a `pi05_base`.
- Línea base para ajustes posteriores: utilizar este checkpoint como punto de partida (o como comparación) para nuevas tareas de RoboCasa365 que compartan la plataforma PandaOmron y las tres vistas de cámara.
- Evaluación de transferencia de tarea: medir cuánto de la política aprendida en `SteamInMicrowave` generaliza a variantes composicionales del conjunto RoboCasa365 mediante el mismo esquema de observación de 16-d y 12-d de acción.
- Prototipado de pipelines de normalización: reutilizar el directorio `19999/assets` para inspeccionar y validar las estadísticas de normalización que openpi espera en tiempo de inferencia.
- Estudio de viabilidad en plataforma PandaOmron: integrar la política en simulador para analizar tasas de éxito con horizonte de 50 pasos y con tres cámaras activas.
- Material didáctico o de referencia: ilustrar un flujo completo de ajuste LoRA de un modelo VLA (preparación de datos LeRobot v2.1, receta coseno de aprendizaje, empaquetado de `params` y `assets`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia, el repositorio ocupa 6,3 GB y la base es un Gemma 2B más un action expert de 300M; con precisión bf16 y pesos en el orden de decenas de gigabytes según el formato, no se puede dar una cifra fiable sin especificar el tipo de archivo y la cuantización.
- GPU recomendadas: no especificadas por el autor.
- Compatibilidad con GPU de consumo: no documentada.
- Opciones de despliegue: no documentadas; el ecosistema declarado por los tags es `openpi`, y el flujo de configuración apunta a `src/openpi/training/config.py` del proyecto `tactile_base`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yrpark/pi05-robocasa365-steam-in-microwave` | ≈2,3B base (Gemma 2B + 300M) + LoRA | No disponible | No disponible | No disponible | Hugging Face (repo de 6,3 GB) |
| `pi05_base` (openpi, π0.5) | ≈2,3B base | No disponible | No disponible | No disponible | Base anunciada por el autor en la model card |
| Otros ajustes RoboCasa365 de la familia openpi | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

## Limitaciones y advertencias

- Especialización extrema: el modelo está ajustado para una única tarea (`SteamInMicrowave`) y no está indicado para tareas fuera de ese conjunto ni para plataformas robóticas distintas de PandaOmron.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución; hay que consultar la licencia del repositorio base `pi05_base` y la del proyecto openpi antes de cualquier despliegue.
- Idiomas y prompts: el soporte multilingüe no está documentado; el prompt de tarea está formulado en inglés.
- Riesgo de sobreajuste: 511 episodios y 20.000 pasos con LoRA sobre una tarea componencial acotada sugieren una generalización limitada a condiciones de simulación distintas de las de entrenamiento.
- Formatos y cuantización: no se documentan formatos alternativos (GGUF, safetensors nominales) ni recetas de cuantización, lo que dificulta estimar el consumo de memoria.
- Reproducibilidad: faltan métricas de éxito, semilla de entrenamiento y número de réplicas por tarea; el directorio `19999` sugiere que se guardó el último paso del bucle de entrenamiento, sin confirmar que sea el mejor checkpoint.
- Contexto no especificado: se desconoce la longitud máxima de la secuencia de entrada del lenguaje y cómo afecta a prompts largos.
- Riesgo de alucinación a nivel de acción: como política VLA simulada, no hay validación de seguridad física documentada; cualquier uso en robot real exigiría límites de seguridad externos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/pi05-robocasa365-steam-in-microwave
- Repositorio openpi (referenciado en la model card): no disponible como URL explícita
- Configuración `pi05_robocasa_SteamInMicrowave` en `tactile_base` (`src/openpi/training/config.py`): no disponible como URL explícita
- Dataset RoboCasa365: no disponible como URL explícita
- Paper, blog o demo: no disponibles
