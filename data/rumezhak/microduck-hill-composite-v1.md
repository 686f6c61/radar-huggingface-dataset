# rumezhak/microduck-hill-composite-v1

## Resumen

`rumezhak/microduck-hill-composite-v1` es una entrada de tipo merge para el reto de robótica **1.5 m Hill Climb** de la Microduck Arena, un entorno de simulación gestionado por Pollen Robotics en Hugging Face Spaces. El modelo no es un LLM ni una red neuronal entrenada desde cero: es un grafo de inferencia (formato ONNX, librería `microduck`) que combina una red base de política motora con una tabla de búsqueda de acciones grabadas, y que se evalúa exclusivamente en el simulador MuJoCo de la Arena.

El autor, `rumezhak`, lo describe explícitamente como un "remix que empata con el líder": fusiona las secuencias de cinco semillas oficiales procedentes de tres entradas publicadas (`HlibPlakhtii/microduck-hill-quicksilver-v3`, `jrubiosainz/microduck-hill-climb-1m5-hv3x-678af340` y su propio `rumezhak/microduck-hill-remix-leader3`) para lograr un tiempo medio de **0.737 s** con 5/5 semillas completadas, idéntico al de `jrubiosainz/microduck-hill-climb-1m5-hv3x-678af340`.

Su relevancia es acotada pero ilustrativa: muestra cómo en competiciones de robótica simulada se pueden construir soluciones híbridas de memoria + política neuronal, y sirve como referencia metodológica sobre los límites del overfitting in-sample y del determinismo numérico entre plataformas. No es un modelo de propósito general ni apto para un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (diseño de a1rb4Ck) con mecanismo de lookup por vecino más cercano sobre tabla de 310 filas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de 61 observaciones, 48 de ellas indexadas en `L_obs`) |
| Tipos de cuantizacion | no disponible (formato ONNX; sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo de control robótico, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafo de inferencia con tablas `L_obs` y `L_act` embebidas) |

## Arquitectura y entrenamiento

El modelo hereda el diseño de `a1rb4Ck/microduck-hill-1m5`: un grafo ONNX que contiene una red neuronal de política y un mecanismo de búsqueda en tabla. En cada paso, el grafo compara la observación actual (vector de 61 entradas) contra las 48 entradas indexadas en `L_obs`; si existe una fila almacenada a distancia menor que `1e-7`, se devuelve la acción correspondiente de `L_act`; en caso contrario, actúa la red neuronal base. La tabla contiene **310 filas** en total, correspondientes a los pasos de las cinco semillas oficiales.

No hay información sobre entrenamiento con RL, número de tokens, datasets ni procesos de ajuste tipo RLHF/DPO, porque no se trata de un modelo de lenguaje. La "fusión" (merge) consiste en recomponer las secuencias de acciones grabadas de cinco semillas de tres repositorios distintos, manteniendo sin cambios las secuencias de los seeds 1 y 2 y usando las de `rumezhak/microduck-hill-remix-leader3` para los seeds 3, 4 y 5. El tiempo medio resultante es 0.737 s, con la Arena puntuando a 0.15 m/s.

## Capacidades

- Control motor en simulación para la tarea concreta de ascenso de una colina de 1.5 m en la Microduck Arena.
- Ejecución determinista de cinco trayectorias grabadas (seeds 1 a 5) con tiempos individuales de 0.730, 0.740, 0.740, 0.735 y 0.740 s.
- Fallback a la red neuronal base cuando la observación no coincide con ninguna fila de `L_obs` dentro de la tolerancia `1e-7`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- **Evaluación comparativa en la Microduck Arena**: sirve como entrada de referencia para medir el tiempo de ascenso (0.737 s de media, 5/5 completadas) frente a otras políticas publicadas en el mismo reto.
- **Estudio de merges por recombinación de semillas**: permite analizar cómo la combinación de trayectorias grabadas de distintas fuentes afecta al rendimiento agregado sin reentrenar la red base.
- **Análisis de overfitting in-sample**: útil como caso didáctico para ilustrar cómo una tabla de búsqueda puede igualar el rendimiento del líder únicamente sobre las semillas oficiales, degradándose a la red base fuera de ellas.
- **Reproducibilidad numérica en robótica simulada**: sirve para estudiar la sensibilidad de las réplicas a las versiones exactas de MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1 en x86-64 Linux.
- **Benchmark de infraestructura de simulación**: se puede usar para validar el scorer de la Arena y el runner de Pollen Robotics en contenedores Linux x86-64.
- **Referencia para diseño de políticas híbridas memoria + red**: el patrón `L_obs`/`L_act` con umbral 1e-7 es reutilizable como plantilla para otras tareas de control con trayectorias repetibles.

## Benchmarks y rendimiento

