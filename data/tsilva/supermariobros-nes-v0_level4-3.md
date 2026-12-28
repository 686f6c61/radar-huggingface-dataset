# tsilva/SuperMarioBros-Nes-v0_Level4-3

## Resumen

SuperMarioBros-Nes-v0_Level4-3 es una política de aprendizaje por refuerzo entrenada desde cero para superar el nivel 4-3 del videojuego Super Mario Bros. de NES. Lo desarrolla tsilva dentro del marco GradLab, una librería propia de entrenamiento de agentes, y se publica en Hugging Face como un paquete de política listo para ejecutar en el emulador con la ROM legal del juego.

El modelo resuelve el problema de control secuencial en un entorno de alto componente de memoria (el nivel 4-3 es un castillo con plataformas móviles), aplicando PPO combinado con self-imitation learning sobre fotogramas apilados y con retardos iniciales muestreados uniformemente entre 0 y 30 fotogramas del emulador. El checkpoint seleccionado alcanza 289 clears de 310 episodios (93,2 % ± 3,6 pp) en el panel de evaluación usado para la selección, tras 7.471.104 transiciones de entrenamiento.

Es relevante como ejemplo reproducible de entrenamiento RL end-to-end con trazabilidad completa: el repositorio incluye el peso (`model.zip`), el manifiesto, la receta ejecutada y una previsualización en vídeo, además de un archivo privado del run.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (red neuronal entrenada con PPO y self-imitation learning); topología interna no disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica; bucle de control por fotogramas con retardos iniciales muestreados entre 0 y 30 fotogramas |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entorno de vídeo, sin salida de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | `model.zip` (formato de la librería GradLab), acompañado de `model.json`, `recipe.yaml` y `replay.mp4` |

Datos adicionales del paquete: tamaño del repositorio 0,1 GB, librería `gradlab`, pipeline `reinforcement-learning`, 0 descargas y 0 likes en el momento de la consulta, creado el 2026-11-20 y actualizado el 2026-12-22.

## Arquitectura y entrenamiento

La política se entrena desde cero mediante PPO con self-imitation learning, una combinación en la que se refuerzan trayectorias propias exitosas para acelerar la convergencia en niveles largos y con memorización. La entrada se construye a partir de fotogramas apilados (frame pooling) y se añade aleatorización del retardo inicial: cada episodio arranca con un retardo uniformemente muestreado entre 0 y 30 fotogramas del emulador, lo que proporciona robustez frente a la fase de arranque del estado.

El entrenamiento consume 7.471.104 transiciones y produce checkpoints en los que se evalúa la frecuencia de clears sobre un panel de retardos iniciales. No se detalla la composición exacta de las arquitecturas internas, el tamaño de la red ni el algoritmo exacto de self-imitation, por lo que esos datos figuran como no disponibles.

## Capacidades

- Control secuencial de un agente en Super Mario Bros. (NES) para el nivel 4-3.
- Política estocástica con capacidad de ejecución repetida bajo semillas de acción distintas (la evaluación usa diez semillas de acción por retardo).
- Robustez ante retardos iniciales de 0 a 30 fotogramas del emulador.
- Éxito alto en el escenario entrenado: 289/310 clears (93,2 %) en el panel de evaluación; 10/10 clears con retardo inicial cero.
- Eficiencia de trayectoria: 411,3 ± 2,3 pasos de política por clear.
- No soporta tool calling, agentes multi-paso fuera del emulador, visión para dominios generales ni idiomas; el entorno es exclusivamente el juego.
- No dispone de modo "thinking" ni capacidades multimedia más allá del propio flujo de fotogramas del emulador.

## Casos de uso

- Investigación en RL reproducible: ejecutar la política con `gradlab play` sobre la ROM propio del usuario para reproducir los resultados del checkpoint y verificar el pipeline PPO + SIL.
- Benchmark de algoritmos de control: comparar variantes de PPO y de self-imitation en el mismo nivel 4-3 y con la misma aleatorización de retardos, partiendo de una línea base medida (411,3 pasos por clear).
- Estudio de robustez a condiciones iniciales: el diseño de retardos uniformes entre 0 y 30 fotogramas permite analizar sensibilidad a la fase de arranque del episodio.
- Educación en RL práctico: el paquete incluye `recipe.yaml` y `replay.mp4`, de modo que estudiantes pueden revisar la receta completa y visualizar el comportamiento entrenado.
- Prototipado de agentes en entornos discretos con memoria: la combinación de fotogramas apilados y self-imitation es aplicable como plantilla a otros juegos de NES con niveles largos.
- Auditoría de artefactos de entrenamiento: el archivo del run (enlace al dataset privado) y los metadatos permiten trazar el checkpoint seleccionado hasta su paso de entrenamiento y su semilla (4401).
- Comparación de políticas de un mismo autor: la colección de políticas de Super Mario Bros. agrupa varios niveles, lo que facilita evaluar transferibilidad de hiperparámetros entre escenarios.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Clears en el panel de evaluacion | 289/310 (93,2 % ± 3,6 pp) |
| Clears con retardo inicial cero | 10/10 |
| Pasos de politica por clear | 411,3 ± 2,3 |
| Transiciones de entrenamiento | 7.471.104 |

