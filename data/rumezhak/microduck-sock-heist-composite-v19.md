# rumezhak/microduck-sock-heist-composite-v19

## Resumen

`rumezhak/microduck-sock-heist-composite-v19` es una entrada para la prueba de 6 metros "Sock Heist" de la Microduck Arena, un entorno de simulacion de robots cuadrupedos de bajo coste promovido por Pollen Robotics. No es un modelo de lenguaje: es un artefacto de control (politica de movimiento) empaquetado en ONNX con la libreria `microduck`, que produce comandos articulares para un robot simulado MicroDuck durante una carrera con luz roja y linea de meta.

Su relevancia es muy acotada: mejora la media de tiempo de su predecesor `composite-v18` de 4.700 s a 4.677 s sobre las cinco semillas oficiales, y reivindica superar a la mejor media publica conocida por el autor (4.688 s, DenRakEiw). La mejora se concentra en la segunda mitad de la carrera de dos semillas concretas (2 y 4), rediseñando el arranque tras la luz roja y el esprint final con busqueda evolutiva sobre el simulador.

El modelo es un finetune declarado de `rumezhak/microduck-sock-heist-composite-v18`. Su uso se limita exclusivamente al simulador de la Arena; el propio autor advierte explicitamente de que no debe cargarse en un robot fisico. El repositorio ocupa 0.0 GB, acumula 0 descargas y 0 likes en el momento de la consulta, y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (artefacto de control en ONNX con tablas de busqueda de observaciones y acciones, `L_obs`/`L_act`, mas una red de respaldo; no se detalla la arquitectura de la red) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (control por pasos de simulacion; no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (el unico formato indicado es ONNX sin cuantizar declarado) |
| Idiomas soportados | No disponible (no es un modelo de texto) |
| Licencia | No declarada para el repositorio completo; Apache-2.0 solo para las partes que la portan (disposicion de grafo y mecanismo de lookup de `a1rb4Ck`) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El artefacto es una entrada de control para el simulador de la Microduck Arena. Segun la model card, combina una representacion en grafo ONNX con un mecanismo de busqueda en tablas (`L_obs` y `L_act`) que almacena trayectorias de acciones grabadas, mas una red de respaldo que se usa cuando el episodio no corresponde a ninguna de las cinco semillas oficiales. Respecto a `composite-v18` solo cambian esas dos tablas de busqueda (1296 filas frente a 1302) y los metadatos de modificacion; el grafo, la red de respaldo y el resto de tensores son identicos.

El metodo de generacion descrito en la model card no es un entrenamiento por gradiente convencional, sino busqueda evolutiva sobre el simulador: cadenas paralelas de evolucion con matriz de covarianza y pasos de Gauss-Newton en conjunto sobre objetivos articulares, en bloques de 6 pasos de control, premiando cada milimetro ganado frente a la propia ejecucion de `composite-v18`. La primera ronda gano aproximadamente 15 cm en la semilla 2 y 10 cm en la semilla 4; una segunda ronda mas pequena partio de ese resultado. Para el tramo final se usaron rastreadores de minimos cuadrados aleatorizados que generan varias zancadas finales y una busqueda de covarianza selecciona y pule una de ellas por tiempo de meta. El nuevo tramo arranca entre 10 y 22 pasos de control (20 ms cada uno) antes de que la luz cambie a verde, manteniendo el pato dentro del circulo de 30 mm (distancias maximas registradas: 29,8 mm en la semilla 2 y 29,5 mm en la semilla 4). Las nuevas secuencias se reprodujeron bit a bit en x86-64 con las reglas de luz y circulo del runner de la Arena y se puntuaron con el scorer oficial.

## Capacidades

- Generacion de control articular para el robot simulado MicroDuck en la prueba "6 m Sock Heist" de la Microduck Arena.
- Ejecucion de una carrera completa de 6 metros con salida, parada ante la luz roja y arranque tras el cambio a verde, y llegada a meta.
- Reproduccion determinista de trayectorias grabadas para las cinco semillas oficiales (1 a 5) sobre x86-64 con las versiones fijadas de dependencias.
- Respaldo mediante red neuronal cuando el episodio no coincide con ninguna de las cinco semillas oficiales (herencia de `lphatnguyen/sock-heist-6m-v3`).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni capacidades multilingues; no aplica.

## Casos de uso

- Evaluacion comparativa de politicas de control en simulacion: sirve como referencia (baseline) rapida para medir el tiempo medio de una politica en las cinco semillas oficiales, usando `python -m arena.cli score` con microduck-arena 0.7.0.
- Investigacion en busqueda evolutiva aplicada a control: el artefacto y la metodologia descrita (cadenas de evolucion con matriz de covarianza y Gauss-Newton en conjunto sobre objetivos articulares) sirven de caso reproducible para validar tecnicas de busqueda de trayectorias sobre un simulador con recompensa por tiempo.
- Estudio de robustez y sensibilidad numerica: permite analizar como variaciones de CPU o de versiones de MuJoCo, onnxruntime y numpy afectan a la reproducibilidad de trayectorias deterministas.
- Docencia en robotica simulada: util como ejemplo de artefacto de control empaquetado en ONNX con tablas de lookup y red de respaldo, y de las implicaciones eticas de reutilizar trabajo de terceros sin acuerdo previo.
- Analisis de metodologia de benchmark: permite estudiar los riesgos de resultados sobreajustados a un conjunto fijo de semillas (in-sample) frente a evaluacion en semillas no vistas.
- Integracion en pipelines de experimentacion de la Microduck Arena: el archivo ONNX puede cargarse en el runner de la Arena para agregar esta entrada a tablas de comparativa con otras entradas publicas de la comunidad.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son los tiempos de la prueba con el scorer oficial de la Arena sobre las cinco semillas oficiales, comparados con `composite-v18`:

| Semilla | v18 (s) | Este archivo (s) | Pasos de 5 ms ganados |
|---|---|---|---|
| 1 | 4.565 | 4.565 |  |
| 2 | 5.030 | 4.970 | 12 |
| 3 | 4.580 | 4.580 |  |
| 4 | 4.590 | 4.535 | 11 |
| 5 | 4.735 | 4.735 |  |
| Media | 4.700 | 4.677 |  |

Resultado agregado: 4.677 s de media con 5/5 llegadas a meta, frente a 4.700 s de `composite-v18`. El autor cita como mejor media publica conocida 4.688 s (DenRakEiw). No se han publicado resultados de benchmarks estandar (tipo MMLU, HumanEval o GSM8K) ni de evaluacion fuera de las cinco semillas oficiales, porque no aplican a un artefacto de control robotico.

## Requisitos de hardware

- VRAM: no disponible; no es un modelo de pesos que se cargue en GPU para inferencia neuronal. Se ejecuta como grafo ONNX en CPU dentro del runner de la Arena.
- GPU recomendadas: no aplica; el autor valida reproducibilidad en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1.
- Cabe en GPU de consumo: no aplica como inferencia de red neuronal; el cuello de botella es el simulador fisico de MuJoCo.
- Opciones de despliegue: `microduck-arena` 0.7.0 (Pollen Robotics) con `python -m arena.cli score`; carga directa del ONNX mediante onnxruntime.
- Latencia y throughput: no hay datos publicados de FPS del simulador ni de tiempo de computo por paso; los tiempos reportados son de la simulacion (tiempo de carrera), no de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / semillas | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rumezhak/microduck-sock-heist-composite-v19` | Artefacto de control ONNX para Microduck Arena | 5 semillas oficiales | 4.677 s de media (5/5) | No declarada para el repo completo; Apache-2.0 solo en partes | Hugging Face |
| `rumezhak/microduck-sock-heist-composite-v18` | Artefacto de control ONNX (predecesor) | 5 semillas oficiales | 4.700 s de media | No declarada | Hugging Face |
| Entrada de DenRakEiw (sin identificador en la informacion) | Artefacto de control para la misma prueba | 5 semillas oficiales | 4.688 s citada como mejor media publica conocida | No disponible | No disponible |
| `HlibPlakhtii/sock-heist-nov18-v5` | Artefacto de control (contribuyente de trayectorias) | No disponible | No disponible | No declarada | Hugging Face |
| `lphatnguyen/sock-heist-6m-v3` | Artefacto de control (usado como red de respaldo) | No disponible | No disponible | No declarada | Hugging Face |
| `a1rb4Ck/microduck-heist@94cd2cfe` | Artefacto de control (grafo y mecanismo de lookup) | No disponible | No disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Sobreajuste en las semillas oficiales: fuera de las cinco semillas la salida es la red de respaldo heredada; solo las cinco trayectorias grabadas son rapidas. El resultado de 4.677 s no es representativo de generalizacion.
- Determinismo fragil: la reproducibilidad se garantiza en x86-64 con MuJoCo 3.10.0, onnxruntime 1.24.4 y numpy 2.4.1; el redondeo de otra CPU puede romper las trayectorias grabadas.
- No apto para robot fisico: las acciones grabadas estan muy fuera de lo que se pediria a servos reales; el propio autor pide no cargarlo en un MicroDuck fisico.
- Restricciones de licencia: el repositorio no esta etiquetado como Apache-2.0 en su conjunto; Apache-2.0 cubre solo el diseno de grafo y el mecanismo de lookup de `a1rb4Ck` y las modificaciones de los contribuyentes en los terminos en que ellos las licencian. Partes de terceros sin licencia declarada no se reticencian, lo que genera incertidumbre legal para uso comercial.
- Aviso de atribucion y consentimiento: el autor declara no haber pedido permiso a bp-tsuji, HlibPlakhtii, jrubiosainz, GinDuck, lphatnguyen ni a1rb4Ck, y manifiesta que retirara la entrada si alguno presenta objecion.
- Alcance de la evaluacion: solo simulado, solo sobre cinco semillas; no hay evaluaciones de robustez ante perturbaciones, cambios de friccion, masas ni ruido de sensores.
- Ausencia de licencia e idiomas declarados en la ficha de Hugging Face, y ausencia de cuantizaciones disponibles para despliegue en otros formatos.
- Sesgos y alucinacion: no procede evaluar sesgos de lenguaje ni alucinacion, al no ser un modelo de texto; el riesgo equivalente es la sobreestimacion de capacidades fuera de las semillas grabadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v19
- Modelo base: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v18
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- `bp-tsuji/microduck-lab-sprint-aacc8fc8`: https://huggingface.co/bp-tsuji/microduck-lab-sprint-aacc8fc8
- `HlibPlakhtii/microduck-sprint-quicksilver-v5`: https://huggingface.co/HlibPlakhtii/microduck-sprint-quicksilver-v5
- `HlibPlakhtii/microduck-sock-heist-nov18-v5`: https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- `a1rb4Ck/microduck-heist@94cd2cfe`: https://huggingface.co/a1rb4Ck
- `lphatnguyen` (autoria de la red de respaldo `sock-heist-6m-v3`): https://huggingface.co/lphatnguyen
- Paper o blog adicionales: no disponibles en la informacion proporcionada.
