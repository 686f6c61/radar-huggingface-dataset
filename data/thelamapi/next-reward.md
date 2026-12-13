# thelamapi/Next-Reward

## Resumen

Next Reward es un agente de aprendizaje por refuerzo de proposito muy acotado, publicado por el usuario thelamapi en Hugging Face. No es un modelo de lenguaje ni una red neuronal profunda: aprende una tabla de transiciones y valores de recompensa a partir de movimientos simulados en rejillas (grid worlds) y, dada una mapa visible, calcula una politica mediante iteracion de valores. El checkpoint se exporta como un unico fichero JSON que se ejecuta en CPU con NumPy, sin dependencias de GPU ni frameworks de deep learning.

El modelo resuelve un problema concreto: navegacion determinista en rejillas de 5x5, 6x6 y 7x7 durante el entrenamiento, y evaluacion en mapas de 5x5, 8x8 y 12x12. Estima frecuencias de desplazamiento para cuatro acciones bajo dieciseis patrones de muros vecinos y recompensas medias para tres tipos de destino (suelo, pozo y meta). La inferencia combina la geometria del mapa, los tipos terminales conocidos, esas estimaciones aprendidas y un factor de descuento de 0,98.

Su relevancia es la de una pieza educativa o de referencia: demuestra un pipeline completo de RL tabular con evaluacion held-out, reproducibilidad por semilla y serializacion verificada, en un formato minimo de 0,0 GB. No compite con modelos fundacionales; su interes esta en la trazabilidad del experimento y en la simplicidad del despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RL tabular con iteracion de valores sobre tabla de transiciones y recompensas aprendidas |
| Parametros totales | no disponible (checkpoint JSON con tablas de frecuencias y recompensas; no es una red neuronal) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada = mapa de rejilla visible) |
| Tipos de cuantizacion | no disponible (no aplica; ejecucion en CPU con NumPy) |
| Idiomas soportados | ingles (documentacion y API) |
| Licencia | no disponible |
| Formato de pesos | JSON (`model.json`), cargado mediante `NextReward.load` |
| Factor de descuento | 0,98 |
| Acciones | 4 |
| Patrones de muros vecinos | 16 |
| Tipos de destino | 3 (suelo, pozo, meta) |
| Semilla de entrenamiento del checkpoint exportado | 73 |
| Tamano del repo | 0,0 GB |

## Arquitectura y entrenamiento

El sistema no emplea un transformer ni una red neuronal. Entrena sobre muestras de transiciones estado-accion aleatorias en mapas procedurales de 5x5, 6x6 y 7x7. Aprende dos componentes: (1) frecuencias de desplazamiento para cuatro acciones condicionadas a dieciseis patrones de muros vecinos, y (2) recompensas medias para tres tipos de destino. En inferencia, dado un mapa visible, aplica iteracion de valores con descuento 0,98 usando la geometria del mapa, los tipos terminales conocidos y las estimaciones aprendidas para producir una politica por celda.

El checkpoint exportado corresponde a la semilla 73. El script `experiment.py --output run` entrena y puntua tres semillas (73, 101 y 149), escribe un checkpoint recargable, metricas por semilla y los mapas de test exactos, y verifica que la serializacion preserva la politica exportada en cada tablero de evaluacion. Los mapas de test se excluyeron de los tres conjuntos de entrenamiento por hash de contenido.

## Capacidades