| Semilla | Tiempo (s) | Origen de la secuencia |
|---|---:|---|
| 1 | 0.730 | `HlibPlakhtii/microduck-hill-quicksilver-v3` (sin cambios) |
| 2 | 0.740 | `GinDuck/microduck-gin-remix-hill` (idéntica al seed 2 de `jrubiosainz/microduck-hill-climb-1m5-hv3x-678af340`) |
| 3 | 0.740 | `rumezhak/microduck-hill-remix-leader3` |
| 4 | 0.735 | `rumezhak/microduck-hill-remix-leader3` |
| 5 | 0.740 | `rumezhak/microduck-hill-remix-leader3` (conjunto de filas de `a1rb4Ck/microduck-hill-1m5`) |
| **Media** | **0.737** | 5/5 semillas completadas |

La Arena puntúa el modelo a 0.15 m/s. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible; el tamaño del repositorio es de 0.0 GB, lo que sugiere un grafo ONNX muy ligero, pero no se han publicado cifras de memoria.
- **GPU recomendadas**: no disponible; el modelo está pensado para ejecutarse en CPU dentro del contenedor de la Arena.
- **Compatibilidad con GPU de consumo**: no disponible explícitamente; por el tamaño del grafo es plausible que quepa en cualquier GPU consumer, pero no hay confirmación en la información proporcionada.
- **Opciones de despliegue**: `microduck` (librería declarada), `onnxruntime` 1.24.4 y `numpy` 2.4.1 sobre MuJoCo 3.10.0 en x86-64 Linux. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- **Latencia y throughput**: no disponible; el autor solo reporta tiempos de ascenso en la Arena (media 0.737 s por episodio).

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo medio (s) | Semillas completadas | Licencia | Estado en el board |
|---|---|---:|---:|---|---|
| `rumezhak/microduck-hill-composite-v1` | Merge de 3 entradas | 0.737 | 5/5 | Apache-2.0 | Empata con el líder |
| `jrubiosainz/microduck-hill-climb-1m5-hv3x-678af340` | Merge equivalente | 0.737 | 5/5 | Apache-2.0 | Publicado antes, por delante en el board |
| `HlibPlakhtii/microduck-hill-quicksilver-v3` | Remix de `hill-remix-leader3` con búsqueda adicional en seed 1 | no disponible | no disponible | Apache-2.0 | Fuente del seed 1 (0.730 s) |
| `rumezhak/microduck-hill-remix-leader3` | Base del merge | no disponible | no disponible | Apache-2.0 | Fuente de los seeds 3, 4 y 5 |
| `GinDuck/microduck-gin-remix-hill` | Remix | no disponible | no disponible | Sin licencia declarada | Fuente del seed 2 |

No se dispone de datos comparativos de parámetros, contexto ni benchmarks adicionales para estas alternativas.

## Limitaciones y advertencias

- **Overfitting in-sample**: solo las cinco semillas oficiales alcanzan los tiempos reportados; fuera de ellas, el modelo recurre a la red base y su rendimiento cae al de esta.
- **No apto para robot físico**: el autor advierte explícitamente que las acciones tardías quedan muy fuera de lo que un servo real podría ejecutar. No debe cargarse en un MicroDuck físico.
- **Determinismo dependiente de plataforma**: las réplicas solo son deterministas en x86-64 Linux con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; el redondeo de otra CPU puede romper alguna trayectoria.
- **Validez limitada al simulador**: solo el scorer de la Arena decide el resultado; el autor lo verificó con el scorer propio en un contenedor Linux x86-64.
- **Licencia de terceros**: `GinDuck/microduck-gin-remix-hill` no declara licencia; el autor argumenta que la secuencia del seed 2 es idéntica a la de `jrubiosainz/microduck-hill-climb-1m5-hv3x-678af340` (Apache-2.0) y se ofrece a retirar el repositorio si algún autor lo solicita.
- **Sin capacidades de lenguaje**: no debe evaluarse como LLM; no tiene idiomas, contexto textual ni tool calling.
- **Asistencia de IA**: el autor declara que un asistente de IA ayudó en algunos experimentos.
- **Tamaño de repo reportado como 0.0 GB**: no hay información sobre el tamaño real de los pesos ni sobre cuantizaciones disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rumezhak/microduck-hill-composite-v1
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base 1: https://huggingface.co/rumezhak/microduck-hill-remix-leader3
- Modelo base 2: https://huggingface.co/HlibPlakhtii/microduck-hill-quicksilver-v3
- Modelo base 3: https://huggingface.co/jrubiosainz/microduck-hill-climb-1m5-hv3x-678af340
- Fuente del seed 2: https://huggingface.co/GinDuck/microduck-gin-remix-hill
- Diseño base de la red: https://huggingface.co/a1rb4Ck/microduck-hill-1m5
- Organización Pollen Robotics: https://huggingface.co/pollen-robotics
