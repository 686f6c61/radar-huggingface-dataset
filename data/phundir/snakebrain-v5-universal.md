# Phundir/snakebrain-v5-universal

## Resumen

SnakeBrain V5 Universal es un agente de inteligencia artificial para el juego de la serpiente entrenado integramente mediante aprendizaje por refuerzo (RL) con PPO, GAE, repeticion de fallos como negativos duros y pulido de politica anclado por KL. Lo desarrolla el autor Phundir y se distribuye en Hugging Face bajo licencia MIT. El modelo resuelve un problema concreto: jugar a la serpiente en tableros de tamanos arbitrarios sin usar heuristicas de busqueda (BFS, ciclos Hamiltonianos ni search) en inferencia; todas las decisiones provienen de la red neuronal.

Arquitectura `resnet_ac_v2` con aproximadamente 2,38 millones de parametros y un codificador `board_v2` disenado para tableros de tamano arbitrario. Generaliza a rejillas rectangulares y cuadradas de 5x5 o superiores, con o sin hambre, y con longitud inicial aleatoria entre 1 y 5. El peso se empaqueta en un formato propio autocontenido `.snk` que incluye pesos, manifiesto y metadatos de entrenamiento en un unico fichero portatil.

Es relevante ahora porque demuestra que un agente RL pequeno (2,38 M de parametros) puede alcanzar mas del 97 % de victorias en rejillas de 5x5 a 24x24 y generalizar fuera de distribucion a tableros de 28x28 y 30x20 con latencias de CPU de entre 2 y 3,8 ms por accion. No es un modelo de lenguaje: no tiene contexto textual, idiomas ni capacidades de generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `resnet_ac_v2` (red residual actor-critica para RL) con codificador `board_v2` de tablero arbitrario |
| Parametros totales | Aproximadamente 2,38 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es modelo de lenguaje); admite rejillas arbitrarias de 5x5 en adelante |
| Tipos de cuantizacion | No disponible (formato `.snk` propio; pesos en PyTorch) |
| Idiomas soportados | No disponible (no es un modelo de texto) |
| Licencia | MIT |
| Formato de pesos | `.snk` autocontenido (pesos, manifiesto y metadatos en un fichero); libreria PyTorch |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de tipo `resnet_ac_v2` (bloques residuales con cabeza actor-critica) acoplada a un codificador `board_v2` que representa el estado del tablero de forma independiente de su tamano, lo que permite generalizar entre rejillas rectangulares y cuadradas. El entrenamiento es 100 % aprendizaje por refuerzo con PPO y GAE como estimador de ventaja, complementado con repeticion de fallos como negativos duros y un pulido final de la politica anclado por divergencia KL para evitar el colapso de la politica durante el ajuste.

No se mencionan en la documentacion disponible el numero de tokens, la composicion del dataset ni si se empleo RLHF o DPO (no aplican a un agente RL de juego). El detalle tecnico destacable es la ausencia total de heuristicas en inferencia: no hay busqueda, BFS ni ciclos Hamiltonianos, de modo que los movimientos se derivan unicamente de la salida de la red. El repositorio incluye dos ficheros `.snk`: un campeon global y una variante `streak200` validada con 200 victorias consecutivas en rejillas aleatorias de 5 a 24.

## Capacidades

- Jugar a la serpiente en rejillas arbitrarias rectangulares y cuadradas de 5x5 en adelante, con o sin mecanica de hambre/inanicion.
- Soporte de longitud inicial aleatoria de la serpiente entre 1 y 5 segmentos.
- Generalizacion fuera de distribucion a tableros de 28x28 y 30x20.
- Inferencia rapida en CPU (2,02 ms a 10x9; 3,79 ms a 30x20).
- Salida de accion con control de temperatura (`T=0.0` greedy o `T=0.15`) para equilibrar consistencia y variabilidad.
- API programatica en Python (`SnakeBrain.from_pretrained`, `init`, `act`) con estado explicito de serpiente, comida y direccion.
- No soporta generacion de texto, razonamiento linguistica, tool calling, agentes multi-paso, vision, audio, capacidades multilingues ni modo "thinking".

## Casos de uso

