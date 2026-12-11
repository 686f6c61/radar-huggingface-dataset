# rohitkalyan619/ppo-SnowballTarget

## Resumen

`rohitkalyan619/ppo-SnowballTarget` es una política de inferencia entrenada con PPO (Proximal Policy Optimization) para el entorno Unity ML-Agents SnowballTarget, un ejercicio del curso de deep reinforcement learning de Hugging Face. El modelo lo entrenó originalmente Chen-Yu Chu (cuenta `poplolioi11`) y este repositorio es una copia atribuida que reutiliza los pesos en la revisión `6acad7971951a0ac56863c5bb07e89a2129f44db`; rohitkalyan619 no entrenó los pesos. No es un modelo de lenguaje ni un transformer generativo: es un artefacto ONNX de política de control para un agente que aprende a lanzar bolas de nieve contra un objetivo.

El problema que resuelve es acotado: dada la observación del entorno SnowballTarget, la política emite acciones de control que maximizan la recompensa acumulada. El entrenamiento acumuló 200.112 pasos de agente desde su inicialización, sin cargar políticas preentrenadas de terceros, y la evaluación congelada sobre las semillas 50000–50009 con 110 episodios completados reporta una recompensa media de 25,85 con desviación típica poblacional de 2,97.

Su relevancia es fundamentalmente didáctica y de referencia: sirve como ejemplo reproducible de un pipeline completo de ML-Agents (entrenamiento PPO, exportación a ONNX, evaluación con semillas fijas y empaquetado), no como componente para aplicaciones de producción. El tamaño del repositorio es de 0,0 GB y no declara idiomas ni parámetros de red neuronal en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning entrenada con PPO, exportada a ONNX para inferencia; red neuronal no especificada en detalle (no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye ONNX en precisión original) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | ONNX (`SnowballTarget.onnx`), con firmas de entrada/salida en `config.json` |

## Arquitectura y entrenamiento

La política se entrenó con PPO sobre el entorno oficial SnowballTarget de Unity ML-Agents, usando el comunicador Python/Unity API 1.5.0 y el paquete Unity 2.1.0-exp.1. El run recopiló 200.112 pasos de entrenamiento de agente desde su propia inicialización, sin cargar ninguna política preentrenada de terceros. La model card no detalla el número de capas, el tamaño de las capas ocultas ni la composición del buffer de entrenamiento, por lo que esos datos figuran como no disponibles. La receta completa de entrenamiento es privada y no se incluye en el paquete.

El artefacto publicado es únicamente de inferencia: `SnowballTarget.onnx` conserva el layout de observación y acción del entorno original. El export se verificó para descartar trazas de código fuente privado, y los inicializadores numéricos, la estructura de operaciones y el contenido de inferencia se comprobaron sin cambios; los hashes del original y del publicado están en `provenance.json`. Se excluyen el código de entrenamiento, los checkpoints del optimizador, los binarios del jugador y las credenciales. La selección del checkpoint no utilizó los resultados del holdout.

## Capacidades

- Control de agente en el entorno SnowballTarget: emite acciones a partir de las observaciones del entorno según el layout oficial.
- Inferencia ONNX pura: se ejecuta sin dependencia de PyTorch ni del stack de entrenamiento.
- Reproducibilidad de evaluación: incluye `evaluation.json` y `episodes.csv` con los registros reales de los 110 episodios sobre las semillas 50000–50009.
- Integración con Unity ML-Agents: compatible con el entorno oficial y con la demo de Hugging Face Spaces.
- Trazabilidad de procedencia: `provenance.json` documenta hashes del original y de la copia publicada.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico, matemáticas, visión, audio ni capacidades multilingües; es una política de control específica de tarea.

## Casos de uso

- Reproducción del ejercicio Unit 5 del curso de deep RL de Hugging Face: cargar el ONNX en el entorno SnowballTarget oficial para verificar el comportamiento de la política y comparar con la recompensa reportada de 25,85.
- Docencia y demostración de ML-Agents: usar el artefacto como ejemplo completo de un pipeline PPO exportado a ONNX, con evaluación sobre semillas fijas y datos de episodios incluidos.
- Verificación de procedencia y auditoría de artefactos: emplear `provenance.json` y los hashes para practicar flujos de atribución y comprobación de integridad en repositorios de modelos.
- Integración en la demo de Hugging Face Spaces: desplegar la política en el Space oficial de SnowballTarget para interactuar con el agente desde el navegador.
- Benchmarking de infraestructura de inferencia ONNX: medir latencia y throughput de un modelo de control pequeño en distintos runtimes ONNX antes de escalar a políticas mayores.
- Base para experimentos de comparación de algoritmos: servir como línea base PPO frente a otros algoritmos (SAC, A2C) sobre el mismo entorno, reutilizando el protocolo de evaluación con semillas 50000–50009.
- Estudio de limitaciones de evaluación en RL: analizar por qué la desviación típica poblacional no constituye un intervalo de confianza y cómo los episodios se agrupan en diez semillas.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente para esta copia):