Nota metodológica publicada por el autor: evaluación con política estocástica congelada, diez episodios por cada retardo inicial de 0 a 30 fotogramas del emulador; el checkpoint se eligió por máximo número de clears en ese panel (empates resueltos al paso más temprano); los ± son desviaciones estándar muestrales entre diez semillas de acción; no se usó un conjunto de holdout independiente. No hay otros benchmarks (como resultados comparados con otras políticas) en la información disponible.

## Requisitos de hardware

- Entorno específico: se ejecuta a través de GradLab con la ROM de Super Mario Bros. de NES; el modelo es una política pequeña de control visual sobre el emulador, no un modelo de lenguaje.
- VRAM estimada: no disponible en la información proporcionada.
- GPU recomendadas: no disponibles; el paquete no declara requisitos.
- Cabida en GPU de consumo: previsiblemente sí en GPU de consumo actuales por el tamaño reducido del repositorio (0,1 GB) y la naturaleza del entorno, aunque no se detalla el consumo real.
- Opciones de despliegue: `gradlab play 'hf://tsilva/SuperMarioBros-Nes-v0_Level4-3'`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles; solo se informa del coste por episodio en pasos de política (411,3 ± 2,3).

## Comparativa con modelos similares

| Aspecto | SuperMarioBros-Nes-v0_Level4-3 | Otras politicas de la coleccion tsilva | Modelos comparables |
|---|---|---|---|
| Entorno | Super Mario Bros. NES, nivel 4-3 | Otros niveles del mismo juego | No disponibles en la informacion |
| Algoritmo | PPO + self-imitation learning | Variantes del mismo pipeline GradLab | No disponible |
| Clears | 289/310 (93,2 %) | No disponible por entrada | No disponible |
| Contexto / episodio | Retardos 0-30 fotogramas | No disponible | No disponible |
| Licencia | No disponible | No disponible | No disponible |
| Disponibilidad | Hugging Face, libreria gradlab | Coleccion "policies-supermariobros-nes-v0" | No disponible |

## Limitaciones y advertencias

- El rendimiento reportado corresponde al panel de selección de checkpoint, sin holdout independiente; puede estar optimista frente a una evaluación externa.
- La política está entrenada y evaluada exclusivamente en el nivel 4-3; no hay evidencia de generalización a otros niveles, modificaciones de la ROM o entornos distintos.
- La licencia no está declarada, lo que genera incertidumbre sobre el uso comercial y la redistribución; además, el uso del paquete requiere una ROM de Super Mario Bros. obtenida legalmente por el usuario.
- La evaluación usa un panel acotado de retardos iniciales (0-30 fotogramas) y diez semillas por retardo; fuera de ese rango no hay datos.
- Es una política estocástica: el comportamiento tiene variabilidad entre semillas de acción (reflejada en ±3,6 pp y ±2,3 pasos).
- Al ser un artefacto de RL sobre un emulador, no existe riesgo de "alucinación" en el sentido lingüístico, pero sí de fallos de control no caracterizados fuera de los episodios evaluados.
- No se documentan sesgos, idiomas, cuantización ni parámetros internos de la red.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tsilva/SuperMarioBros-Nes-v0_Level4-3
- Librería GradLab: https://github.com/tsilva/gradlab
- Fuente del runtime de entrenamiento: https://github.com/tsilva/gradlab/tree/3db4f5bf2e3e4505bc0cbc030971361429acfabd
- Archivo del run (dataset privado verificado): https://huggingface.co/datasets/tsilva/gradlab-supermario-run-archives/blob/71435e4a2393d92904fe5afa3ad8bb5c9db7c91b/gradlab-e0f2b71e95f222210bbe786ea836e92e.tar.zst
- Colección de políticas Super Mario Bros. NES: https://huggingface.co/collections/tsilva/policies-supermariobros-nes-v0-6a5675af108d798040f3aafb