- Calculo de politica greedy sobre mapas de rejilla visibles mediante iteracion de valores.
- Modelado de cuatro acciones de movimiento con desplazamiento determinista.
- Manejo de tres tipos de celda terminal: suelo transitable, pozo (X) y meta (G).
- Deteccion de muros (#) como celdas bloqueadas; las entradas de politica para muros y celdas terminales se marcan como -1.
- Generalizacion a tamanos de mapa no vistos en entrenamiento (evaluado en 8x8 y 12x12).
- Ejecucion en CPU con NumPy a partir de un unico fichero JSON.
- Reproducibilidad completa por semilla y verificacion de serializacion.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni capacidades multilingues mas alla de la API en ingles.

## Casos de uso

- Docencia de RL tabular: sirve como ejemplo ejecutable de iteracion de valores con checkpoint JSON y evaluacion held-out, adecuado para practicas donde el alumnado inspecciona directamente las tablas aprendidas.
- Referencia de reproducibilidad: el comando `experiment.py --output run` genera metricas por semilla y mapas de test exactos, util para validar pipelines de experimentacion antes de escalar a modelos mayores.
- Test de serializacion: el propio flujo comprueba que el checkpoint recargado reproduce la politica en cada tablero, lo que lo convierte en un caso de prueba para herramientas de versionado de artefactos.
- Prototipado de navegacion en rejillas: para entornos simulados deterministas con mapa completamente visible, el agente calcula politica sin GPU ni framework de deep learning.
- Baseline en investigacion de planificacion: al compararse contra un greedy por distancia Manhattan con desempate por orden de accion, ofrece una referencia medible en tareas de pathfinding en rejillas.
- Integracion en demos interactivas: el Space asociado y la API minima (`NextReward.load`, `agent.policy`) permiten montar visualizaciones de politica sobre mapas pequenos con coste de computo despreciable.
- Validacion de entornos de simulacion: util para comprobar que un simulador de rejillas produce transiciones consistentes antes de entrenar agentes mas complejos.

## Benchmarks y rendimiento

Evaluacion held-out sobre 120 mapas nuevos, con todos los inicios de suelo alcanzables y referencia de camino mas corto por BFS. Los conteos son por semilla de entrenamiento y las tres semillas produjeron las mismas puntuaciones.

| Tamano de mapa | Mapas | Inicios alcanzables | Agente llega a meta en camino mas corto | Greedy llega a meta |
|---|---:|---:|---:|---:|
| 5x5 | 40 | 569 | 569 | 474 |
| 8x8 | 40 | 1.417 | 1.417 | 927 |
| 12x12 | 40 | 3.373 | 3.373 | 1.555 |

Se contabilizaron aparte 1.122 celdas de suelo sin camino a la meta. El tablero de la demo original se puntuo por separado con 21/21 para ambos metodos.

## Requisitos de hardware

- VRAM: no aplica; la inferencia se ejecuta en CPU con NumPy.
- GPU recomendadas: ninguna; no requiere aceleracion por hardware.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,0 GB y el checkpoint es un unico JSON.
- Opciones de despliegue: ejecucion directa en Python con NumPy (`from next_reward import NextReward, ACTIONS`), o exposicion via el Space de Hugging Face.
- Latencia y throughput: no disponibles de forma numerica; la iteracion de valores sobre mapas de hasta 12x12 y las tablas de 16 patrones de muros y 3 tipos de destino implican un coste de computo muy bajo.
- No requiere vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (RL tabular con checkpoint JSON para navegacion en rejillas). Como referencia interna, el propio autor incluye un baseline greedy por distancia Manhattan con desempate por orden de accion, cuyos resultados se recogen en la tabla de benchmarks.

## Limitaciones y advertencias

- El alcance medido asume rejilla estatica completamente visible y movimiento determinista; no cubre navegacion real, obstaculos cambiantes, observaciones parciales ni actuadores estocasticos.
- La evaluacion se limita a disposiciones reordenadas bajo las mismas reglas de movimiento; no hay evidencia de generalizacion a otras dinamicas.
- El entrenamiento se realizo en mapas de 5x5, 6x6 y 7x7, mientras que la evaluacion incluye 8x8 y 12x12; el comportamiento en tamanos muy superiores no esta caracterizado.
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no soporta codigo, matematicas ni vision.
- Riesgo de alucinacion no aplica en el sentido habitual, pero la politica depende de las estimaciones tabulares aprendidas y de los tipos terminales conocidos; mapas con celdas o dinamicas no representadas pueden producir politicas incorrectas.
- La licencia no esta disponible, por lo que no puede confirmarse el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- El repositorio tiene 0 descargas y 1 like, y el checkpoint corresponde a una sola semilla (73); aunque las tres semillas evaluadas dieron las mismas puntuaciones, la madurez del proyecto es minima.
- Idioma de la documentacion y la API: solo ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelamapi/Next-Reward
- Demo (Space): https://huggingface.co/spaces/thelamapi/Next-Reward