- Baseline de investigacion en RL: sirve como referencia reproducible y ligera (2,38 M de parametros) para comparar algoritmos PPO con repeticion de negativos duros y pulido KL; se carga via `from_pretrained` o `.snk` local.
- Evaluacion de generalizacion de politica: utilidad para medir capacidad de generalizacion en rejillas no vistas (OOD 28x28, 30x20) sin reentrenar, gracias a que el fichero `.snk` incluye metadatos de validacion.
- Demos educativas de RL en minimo hardware: con latencias de 2 a 3,8 ms en CPU, se puede ejecutar en tiempo real en portatil o Raspberry Pi sin GPU.
- Benchmark de agentes de juego: comparacion contra heuristicas clasicas (BFS, ciclos Hamiltonianos) para ilustrar que una politica neuronal sin busqueda puede alcanzar tasas de victoria superiores al 97 %.
- Integracion en simuladores propios: la API `init(width, height)` permite generar partidas sobre tableros personalizados dentro de un entorno Python de evaluacion o entrenamiento.
- Generacion de datos sinteticos de partidas: la variante `T=0.15` produce trayectorias no deterministas utiles para imitacion o analisis de politicas.

## Benchmarks y rendimiento

Datos proporcionados en la model card (1.400 partidas por modo: 100 episodios x 14 tamanos de 5x5 a 24x24):

| Modelo | Modo estandar (con hambre) | Modo Universal API | OOD 28x28 / 30x20 |
|---|---|---|---|
| `snakebrain-v5-universal.snk` | 96,71 % (T=0.0) / 97,14 % (T=0.15) | 97,43 % (T=0.0) / 97,57 % (T=0.15) | 100,00 % (T=0.0) / 95,00 % (T=0.15) |
| `snakebrain-v5-streak200.snk` | 96,79 % (T=0.0) / 97,14 % (T=0.15) | 97,50 % (T=0.0) / 97,07 % (T=0.15) | 92,50 % (T=0.0) |

Validacion adicional de `streak200`: 200/200 victorias consecutivas en rejillas aleatorias de 5 a 24. Minimos por tamano de `universal` en modo estandar: 93,0 %; en modo Universal API: 92,0 %. Latencia de CPU del campeon: 2,02 ms (10x9), 2,91 ms (17x15), 3,38 ms (24x21), 3,79 ms (30x20). No se han publicado datos de MMLU, HumanEval, GSM8K ni benchmarks de lenguajes (no aplican).

## Requisitos de hardware

- VRAM estimada: no aplica para CPU; el modelo tiene aproximadamente 2,38 M de parametros y el fichero `.snk` ocupa una fraccion minima de un repositorio de 0,0 GB reportado.
- GPU recomendadas: cualquiera es sobrada; se ejecuta en CPU por defecto, y se puede pasar `device="cuda"` si se dispone de GPU.
- Cabe en cualquier GPU de consumo y en CPU sin acceleracion; la documentacion solo reporta latencias en CPU.
- Opciones de despliegue: libreria Python `snakebrain` (`SnakeBrain.from_pretrained` o `SnakeBrain.load`), PyTorch como backend. No se documenta vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia: 2,02 a 3,79 ms por accion en CPU segun tamano de tablero. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SnakeBrain V5 Universal | ~2,38 M | No aplica (rejillas >= 5x5) | 97,1-100 % segun modo | MIT | Hugging Face (`Phundir/snakebrain-v5-universal`) |
| Agentes BFS / Hamiltonianos (heuristicas) | No aplica | Depende del tablero | Teoricamente optimos en tableros pequenos, no aprendidos | Variable | Implementaciones abiertas habituales |
| Otros agentes PPO para Snake | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de otros modelos RL comparables documentados; la comparativa con heuristicas es cualitativa, ya que la model card resalta que el modelo iguala o supera heuristicas de busqueda sin utilizarlas en inferencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el dominio es acotado (juego Snake) y el entrenamiento puede sesgar la politica hacia patrones de los tamanos de entrenamiento (5x5 a 24x24), aunque se reporta generalizacion OOD.
- Riesgo de alucinacion: no aplica en sentido textual, pero la politica puede elegir acciones suboptimas cuando la temperatura es mayor que cero; con `T=0.15` el rendimiento baja en OOD de 100 % a 95 % en `universal`.
- Limitaciones de contexto o idioma: no aplica; no admite rejillas menores de 5x5 segun la documentacion.
- Restricciones de licencia: MIT, permite uso comercial y redistribucion; no se citan restricciones adicionales.
- Caveats para produccion: la inferencia se apoya en el paquete `snakebrain`, del que solo se documentan los llamados a `from_pretrained` y `load`; el formato `.snk` es propietario del autor y no es compatible con piezas de modelado de lenguajes (no convertible a GGUF ni ejecutable en vLLM/Ollama). El modelo deja de ser util si el tablero o las reglas del juego cambian (por ejemplo, mas de una comida simultanea o direccion inicial distinta a la documentada).

## Enlaces

- Hugging Face: https://huggingface.co/Phundir/snakebrain-v5-universal
- Formato de pesos `.snk` y metadatos: incluidos en el propio repositorio de Hugging Face
- No se proporcionan papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