| Metrica | Valor |
|---|---:|
| Recompensa media por episodio (retorno bruto de Unity) | 25,8545454545 |
| Desviación típica poblacional (ddof=0) | 2,9721016856 |
| Media menos desviación típica | 22,8824437689 |
| Episodios completados | 110 |
| Semillas de evaluación | 50000–50009 |

La model card advierte que los retornos son valores reales de Unity sin escalar, que los episodios están agrupados en diez semillas y que la desviación típica no es un intervalo de confianza. El objetivo opcional del tutorial (recompensa media de 15) se supera, pero la certificación oficial del curso es un proceso aparte que no se reclama. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y la política es un ONNX de control, por lo que se espera un consumo mínimo, pero no se publican cifras.
- GPU recomendadas: no disponible; al ser una política pequeña de ML-Agents, la inferencia puede ejecutarse en CPU, aunque no se documenta el rendimiento.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del artefacto, aunque no hay confirmación explícita en la información disponible.
- Opciones de despliegue: ONNX Runtime para inferencia; el entorno Unity ML-Agents para la simulación; la demo oficial de Hugging Face Spaces como referencia de integración.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Recompensa media reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rohitkalyan619/ppo-SnowballTarget (copia) | PPO + ONNX | SnowballTarget | 25,85 ± 2,97 | MIT | Hugging Face |
| poplolioi11/deep-rl-unit5-snowball-20261105 (original) | PPO + ONNX | SnowballTarget | 25,85 ± 2,97 (mismos pesos) | MIT | Hugging Face |
| Otras políticas del curso Unit 5 | PPO | SnowballTarget | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada; la comparativa se limita al original y a esta copia, que comparten pesos y estadísticas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no responde preguntas ni procesa lenguaje natural; cualquier uso fuera del entorno SnowballTarget carece de sentido.
- Especificidad de entorno: la política solo funciona con el layout de observación y acción del SnowballTarget oficial; cambios en el entorno invalidan la política.
- Estadísticas no reproducidas de forma independiente: la recompensa media y la desviación típica son datos reportados por la fuente original y no se han reproducido para esta copia, salvo donde se indique una evaluación local explícita.
- La desviación típica poblacional no es un intervalo de confianza; los episodios están agrupados en diez semillas y el número de episodios por semilla puede superar diez si llegan varios eventos terminales juntos.
- Autoría: rohitkalyan619 no entrenó los pesos; la implementación, orquestación del entrenamiento, evaluación y empaquetado contaron con asistencia de IA bajo autorización de Chen-Yu Chu, y no se evaluó el dominio humano independiente de los algoritmos.
- La receta completa de entrenamiento es privada; no se incluyen checkpoints del optimizador, binarios del jugador ni credenciales.
- La licencia MIT cubre los pesos de inferencia, los datos de evaluación, la configuración mínima y la documentación; no relicencia Unity, ML-Agents, PyTorch ni los assets del entorno, que no se distribuyen en el paquete.
- La aceptación técnica por un servicio de certificación no implica que la reutilización de pesos preentrenados satisfaga las expectativas de autoría del curso.
- No se declaran sesgos conocidos ni riesgo de alucinación en el sentido habitual de los modelos generativos, pero la política puede exhibir comportamientos subóptimos fuera de la distribución de entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rohitkalyan619/ppo-SnowballTarget
- Modelo original: https://huggingface.co/poplolioi11/deep-rl-unit5-snowball-20261105
- Ejercicio oficial Unit 5: https://huggingface.co/learn/deep-rl-course/unit5/hands-on
- Entorno oficial SnowballTarget: https://github.com/huggingface/Snowball-Target
- Unity ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Demo oficial en Hugging Face Spaces: https://huggingface.co/spaces/ThomasSimonini/ML-Agents-SnowballTarget
