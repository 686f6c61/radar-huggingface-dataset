# QriusLabs/qrius-eval-ensemble

## Resumen

Qrius Eval Ensemble es un conjunto de cinco modelos del mundo (world models) de muy pequeno tamano desarrollados por Qrius Labs. Su proposito no es generar texto ni actuar como politica robótica, sino evaluar si una politica de brazo robótico simulada tendra exito en una tarea FetchPush de MuJoCo, y abstenerse de emitir veredicto cuando la incertidumbre es alta. Cada modelo tiene 553.497 parametros y se ejecuta en CPU.

El sistema combina los votos de los cinco modelos y aplica un umbral de confianza (THRESHOLD_70) para juzgar solo el 70% de los ensayos en los que se muestra seguro. Sobre 24 politicas no vistas durante el entrenamiento y 14.400 ensayos, el ensemble acierta un 93,2% en los ensayos que decide juzgar, frente al 87,9% de un modelo individual y el 83,2% de su modelo predecesor Eval Lite.

Es relevante porque plantea un enfoque de evaluacion selectiva (learning to defer) aplicado a simulacion robótica: en lugar de ejecutar siempre el simulador, el ensemble predice el resultado y deriva al simulador solo los casos dudosos, reduciendo coste computacional con una perdida acotada de precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal fully-connected (tres capas ocultas de 512 neuronas) como world model; ensemble de 5 modelos |
| Parametros totales | 553.497 por modelo (aprox. 2,77 M en el ensemble de 5) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada es un estado de 25 numeros de FetchPush y una accion |
| Tipos de cuantizacion | No disponible (pesos PyTorch en punto flotante) |
| Idiomas soportados | No aplica (modelo numerico para robotica, no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

Cada uno de los cinco modelos es una red fully-connected con tres capas ocultas de 512 neuronas que predice el siguiente estado de 25 numeros de FetchPush a partir del estado actual y la accion. La politica se ejecuta dentro de cada modelo durante 50 pasos; un modelo vota "exito" si el bloque termina a menos de 5 cm del objetivo. La confianza se calcula como el margen medio de log-distancia menos la dispersion entre modelos.

Los cinco modelos se entrenaron sobre las mismas 2.000 episodios simulados con semillas aleatorias distintas: una cuarta parte con acciones aleatorias y el resto con empujadores aprendidos y programados, la mayoria con ruido anadido en la accion. Se conservaron tambien los episodios fallidos. No se menciona uso de RLHF, DPO ni tecnicas de alineacion, al no tratarse de un modelo de lenguaje.

## Capacidades

- Prediccion del siguiente estado en un entorno FetchPush simulado de MuJoCo (estado de 25 numeros).
- Evaluacion de si una politica robótica tendra exito en un ensayo, con veredicto binario y puntuacion de confianza.
- Abtencion selectiva: declina juzgar el 30% de los ensayos con menor confianza mediante THRESHOLD_70.
- Votacion por ensemble de cinco modelos entrenados con semillas distintas.
- Ejecucion en CPU sin GPU.
- No soporta generacion de texto, codigo, vision, audio ni tool calling.
- No dispone de capacidades multilingues ni de modo de razonamiento extendido.

## Casos de uso

- Filtrado previo de ensayos en simulacion: antes de lanzar un lote grande de evaluaciones en MuJoCo, el ensemble juzga el 70% de los ensayos y solo los declinados se ejecutan en el simulador, que segun el autor reproduce las tasas de exito con 1,2 puntos de error medio.
- Ranking aproximado de politicas: la correlacion de rango entre tasas predichas y verdaderas es de 0,975 sobre 24 politicas, lo que permite ordenar candidatas con coste minimo antes de una evaluacion completa.
- Deteccion de politicas fragiles ante perturbaciones: el conjunto se evaluo con la mitad de los ensayos con un desplazamiento lateral de 8 cm del bloque a mitad de la tarea; sirve para estimar robustez frente a perturbaciones.
- Integracion en pipelines de evaluacion continua: al ejecutarse en CPU y tardar 9 minutos en reproducir todo el experimento con 2 procesos en una maquina Linux de 2 nucleos, encaja en servidores sin GPU.
- Prototipado de metodos de abtencion selectiva: el codigo de ejemplo con EnsembleJudge y BCPolicy permite reutilizar el esquema de confianza para otros entornos simulados.
- Investigacion en world models para robotica: los cinco modelos de 553.497 parametros sirven como referencia ligera para comparar arquitecturas de prediccion de dinamica en FetchPush.

## Benchmarks y rendimiento

Evaluacion sobre 24 politicas no vistas en entrenamiento, 200 tareas nuevas cada una, 14.400 ensayos, la mitad con un desplazamiento lateral de 8 cm del bloque a mitad de la tarea. "Acierto" significa que el veredicto coincide con el simulador MuJoCo.

| Juez | Acierto en el 70% de ensayos que juzga |
|---|---|
| Ensemble de los cinco modelos (votacion) | 93,2% (IC 95%: 92,3 a 93,9) |
| Un modelo individual (media de los cinco) | 87,9% |
| Eval Lite (modelo anterior) | 83,2% |
| Oracle con la tasa de exito real de cada politica | 79,6% |

Otros datos publicados:

| Metrica | Valor |
|---|---|
| Acierto juzgando todos los ensayos sin declinar ninguno | 84% |
| Correlacion de rango entre tasa predicha y real (24 politicas) | 0,975 |
| Error medio de tasa de exito al ejecutar solo el 30% declinado | 1,2 puntos |
| Acierto en llamadas de "exito" (18 politicas originales) | 86% |
| Sesgo en politicas con ruido anadido en la accion | Aprox. +5 puntos |
| Reproducibilidad Mac Apple Silicon frente a x86 Linux | 93,16% frente a 93,18% |

## Requisitos de hardware

- VRAM: no requiere GPU; los modelos corren en CPU.
- GPU recomendadas: ninguna; el autor indica explicitamente CPU only.
- Cabe en cualquier equipo consumer: el experimento completo de reproduccion tardo 9 minutos con 2 procesos en una maquina Linux de 2 nucleos.
- Opciones de despliegue: script `reproduce.py` incluido, con entorno Python 3.12 o 3.13 y `pip install -r requirements.txt`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma desagregada; solo se conoce el tiempo total de reproduccion (9 minutos, 2 workers, 2 nucleos).

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Acierto en el 70% juzgado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qrius Eval Ensemble | 553.497 por modelo (x5) | Evaluacion de politicas en FetchPush | 93,2% | MIT | Hugging Face |
| Eval Lite | No disponible | Evaluacion de politicas en FetchPush | 83,2% | No disponible | GitHub (QriusLabs/eval-lite) |
| Oracle con tasa real | No aplica | Referencia teorica | 79,6% | No aplica | No aplica |

No se han identificado otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo simulacion y una unica tarea (FetchPush); no se ha demostrado su funcionamiento en un robot real.
- Requiere posiciones exactas de los objetos como entrada.
- Las politicas de test fuertes son empujadores programados relacionados con los del entrenamiento, mas una copia aprendida de uno de ellos.
- Los veredictos de "exito" son menos fiables que los de "fracaso": 86% de acierto en las 18 politicas originales.
- Las tasas de exito para politicas con ruido anadido en la accion salen aproximadamente 5 puntos demasiado altas.
- No debe usarse para elegir la mejor politica por tarea: sus elecciones entre 18 politicas sin ruido tuvieron exito el 79,0% de las veces, frente al 84,3% de usar siempre la politica mas fuerte.
- No debe usarse para planificar o entrenar una politica y luego juzgarla con los mismos modelos: en una prueba anterior, las politicas que planificaron con el modelo evaluador obtuvieron puntuaciones entre 20 y 66 puntos demasiado altas.
- No se documentan sesgos de otro tipo ni restricciones de licencia para uso comercial; la licencia MIT permite uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/QriusLabs/qrius-eval-ensemble
- Repositorio Eval Lite: https://github.com/QriusLabs/eval-lite
- Sitio de Qrius Labs: https://qriuslabs.com
- Contacto: gm@qriuslabs.com
