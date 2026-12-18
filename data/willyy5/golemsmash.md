# willyy5/GolemSmash

## Resumen

GolemSmash es una política de aprendizaje por refuerzo (reinforcement learning) entrenada para jugar a Clash Royale, distribuida como un modelo ONNX autocontenido. El autor, willyy5, la publica en Hugging Face bajo el pipeline `reinforcement-learning` y con licencia MIT. No es un modelo de lenguaje: no genera texto ni procesa lenguaje natural, sino que produce acciones de juego (colocación de cartas, gestión de elixir) a partir del estado del tablero.

El repositorio contiene dos variantes: una política base (versión `16.635.8`, nivel 11 de torre) y una actualización v2 (`17.456.261210`, nivel 16) entrenada con los ajustes de equilibrio de la Temporada 90, que incluye al Rey Bárbaro y a la Reina Arquera Evolucionada. Ambas se describen como especialistas en mazos con Golem, con capacidad declarada de jugar los 200 mazos del mismo checkpoint.

Su relevancia es acotada pero clara: es un ejemplo práctico de agente de juego desplegable en CPU mediante ONNX Runtime, con verificación de integridad por SHA-256 y una API mínima (`bot.make`) pensada para integrarse en arneses de evaluación como `towerbench-eval`. El tamaño del repositorio (0,1 GB) y las 0 descargas registradas indican un proyecto experimental de nicho, no un modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning exportada a ONNX (arquitectura interna no disponible) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre estados de tablero) |
| Tipos de cuantizacion | No disponible; el artefacto se distribuye en ONNX sin cuantizaciones alternativas documentadas |
| Idiomas soportados | No disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`, `golemsmash_v2.onnx`) |

Datos adicionales relevantes:

| Parametro | Valor |
|---|---|
| Version base | `16.635.8`, torre nivel 11 |
| Version v2 | `17.456.261210`, torre nivel 16 (Temporada 90) |
| SHA-256 `model.onnx` | `8553771c3d9bf231cba6f3b5c396ee3f4988f56d858e7ad414d32f3da4031514` |
| SHA-256 `golemsmash_v2.onnx` | `c18d6988a061694575f7752b5d85b02efb68a508649cd44c5929c9bf5526d95c` |
| SHA-256 `bot.py` | `f7c27e4ac4c664f093a23158aff8425f62d184a66283a7d29eb03f74c533e0ff` |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna de la red (número de capas, dimensiones, tipo de encoder del estado del tablero ni función de valor). Lo que sí se especifica es el pipeline: un agente de reinforcement learning entrenado con `crforge 17.456.261210` para la versión v2, sobre el equilibrio de la Temporada 90 con Rey Bárbaro y Reina Arquera Evolucionada activos. La versión base corresponde a `16.635.8`, nivel de torre 11.

El artefacto se exporta a ONNX y se consume en CPU mediante un wrapper Python (`bot.py`) que expone `make(model_path=..., device="cpu", temperature=0.25, intra_threads=1, sha256=...)`. El parámetro `temperature=0.25` sugiere muestreo estocástico sobre una distribución de acciones con baja entropía, y el parámetro `sha256` obliga a validar la integridad del fichero antes de cargarlo. No se documentan detalles de datos de entrenamiento, número de episodios, recompensas ni si hubo fases de self-play o currículo.

## Capacidades

- Juego de Clash Royale mediante política ONNX: selección de cartas y colocación en el tablero a partir del estado de la partida.
- Especialización en mazos con Golem; la model card afirma que el mismo checkpoint puede jugar los 200 mazos disponibles.
- Mazo documentado de la versión base: Golem (normal), MiniPekka (hero), Phoenix (normal), Bomber (normal), Fireball (normal), Zap (evolución), AngryBarbarians (evolución) y DarkWitch (normal).
- Variante v2 descrita como especialista en Bomber + Fireball + Evo Zap con el equilibrio de la Temporada 90.
- Soporte de torre `King_PrincessTowers` en ambos niveles (11 y 16).
- Inferencia en CPU con hilos configurables (`intra_threads`).
- Verificación de integridad por SHA-256 integrada en la API de carga.
- No soporta tool calling, ni agentes multi-paso, ni capacidades multilingües, ni visión, ni audio, ni modo de razonamiento: no es un modelo de lenguaje.

## Casos de uso

- Evaluación comparativa de agentes de juego: el modelo se registra como entrada de roster en `towerbench-eval` con `factory: "bot:make"` y sus argumentos (`device`, `temperature`, `sha256`), lo que permite medirlo frente a otras políticas bajo el mismo arnés.
- Benchmark reproducible de mazos: al declarar que un mismo checkpoint juega los 200 mazos, sirve para estudiar la transferencia de una política especializada en Golem a arquetipos distintos sin reentrenar.
- Partidas locales de prueba: el comando `./gradlew :desktop:run --args="--model /path/to/model.onnx --level 11"` permite ejecutar el agente en el entorno de escritorio del proyecto para validar comportamiento antes de integrarlo.
- Investigación sobre ajustes de equilibrio: la v2 está entrenada contra los cambios de la Temporada 90, por lo que es útil para analizar cómo una política RL se adapta a parches de balance concretos (Rey Bárbaro, Reina Arquera Evolucionada).
- Integración en pipelines de CI de agentes de juego: la comprobación de SHA-256 en la carga y el formato ONNX único facilitan tests de regresión deterministas sobre el artefacto distribuido.
- Referencia educativa de despliegue RL en CPU: el repositorio ilustra el patrón de exportar una política a ONNX, envolverla en Python con parámetros de muestreo y servirla sin GPU, replicable en otros dominios de decisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de victoria, win rate por mazo, Elo ni métricas de `towerbench-eval` para ninguna de las dos versiones.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; la API por defecto usa `device="cpu"`.
- GPU recomendadas: no disponible; no se documenta uso de GPU ni requisitos de CUDA.
- Cabe en cualquier CPU consumer: el repositorio completo ocupa 0,1 GB y la inferencia se ejecuta con `intra_threads=1` por defecto.
- Opciones de despliegue: ONNX Runtime a través del wrapper `bot.py` (`bot.make`), el arnés `towerbench-eval` y el entorno de escritorio del proyecto vía Gradle (`:desktop:run`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. No hay datos de otros agentes RL para Clash Royale, ni métricas que permitan situar a GolemSmash frente a alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GolemSmash (willyy5) | No disponible | No aplica | No disponible | MIT | Hugging Face, ONNX |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: es un especialista en mazos con Golem; aunque se afirma que juega los 200 mazos, su rendimiento fuera de ese arquetipo no está cuantificado.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de acciones subóptimas o inválidas ante estados de tablero no vistos durante el entrenamiento.
- Limitaciones de contexto o idioma: no procesa lenguaje natural; no hay datos de idiomas porque no aplica.
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución con atribución y sin garantía; el uso del modelo para automatizar partidas en Clash Royale puede infringir los términos de servicio del juego, aspecto que la licencia del modelo no cubre.
- Caveats para producción: las versiones están atadas a versiones concretas del juego (`16.635.8` y `17.456.261210`) y a niveles de torre específicos (11 y 16); cualquier parche de equilibrio posterior puede degradar el comportamiento. El proyecto tiene 0 descargas y 4 likes, sin evidencia de mantenimiento continuado.
- La arquitectura interna y el proceso de entrenamiento no están documentados, lo que dificulta auditar el comportamiento del agente o reproducir el entrenamiento.
- La API depende de un `bot.py` con hash propio; si el wrapper cambia sin actualizar el SHA-256 esperado, la carga fallará por diseño.

## Enlaces

- Hugging Face: https://huggingface.co/willyy5/GolemSmash
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
