# Susopita/LarpNet

## Resumen

LarpNet (publicado en Hugging Face como Susopita/LarpNet y presentado en la model card como "The Six & Seven") es un agente de conduccion autonoma para el videojuego SuperTuxKart. No es un modelo de lenguaje: es una red neuronal convolucional residual entrenada con tecnicas de aprendizaje por refuerzo e imitacion para conducir un kart usando exclusivamente imagenes RGB como entrada. El modelo predice la geometria de la pista en forma de waypoints y delega el control de direccion, derrape, freno y nitro en un controlador clasico de tipo pure pursuit.

El desarrollo corre a cargo del autor identificado como Susopita, con codigo publicado en GitHub (larper-agent) y licencia MIT. La red tiene 11,88 millones de parametros y procesa cuatro fotogramas RGB de 90x160 pixeles como observacion. Su salida combina diez waypoints situados entre 3 y 46 metros, estimacion de velocidad, ancho de pista, offset a items, indicadores de powerup y nitro, y clasificacion de pista entre 21 clases.

Es relevante como ejemplo reproducible de un pipeline completo de RL e imitacion sobre un entorno de videojuego, con metricas de evaluacion publicadas y una infraestructura documentada de siete equipos con Ray RLlib y PyTorch. La entrega incluye un modelo general y especialistas por pista para black_forest, stk_enterprise y volcano_island.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN residual (LarpNet) con cabezas de prediccion de waypoints y variables de estado, seguida de controlador pure pursuit |
| Parametros totales | 11,88 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de 4 fotogramas RGB de 90x160 |
| Tipos de cuantizacion | no disponible (pesos en PyTorch .pt) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt), checkpoint general y especialistas por pista |

## Arquitectura y entrenamiento

La arquitectura es una CNN residual que recibe una pila de cuatro fotogramas RGB de 90x160 y produce varias salidas simultaneas: diez waypoints a distancias entre 3 y 46 metros, estimacion de velocidad, ancho de pista, offset a items, flags de powerup y nitro, y una clasificacion de pista entre 21 clases. Las predicciones geometricas alimentan un controlador pure pursuit que traduce los waypoints en acciones discretas de direccion, derrape, freno y nitro. El agente es autocontenido y solo requiere numpy y torch para ejecutarse.

El entrenamiento se organizo en etapas: primero MARWIL/AWR con 53 episodios y 256.563 transiciones (37,3 minutos), despues fine-tuning de imitation learning por comportamiento (BC) sobre los mismos 53 episodios (36,6 minutos), y finalmente especializacion por pista de 1 a 5 minutos por mapa. Los datos base son 53 episodios humanos de 8,5 GB, mientras que los caches de teacher/DAgger usados para los waypoints alcanzan 285-299 episodios (1,51-1,88 M fotogramas). La infraestructura fue un cluster homogeneo de siete PCs con Intel Core Ultra 9 285K, 62 GiB de RAM, RTX PRO 4000 Blackwell de 24 GB, Ray 2.49 y PyTorch 2.7.1+cu128.

## Capacidades

- Conduccion autonoma en SuperTuxKart a partir unicamente de imagenes RGB, sin acceso a estado interno del juego.
- Prediccion de geometria de pista mediante waypoints a multiples distancias (3 a 46 metros).
- Estimacion de velocidad, ancho de pista y offset a items para planificacion de trayectoria.
- Deteccion de flags de powerup y nitro para decidir su uso.
- Clasificacion de pista entre 21 clases, con especialistas dedicados para black_forest, stk_enterprise y volcano_island.
- Control integrado de direccion, derrape, freno y nitro mediante pure pursuit.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Investigacion en aprendizaje por imitacion: el pipeline MARWIL/AWR mas BC sobre 53 episodios humanos sirve como referencia reproducible para estudiar destilacion de politicas en entornos con observaciones visuales.
- Benchmark de agentes en videojuegos: las metricas publicadas (finish rate del 100 %, posicion media 11,6 sobre 20 karts en dificultad Hard) permiten comparar nuevas politicas bajo un protocolo fijo de 20 pistas.
- Desarrollo de controladores hibridos: la combinacion de una red que predice waypoints con un controlador clasico pure pursuit es un patron util para transferir a robotica de bajo nivel computacional.
- Docencia y divulgacion: el agente es autocontenido (numpy y torch) y se puede ejecutar con un manifiesto JSON, lo que facilita demostraciones en cursos de RL.
- Entrenamiento distribuido con Ray RLlib: la infraestructura documentada de siete nodos con 168 GB de VRAM agregada sirve de plantilla para escalar experimentos de PPO/MARWIL.
- Especializacion por mapa: el flujo de fine-tuning de 1 a 5 minutos por pista es aplicable a cualquier escenario donde se quiera adaptar un agente general a entornos concretos.
- Evaluacion automatizada de agentes: los scripts de evaluacion sobre 20 pistas y los ficheros metrics.json y final_a_20tracks.json permiten montar un arnes de validacion continuo.

## Benchmarks y rendimiento

Evaluacion interna publicada en la model card: 20 pistas, una carrera por pista, 20 karts, dificultad Hard.

| Metrica | Valor |
|---|---:|
| Top-1 | 3 |
| Top-10 | 8 |
| Top-14 | 12 / 20 |
| Finish rate | 100 % |
| Posicion media | 11,6 |
| Tiempo medio | 177,5 s |

No se han publicado resultados comparativos frente a otros agentes de SuperTuxKart en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: reducida; el modelo tiene 11,88 M de parametros y el repositorio ocupa 0,5 GB, por lo que cabe en cualquier GPU consumer con varios GB de VRAM.
- GPU recomendadas: el entrenamiento se realizo con RTX PRO 4000 Blackwell de 24 GB; para inferencia basta una GPU integrada o una RTX de gama baja.
- Cabe en GPU consumer: si, practicamente en cualquier tarjeta moderna.
- Opciones de despliegue: ejecucion directa con PyTorch y numpy; integracion en el runner de SuperTuxKart mediante el manifiesto agent.json. No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada otros agentes publicados para SuperTuxKart con parametros, contexto o licencia comparables.

## Limitaciones y advertencias

- Entrenado para una sola vuelta; no modela eventos especiales de todos los mapas.
- La estrategia por puesto y el uso optimo de items quedaron explicitamente como trabajo futuro.
- El rendimiento es limitado en terminos absolutos: posicion media 11,6 sobre 20 karts y solo 3 victorias en 20 carreras.
- Depende de la representacion visual del juego y del controlador pure pursuit; cambios en el motor o en la camara pueden degradar el comportamiento.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni razonamiento simbolico.
- Licencia MIT, que permite uso comercial, pero el modelo esta disenado para un videojuego concreto y no se ha validado fuera de el.
- Riesgo de sobreajuste a las pistas vistas durante el entrenamiento; los especialistas por pista solo cubren tres mapas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Susopita/LarpNet
- Codigo del agente: https://github.com/Susopita/larper-agent
- Documentacion de arquitectura: docs/ARQUITECTURA.md (dentro del repositorio)
- Documentacion de infraestructura: docs/INFRAESTRUCTURA.md (dentro del repositorio)
- Metricas: docs/METRICAS.md (dentro del repositorio)
- Guia de reproduccion: docs/REPRODUCIR.md (dentro del repositorio)
- Entrega empaquetada: releases/the_six_and_seven.zip (dentro del repositorio)
